"""nm000835 / mendeley_tsfs9fhn5y (implicit learning, simultaneous EEG-fNIRS, Nihon Kohden EEG + Hitachi fNIRS).
The release has two EDF versions of every EEG recording:
- Raw_S<nn>[_1-<k>].edf: full-length exports; 29 carry the cap labels, 10 the amplifier's default input names (EEG FP1 ...
  X1-X6), which are not the cap positions; task triggers only as analog channels.
- Truncated_S<nn>[_1-<k>].edf: the same recordings cut to the task by the authors ('reduce signal ... to desire duration',
  EEG BasicHowToEEGLABandEDFbroswer.txt), all 39 with the cap labels, with the authors' event tables
  Event_S<nn>[_1-<k>]_sepQ.txt (latency in s, type begin / Q1-Q4 / ans).
The Truncated files are added: one per fNIRS run (S<nn>_1-<k> = run-<k> where the fNIRS was split, as in the fNIRS conversion's
'_Part<k>_'; unsplit otherwise), events from the matching Event file. EDF data records copied unchanged; header anonymised.
Channel types: the 32 electrodes of the release's LocationCap32.ced are EEG; 'E', 'DC09', 'EEG Mark1', 'EEG Mark2' and
'Events/Markers' (amplifier inputs outside the cap, trigger and marker channels) are MISC.
"""
from __future__ import annotations

import csv
import os
import re

from .common import eeg_item, line_noise, summarise, sync_details, sync_sentence, units_sentence, write_deposit_report

RX = re.compile(r'^Truncated_[Ss]0*(\d+)(?:_1-(\d+))?\.edf$')
TASK = 'implicitlearning'


def cap_labels(rel):
    f = [x for x in os.listdir(rel) if x.lower().endswith('.ced')][0]
    with open(os.path.join(rel, f), encoding='latin-1') as fh:
        rows = list(csv.reader(fh, delimiter='\t'))
    k = [c.strip().lower() for c in rows[0]].index('labels')
    return {r[k].strip().upper() for r in rows[1:] if len(r) > k and r[k].strip()}, f


def event_file(rel, code_raw, part):
    pat = re.compile(r'^Event_[Ss]0*' + code_raw + (r'_1-' + part if part else '') + r'_sepQ(\.txt)+$')
    c = [x for x in os.listdir(rel) if pat.match(x)]
    return os.path.join(rel, c[0]) if len(c) == 1 else None


