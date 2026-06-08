# excel_reader.py
"""
Reads and standardizes Google Forms Excel survey results.
Uses fuzzy keyword matching to align custom spreadsheet headers with standard internal keys.
Automatically resolves Google Drive upload URLs to the actual submitted code text.
"""
import re
import urllib.request
import urllib.parse
import pandas as pd
from config import COLUMN_KEYWORDS

def extract_gdrive_id(url):
    """Extracts File ID from various Google Drive URL patterns."""
    if not isinstance(url, str):
        return None
    match_d = re.search(r'/d/([a-zA-Z0-9_-]+)', url)
    if match_d:
        return match_d.group(1)
    match_id = re.search(r'id=([a-zA-Z0-9_-]+)', url)
    if match_id:
        return match_id.group(1)
    return None

def download_file_from_google_drive(file_id):
    """
    Downloads file content from Google Drive, automatically bypassing the 
    Virus Scan Warning screen by parsing the confirmation token and UUID.
    """
    url = f"https://drive.google.com/uc?export=download&id={file_id}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10.0) as response:
            content_bytes = response.read()
            html = content_bytes.decode('utf-8', errors='ignore')
            
            # Bypasses the virus warning check if present
            if "confirm=" in html or "Virus scan warning" in html:
                uuid_match = re.search(r'name="uuid"\s+value="([^"]*)"', html)
                confirm_match = re.search(r'name="confirm"\s+value="([^"]*)"', html)
                
                uuid_val = uuid_match.group(1) if uuid_match else ""
                confirm_val = confirm_match.group(1) if confirm_match else "t"
                
                # Build redirect URL
                params = {
                    'id': file_id,
                    'export': 'download',
                    'confirm': confirm_val
                }
                if uuid_val:
                    params['uuid'] = uuid_val
                    
                confirm_url = 'https://drive.usercontent.google.com/download?' + urllib.parse.urlencode(params)
                confirm_req = urllib.request.Request(confirm_url, headers=headers)
                
                with urllib.request.urlopen(confirm_req, timeout=10.0) as confirm_response:
                    return confirm_response.read().decode('utf-8', errors='ignore')
                    
            return html
    except Exception as e:
        print(f"Error downloading Google Drive file {file_id}: {e}")
        return None

def resolve_gdrive_links(df, progress_callback=None):
    """
    Iterates over the code columns (t1_code, t2_code).
    If a cell contains a Google Drive link, downloads the script content 
    and replaces the URL with the downloaded code text.
    """
    df_resolved = df.copy()
    
    # Identify how many links need resolution
    links_to_resolve = []
    for col in ["t1_code", "t2_code"]:
        if col in df_resolved.columns:
            for idx, val in df_resolved[col].items():
                if isinstance(val, str) and ("drive.google.com" in val or "docs.google.com" in val):
                    links_to_resolve.append((idx, col, val))
                    
    total_resolves = len(links_to_resolve)
    if total_resolves == 0:
        return df_resolved
        
    for resolved_count, (idx, col, val) in enumerate(links_to_resolve):
        file_id = extract_gdrive_id(val)
        if file_id:
            if progress_callback:
                progress_callback(resolved_count, total_resolves, f"Downloading code for student {idx+1} ({col})...")
            
            code_content = download_file_from_google_drive(file_id)
            if code_content:
                # Replace the link with the downloaded code content
                df_resolved.at[idx, col] = code_content
            else:
                # If download fails, retain original link string
                pass
                
    return df_resolved

def read_survey_results(file_path_or_buffer):
    """
    Reads the Excel file and standardizes column headers using configuration keywords.
    Returns:
        - df_standardized: Pandas DataFrame with standardized columns
        - column_mapping: Dict mapping original columns to standard keys
    """
    try:
        # Check if it's a file path or a Streamlit uploaded file buffer
        df = pd.read_excel(file_path_or_buffer)
    except Exception as e:
        raise ValueError(f"Failed to read Excel file: {str(e)}")

    # Clean headers: strip whitespace
    df.columns = [str(col).strip() for col in df.columns]
    
    # Perform Keyword Mapping
    mapped_columns = {}
    used_original_cols = set()
    
    for std_key, keywords in COLUMN_KEYWORDS.items():
        found = False
        
        # Try exact matching first (case-insensitive)
        for col in df.columns:
            if col in used_original_cols:
                continue
            if col.lower() in [kw.lower() for kw in keywords]:
                mapped_columns[col] = std_key
                used_original_cols.add(col)
                found = True
                break
                
        # If not found, try substring matching with word boundaries
        if not found:
            for col in df.columns:
                if col in used_original_cols:
                    continue
                for kw in keywords:
                    # Escape keyword for regex, ensuring word-boundary matches to prevent "id" matching "did"
                    kw_esc = re.escape(kw.lower())
                    col_esc = re.escape(col.lower())
                    if re.search(r'\b' + kw_esc + r'\b', col.lower()) or re.search(r'\b' + col_esc + r'\b', kw.lower()):
                        mapped_columns[col] = std_key
                        used_original_cols.add(col)
                        found = True
                        break
                if found:
                    break
                    
    # Rename matching columns
    df_renamed = df.rename(columns=mapped_columns)
    
    # Identify which standard columns are missing
    all_std_keys = set(COLUMN_KEYWORDS.keys())
    mapped_std_keys = set(mapped_columns.values())
    missing_keys = all_std_keys - mapped_std_keys
    
    # Ensure missing columns exist in the DataFrame with default/NaN values
    for m_key in missing_keys:
        df_renamed[m_key] = None
        
    return df_renamed, mapped_columns
