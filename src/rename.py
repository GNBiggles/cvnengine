"""CVNEngine+ naming: display name CVNEngine+, file/folder/URL name CVNEngine (no plus)."""
import re, sys, pathlib
def rename(s):
    s = s.replace("GNBiggles/vnengine/", "GNBiggles/cvnengine/")
    s = re.sub(r"VnEngine-(?=\d|X)", "CVNEngine-", s)
    s = re.sub(r"VnEngine(?= Plugins| Projects|[\\/])", "CVNEngine", s)
    s = re.sub(r"(?<![\w%/\\])VnEngine(?![.][A-Za-z]|[\w])", "CVNEngine+", s)
    return s
