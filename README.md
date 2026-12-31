# repository.5star
Kodi repository for the 5 Star addons:

| Addon | Version | Kodi |
|-------|---------|------|
| Last Played (`plugin.video.last_played`) | 7.1.4 | 20+ |
| Star Movies (`plugin.video.starmovies.org`) | 7.3.4 | 20+ |
| Clean Remove (`context.clean_remove`) | 7.9.0 | 20+ |
| AutoSRT (`service.autoSRT`) | 7.1.1 | 20+ |
| myIPTV (`plugin.video.myIPTV`) | 1.20.4 | 19+ |
| myKodi (`plugin.program.mykodi`) | 1.2.2 | 19+ |
| MyMovieScraper (`metadata.mymoviescraper`) | 1.0.1 | 21+ |
| MyTvScraper (`metadata.mytvscraper`) | 1.0.1 | 21 only |
| myMusicScraper (`metadata.mymusicscraper`) | 1.0.0 | 21+ |
| mySearch (`plugin.video.mysearch`) | 1.0.1 | 19+ |

> [!IMPORTANT]
> **Using Kodi 20, 21 or 22 and no updates appear?** Reinstall the repository once — see
> [No new versions appear](#no-new-versions-appear--não-aparecem-versões-novas) below.
> **Usa Kodi 20, 21 ou 22 e não aparecem atualizações?** Reinstale o repositório uma vez — veja abaixo.

## Install
1. Download [5star.zip](https://www.starmovies.org/5star.zip)
   (same file on GitHub: [repository.5star-7.0.0.zip](https://raw.githubusercontent.com/5-star/repository.5star/master/zips/repository.5star/repository.5star-7.0.0.zip))
2. Kodi: *Settings → Add-ons → Install from zip file* and pick the downloaded file
   (enable *Unknown sources* first if Kodi asks)
3. *Install from repository → 5Star Kodi addons* and choose the addons

> **Do not install from GitHub's "Code → Download ZIP" or "Source code (zip)".** GitHub generates those files
> and the folder inside is named like `repository.5star-master` instead of `repository.5star`, so Kodi cannot install it. Use `5star.zip`
> above, or the zip in the [Releases](https://github.com/5-star/repository.5star/releases/latest).

> **Não instale a partir de "Code → Download ZIP" nem de "Source code (zip)" do GitHub.** Esses ficheiros são gerados
> pelo GitHub e a pasta lá dentro chama-se, por exemplo, `repository.5star-master` em vez de `repository.5star`, por isso o Kodi não
> consegue instalar. Use o `5star.zip` acima, ou o zip em [Releases](https://github.com/5-star/repository.5star/releases/latest).

## No new versions appear / Não aparecem versões novas

### English
Repository versions **6.4.0 and older** use an `addon.xml` format that **Kodi 20 and newer no longer accept**.
Kodi keeps them installed but never reads the repository again, so neither the repository nor the addons
are updated. Your Kodi log shows:

```
Repository add-on repository.5star uses old schema definition for the repository extension point! This is no longer supported
```

**Fix: install the new repository once, over the old one.** Your addons, their settings and the
Last Played history are kept.

1. Download [5star.zip](https://www.starmovies.org/5star.zip) on the device
   (Android: open the link in the browser, it goes to the *Download* folder).
2. Kodi: *Settings → System → Add-ons* → enable **Unknown sources**.
3. *Settings → Add-ons → **Install from zip file*** → pick `5star.zip`
   (Android: *External storage* → *Download*; if Kodi cannot see the folder, give Kodi storage access in Android's app settings).
4. *Add-ons → My add-ons → Add-on repository → 5Star Kodi addons* must now show **7.0.0**.
5. Open its context menu (long press / `C`) → **Check for updates**.
6. The addons update automatically, or appear in *Add-ons → Available updates*
   (depends on *Settings → Add-ons → Updates*). Restart Kodi at the end.

Kodi 19: the 7.x addons need Kodi 20 or newer, Kodi 19 stays on the 6.x versions.

### Português
As versões do repositório **6.4.0 e anteriores** usam um formato de `addon.xml` que **o Kodi 20 e mais recentes já não aceitam**.
O Kodi mantém-nas instaladas mas nunca mais lê o repositório, por isso nem o repositório nem os addons
são atualizados. O log do Kodi mostra:

```
Repository add-on repository.5star uses old schema definition for the repository extension point! This is no longer supported
```

**Solução: instalar o repositório novo uma vez, por cima do antigo.** Os addons, as definições e o
histórico do Last Played mantêm-se.

1. Descarregue o [5star.zip](https://www.starmovies.org/5star.zip) no próprio dispositivo
   (Android: abra o link no browser, fica na pasta *Download*).
2. Kodi: *Definições → Sistema → Add-ons* → ligar **Fontes desconhecidas**.
3. *Definições → Add-ons → **Instalar a partir de ficheiro zip*** → escolher o `5star.zip`
   (Android: *Armazenamento externo* → *Download*; se o Kodi não vir a pasta, dê-lhe acesso ao armazenamento nas definições de apps do Android).
4. *Add-ons → Os meus add-ons → Repositório de add-ons → 5Star Kodi addons* deve mostrar **7.0.0**.
5. No menu de contexto (toque longo / `C`) → **Procurar atualizações**.
6. Os addons atualizam sozinhos, ou aparecem em *Add-ons → Atualizações disponíveis*
   (depende de *Definições → Add-ons → Atualizações*). No fim, reinicie o Kodi.

Kodi 19: os addons 7.x precisam do Kodi 20 ou mais recente; o Kodi 19 fica nas versões 6.x.

## Publishing a new version (maintainers)
1. Bump `version` in the addon's `addon.xml` (and its `<news>` / changelog)
2. From this folder run, pointing to the addon source folders:

       python _tools/build.py ../plugin.video.last_played ../plugin.video.starmovies.org --keep 2

   This creates `zips/<id>/<id>-<version>.zip` (without `.git`, caches, etc.), its `.sha256`,
   the icon/fanart shown in Kodi, and regenerates `addons/addons.xml` and `addons/addons.xml.md5`.
   The repository addon itself is always packaged with only its own files.
3. Commit and push. Kodi picks up the update from `addons.xml.md5`.

When `repository.5star` itself changes, also upload the new repository zip as `5star.zip` on starmovies.org.
