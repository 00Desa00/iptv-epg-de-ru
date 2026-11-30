import gzip
import io
import os
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

def fetch_gz(url):
    print(f"Fetching {url}...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return gzip.decompress(resp.read()).decode('utf-8', errors='ignore')

def main():
    de_xml = fetch_gz('https://epgshare01.online/epgshare01/epg_ripper_DE1.xml.gz')
    ru_xml = fetch_gz('http://programtv.ru/xmltv.xml.gz')

    channel_aliases = {
        "146": ["Первый канал (1TV Europa)", "Первый канал", "1TV Europa"],
        "711": ["Россия / РТР-Планета", "Россия 1", "РТР-Планета"],
        "2075": ["НТВ (NTV)", "НТВ", "NTV"],
        "353": ["ТНТ (TNT)", "ТНТ", "TNT"],
        "79": ["СТС HD (STS)", "СТС", "STS"],
        "18": ["РЕН ТВ (REN TV)", "РЕН ТВ", "REN TV"],
        "698": ["ТВ-3 HD", "ТВ-3", "TV-3"],
        "304": ["Домашний (Domashniy)", "Домашний", "Domashniy"],
        "1598": ["Че! (Che)", "Че!", "Che"],
        "323": ["2x2 (Animation/Comedy)", "2x2"],
        "2037": ["Суббота! HD", "Суббота!"],
        "405": ["Звезда HD (Zvezda)", "Звезда", "Zvezda"],
        "1000": ["ОТР (Общественное ТВ)", "ОТР"],
        "726": ["Мир 24 (Mir 24)", "МИР", "Мир 24"],
        "897": ["Муз-ТВ (Muz-TV)", "МУЗ-ТВ", "Muz-TV"],
    }

    for cid, aliases in channel_aliases.items():
        pattern = f'<channel id="{cid}">'
        if pattern in ru_xml:
            extra_names = "".join([f"\n<display-name>{a}</display-name>" for a in aliases])
            ru_xml = ru_xml.replace(pattern, pattern + extra_names)

    idx_tv_de = de_xml.find('<tv')
    idx_tv_end_de = de_xml.rfind('</tv>')
    idx_tv_ru = ru_xml.find('<tv')
    idx_tv_end_ru = ru_xml.rfind('</tv>')

    if -1 in (idx_tv_de, idx_tv_end_de, idx_tv_ru, idx_tv_end_ru):
        raise ValueError("Invalid XMLTV structure")

    header = de_xml[:de_xml.find('>', idx_tv_de) + 1] + "\n"
    content_de = de_xml[de_xml.find('>', idx_tv_de) + 1:idx_tv_end_de]
    content_ru = ru_xml[ru_xml.find('>', idx_tv_ru) + 1:idx_tv_end_ru]

    merged = header + content_de + "\n" + content_ru + "\n</tv>"
    out_file = "epg_de_ru.xml.gz"
    with gzip.open(out_file, 'wb') as f:
        f.write(merged.encode('utf-8'))
    print(f"Successfully generated {out_file} ({len(merged)} characters).")

if __name__ == '__main__':
    main()
