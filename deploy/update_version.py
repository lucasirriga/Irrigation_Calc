import os
import sys
import re
import zipfile
import hashlib
import shutil
import xml.etree.ElementTree as ET
from datetime import datetime

# Config
PLUGIN_NAME = "Irrigation_Calc"
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METADATA_PATH = os.path.join(ROOT_DIR, 'metadata.txt')
XML_PATH = os.path.join(ROOT_DIR, 'plugins.xml')
DIST_DIR = os.path.join(ROOT_DIR, 'dist')

def read_metadata():
    with open(METADATA_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
    return content

def get_version(content):
    match = re.search(r'version=(.+)', content)
    if match:
        return match.group(1).strip()
    return None

def increment_version(version):
    parts = version.split('.')
    if len(parts) >= 3:
        parts[-1] = str(int(parts[-1]) + 1)
    else:
        parts.append('1')
    return ".".join(parts)

def update_metadata(version):
    with open(METADATA_PATH, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    with open(METADATA_PATH, 'w', encoding='utf-8') as f:
        for line in lines:
            if line.startswith('version='):
                f.write(f'version={version}\n')
            else:
                f.write(line)

def zip_plugin(version):
    if not os.path.exists(DIST_DIR):
        os.makedirs(DIST_DIR)
    
    zip_name = f"{PLUGIN_NAME}.zip" # QGIS expects static name often, or versioned. Using static for easier XML link usually, but let's see. 
    # Usually: https://repo/plugin_v0.1.zip
    # Let's verify: QGIS repo xml points to a download url.
    # To keep repo size small, we might overwrite the zip or keep versions.
    # Let's overwrite "Irrigation_Calc.zip" for simplicity in URL, 
    # OR use "Irrigation_Calc.zip" and just update it.
    
    zip_path = os.path.join(DIST_DIR, zip_name)
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(ROOT_DIR):
            if 'deploy' in root or '.git' in root or 'dist' in root or '__pycache__' in root:
                continue
            
            for file in files:
                if file.endswith('.pyc') or file == 'plugins.xml':
                    continue
                    
                abs_path = os.path.join(root, file)
                rel_path = os.path.relpath(abs_path, os.path.dirname(ROOT_DIR)) # Include parent folder name "Irrigation_Calc" in zip?
                # QGIS Plugins usually allow the folder inside zip or zip content directly?
                # Best practice: Zip should contain the folder "Irrigation_Calc"
                
                zipf.write(abs_path, rel_path)
                
    return zip_path

def calculate_md5(file_path):
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()

def update_xml(version, zip_url, md5):
    # If doesn't exist, create
    if not os.path.exists(XML_PATH):
        root = ET.Element("plugins")
        tree = ET.ElementTree(root)
    else:
        tree = ET.parse(XML_PATH)
        root = tree.getroot()
    
    # Check if plugin exists
    plugin = None
    for p in root.findall('pyqgis_plugin'):
        if p.get('name') == 'Irrigation Calc':
            plugin = p
            break
            
    if plugin is None:
        plugin = ET.SubElement(root, 'pyqgis_plugin')
        plugin.set('name', 'Irrigation Calc')
        plugin.set('plugin_id', 'irrigation_calc')
    
    # Update attributes
    plugin.set('version', version)
    
    # Read other metadata for XML
    meta = read_metadata()
    desc_match = re.search(r'description=(.+)', meta)
    if desc_match:
        if plugin.find('description') is None:
            ET.SubElement(plugin, 'description')
        plugin.find('description').text = desc_match.group(1).strip()

    if plugin.find('qgis_minimum_version') is None:
         ET.SubElement(plugin, 'qgis_minimum_version')
    plugin.find('qgis_minimum_version').text = "3.0"
    
    if plugin.find('file_name') is None:
         ET.SubElement(plugin, 'file_name')
    plugin.find('file_name').text = "Irrigation_Calc.zip"
    
    if plugin.find('download_url') is None:
         ET.SubElement(plugin, 'download_url')
    plugin.find('download_url').text = zip_url
    
    # Remove old checksums if unique
    # We just update current entry
    
    tree.write(XML_PATH) # This writes simple xml, might lack indent
    
    # Pretty print hack
    from xml.dom import minidom
    xmlstr = minidom.parseString(ET.tostring(root)).toprettyxml(indent="   ")
    with open(XML_PATH, "w", encoding="utf-8") as f:
        f.write(xmlstr)

def main():
    print("Reading metadata...")
    content = read_metadata()
    current_version = get_version(content)
    print(f"Current version: {current_version}")
    
    new_version = increment_version(current_version)
    print(f"New version: {new_version}")
    
    print("Updating metadata...")
    update_metadata(new_version)
    
    print("Zipping plugin...")
    zip_path = zip_plugin(new_version)
    
    print("Calculating MD5...")
    md5 = calculate_md5(zip_path)
    print(f"MD5: {md5}")
    
    # Assuming GitHub Pages or Raw content access
    # URL needs to be generic or specific.
    # To make it easy, we assume a standard github raw url for now, user needs to change it.
    repo_url = "https://github.com/USERNAME/REPO_NAME/raw/main/dist/Irrigation_Calc.zip"
    # Or raw.githubusercontent ...
    
    print("Updating plugins.xml...")
    update_xml(new_version, repo_url, md5)
    
    print("Done in Python.")

if __name__ == "__main__":
    main()
