#!/usr/bin/env python3
"""Builds the 5Star Kodi repository.

    python _tools/build.py [ADDON_DIR ...] [--keep N] [--force]

For every ADDON_DIR given (an addon source folder, e.g. ../plugin.video.last_played)
a zip  zips/<id>/<id>-<version>.zip  is created, plus its icon / fanart next to it.
The repository addon itself (this folder) is always packaged.

Then, for every addon found in zips/, the newest zip is used to regenerate
addons/addons.xml, addons/addons.xml.md5 and a .sha256 file for each zip.
With --keep N only the newest N versions of the addons given as ADDON_DIR are kept; the zips of
the other addons are never removed.
"""
import argparse
import hashlib
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIPS = os.path.join(REPO_DIR, 'zips')
ADDONS_XML = os.path.join(REPO_DIR, 'addons', 'addons.xml')

EXCLUDE_DIRS = {'.git', '.github', '.vscode', '.idea', '.claude', '__pycache__', '_tools', 'zips', 'addons', 'Scripts'}
EXCLUDE_FILES = {'.gitignore', '.gitattributes', 'Thumbs.db', '.DS_Store', 'desktop.ini'}
EXCLUDE_EXT = ('.pyc', '.pyo', '.bak', '.tmp', '.zip')
# Notes for Claude Code stay with the source, never in a published zip (any letter case)
EXCLUDE_FILES_ANY_CASE = {'claude.md', 'claude.local.md'}
# The repository addon must only contain its own description
REPO_FILES = {'addon.xml', 'icon.png', 'fanart.jpg', 'LICENSE.txt', 'changelog.txt'}


def version_key(version):
    parts = re.split(r'[.\-~+]', version)
    return [(0, int(p)) if p.isdigit() else (-1, p) for p in parts]


def read_addon_xml(text):
    root = ET.fromstring(text)
    return root.get('id'), root.get('version'), root


def sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def asset_files(root):
    assets = root.find(".//extension[@point='xbmc.addon.metadata']/assets")
    names = [] if assets is None else [a.text.strip() for a in assets if a.text]
    return names or ['icon.png']


def package(source, force=False):
    source = os.path.abspath(source)
    with open(os.path.join(source, 'addon.xml'), 'rb') as handle:
        addon_id, version, _ = read_addon_xml(handle.read())
    if os.path.basename(source) != addon_id:
        sys.exit('Folder name %s does not match addon id %s' % (source, addon_id))
    target_dir = os.path.join(ZIPS, addon_id)
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, '%s-%s.zip' % (addon_id, version))
    if os.path.exists(target) and not force:
        print('  %-32s %-8s already built (use --force to rebuild)' % (addon_id, version))
    else:
        is_repo = source == REPO_DIR
        count = 0
        with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(addon_id + '/', '')
            for folder, dirs, files in os.walk(source):
                rel_folder = os.path.relpath(folder, source)
                dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS and not (is_repo and rel_folder == '.'))
                if rel_folder != '.':
                    archive.writestr('%s/%s/' % (addon_id, rel_folder.replace(os.sep, '/')), '')
                for name in sorted(files):
                    if (name in EXCLUDE_FILES or name.lower() in EXCLUDE_FILES_ANY_CASE
                            or name.lower().endswith(EXCLUDE_EXT)):
                        continue
                    if is_repo and name not in REPO_FILES:
                        continue
                    path = os.path.join(folder, name)
                    arcname = os.path.join(addon_id, os.path.relpath(path, source)).replace(os.sep, '/')
                    archive.write(path, arcname)
                    count += 1
        print('  %-32s %-8s %d files, %d KB' % (addon_id, version, count, os.path.getsize(target) // 1024))
    return addon_id


def build_index(keep, keep_ids=()):
    """keep: how many versions to leave of the addons in keep_ids (the ones just packaged); 0 = all."""
    entries = []
    for addon_id in sorted(os.listdir(ZIPS)):
        folder = os.path.join(ZIPS, addon_id)
        if not os.path.isdir(folder):
            continue
        found = []
        for name in os.listdir(folder):
            match = re.match(re.escape(addon_id) + r'-(.+)\.zip$', name)
            if match:
                found.append((version_key(match.group(1)), match.group(1), os.path.join(folder, name)))
        if not found:
            continue
        found.sort(reverse=True)
        if keep and addon_id in keep_ids:
            for _, version, path in found[keep:]:
                os.remove(path)
                if os.path.exists(path + '.sha256'):
                    os.remove(path + '.sha256')
                print('  removed %s-%s.zip' % (addon_id, version))
            found = found[:keep]
        for _, _, path in found:
            with open(path + '.sha256', 'w', newline='\n') as handle:
                handle.write(sha256(path))
        _, version, newest = found[0]
        with zipfile.ZipFile(newest) as archive:
            text = archive.read('%s/addon.xml' % addon_id).decode('utf-8')
            zip_id, zip_version, root = read_addon_xml(text.encode('utf-8'))
            for asset in asset_files(root):  # shown by Kodi when browsing the repository
                try:
                    data = archive.read('%s/%s' % (addon_id, asset))
                except KeyError:
                    continue
                dst = os.path.join(folder, asset)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, 'wb') as handle:
                    handle.write(data)
        if (zip_id, zip_version) != (addon_id, version):
            sys.exit('%s contains %s %s' % (newest, zip_id, zip_version))
        text = re.sub(r'^\s*<\?xml[^>]*\?>\s*', '', text).strip()
        entries.append(text)
        print('  index  %-32s %s' % (addon_id, version))

    os.makedirs(os.path.dirname(ADDONS_XML), exist_ok=True)
    content = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n\n%s\n\n</addons>\n' % '\n\n'.join(entries)
    # Always LF: git may convert CRLF on commit, and the md5 must match what GitHub serves
    content = content.replace('\r\n', '\n').replace('\r', '\n')
    ET.fromstring(content.encode('utf-8'))  # must be valid XML
    with open(ADDONS_XML, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(content)
    with open(ADDONS_XML + '.md5', 'w', newline='\n') as handle:
        handle.write(hashlib.md5(content.encode('utf-8')).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('addons', nargs='*', help='addon source folders to package')
    parser.add_argument('--keep', type=int, default=0, help='keep only the newest N versions of the addons given')
    parser.add_argument('--force', action='store_true', help='rebuild zips that already exist')
    args = parser.parse_args()
    print('Packaging')
    package(REPO_DIR, force=args.force)
    published = {package(folder, force=args.force) for folder in args.addons}
    print('Index')
    build_index(args.keep, published)
    print('Done: %s' % ADDONS_XML)


if __name__ == '__main__':
    main()
