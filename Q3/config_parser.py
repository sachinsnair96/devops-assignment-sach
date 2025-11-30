#!/usr/bin/env python3
# Parse INI config and save as JSON (very simple)

import configparser
import json
from pathlib import Path

def parse_and_save(config_path="Q3/sample.conf", out_path="Q3/database.json"):
    cfg = configparser.ConfigParser()
    files_read = cfg.read(config_path)
    if not files_read:
        print("Error: config file not found:", config_path)
        return

    data = {}
    for section in cfg.sections():
        data[section] = dict(cfg.items(section))

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print("Saved parsed config to", out_path)

if __name__ == "__main__":
    parse_and_save()
