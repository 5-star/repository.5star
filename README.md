# repository.5star
Kodi repository for the 5 Star addons:

| Addon | Version | Kodi |
|-------|---------|------|
| Last Played (`plugin.video.last_played`) | 7.0.0 | 20+ |
| Star Movies (`plugin.video.starmovies.org`) | 7.0.0 | 20+ |
| Clean Remove (`context.clean_remove`) | 7.6.0 | 20+ |
| AutoSRT (`service.autoSRT`) | 7.0.0 | 20+ |

## Install
1. Download [repository.5star-7.0.0.zip](https://raw.githubusercontent.com/5-star/repository.5star/master/zips/repository.5star/repository.5star-7.0.0.zip)
   (also available at https://www.starmovies.org/5star.zip)
2. Kodi: *Settings → Add-ons → Install from zip file* and pick the downloaded file
   (enable *Unknown sources* first if Kodi asks)
3. *Install from repository → 5Star Kodi addons* and choose the addons

## Publishing a new version (maintainers)
1. Bump `version` in the addon's `addon.xml` (and its `<news>` / changelog)
2. From this folder run, pointing to the addon source folders:

       python _tools/build.py ../plugin.video.last_played ../plugin.video.starmovies.org --keep 2

   This creates `zips/<id>/<id>-<version>.zip` (without `.git`, caches, etc.), its `.sha256`,
   the icon/fanart shown in Kodi, and regenerates `addons/addons.xml` and `addons/addons.xml.md5`.
   The repository addon itself is always packaged with only its own files.
3. Commit and push. Kodi picks up the update from `addons.xml.md5`.

When `repository.5star` itself changes, also upload the new repository zip as `5star.zip` on starmovies.org.
