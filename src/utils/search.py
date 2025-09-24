import os
from typing import List, Optional

DEFAULT_DOWNLOADS = r"C:\Users\gohzu\Desktop\pwlrx_flask_app\n69r"

def search_files(lot_id: str) -> List[str]:
    r"""
    Return filenames in `directory` that start with `lot_id`.
    If `directory` is None it defaults to C:\Users\gohzu\Downloads.
    """
    if not lot_id:
        return []

    lot_id = lot_id.strip()
    if not lot_id:
        return []

    directory = DEFAULT_DOWNLOADS

    try:
        return [f for f in os.listdir(directory) if f.startswith(lot_id)]
    except (FileNotFoundError, PermissionError):
        return []


def find_good_log_and_count(file_directory: str, bin_results_signature: str = "Bin Results             1(.) 1001(9)") -> Optional[str]:
    """
    Given a directory path (or filename within DEFAULT_DOWNLOADS), look for files inside it
    whose last line is exactly `bin_results_signature` (search order: prefer files directly inside
    the directory; if `file_directory` is a file path, check that file first).

    When a file is found whose last line matches the signature, search that file from bottom to top
    for a line that contains "SELECTED_BLK_COUNT" and return that full line (the first encountered
    when scanning upwards). If nothing is found, return None.

    Note: `file_directory` is typically an entry returned by `search_files`, which may be a filename
    (not an absolute path). This function will resolve it relative to DEFAULT_DOWNLOADS if necessary.
    """
    if not file_directory:
        return None

    # Resolve to absolute path(s) we should inspect
    candidates: List[str] = []

    # If user supplied a full path, prefer it
    if os.path.isabs(file_directory):
        candidates.append(file_directory)
    else:
        base = DEFAULT_DOWNLOADS
        # If file_directory refers to an existing directory inside base, inspect files within it
        possible_dir = os.path.join(base, file_directory)
        if os.path.isdir(possible_dir):
            # add all files inside this directory
            try:
                for name in os.listdir(possible_dir):
                    candidates.append(os.path.join(possible_dir, name))
            except (FileNotFoundError, PermissionError):
                pass
        else:
            # treat as a file name under base
            candidates.append(os.path.join(base, file_directory))

    # Also, if the input string looks like a filename with extension and exists in base, consider it
    # (this prevents missing top-level files)
    try:
        for c in list(candidates):
            if os.path.isdir(c):
                # expand and add files directly under this dir
                try:
                    for name in os.listdir(c):
                        path = os.path.join(c, name)
                        if path not in candidates:
                            candidates.append(path)
                except Exception:
                    pass
    except Exception:
        pass

    # Inspect candidates for the bin results signature as the last non-empty line
    for path in candidates:
        try:
            if not os.path.isfile(path):
                continue
            with open(path, "r", errors="replace") as fh:
                lines = fh.read().splitlines()
                # skip trailing empty lines
                idx = len(lines) - 1
                while idx >= 0 and lines[idx].strip() == "":
                    idx -= 1
                if idx < 0:
                    continue
                last_line = lines[idx]
                if last_line.strip() == bin_results_signature:
                    # found a good log file; search upwards for SELECTED_BLK_COUNT
                    for rev_idx in range(idx - 1, -1, -1):
                        if "SELECTED_BLK_COUNT" in lines[rev_idx]:
                            return lines[rev_idx].strip()
                    # signature matched but count not found; return None
                    return None
        except (FileNotFoundError, PermissionError, OSError):
            continue

    return None