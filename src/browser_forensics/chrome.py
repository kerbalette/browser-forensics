import os
from browser_forensics import common_lib


def get_default_browser_profile_path(operating_system):
    user_home = os.path.expanduser('~')

    if operating_system == 'osx':
        base = os.path.join(user_home, 'Library', 'Application Support', 'Google', 'Chrome')
    else:
        base = os.path.join(user_home, 'AppData', 'Local', 'Google', 'Chrome', 'User Data')

    # A valid Chrome profile directory contains a History file
    profiles = []
    for entry in os.scandir(base):
        if entry.is_dir() and os.path.exists(os.path.join(entry.path, 'History')):
            profiles.append((entry.name, entry.path))

    profiles.sort(key=lambda x: x[0])
    return common_lib.select_profile(profiles)


def read_history(profile_path, operating_system):
    sql_cmd = "SELECT datetime((visits.visit_time/1000000)-11644473600, 'unixepoch', 'localtime') AS Decoded_Visit_time, visits.visit_duration, urls.url, urls.visit_count, datetime((urls.last_visit_time/1000000)-11644473600, 'unixepoch', 'localtime') AS Decoded_Last_Visit_Time FROM visits LEFT JOIN urls ON visits.url = urls.id ORDER BY Decoded_Last_Visit_time DESC"
    history_db = complete_db(profile_path, 'History')
    result = common_lib.fetch_db(history_db, sql_cmd)
    for row in result:
        (Decoded_Visit_time, visit_duration, url, visit_count, Decoded_Last_Visit_Time) = row
        print(f"{Decoded_Visit_time}, {url}, {visit_count}")


def read_downloads(profile_path, operating_system):
    sql_cmd = "SELECT datetime((start_time/1000000)-11644473600, 'unixepoch', 'localtime') AS timestamp, current_path, received_bytes, referrer, tab_url, mime_type FROM downloads ORDER BY timestamp DESC"
    history_db = complete_db(profile_path, 'History')
    result = common_lib.fetch_db(history_db, sql_cmd)
    for row in result:
        (start_time, current_path, received_bytes, referrer, tab_url, mime_type) = row
        print(f'{start_time}, {current_path}, {received_bytes}, {referrer}, {tab_url}, {mime_type}')


def read_search_terms(profile_path, operating_system):
    sql_cmd = "SELECT urls.url AS search_url, keyword_search_terms.term FROM keyword_search_terms INNER JOIN urls ON keyword_search_terms.url_id = urls.id"
    history_db = complete_db(profile_path, 'History')
    result = common_lib.fetch_db(history_db, sql_cmd)
    for row in result:
        (search_url, term) = row
        print(f'{search_url}, {term}')


def complete_db(profile_path, browser_db_file):
    return os.path.join(profile_path, browser_db_file)
