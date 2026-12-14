#!/usr/bin/env python3
"""Public RSS headline monitor. No Microsoft 365 access, no AI claims."""
import argparse
import datetime as dt
import html
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

SECTORS = [
    ('New Technology', 'industrial gas detection TDLAS QCL laser sensor AI wireless leak detection'),
    ('BESS', 'battery energy storage BESS off-gas thermal runaway detection'),
    ('Marine', 'marine ammonia methanol hydrogen LNG fuel gas detection IMO'),
    ('Data Center', 'data center UPS lithium ion battery gas detection'),
    ('OG&P', 'oil gas methane leak detection industrial sensors'),
    ('Chemical', 'chemical plant toxic gas detection hydrogen sulfide ammonia'),
]
HEADERS = {'User-Agent': 'GasDetectionIntelligence/1.0 (public RSS reader)'}


def fetch(query, limit=4):
    url = 'https://news.google.com/rss/search?' + urllib.parse.urlencode({
        'q': query + ' when:2d', 'hl': 'en-US', 'gl': 'US', 'ceid': 'US:en'
    })
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=18) as response:
        data = response.read(1_500_000)
    root = ET.fromstring(data)
    items = []
    for item in root.findall('.//channel/item')[:limit]:
        title = re.sub(r'\s+', ' ', html.unescape(item.findtext('title') or '')).strip()
        link = (item.findtext('link') or '').strip()
        pub = (item.findtext('pubDate') or '').strip()
        source = (item.findtext('source') or '').strip()
        if not title or not link or not link.startswith('https://'):
            continue
        try:
            timestamp = parsedate_to_datetime(pub).astimezone(ZoneInfo('Asia/Shanghai')).strftime('%Y-%m-%d %H:%M CST')
        except (ValueError, TypeError, OverflowError):
            timestamp = 'Date unavailable'
        items.append((title, link, source, timestamp))
    return items


def clean(text):
    return text.replace('|', '\\|').replace('\n', ' ').replace('[', '\\[').replace(']', '\\]')


def build(now=None, fetcher=fetch):
    now = now or dt.datetime.now(ZoneInfo('Asia/Shanghai'))
    lines = [f'# Gas Detection Market Intelligence | {now:%Y-%m-%d}',
             '', '**Schedule:** weekdays at 08:30 China Standard Time (GitHub Actions may start late).',
             '**Scope:** public headlines only. This is not a verified technical or regulatory assessment.',
             '**Priority:** New Technology, BESS, Marine, then Data Center, OG&P and Chemical.',
             '', '## Executive signals',
             'Review the linked articles before treating a headline as a fact or acting on it.',
             'No Outlook, Teams, OneDrive, CRM, or customer records are accessed.', '']
    failures = []
    for name, query in SECTORS:
        lines += [f'## {name}', '']
        try:
            items = fetcher(query)
        except Exception as exc:
            failures.append(name)
            lines += [f'- Source temporarily unavailable ({type(exc).__name__}).', '']
            continue
        if not items:
            lines += ['- No matching recent public headlines found.', '']
        for title, link, source, published in items:
            lines.append(f'- [{clean(title)}]({link})  ')
            lines.append(f'  Source: {clean(source) or "Publisher not provided"}; published: {published}.')
        lines.append('')
    lines += ['## Current workpoints (manual review)',
              '- **P1 BESS:** Validate chemistry-specific off-gas sensing and UL 9540A evidence; review alarm-to-ventilation/isolation logic.',
              '- **P1 Marine:** Compare ammonia, hydrogen, methanol and LNG detection philosophies against applicable IMO/class requirements.',
              '- **P2 New Technology:** Compare optical sensing and sensor-fusion claims against field performance and certification.',
              '- **P1 Data Center:** Check UPS/BBU and hybrid power detection requirements.',
              '', '## What happens next',
              '1. Review headlines and open original publisher/standard documents.',
              '2. Record material developments in the approved OneDrive/SharePoint tracker.',
              '3. Assign owner, deadline and next action for confirmed opportunities.',
              '4. Seek approval before external communications or changing confidential customer records.',
              '', '**Note:** These are baseline workpoints, not synchronized live tasks.']
    if failures:
        lines += ['', f'**Coverage gap:** Feed retrieval failed for: {", ".join(failures)}.']
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='briefing.md')
    args = parser.parse_args()
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(build())
    print('Briefing created:', args.output)

if __name__ == '__main__':
    main()
