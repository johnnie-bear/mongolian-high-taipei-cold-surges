# Data dictionary

[File inventory with row counts and column names](inventory.csv) · [Processed files](processed/) · [Station quality](../results/stage5_supplement_quality.md)

All temperatures and temperature differences use °C. The complete station calendar spans January 1979 through December 2021. December names the winter year. The reference sample includes November–March for winters 1979–2020, and onset counts use December–February. Early denotes 1979–2001, Late 2002–2020.

## Station data

- **taipei_daily_tmin** contains 15,706 calendar days including three missing official minima on 1 July, 1 August and 1 September 1979. The reference seasons are complete. **taipei_winter_temperature** contains the 6,353 reference days. D48 is the daily minimum two days earlier minus today’s minimum. R24 is today’s minimum minus yesterday’s.
- **taipei_hourly_temperature.csv.gz** is losslessly compressed. Open with pandas.read_csv or Python gzip. Report hour 24 maps to the next midnight using the study’s fixed UTC+8 convention. The original station and source file remain in station_id and source_file. **taipei_6hourly_temperature** samples 00, 06, 12 and 18 UTC. **taipei_temperature_climatology** supplies the same-local-hour reference. The 15-day window is primary, the 31-day window a sensitivity check.
- Taiwan Central Weather Administration station 466920 covers the period except February 1992 through August 1997, when the temporary site 466921 supplies observations. No homogenization or gap filling was applied.

## Highs and cold surges

- **mongolian_high_events** identifies 269 high peaks. The event_id here joins to high_id in downstream tables. day0_utc is the time origin. Use the indexed dates rather than 211 stale headers. **mongolian_high_track_duration** supplies the start and end of tracking.
- **cold_surges_modified_rule_b** is the final event catalog. It contains 221 records across the observation calendar. Count the 179 DJF onsets in the 42 reference winters for frequency analysis. Its event_id identifies a surge, not a high. onset_date precedes trigger_date by one day. duration_days includes both endpoints. coldness is the minimum within an event. intensity measures the two-day drop centered on onset. The other event catalogs and daily flags retain earlier sensitivity definitions.
- **high_cold_surge_matching** contains one row per high. **cold_surge_high_matching** reverses the lookup. **high_cold_surge_pairs** contains 122 links, involving 111 highs and 114 distinct onsets. A match requires at least one onset from day −2 through day +5, inclusive. Matching uses Taipei dates and can include onsets outside DJF.

## Analysis units

- **high_relative_temperature_anomaly** contains 57 offsets per high from −168 to +168 hours. temperature_anomaly equals temperature minus climatology. A timestamp can enter several windows. **high_temperature_characteristics** summarizes each high.
- **high_cooling_metrics** measures mean background temperature at −120 through −78 hours minus mean post-peak temperature at 0 through +42 hours, every six hours. D_A_raw uses observed temperature and D_A_anomaly uses anomalies. Positive values indicate cooling. Methods B and C are sensitivity definitions.
- **high_event_occurrence** compares the indicator D_A_raw > 0 with cold_surge_occurred, the matched onset indicator. **annual_winter_statistics** counts independent DJF events and high-level outcomes separately. **southward_background_temperature** restricts the sample to 115 Southward highs.

Use the flags and documented denominators. A missing value is not a zero. Relative file names in source_file record provenance and do not imply that the upstream file is distributed here.
