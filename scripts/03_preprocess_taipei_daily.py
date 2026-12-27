"""Official daily minimum, full calendar. Run from the project root."""
import csv
from datetime import date, timedelta
from importlib import import_module
from pathlib import Path

source = import_module('02_download_taipei_temperature')
OUT = Path('data/processed')


def season(d):
    nd = d.month in (11, 12, 1, 2, 3)
    winter = d.year - int(d.month <= 3) if nd else None
    return winter, d.month in (12, 1, 2), nd, nd and 1979 <= winter <= 2020


def reports(hourly=False):
    source.HOURLY = hourly
    source.RAW = Path('data/raw/taipei_temperature') / ('hourly' if hourly else '')
    name = 'hourly_data_availability' if hourly else 'daily_data_availability_updated'
    with open(f'results/{name}.csv') as f:
        lookup = {r['month']: r for r in csv.DictReader(f)}
    assert len(lookup) == len(source.MONTHS) == 516
    for m in source.MONTHS:
        p = source.target(m)
        values, _, sha = source.validate(p, m)
        assert sha == lookup[m]['sha256'] and p.name.startswith(source.station(m))
        yield source.station(m), p.name, values


def main():
    expected = date(1979, 1, 1)
    missing = []
    n = 0
    with (OUT/'taipei_daily_tmin.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow('date year month day winter_year station_id tmin is_missing is_djf is_ndjfm is_reference_period source_file'.split())
        for station, filename, values in reports():
            for key, t in sorted(values.items()):
                d = date.fromisoformat(key)
                assert d == expected
                expected += timedelta(days=1)
                winter, djf, nd, ref = season(d)
                if t is None:
                    missing.append(key)
                w.writerow([d,d.year,d.month,d.day,winter,station,t if t is not None else 'NaN',
                            t is None,djf,nd,ref,filename])
                n += 1
    assert expected == date(2022,1,1) and n == 15706
    assert missing == ['1979-07-01','1979-08-01','1979-09-01']
    print(n, n-len(missing), missing)


if __name__ == '__main__':
    main()
