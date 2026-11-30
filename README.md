# IPTV EPG DE + RU

Automatisch generierter XMLTV-EPG (Deutsch + Russisch) und kuratierte Playlist.
Der Workflow `Nightly EPG Update` läuft täglich um 03:00 UTC (und manuell per `workflow_dispatch`).

## URLs

- **EPG:** https://raw.githubusercontent.com/00Desa00/iptv-epg-de-ru/main/epg_de_ru.xml.gz
- **Playlist:** https://raw.githubusercontent.com/00Desa00/iptv-epg-de-ru/main/tv_channels.m3u

## Quellen

- DE: https://epgshare01.online/epgshare01/epg_ripper_DE1.xml.gz
- RU: http://programtv.ru/xmltv.xml.gz (mit zusätzlichen `display-name`-Aliasen für die Playlist-Sendernamen)

## Dateien

- `update_epg.py` – lädt, ergänzt Aliase, merged und gzippt
- `.github/workflows/update_epg.yml` – nächtlicher Cron-Job
- `tv_channels.m3u` – Playlist (Zeile 1 verweist auf den EPG)
- `epg_de_ru.xml.gz` – wird vom Bot committed