def convert(ctx):
    import mne
    mne.set_log_level('ERROR')
    rel = ctx.release
    cap, ced = cap_labels(rel)
    files = sorted(f for f in os.listdir(rel) if RX.match(f))
    ctx.report['source_files'] = len(files)
    ev_stats, blank, encodings = [], 0, {}
    for f in files:
        code, part = RX.match(f).groups()
        sub = ctx.submap.get(code)
        runs = [r for r in ctx.runs if r['sub'] == sub] if sub else []
        run = part if any(r['run'] for r in runs) else None
        if sub is None or not any(r['run'] == run for r in runs):
            ctx.report['skipped'].append({'source': f, 'reason': 'no fNIRS run with this subject/part in the deposit'})
            continue
        if part and run is None:
            ctx.report['skipped'].append({'source': f, 'reason': 'split EEG for an unsplit fNIRS recording'})
            continue
        p = os.path.join(rel, f)
        raw = mne.io.read_raw_edf(p, preload=False, verbose=False)
        types = {c: 'misc' for c in raw.ch_names if c.upper() not in cap}
        raw.set_channel_types(types)
        ef = event_file(rel, re.match(r'^Truncated_[Ss](\d+)', f).group(1), part)
        if ef is None:
            raise FileNotFoundError(f'{f}: no unique event table')
        on, de = [], []
        head = open(ef, 'rb').read(4)
        enc = 'utf-16' if head[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig' if head[:3] == b'\xef\xbb\xbf' else 'latin-1'
        encodings[enc] = encodings.get(enc, 0) + 1
        with open(ef, encoding=enc) as fh:
            for r in csv.DictReader(fh, delimiter='\t'):
                t = (r.get('type') or '').strip()
                if not t:
                    blank += 1
                    continue
                on.append(float(r['latency']))
                de.append(t)
        keep = [i for i, o in enumerate(on) if 0 <= o <= raw.times[-1]]
        raw.set_annotations(mne.Annotations([on[i] for i in keep], [0.0] * len(keep), [de[i] for i in keep]))
        ev_stats.append({'sub': sub, 'run': run, 'events': len(keep), 'outside': len(on) - len(keep)})
        lf = line_noise(raw)[0]
        desc = {c: {'description': 'amplifier input outside the cap locations' if c == 'E' else 'trigger / marker channel'}
                for c in types}
        eeg_item(ctx, raw, sub, TASK, run=run, source=f, copy_of=p, channels_extra=desc,
                 sidecar={'PowerLineFrequency': lf if lf else 'n/a', 'EEGReference': 'n/a',
                          'EEGPlacementScheme': f'10-20 cap positions as listed in the release file {ced}'},
                 sync_filter=lambda tt: tt != 'begin')
    s = summarise(ctx)
    ctx.report['summary'] = s
    ctx.report['events'] = {'per_recording': ev_stats, 'blank_type_rows_skipped': blank, 'table_encodings': encodings}
    outside = [e for e in ev_stats if e['outside']]
    out_txt = (f"{sum(e['outside'] for e in outside)} table rows lie after the end of their EDF file and were left out ("
               + ', '.join(f"sub-{e['sub']}" + (f" run-{e['run']}" if e['run'] else '') + f": {e['outside']}" for e in outside)
               + '). ') if outside else ''
    write_deposit_report(ctx, 'EEG', {'events': ctx.report['events']})
    section = f"""## EEG (added to this copy)

- The release has two EDF versions of each EEG recording: Raw_* (full-length exports; 10 of them carry the amplifier's default input names instead of the cap positions, and task triggers only as analog channels) and Truncated_* (the same recordings cut to the task by the authors, all with the cap labels, with the authors' event tables Event_*_sepQ.txt). The {s['n']} Truncated recordings ({s['subjects']} subjects, one per fNIRS run; part <k> = run-<k> where the fNIRS recording is split) were added under sub-*/eeg/. Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz. The Raw_* files stay in the source release.
- The EDF data records are the release's bytes (checked for all {s['copies_equal']} files); only the EDF header was anonymised (patient and recording fields 'X', start date by the convention of this copy).
- Channels (counts over all recordings): {s['types']}. The 32 electrodes listed in the release's {ced} are EEG; 'E', 'DC09', 'EEG Mark1', 'EEG Mark2' and 'Events/Markers' (an amplifier input outside the cap list, trigger and marker channels) are MISC. {units_sentence(s, 'the EDF headers')}
- Events: the authors' event tables (begin; Q1-Q4 = question; ans = answer; latency in seconds from the start of the Truncated file{('; ' + str(encodings.get('utf-16', 0)) + ' of the tables are UTF-16 encoded and were read as such') if encodings.get('utf-16') else ''}). {blank} rows without an event type were left out. {out_txt} Sync with the fNIRS marks of the same run (1 = question, 2 = answer; EEG events other than 'begin', one constant offset per run, tolerance 0.1 s or 1.5 fNIRS samples, whichever is larger): {sync_sentence(s)}. {sync_details(ctx)} Per-run numbers are in code/modalities/eeg_report.json.
- PowerLineFrequency: from the EEG spectrum of each recording (n/a where neither 50 nor 60 Hz stands out); EEGReference: not stated in the release (n/a).
"""
    replace = [('- Simultaneous EEG (EDF) and event text files are not converted..',
                "- The simultaneous EEG (the Truncated_* EDF files, with the authors' event tables) is included (section 'EEG "
                "(added to this copy)'); the full-length Raw_* EDF exports are not.")]
    changes = (f"- Added EEG: {s['n']} EDF recordings ({s['subjects']} subjects, one per fNIRS run; the authors' Truncated_* "
               "versions with the cap labels) under sub-*/eeg/, copied with anonymised EDF headers; events from the authors' "
               "event tables; code/modalities/ (converter and per-run report); README section 'EEG (added to this copy)'; "
               "dataset_description GeneratedBy entry for the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already says EEG-fNIRS
