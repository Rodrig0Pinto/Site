#!/usr/bin/env python3
"""Resume relatórios DMARC agregados (XML já extraído do .zip/.gz).
Uso: python3 -I ferramentas/ler-dmarc.py <pasta-com-xml>  (extrair anexos em pasta isolada)."""
import sys, glob, xml.etree.ElementTree as ET, datetime
for f in glob.glob(sys.argv[1] + '/*.xml'):
    r = ET.parse(f).getroot()
    md = r.find('report_metadata'); pp = r.find('policy_published')
    ini = datetime.datetime.fromtimestamp(int(md.findtext('date_range/begin')), datetime.timezone.utc); fim = datetime.datetime.fromtimestamp(int(md.findtext('date_range/end')), datetime.timezone.utc)
    print('Org:', md.findtext('org_name'), '| período', ini, '→', fim)
    print('Política publicada:', {c.tag: c.text for c in pp})
    for rec in r.findall('record'):
        row = rec.find('row'); pe = row.find('policy_evaluated'); ar = rec.find('auth_results')
        print('\nIP', row.findtext('source_ip'), '| qtd', row.findtext('count'), '| disposição', pe.findtext('disposition'), '| DKIM', pe.findtext('dkim'), '| SPF', pe.findtext('spf'))
        print('  header_from', rec.findtext('identifiers/header_from'))
        for d in ar.findall('dkim'): print('  dkim:', d.findtext('domain'), d.findtext('selector'), d.findtext('result'))
        for s in ar.findall('spf'): print('  spf:', s.findtext('domain'), s.findtext('result'))
        for reason in pe.findall('reason'): print('  motivo:', reason.findtext('type'), reason.findtext('comment'))
