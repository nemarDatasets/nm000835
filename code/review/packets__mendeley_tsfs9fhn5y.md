# Review packet: mendeley_tsfs9fhn5y

- cid: mendeley:tsfs9fhn5y | family: table | census format: generic:csv | device: unknown | licence: CC-BY-4.0 | census hours 16.83 | census participants 21
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/mendeley_tsfs9fhn5y/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/ca02b73ce3/scripts/fnirs_bids (commit ca02b73ce3)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/ca02b73ce3/scripts/fnirs_bids/configs/mendeley_tsfs9fhn5y.json

## Gate report
```json
{
 "id": "mendeley_tsfs9fhn5y",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 1051,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 780,
   "warning:JSON_KEY_RECOMMENDED": 271
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 39,
  "ok": 39,
  "data_exact": 39,
  "n_times_ok": 39,
  "time_equal": 39,
  "mne_ok": 39
 },
 "events": {
  "expected": 36724,
  "tsv": 36724,
  "src_stim_rows": 36724,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0,
  "onsets_beyond_recording": 0,
  "onset_unparsable": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 222,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 222,
 "bytes": 474993809,
 "subjects": 30,
 "hours": 16.518,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 234, 'duplicates_by_fingerprint': 0}; selected 39; ok 39; fail 0; subjects 30 (census measured 21); hours 16.518; subject rules {'auto:census': 21, 'regex': 18}
- errors: 0
- first and last recordings (of 39):
  - {"bids": "sub-01/nirs/sub-01_task-implicitlearning_nirs.snirf", "n_times_src": 22686, "n_times_out": 22686, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 1435, "events_tsv": 1435, "events_from": "reader_stim", "fs": 10.0, "duration_s": 2268.6, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "HbT channels that equal HbO+HbR of the same source-detector pair (relative difference <= 1e-4) are not converted, because mne.io.read_raw_snirf reads processed SNIRF only as optical density or HbO/HbR (dataset config exclude_hbt)", "probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from source_file: Wave[nm],695,830 (re
  - {"bids": "sub-02/nirs/sub-02_task-implicitlearning_nirs.snirf", "n_times_src": 12129, "n_times_out": 12129, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 585, "events_tsv": 585, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1212.9, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "HbT channels that equal HbO+HbR of the same source-detector pair (relative difference <= 1e-4) are not converted, because mne.io.read_raw_snirf reads processed SNIRF only as optical density or HbO/HbR (dataset config exclude_hbt)", "probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from source_file: Wave[nm],695,830 (rele
  - {"bids": "sub-03/nirs/sub-03_task-implicitlearning_nirs.snirf", "n_times_src": 21564, "n_times_out": 21564, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 1364, "events_tsv": 1364, "events_from": "reader_stim", "fs": 10.0, "duration_s": 2156.4, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "HbT channels that equal HbO+HbR of the same source-detector pair (relative difference <= 1e-4) are not converted, because mne.io.read_raw_snirf reads processed SNIRF only as optical density or HbO/HbR (dataset config exclude_hbt)", "probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from source_file: Wave[nm],695,830 (re
  - {"bids": "sub-29/nirs/sub-29_task-implicitlearning_run-2_nirs.snirf", "n_times_src": 20336, "n_times_out": 20336, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 1288, "events_tsv": 1288, "events_from": "reader_stim", "fs": 10.0, "duration_s": 2033.6, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "HbT channels that equal HbO+HbR of the same source-detector pair (relative difference <= 1e-4) are not converted, because mne.io.read_raw_snirf reads processed SNIRF only as optical density or HbO/HbR (dataset config exclude_hbt)", "probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from source_file: Wave[nm],695,8
  - {"bids": "sub-30/nirs/sub-30_task-implicitlearning_nirs.snirf", "n_times_src": 10129, "n_times_out": 10129, "n_ch_src": 96, "data_exact": true, "time_equal": true, "events_src": 618, "events_tsv": 618, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1012.9, "pos_dim": 0, "mne_ok": true, "notes": ["Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period)", "HbT channels that equal HbO+HbR of the same source-detector pair (relative difference <= 1e-4) are not converted, because mne.io.read_raw_snirf reads processed SNIRF only as optical density or HbO/HbR (dataset config exclude_hbt)", "probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from source_file: Wave[nm],695,830 (rele
- aggregates over recordings: {'data_exact': 39, 'time_equal': 39, 'mne_ok': 39, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 39, 'events_from_reader_stim': 39}

## Tree (top level + first subject; tree total 222 files)
- .bidsignore
- .git
- .gitignore
- .nemar
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16

## dataset_description.json
```
{
  "Name": "Simultaneous EEG-fNIRS Data on Learning Capability via Implicit Learning Induced by Cognitive Tasks",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Kaewkamnerdpong, Boonserm",
    "Angsuwatanakul, Thanate",
    "Iramina, Keiji",
    "Chaiyanan, Chayapol"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17632/tsfs9fhn5y",
    "https://data.mendeley.com/datasets/tsfs9fhn5y",
    "https://doi.org/10.3390/data10080131"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "ca02b73ce3",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17632/tsfs9fhn5y",
      "URL": "https://data.mendeley.com/datasets/tsfs9fhn5y"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.3390/data10080131)."
}

