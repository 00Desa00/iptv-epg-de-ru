import gzip
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')


def fetch_gz(url):
    print(f"Fetching {url}...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return gzip.decompress(resp.read()).decode('utf-8', errors='ignore')


def extract_tv_inner(xml_str):
    idx_tv = xml_str.find('<tv')
    idx_end = xml_str.rfind('</tv>')
    if -1 in (idx_tv, idx_end):
        raise ValueError("Invalid XMLTV structure")
    start_gt = xml_str.find('>', idx_tv)
    return xml_str[:start_gt + 1], xml_str[start_gt + 1:idx_end]


def main():
    de_xml = fetch_gz('https://epgshare01.online/epgshare01/epg_ripper_DE1.xml.gz')
    ru_xml = fetch_gz('http://programtv.ru/xmltv.xml.gz')
    stvp_xml = fetch_gz('https://i.mjh.nz/SamsungTVPlus/de.xml.gz')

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

    header, content_de = extract_tv_inner(de_xml)
    _, content_ru = extract_tv_inner(ru_xml)
    _, content_stvp = extract_tv_inner(stvp_xml)

    merged = header + "\n" + content_de + "\n" + content_ru + "\n" + content_stvp + "\n</tv>"
    out_file = "epg_de_ru.xml.gz"
    with gzip.open(out_file, 'wb') as f:
        f.write(merged.encode('utf-8'))
    print(f"Successfully generated {out_file} ({len(merged)} characters).")


if __name__ == '__main__':
    main()
