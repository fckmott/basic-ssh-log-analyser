import sys
import re
from collections import Counter


def brute(log):
    regex_failed = r"(\w{3}\s+\d{1,2})\s+(\d{2}:\d{2}:\d{2}).*Failed password for (?:invalid user )?(\S+) from (\d{1,3}(?:\.\d{1,3}){3}) port (\d+)"
    counter = Counter()

    with open(log, "r", encoding="utf-8", errors="ignore") as file:
        lines = file.readlines()
        for line in lines:
            incidentes_achados = re.findall(line, regex_failed)
            print(incidentes_achados)
    