VERIFY: RESOLVED
P0-1 RESOLVED 30 subject dirs; gate subjects 30 GATE_OK. conversion_report n_times_out: sub-01 22686 (=S0001), sub-02 12129 (=S0002), sub-08 run-1 6044 / run-2 6745 (=S0008 Part1/Part2), the same values the review gives.
P1-2 RESOLVED README line 54 states that CH4, CH8, CH10, CH11, CH12, CH16 and CH21 of probe 1 and probe 2 have reversed polarity and that the values are unchanged. Channel numbering is unchanged by exclude_hbt, which only drops HbT.
exclude_hbt RESOLVED (truthful) Config exclude_hbt true. The tree has HbO/HbR only (1872+1872); MNE 39/39. Independent check: I compared all 39 SNIRF files with work/<ID>/bids.prev-1105093726, which still has HbT. HbO/HbR data and time are identical in 39/39. All 1872 dropped HbT channels equal HbO+HbR of their pair (largest relative difference 1.0e-7); none differing was dropped. README line 35 and the line 40 note state this.
Gate: STATE last = gated_ok (2026-11-05T10:17:34Z), snapshot 1705619bfe, privacy 0. The wavelengths 695/830 come from the source header (wavelengths_evidence source_file).

--- previous verify ---
VERIFY: RESOLVED
P0-1 RESOLVED config subject_regex `(?:^|/)S0*(\d+)_`, run_regex `_Part(\d+)_`, subjects_expected 30 (code/73d18a11e3 configs); gate_report subjects=30 GATE_OK; 39 snirf; participant_labels 1..30 -> 01..30; sub-01 22686 samples (=S0001), sub-02 12129 (=S0002), sub-08 run-1 6044 / run-2 6745 (=S0008 Part1/Part2); participants.tsv 30 rows.
P1-2 RESOLVED bids/README line 54 states reversed polarity for CH4, CH8, CH10, CH11, CH12, CH16, CH21 of probe 1 and probe 2, values unchanged.

Notes: STATE last = gated_ok (2026-11-05T04:11:19Z), snapshot 73d18a11e3. Subject labels are zero-padded digits (01..30), not name-like.
