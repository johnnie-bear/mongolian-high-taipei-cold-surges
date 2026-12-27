"""Download official CODiS all-element daily reports through the site's CSV button."""
import argparse
import calendar
import csv
import hashlib
import gzip
import json
import io
import os
import tempfile
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs

URL = 'https://codis.cwa.gov.tw/StationData'
RAW = Path('data/raw/taipei_temperature')
OUT = Path('results')
SAMPLES = ('1979-12', '2017-12')
PILOT = ('1979-12','1980-02','1994-01','2005-01','2017-12','2020-02')
MONTHS = [f'{y}-{m:02}' for y in range(1979,2022) for m in range(1,13)]


def days(month):
    return calendar.monthrange(*map(int,month.split('-')))[1]


TEMP_MONTHS = ('1992-02','1994-01','1996-02','1997-08')
HOURS = ('1979-12','1980-02',*TEMP_MONTHS,'1997-09','2005-01','2016-01','2017-12','2020-02')
HOURLY = False
STATION = 'auto'


def station(m):
    if STATION != 'auto':
        return STATION
    return '466921' if '1992-02' <= m <= '1997-08' else '466920'


def target(month):
    suffix = '-AirTemperature-hour' if HOURLY else ''
    return RAW / f'{station(month)}-{month}{suffix}.csv'


def number(token):
    try:
        v = float(token)
        return v if -20 < v < 55 else None
    except ValueError:
        return None


def hourly(data,m):
    header,*rows,avg = csv.reader(io.StringIO(data.decode('utf-8-sig')),strict=True)
    if header!=['日/時',*map(str,range(1,25)),'平均'] or avg[0]!='平均' or len(avg)!=26:
        raise ValueError(f'Unexpected hourly layout {header} {avg[:1]}')
    if len(rows)!=days(m):
        raise ValueError('Wrong day count')
    values = {}
    for d,row in enumerate(rows,1):
        if len(row)!=26 or int(row[0])!=d:
            raise ValueError('Duplicate, unordered or malformed date')
        for h,token in enumerate(row[1:25],1):
            values[f'{m}-{d:02} H{h:02}']=number(token)
    return values,26,hashlib.sha256(data).hexdigest()


def validate(path, month):
    data = path.read_bytes()
    if path.name != target(month).name or b'<html' in data.lower():
        raise ValueError('Wrong filename or HTML')
    if HOURLY:
        return hourly(data,month)
    zh, en, *rows = csv.reader(io.StringIO(data.decode('utf-8-sig')), strict=True)
    if len(en)<5 or len(zh)!=len(en) or en.count('T Min')!=1 or en.count('ObsTime')!=1:
        raise ValueError('Unexpected report columns')
    i,j = en.index('ObsTime'),en.index('T Min')
    if zh[j]!='最低氣溫(℃)' or zh[i]!='觀測時間(day)':
        raise ValueError('Wrong unit or time resolution')
    values = {}
    for r in rows:
        if len(r)!=len(en):
            raise ValueError('Malformed row')
        day = int(r[i])
        date = f'{month}-{day:02}'
        if date in values or not 1<=day<=days(month):
            raise ValueError('Duplicate or invalid date')
        values[date] = number(r[j])
    if len(values)!=days(month):
        raise ValueError(f'Expected {days(month)} dates, got {len(values)}')
    return values,len(en),hashlib.sha256(data).hexdigest()


def record(month,status,detail='',digest=''):
    path = OUT/('hourly_download_log.csv' if HOURLY else 'daily_supplement_log.csv')
    with path.open('a',encoding='utf8',newline='') as f:
        w = csv.writer(f)
        if not f.tell():
            w.writerow(['timestamp','month','status','detail','sha256','source','station','report'])
        w.writerow([datetime.now().astimezone().isoformat(),month,status,detail,digest,URL,station(month),'one_date:AirTemperature' if HOURLY else 'report_month'])
    print(month,status,detail,flush=True)


