import configparser, os
from browser_forensics import common_lib


def get_default_browser_profile_path(operating_system):
    user_home = os.path.expanduser('~')

    if operating_system == 'osx':
        profiles_ini = os.path.join(user_home, 'Library', 'Application Support', 'Firefox', 'profiles.ini')
        base = os.path.join(user_home, 'Library', 'Application Support', 'Firefox')
    else:
        profiles_ini = os.path.join(user_home, 'AppData', 'Roaming', 'Mozilla', 'Firefox', 'profiles.ini')
        base = os.path.join(user_home, 'AppData', 'Roaming', 'Mozilla', 'Firefox')

    config = configparser.ConfigParser()
    config.read(profiles_ini)

    profiles = []
    for section in config.sections():
        if not config.has_option(section, 'Path'):
            continue
        name = config.get(section, 'Name', fallback=section)
        path = config.get(section, 'Path')
        is_relative = config.getint(section, 'IsRelative', fallback=1)
        full_path = os.path.join(base, path) if is_relative else path
        if os.path.exists(full_path):
            profiles.append((name, full_path))

    return common_lib.select_profile(profiles)


def read_history(profile_path, operating_system):
    sql_cmd = "SELECT datetime(visit_date/1000000,'unixepoch') AS visit_date, url, title, visit_count, frecency FROM moz_places mp INNER JOIN moz_historyvisits mhv ON mp.id = mhv.place_id"
    history_db = complete_db(profile_path, 'places.sqlite')
    result = common_lib.fetch_db(history_db, sql_cmd)
    for row in result:
        (visit_date, url, title, visit_count, frecency) = row
        print(f"{visit_date}, {url}, {title}, {visit_count}, {frecency}")


def read_downloads(profile_path, operating_system):
    print("downloads")


def read_search_terms(profile_path, operating_system):
    print("search_terms")


def complete_db(profile_path, browser_db_file):
    return os.path.join(profile_path, browser_db_file)
