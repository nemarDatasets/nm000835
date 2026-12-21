VERDICT: FIX

# QA review: mendeley_tsfs9fhn5y (Hitachi ETG HBA csv -> SNIRF), snapshot 4efc8a880f

## Summary
Signal conversion is exact (39/39 data_exact, time_equal, events equal) but the subject assignment is wrong:
the census subject code was taken from the `_Part1_`/`_Part2_` token, so the 9 split subjects were folded into
sub-01 (all Part1 files) and sub-02 (all Part2 files). The release has 30 subjects (S0001..S0030), not 21.
The gate could not catch this because it compared against the same (wrong) census count of 21. Fixable by config.

## Findings

### P0-1 Wrong subject/run assignment: 9 subjects merged into sub-01 and sub-02
- Evidence: source HBA csv names are `S00NN[_PartK]_HBA_Probe{1,2}_{Oxy,Deoxy,Total}.csv`; 30 distinct S-codes,
  9 of them (S0008, 10, 13, 19, 21, 22, 23, 27, 29) split into Part1/Part2 (234 files = 39 recordings x 6).
  conv/participant_labels.tsv maps source codes "1".."30" with rule `census` for all 39 (conversion_report subject_rules
  {'census': 39}). Sample counts match exactly: sub-01 run-1 = S0001 (22686), sub-01 run-2..10 = S0008/10/13/19/21/
  22/23/27/29 _Part1 (6044, 7913, 9961, 2075, 8470, 5676, 8149, 3686, 3024); sub-02 run-1 = S0002 (12129),
  sub-02 run-2..10 = the same subjects' _Part2 (6745 ... 20336). Subjects 08,10,13,19,21,22,23,27,29 are absent.
- Impact: 18 recordings attributed to the wrong person; participants.tsv (21 rows) and README ("subjects: 21")
  are wrong; census metadata itself says "thirty healthy adults".
- Fix (config): `subject_regex` `(?:^|/)S0*(\d+)_`, `run_regex` `_Part(\d+)_`, `subjects_expected` 30.
  Tested on the 234 source HBA names: 30 subjects, 39 (subject, part) groups, 6 files each.

### P1-2 Polarity-reversed channels not stated
- Evidence: source "fNIRS Read Me Excel file.txt": a column marked "(-)" in "fNIRS to EEG Electrode channels
  reference.csv" has reversed polarity for all its data. That reference marks CH4, 8, 10, 11, 12, 16, 21 of both
  probes "(-)". Values were copied as-is (correct, no rescaling) but neither README nor channels.tsv says this, so
  users will average sign-flipped channels.
- Fix (config): add a `known_gaps` entry (and ideally a `sidecar_extra` note) naming the reversed channels
  (probe 1 and probe 2 CH4, CH8, CH10, CH11, CH12, CH16, CH21 -> BIDS S<k>_D<k> with the probe offset 24 for probe 2).
  If channels.tsv `description` support exists in code, put it per channel (see NEEDS_CODE).

### P2-3 Event codes undocumented
- Evidence: trial_type is "1"/"2"; source read-me: Mark 1 = question asked, Mark 2 = answer given for the
  preceding question; trials with consecutive "1" are missed answers. task-unknown_events.json gives only generic text.
- Fix: `events_note` with these meanings (stated as source read-me text).

### P2-4 Task label "unknown"
- Evidence: gate warning "task label unknown"; title/read-me describe one implicit-learning question task.
- Fix: `task` "implicitlearning".

### P3-5 Channel -> 10-20 site table and bad-channel list not carried over
- Source has a channel-to-EEG-electrode reference (2D layout only) and an "Exception Ch" header row per file.
  Optodes stay n/a (correct, no coordinates invented). Suggest mentioning in README via `known_gaps`/
  `coord_description`; no coordinates should be created.

### P3-6 Device moving average
- Source header "Moving Average[s] 0.1": the exported Hb data are device-smoothed. README says no filtering by the
  converter (true), could add one line that the export is already 0.1 s moving-averaged.

## Checks performed
- Packet, gate report, conversion_report (39 records), participant_labels.tsv, config, census row and measure3 record.
- Listed source tree; counted S-codes/Part tokens; matched n_times of all sub-01/sub-02 runs to source line counts.
- Read source header (S0001 Probe1 Oxy): Sampling Period 0.1 s (fs 10 OK), Wave 695/830 (Hb data, wavelength n/a OK),
  header contains a measurement date and patient fields -> SNIRF MeasurementDate/Time 'unknown', SubjectID '01' (OK).
- Mark column of S0001: 1435 non-zero samples (720 x '1', 715 x '2') = stim1/stim2 sizes and events_src (OK).
- h5py on sub-01 run-1: dataType 99999 + HbO labels, time from 0 at 0.1 s, no positions (pos dim 0).
- Privacy report 0 findings; README/participants have no names or dates. Regexes in PROPOSED_CONFIG tested.

## Not covered
- EDF EEG files (78) and Event_*_sepQ.txt files not converted (README lists them generically); MNE load (coordinator).
- Validator rerun; Subject data.xlsx contents not compared with header ages.

## NEEDS_CODE
- Per-channel description/polarity flag in channels.tsv (if no config path exists for it).
- Gate: subject-count check should not use a census count derived by the same name rule (here both said 21).

## PROPOSED_CONFIG
```json
{
 "reader": "hitachi_csv",
 "allow_failures": true,
 "subject_regex": "(?:^|/)S0*(\\d+)_",
 "run_regex": "_Part(\\d+)_",
 "subjects_expected": 30,
 "subjects_evidence": "30 distinct S00NN codes in the HBA csv file names (9 split into _Part1/_Part2); repository text: thirty healthy adults",
 "task": "implicitlearning",
 "events_note": "Source read-me: Mark 1 = a question was asked; Mark 2 = the answer to the preceding question was given; consecutive 1s mean an unanswered question.",
 "known_gaps": [
  "Source read-me: channels marked (-) in 'fNIRS to EEG Electrode channels reference.csv' have reversed polarity for all their data (CH4, CH8, CH10, CH11, CH12, CH16, CH21 of probe 1 and of probe 2). Values were copied unchanged; flip the sign of these channels before analysis.",
  "The exported Hb data carry the device's 0.1 s moving average (source header).",
  "The source maps fNIRS channels to nearby 10-20 EEG sites (2D, no coordinates); see 'fNIRS to EEG Electrode channels reference.csv' in the source release.",
  "Simultaneous EEG (EDF) and event text files are not converted."
 ]
}
```
