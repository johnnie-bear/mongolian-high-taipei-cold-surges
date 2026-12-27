"""CODiS hourly AirTemperature monthly reports."""
from importlib import import_module

if __name__ == '__main__':
    import_module('02_download_taipei_temperature').main(hourly_mode=True)
