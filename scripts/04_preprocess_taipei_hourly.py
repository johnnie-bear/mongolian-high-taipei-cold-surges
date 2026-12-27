"""Preserve original CODiS labels and sample instantaneous observations on UTC hours."""
import csv
from datetime import datetime, timedelta, timezone
from importlib import import_module

base = import_module('03_preprocess_taipei_daily')
LST = timezone(timedelta(hours=8))
UTC = timezone.utc
HOUR = timedelta(hours=1)


def main():
    with open('results/hourly_time_metadata.csv') as f:
        meta = {(r['station_id'],r['month']):r for r in csv.DictReader(f)}
    prev = datetime(1979,1,1,tzinfo=LST)
    ticks = set()
    n = 0
    with (base.OUT/'taipei_hourly_temperature.csv').open('w',newline='') as a, (
            base.OUT/'taipei_6hourly_temperature.csv').open('w',newline='') as b:
        hourly, six = csv.writer(a), csv.writer(b)
        columns = 'original_date original_hour original_time_marker datetime_lst datetime_utc year month day hour winter_year station_id temperature is_missing is_djf is_ndjfm is_reference_period source_file'.split()
        for w in (hourly,six):
            w.writerow(columns)
        for station, filename, values in base.reports(True):
            m = filename[7:14]
            info = meta[station,m]
            labels = info['clock_labels'].split('|')
            assert info['timezone']=='+08:00' and int(info['rows'])==len(values)
            assert labels == [f'{i:02}:00:00' for i in range(1,24)]+['23:59:00']
            for key,t in values.items():
                raw, hour = key.split(' H')
                h = int(hour)
                local = datetime.fromisoformat(raw).replace(tzinfo=LST)+h*HOUR
                utc = local.astimezone(UTC)
                assert local-prev == HOUR and t is not None and utc.astimezone(LST)==local
                prev = local
                winter,djf,nd,ref = base.season(local)
                row = [raw,h,labels[h-1],local.isoformat(),utc.isoformat(),local.year,local.month,
                       local.day,local.hour,winter,station,t,False,djf,nd,ref,filename]
                hourly.writerow(row)
                n += 1
                if utc.hour in (0,6,12,18):
                    assert local.hour == (utc.hour+8)%24
                    if ticks:
                        assert utc-last == 6*HOUR
                    six.writerow(row)
                    ticks.add(utc)
                    last = utc
    assert n==376944 and len(ticks)==n//6 and prev==datetime(2022,1,1,tzinfo=LST)
    with (base.OUT/'mongolian_high_events.csv').open() as f, open('results/stage6_alignment.csv','w',newline='') as g:
        w = csv.writer(g)
        w.writerow(['event_id','day0_utc','day0_lst','matched','valid_6h_points'])
        ids = set()
        for r in csv.DictReader(f):
            d = datetime.fromisoformat(r['day0_utc'])
            assert d.astimezone(LST).isoformat()==r['day0_taipei']
            count = sum(d+i*HOUR in ticks for i in range(-168,169,6))
            w.writerow([r['event_id'],d.isoformat(),r['day0_taipei'],d in ticks,count])
            assert d in ticks and count==57 and r['event_id'] not in ids
            ids.add(r['event_id'])
    assert len(ids)==269
    print(n,len(ticks),min(ticks),max(ticks),len(ids))


if __name__=='__main__':
    main()