```
## participants.tsv
```
participant_id	age	sex
sub-01	26	M
sub-02	27	F
sub-03	23	M
sub-04	25	M
sub-05	22	M
sub-06	23	M
sub-07	29	M
sub-08	22	F
sub-09	23	M
sub-10	24	M
sub-11	22	M
sub-12	21	M
sub-13	27	M
sub-14	22	M
sub-15	28	M
sub-16	25	M
sub-17	22	M
sub-18	27	F
sub-19	25	M
sub-20	21	F
sub-21	21	M
sub-22	24	F
sub-23	23	M
sub-24	23	M
sub-25	23	F
sub-26	22	M
sub-27	26	F
sub-28	22	M
sub-29	23	M
sub-30	23	M

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "Age as given in the source (participants.tsv, or the recording file header)",
    "Units": "year"
  },
  "sex": {
    "Description": "Sex as given in the source"
  }
}

```
## README
```
# Simultaneous EEG-fNIRS Data on Learning Capability via Implicit Learning Induced by Cognitive Tasks

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

The dataset procured by this research was used to systematically identify the relationship between implicit learning events and neurological signals’ characteristics by measuring the participant’s brain state as they performed cognitive tasks experiments. Implicit learning is the ability to learn [...]

## Source

- Repository: mendeley (mendeley:tsfs9fhn5y)
- Dataset DOI: https://doi.org/10.17632/tsfs9fhn5y
- URL: https://data.mendeley.com/datasets/tsfs9fhn5y
- Creators (repository metadata): Kaewkamnerdpong, Boonserm; Angsuwatanakul, Thanate; Iramina, Keiji; Chaiyanan, Chayapol
- Publication year: 2026
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.3390/data10080131 (Simultaneous EEG-fNIRS Data on Learning Capability via Implicit Learning Induced by Cognitive Tasks) [repository metadata (DOI in repository text)]

## Contents of this copy

- Recordings converted: 39 of 39 selected (table files in the release); subjects: 30; total duration: 16.518 h.
- fNIRS recording files found by the census, by format: {'table': 234}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'edf': 78, 'csv': 1, 'png': 1, 'xlsx': 1, 'ced': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): implicitlearning.
- Signal type (census): Hb concentration (table names/headers).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWHBO': 1872, 'NIRSCWHBR': 1872}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 30 converted subjects. Columns age, sex come from the source participants.tsv or the recording file headers (30 subjects).
- Census value, age range: 21-29 years (source: metadata/paper text).

## Conversion

- Hitachi ETG csv exports were written to SNIRF 1.1. Hemoglobin columns became processed channels (SNIRF dataType 99999 with dataTypeLabel HbO/HbR; BIDS types NIRSCWHBO/NIRSCWHBR; the HbT columns were left out, see the notes); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal; for channels left out by the dataset config, see the notes, the comparison is with the source without them), and by counting events independently in the source.
- 39 of 39 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: HbT channels that equal HbO+HbR of the same source-detector pair (relative difference <= 1e-4) are not converted, because mne.io.read_raw_snirf reads processed SNIRF only as optical density or HbO/HbR (dataset config exclude_hbt); Hitachi ETG HBA csv exports (probes [1, 2]; Hb kinds per probe merged into one run); source/detector indices are channel numbers with probe offsets; Mark column -> events; the clock-time column is not converted (time = sample index x Sampling Period); probe wavelengths [695.0, 830.0] nm (hemoglobin-only source file) from source_file: Wave[nm],695,830 (release: *_HBA_Probe*_{Oxy,Deoxy,Total}.csv line 21; the one csv without it is "fNIRS to EEG Electrode channels reference.csv" (not a recording)).

## Known issues

- The release does not state the unit of the HbO/HbR values: channels.tsv gives units n/a and the values are stored as released (their magnitudes alone do not identify the unit).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (c) 2D layout only.

## Events

- 36724 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Source read-me: Mark 1 = a question was asked; Mark 2 = the answer to the preceding question was given; consecutive 1s mean an unanswered question.

