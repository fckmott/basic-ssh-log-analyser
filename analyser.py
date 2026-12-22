import sys
import re
from collections import Counter





def analyser_user(log):
    counter = Counter()
    invalid_logins = []

    regex = r"(\w{3}\s+\d{1,2})\s+(\d{2}:\d{2}:\d{2}).*Invalid user (\S+) from (\d{1,3}(?:\.\d{1,3}){3}) port (\d+)"

    with open(log, "r", encoding="utf-8", errors="ignore") as file:
        lines = file.readlines()

        for line in lines:
            resultado = re.findall(regex, line)
            invalid_logins.extend(resultado)

        for data, time, user, ip, port in invalid_logins:
            print(f"{data} | {time} | {user} | {ip} | {port}")
            counter.update([ip])
        

        for ip, count in counter.most_common():
            if count > 10:
                print("-------------------------------ALERT-----------------------------------------")
                print(f"[-] {ip} - {count} | {data}")
                
        return invalid_logins


