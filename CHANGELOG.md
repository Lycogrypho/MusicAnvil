# Changelog

Release-level changes, newest first, in the spirit of [Keep a Changelog](https://keepachangelog.com/).
The version is the one in `pyproject.toml`; no release has been tagged yet.

## [Unreleased]

### Fixed
- The Main tab's phrasing, dynamics and switch values (phrase bars, metric accent,
  intensity, final lengthening, syncopation, cadence beats, open/closed endings, drum
  fills, expression) now take effect and are saved; before, only the seven articulation
  values reached the piece.
- Section phrasing overrides are shown when a section is selected and no longer leak
  into the next section edited.
- A high tonic (e.g. A in octave 6) no longer fails at write time with a pitch above 127;
  chord tones are folded into range.
- A tempo override on the first section is now written to the file's tempo map.
- A zero or tiny gate no longer produces notes that hang until the next note.
- A section with expression switched off no longer inherits the previous section's
  swell and effect sends.
- Section-editor widgets no longer overlap; Move Up/Down moves the whole selection.
- Cadence chords sound every chord tone; portamento holds through a whole stepwise run;
  keyswitches and fret noise are no longer transposed by modifiers.
- Support instruments double the beat a note starts in and always stay a quieter subset
  of the (shaped) line they support.
- The standalone build bundles `MusicAnvil.json`.

### Added
- `musicanvil-gui` command for an installed package.
- `LICENSE` (GPL-3.0-or-later text).
- An invalid section override is named in the editor and the other edits are kept.
- Project saves are atomic; project files from a newer MusicAnvil are refused.
- `generate_random_beat(..., rng=)` for reproducible beats.

### Changed
- README describes the current GUI (all overrides, the modifier stack, multi-select), the
  full modifier API, the standalone build, and corrects several stale facts.

### Security
- CI runs with a read-only token and actions pinned to commit SHAs.

### Known issues
- An executable built from an Anaconda-based virtual environment stops at `import tkinter`;
  build from a python.org-based one.

## [1.0.0] — version declared 2026-08-20, not tagged

- Piece model: piece defaults, a library of sections with per-section overrides, and an
  ordered structure of section occurrences carrying stacked modifiers.
- Generation: lead, bass, accompaniment and support lines from scales and chords;
  genre drum patterns fitted to any time signature; tempo and time-signature events.
- Phrasing: rhythmic motifs, metric accents, phrase-final lengthening, open/closed
  cadences, drum fills and `tension` / `release` modifiers.
- Expression: controller swells and effect sends, pitch bends and vibrato, power-chord
  voicing for distorted programs, palm mutes, optional keyswitches.
- The whole General MIDI instrument set; all presets in `MusicAnvil.json`.
- tkinter GUI with project files, parameter help and a techniques summary.