## Known gaps

- Source read-me: channels marked (-) in 'fNIRS to EEG Electrode channels reference.csv' have reversed polarity for all their data (CH4, CH8, CH10, CH11, CH12, CH16, CH21 of probe 1 and of probe 2). Values were copied unchanged; flip the sign of these channels before analysis..
- The exported Hb data carry the device's 0.1 s moving average (source header)..
- The source maps fNIRS channels to nearby 10-20 EEG sites (2D, no coordinates); see 'fNIRS to EEG Electrode channels reference.csv' in the source release..
- Simultaneous EEG (EDF) and event text files are not converted..


```
## sample sub-01/nirs/sub-01_task-implicitlearning_nirs.json
```
{
  "TaskName": "implicitlearning",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 96,
  "NIRSSourceOptodeCount": 48,
  "NIRSDetectorOptodeCount": 48,
  "RecordingDuration": 2268.6,
  "RecordingType": "continuous",
  "Manufacturer": "Hitachi"
}

```
## sample sub-01/nirs/sub-01_task-implicitlearning_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 hbo	NIRSCWHBO	S1	D1	n/a	n/a	good
S1_D1 hbr	NIRSCWHBR	S1	D1	n/a	n/a	good
S2_D2 hbo	NIRSCWHBO	S2	D2	n/a	n/a	good
S2_D2 hbr	NIRSCWHBR	S2	D2	n/a	n/a	good
S3_D3 hbo	NIRSCWHBO	S3	D3	n/a	n/a	good
S3_D3 hbr	NIRSCWHBR	S3	D3	n/a	n/a	good
S4_D4 hbo	NIRSCWHBO	S4	D4	n/a	n/a	good
S4_D4 hbr	NIRSCWHBR	S4	D4	n/a	n/a	good
S5_D5 hbo	NIRSCWHBO	S5	D5	n/a	n/a	good
S5_D5 hbr	NIRSCWHBR	S5	D5	n/a	n/a	good
S6_D6 hbo	NIRSCWHBO	S6	D6	n/a	n/a	good
S6_D6 hbr	NIRSCWHBR	S6	D6	n/a	n/a	good
S7_D7 hbo	NIRSCWHBO	S7	D7	n/a	n/a	good
S7_D7 hbr	NIRSCWHBR	S7	D7	n/a	n/a	good
S8_D8 hbo	NIRSCWHBO	S8	D8	n/a	n/a	good
S8_D8 hbr	NIRSCWHBR	S8	D8	n/a	n/a	good
S9_D9 hbo	NIRSCWHBO	S9	D9	n/a	n/a	good
S9_D9 hbr	NIRSCWHBR	S9	D9	n/a	n/a	good
S10_D10 hbo	NIRSCWHBO	S10	D10	n/a	n/a	good
S10_D10 hbr	NIRSCWHBR	S10	D10	n/a	n/a	good
S11_D11 hbo	NIRSCWHBO	S11	D11	n/a	n/a	good
S11_D11 hbr	NIRSCWHBR	S11	D11	n/a	n/a	good
S12_D12 hbo	NIRSCWHBO	S12	D12	n/a	n/a	good
S12_D12 hbr	NIRSCWHBR	S12	D12	n/a	n/a	good
S13_D13 hbo	NIRSCWHBO	S13	D13	n/a	n/a	good
S13_D13 hbr	NIRSCWHBR	S13	D13	n/a	n/a	good
S14_D14 hbo	NIRSCWHBO	S14	D14	n/a	n/a	good
S14_D14 hbr	NIRSCWHBR	S14	D14	n/a	n/a	good
S15_D15 hbo	NIRSCWHBO	S15	D15	n/a	n/a	good
S15_D15 hbr	NIRSCWHBR	S15	D15	n/a	n/a	good
S16_D16 hbo	NIRSCWHBO	S16	D16	n/a	n/a	good
S16_D16 hbr	NIRSCWHBR	S16	D16	n/a	n/a	good
S17_D17 hbo	NIRSCWHBO	S17	D17	n/a	n/a	good
S17_D17 hbr	NIRSCWHBR	S17	D17	n/a	n/a	good
S18_D18 hbo	NIRSCWHBO	S18	D18	n/a	n/a	good
S18_D18 h
```
## sample sub-01/nirs/sub-01_task-implicitlearning_events.tsv
```
onset	duration	trial_type	value
19.7	n/a	1	1.0
23.5	n/a	1	1.0
26.6	n/a	1	1.0
26.7	n/a	2	1.0
29.6	n/a	1	1.0
30.4	n/a	2	1.0
32.9	n/a	1	1.0
33.9	n/a	2	1.0
35.9	n/a	1	1.0
37.0	n/a	2	1.0
38.9	n/a	1	1.0
39.7	n/a	2	1.0
41.9	n/a	1	1.0
42.6	n/a	2	1.0
45.1	n/a	1	1.0
45.8	n/a	2	1.0
48.1	n/a	1	1.0
49.0	n/a	2	1.0
51.1	n/a	1	1.0
51.9	n/a	2	1.0
54.1	n/a	1	1.0
54.8	n/a	2	1.0
57.7	n/a	1	1.0
59.1	n/a	2	1.0
60.7	n/a	1	1.0
61.6	n/a	2	1.0
63.7	n/a	1	1.0
64.9	n/a	2	1.0
66.7	n/a	1	1.0
67.6	n/a	2	1.0
70.1	n/a	1	1.0
71.1	n/a	2	1.0
73.1	n/a	1	1.0
74.5	n/a	2	1.0
76.1	n/a	1	1.0
77.2	n/a	2	1.0
79.1	n/a	1	1.0
80.0	n/a	2	1.0
83.0	n/a	1	1.0
84.1	n/a	2	1.0
86.0	n/a	1	1.0
86.8	n/a	2	1.0
88.9	n/a	1	1.0
89.8	n/a	2	1.0
91.9	n/a	1	1.0
93.1	n/a	2	1.0
95.9	n/a	1	1.0
96.9	n/a	2	1.0
98.9	n/a	1	1.0
100.4	n/a	2	1.0
101.9	n/a	1	1.0
102.8	n/a	2	1.0
104.9	n/a	1	1.0
105.7	n/a	2	1.0
108.1	n/a	1	1.0
109.1	n/a	2	1.0
111.1	n/a	1	1.0
112.7	n/a	2	1.0
114.1	n/a	1	1.0
116.0	n/a	2	1.0
117.1	n/a	1	1.0
118.2	n/a	2	1.0
120.7	n/a	1	1.0
122.1	n/a	2	1.0
123.7	n/a	1	1.0
124.7	n/a	2	1.0
126.7	n/a	1	1.0
127.9	n/a	2	1.0
129.7	n/a	1	1.0
130.9	n/a	2	1.0
133.7	n/a	1	1.0
134.7	n/a	2	1.0
136.7	n/a	1	1.0
137.6	n/a	2	1.0
139.7	n/a	1	1.0
141.7	n/a	2	1.0
142.7	n/a	1	1.0
144.2	n/a	2	1.0
145.7	n/a	1	1.0
146.9	n/a	2	1.0
148.7	n/a	1	1.0
150.2	n/a	2	1.0
151.7	n/a	1	1.0
153.0	n/a	2	1.0
154.7	n/a	1	1.0
155.7	n/a	2	1.0
157.8	n/a	1	1.0
159.3	n/a	2	1.0
160.8	n/a	1	1.0
162.1	n/a	2	1.0
163.8	n/a	1	1.0
165.3	n/a	2	1.0
166.8	n/a	1	1.0
168.8	n/a	2	1.0
170.7	n/a	1	1
```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
S23	source	n/a	n/a	n/a	n/a	n/a	n/a
S24	source	n/a	n/a	n/a	n/a	n/a	n/a
S25	source	n/a	n/a	n/a	n/a	n/a	n/a
S26	source	n/a	n/a	n/a	n/a	n/a	n/a
S27	source	n/a	n/a	n/a	n/a	n/a	n/a
S28	source	n/a	n/a	n/a	n/a	n/a	n/a
S29	source	n/a	n/a	n/a	n/a	n/a	n/a
S30	source	n/a	n/a	n/a	n/a	n/a	n/a
S31	source	n/a	n/a	n/a	n/a	n/a	n/a
S32	source	n/a	n/a	n/a	n/a	n/a	n/a
S33	source	n/a	n/a	n/a	n/a	n/a	n/a
S34	source	n/a	n/a	n/a	n/a	n/a	n/a
S35	source	n/a	n/a	n/a	n/a	n/a	n/a
S36	source	n/a	n/a	n/a	n/a	n/a	n/a
S37	source	n/a	n/a	n/a	n/a	n/a	n/a
S38	source	n/a	n/a	n/a	n/a	n/a	n/a
S39	source	n/a	n/a	n/a	n/a	n/a	n/a
S40	source	n/a	n/a	n/a	n/a	n/a	n/a
S41	source	n/a	n/a	n/a	n/a	n/a	n/a
S42	source	n/a	n/a	n/a	n/
```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