def audit():
    log = OUT/('hourly_download_log.csv' if HOURLY else 'daily_supplement_log.csv')
    last = {}
    if log.exists():
        with log.open(encoding='utf8') as f:
            for row in csv.DictReader(f):
                last[row['station'],row['month']] = row['status']+' '+row['detail']
    rows = []
    for m in MONTHS:
        valid = cols = 0
        digest = missing = ''
        status = 'absent'
        reason = last.get((station(m),m),'not attempted')
        if target(m).exists():
            try:
                values,cols,digest = validate(target(m),m)
                valid = sum(v is not None for v in values.values())
                missing = '|'.join(k for k,v in values.items() if v is None)
                status = 'complete' if not missing else 'partial' if valid else 'no_tmin'
                reason = 'missing or invalid temperature' if missing else ''
            except Exception as e:
                status,reason = 'invalid',str(e)
        rows.append([m,status,days(m)*(24 if HOURLY else 1),valid,cols,missing,reason,digest,station(m),str(target(m))])
    names = ('hourly_data_availability','hourly_missing_months') if HOURLY else ('daily_data_availability_updated','daily_missing_months_updated')
    for name in names:
        with (OUT/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
            w = csv.writer(f)
            w.writerow(['month','status','expected','valid','columns','missing_slots','reason','sha256','station_id','source_file'])
            w.writerows(r for r in rows if name==names[0] or r[1]!='complete')
    print('Complete months:',sum(r[1]=='complete' for r in rows),'Valid records:',sum(r[3] for r in rows))


def fetch(page,m,folder):
    # Use the page's own month selector model and export the unmodified browser download.
    kind = 'one_date' if HOURLY else 'report_month'
    def matches(response):
        if response.url.split('?')[0]!='https://codis.cwa.gov.tw/api/station':
            return False
        q = parse_qs(response.request.post_data or '')
        return (response.url.split('?')[0]=='https://codis.cwa.gov.tw/api/station'
                and q.get('type')==[kind] and q.get('stn_ID')==[station(m)]
                and (not HOURLY or q.get('item')==['AirTemperature'])
                and q.get('start',[''])[0].startswith(m+'-01'))
    with page.expect_response(matches,timeout=35000) as event:
        page.evaluate("""([m,id,kind])=>{
          const s=global.vm.$refs['stn-tool'];
          global.vm.selected_remove_station='show';
          s.default_type=kind;
          
          s.table.report_month=m+'-01T00:00:00+08:00';
          if(!s.show) global.vm.show_stn_tool({stn_id:id});
          if(kind==='one_date') return s.$nextTick().then(()=>{s.obs_item='AirTemperature'});
        }""",[m,station(m),kind])
    response = event.value
    if response.status in (401,403,429):
        raise PermissionError(f'HTTP {response.status}')
    if not response.ok:
        raise ValueError(f'HTTP {response.status}')
    body = response.body()
    payload = json.loads(gzip.decompress(body) if body.startswith(bytes([31,139])) else body)
    if payload.get('code')==200 and payload.get('data')==[] and payload.get('metadata',{}).get('count')==0:
        return None
    if HOURLY:
        recs=payload['hour']['data']
        if not recs and payload['hour'].get('metadata',{}).get('count')==0:
            return None
        times = [str(r['DataTime']) for r in recs[0]['dts']]
        meta=payload['hour'].get('metadata',{})
        with (OUT/'hourly_time_metadata.csv').open('a',newline='',encoding='utf8') as f:
            w=csv.writer(f)
            if not f.tell():
                w.writerow(['station_id','month','timezone','rows','first','last','clock_labels','variable_keys'])
            keys=set()
            for r in recs[0]['dts']:
                keys.update((r.get('AirTemperature') or {}).keys())
            w.writerow([station(m),m,meta.get('timezone'),len(times),min(times),max(times),
                        '|'.join(sorted(set(t[11:19] for t in times))),'|'.join(sorted(keys))])
        if not times or not all(t.startswith(m) for t in times) or len(times)!=len(set(times)):
            raise ValueError(f'Unexpected hourly dates {times[:1]} {times[-1:]}')
        dates = sorted(set(t[:10] for t in times))
    else:
        dates = [str(r['DataDate'])[:10] for r in payload['data'][0]['dts']]
    if not dates or any(not d.startswith(m+'-') for d in dates) or len(set(dates))!=len(dates):
        raise ValueError('Invalid response dates')
    page.wait_for_function("""([m,id,kind])=>{
        const s=global.vm.$refs['stn-tool'];
        return s.selected_type===kind && s.stn_info.ID===id
          && s.table.report_month.startsWith(m) && s.table[kind+'_vtd'].tbody_rows.length>0
    }""",arg=[m,station(m),kind],timeout=8000)
    with page.expect_download(timeout=12000) as event:
        page.locator('.lightbox-tool-type-ctrl-btn:visible').filter(has_text='CSV').click(timeout=8000)
    download = event.value
    if download.suggested_filename!=target(m).name:
        raise ValueError('Unexpected station or month')
    tmp = folder/target(m).name
    download.save_as(tmp)
    return tmp


def run(months,pilot):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p, tempfile.TemporaryDirectory(dir=RAW) as folder:
        browser = p.chromium.launch(channel='chrome')
        print('Chrome',browser.version,flush=True)
        page = None
        comparisons=set()
        previous = None
        for m in months:
            if previous!=station(m) and page:
                page.close()
                page=None
            previous=station(m)
            dest = target(m)
            if dest.exists() and not (pilot and m in SAMPLES and station(m)=='466920'):
                try:
                    record(m,'existing','',validate(dest,m)[2])
                except Exception as e:
                    record(m,'invalid_existing',str(e))
                continue
            if pilot and m in SAMPLES and dest.exists():
                comparisons.add(m)
            for attempt in range(3):
                try:
                    time.sleep(1 if not attempt else 5*attempt)
                    if page is None:
                        page = browser.new_page()
                        # Request uncompressed JSON for the site's own report request.
                        def report_request(route):
                            if HOURLY and parse_qs(route.request.post_data or '').get('item')!=['AirTemperature']:
                                route.abort()
                                return
                            headers = dict(route.request.headers)
                            headers['accept-encoding'] = 'identity'
                            response = route.fetch(headers=headers,timeout=30000,max_redirects=0)
                            route.fulfill(response=response)
                        page.route('https://codis.cwa.gov.tw/api/station?*',report_request)
                        page.goto(URL,wait_until='domcontentloaded',timeout=90000)
                        page.wait_for_function("typeof global!='undefined' && global.vm?.$refs['stn-tool']?.table")
                    tmp = fetch(page,m,Path(folder))
                    if tmp is None:
                        record(m,'no_data','CODiS HTTP 200, count=0, data=[]')
                        break
                    with tmp.open(encoding='utf-8-sig',newline='') as f:
                        report = list(csv.reader(f))
                    if (len(report)==days(m)+2 and report[0][0]=='觀測時間(day)'
                            and report[1][0]=='ObsTime' and 'T Min' not in report[1]
                            and '最低氣溫(℃)' not in report[0]
                            and all(len(r)==len(report[1]) and int(r[0])==i
                                    for i,r in enumerate(report[2:],1))):
                        record(m,'no_tmin','No T Min. Columns: '+'|'.join(report[1]),
                               hashlib.sha256(tmp.read_bytes()).hexdigest())
                        tmp.unlink()
                        break
                    values,cols,digest = validate(tmp,m)
                    if m in SAMPLES and pilot and dest.exists():
                        original = validate(dest,m)
                        if values!=original[0] or None in values.values():
                            raise ValueError('Sample mismatch')
                        comparisons.discard(m)
                        record(m,'matched',f'{len(values)} records, Celsius, byte_equal={digest==original[2]}',digest)
                    else:
                        os.link(tmp,dest)  # atomic exclusive creation
                        record(m,'downloaded',f'{cols} columns',digest)
                    tmp.unlink()
                    break
                except PermissionError as e:
                    record(m,'blocked',str(e))
                    raise
                except Exception as e:
                    record(m,'failed' if attempt==2 else 'retry',str(e)[:220])
                    if page:
                        page.close()
                    page = None
        if comparisons:
            raise SystemExit(f'Unverified samples: {sorted(comparisons)}')


def main(hourly_mode=False):
    global HOURLY, RAW, STATION
    HOURLY=hourly_mode
    if HOURLY:
        RAW=RAW/'hourly'
    parser = argparse.ArgumentParser()
    parser.add_argument('--station',choices=['auto','466920','466921'],default='auto')
    parser.add_argument('--start',default=MONTHS[0])
    parser.add_argument('--end',default=MONTHS[-1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--pilot',action='store_true')
    mode.add_argument('--audit',action='store_true')
    args = parser.parse_args()
    if args.start not in MONTHS or args.end not in MONTHS or args.end<args.start:
        parser.error('Use YYYY-MM within 1979-01 to 2021-12 in chronological order')
    STATION=args.station
    OUT.mkdir(exist_ok=True)
    RAW.mkdir(parents=True,exist_ok=True)
    months=[m for m in MONTHS if args.start<=m<=args.end]
    if args.pilot:
        months=HOURS if HOURLY else TEMP_MONTHS if STATION=='466921' else PILOT
        if HOURLY and STATION!='auto':
            months=[m for m in months if (STATION=='466921')==('1992-02'<=m<='1997-08')]
    try:
        if not args.audit:
            run(months,args.pilot)
            if args.pilot:
                for m in months:
                    if STATION=='466920' and m=='1994-01' and not HOURLY:
                        continue
                    vals=validate(target(m),m)[0]
                    nums=[v for v in vals.values() if v is not None]
                    print(m,len(nums),min(nums),max(nums))
                    if HOURLY and m in SAMPLES:
                        assert (len(nums),min(nums),max(nums))==((744,9.8,27.8) if m=='1979-12' else (744,12.9,26.2))
                    if not HOURLY and m=='1994-01':
                        assert (len(nums),vals[m+'-01'],vals[m+'-21'])==(31,13.1,8.1)
    finally:
        STATION='auto'
        audit()


if __name__=='__main__':
    main()
