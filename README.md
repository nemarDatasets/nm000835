[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000835-blue)](https://doi.org/10.82901/nemar.nm000835)

# Simultaneous EEG-fNIRS Data on Learning Capability via Implicit Learning Induced by Cognitive Tasks

This is a derivative BIDS dataset with simultaneous EEG and fNIRS from 30 healthy adults (23 male, 7 female, aged 21-29) who performed a serial reaction time task that induces implicit learning. It was converted from the public Mendeley Data release cited below. Please cite the original release and its paper.

`DatasetType` is "derivative" because the signals are not raw measurements: the fNIRS files hold haemoglobin concentration changes rather than light intensities, and the EEG files are the authors' recordings already cut to the task period.

## Source

- Dataset: Kaewkamnerdpong B, Angsuwatanakul T, Iramina K, Chaiyanan C (2026). Simultaneous EEG-fNIRS Data on Learning Capability via Implicit Learning Induced by Cognitive Tasks. Mendeley Data, version 2.
- DOI: https://doi.org/10.17632/tsfs9fhn5y.2
- URL: https://data.mendeley.com/datasets/tsfs9fhn5y/2
- Paper: Chaiyanan C, Angsuwatanakul T, Iramina K, Kaewkamnerdpong B (2025). Simultaneous EEG-fNIRS Data on Learning Capability via Implicit Learning Induced by Cognitive Tasks. Data 10, 131. https://doi.org/10.3390/data10080131
- Licence: CC-BY-4.0, as stated by the source record. The full text is in `LICENSE`.

## Ethics

The paper states: "The study was conducted in accordance with the Declaration of Helsinki and approved by the Experimental Ethics Committee of the Faculty of Information Science and Electrical Engineering, Kyushu University (ISEE H26-3, 23 June 2014)." It also states: "Informed consent was obtained from all subjects involved in the study."

## Description by the original authors

The dataset procured by this research was used to systematically identify the relationship between implicit learning events and neurological signals’ characteristics by measuring the participant’s brain state as they performed cognitive tasks experiments. Implicit learning is the ability to learn complex information without explicit awareness, commonly seen in small children while learning to speak their native language for the first time without learning grammar. Research suggests that people skilled at implicit learning tend to learn faster. The implicit learning of the underlying rules, commonly used in learning approaches, is of interest. Simultaneous measurement of Encephalography (EEG) and Functional Near-Infrared Spectroscopy (fNIRS) signals at shared locations over the head was obtained to understand participants’ learning ability in a laboratory setting. Utilizing the data obtained from measuring both electrophysiological activity and hemodynamic responses at the same locations at the same time could bring about new insights, leading to new findings for neurovascular coupling in the brain and extending knowledge on how brains work. This dataset comprised EEG and fNIRS data from thirty healthy adults (age 21-29) while undergoing cognitive serial reaction times task experiments. The participants’ data from each data type are divided into two main groups: participants deemed to have achieved implicit learning during the experiment and those who did not. The differentiations were evaluated during the post-interviews of the experiment. This grouping of datasets could be used for classification applications. Brain data in this research can help identify prominent brain areas and features or patterns corresponding to implicit learning events. Thus, it can be used to identify and develop a learning detection model. With the detection model, a form of neurofeedback training regimen or therapy could be developed to produce a better and novel teaching approach.

## Task

Each trial has four questions. A question is a pair of coloured boxes on the monitor, answered within 3 s on a three-button keypad (red, green, blue). Questions 1-3 follow explicit rules and question 4 follows a hidden rule. The session has up to 180 trials. The BIDS task label is `implicitlearning`.

## Contents

- **Participants and recordings:** `30` participants (`sub-01` to `sub-30`) and `77` recordings: `39` fNIRS and `38` EEG. Nine participants took a break and have two parts, `run-1` and `run-2`. One participant (`sub-25`) has fNIRS only; see Known limitations.
- **fNIRS (`nirs`, `.snirf`):** `96` channels per recording (`48` HbO and `48` HbR, from two 24-channel probes) at `10` Hz, 16.518 h in total. Device: Hitachi ETG-7100.
- **EEG (`eeg`, `.edf`):** `37` channels per recording (`32` EEG and `5` MISC) at `1000` Hz, 15.507 h in total. Device: Nihon Kohden Neurofax EEG-1100.
- **`participants.tsv`:** age and sex, from the source release. The implicit-learning group of each participant is not included; it is listed in the source release.
- **`derivatives/neuralreport/`:** an automated quality report of the 38 EEG recordings. It does not cover the fNIRS recordings.
- **`code/`:** conversion, processing and quality-check code; see `code/README`.

The original source files are not included. They are available from the Mendeley Data record above.

## What was converted

The source release has 357 files.

- **fNIRS:** the 234 Hitachi csv exports were converted to 39 SNIRF files. Total haemoglobin (HbT) was left out.
- **EEG:** the release has two EDF versions of each recording. The `Truncated` files, cut to the task by the authors, are included with the authors' event tables: 38 recordings from 29 participants. The full-length `Raw` files are not included, and the `Truncated` file named for `sub-25` is not included either; see Known limitations.

## Processing

- **By the source, fNIRS:** the device exported haemoglobin values with a 0.1 s moving average. The release does not describe how they were computed from the measured intensities (695 and 830 nm).
- **By the source, EEG:** recordings were cut to the task period. The paper gives an acquisition rate of 1500 Hz, but the released EDF files are at 1000 Hz; the release does not explain the difference.
- **By this conversion:** no signal was filtered, resampled, cropped or rescaled. EDF patient and recording fields and start dates were anonymised.

## Events

- **fNIRS:** 36724 events. `1` = question asked; `2` = answer to the preceding question. Consecutive `1` events mean an unanswered question.
- **EEG:** 34159 events from the authors' tables. `Q1` to `Q4` = question onset; `ans` = answer. The tables also contain `begin`, `start`, `error`, `nan` and `qOne` to `qFour`, which the source does not define; they are kept as released.
- **Rows left out:** 813 EEG table rows without an event type, and 91 rows that lie after the end of their EDF file (sub-06: 50, sub-08 run-2: 39, sub-03: 2).

## Known limitations

- **Missing EEG for one participant:** in the source release the truncated EEG files named for two participants are byte-identical, while their event tables and fNIRS files differ. The marker channel inside the shared file matches the first participant's event table at every question onset, so that copy is kept for the first participant and no EEG is shown for the second participant (`sub-25`), whose fNIRS recording is kept. The source record still needs a corrected truncated file for that participant.
- **Reversed fNIRS polarity:** the source marks channels 4, 8, 10, 11, 12, 16 and 21 of both probes as reversed. Values were copied unchanged, so flip the sign of these channels before analysis.
- **fNIRS channels marked bad:** 34 channel rows in six recordings, always the HbO and HbR rows of one channel. The reasons are in the channel tables.
  - No signal in the whole recording: S14_D14 in both runs of `sub-08`, and S23_D23 in `sub-28`.
  - Constant at the start, noisier than most channels afterwards: S11_D11 in `sub-08` run-1 for the first 174 s, and 11 channels in `sub-17` for the first 354 to 641 s (S6, S9, S15, S19, S22, S24, S30, S33, S41, S43 and S46).
  - Almost no signal: S12_D12 in `sub-20`.
  - Signal that changes only in steps: S1_D1 in `sub-23` run-2, unchanged from one sample to the next in 89% of the samples.
- **fNIRS unit:** the release does not state one. `mM.mm` in `channels.tsv` follows the usual convention for Hitachi ETG exports.
- **fNIRS geometry:** the files hold no optode positions, so coordinates are n/a. The csv exports have no source-detector list, so the source and detector numbers are channel numbers, not optode identities.
- **EEG reference:** not stated in the release, so `EEGReference` is n/a.
- **EEG MISC channels:** `E`, `DC09`, `EEG Mark1`, `EEG Mark2` and `Events/Markers` are amplifier inputs, triggers and markers outside the 32-electrode cap.
