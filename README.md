# AngoraStudio Community

**Design intelligence, not templates.**

An open-core companion for sector-aware web art direction, inspired by the ANGORA 369 design framework. Start from the subject and visitor's needs, choose a visual direction, then implement and verify the experience rather than applying a fixed template.

## What's included

- An agent instruction file: [`SKILL.md`](skills/angorastudio-community/SKILL.md).
- A Turkish reference catalog: 159 sector suggestions across 14 families (143 distinct hero combinations and 135 distinct interaction labels).
- A dependency-free Python lookup utility and unit tests.
- An original offline HTML example with a basic reveal and native disclosure controls.

The suggestions are not 159 ready-made websites or 135 installed animation effects. This edition does not include the private Studio component vault, expanded workbook, private art-direction tools or proprietary production algorithms. It does not guarantee award-level design.

## Quick start

Requires Python 3.10+ for catalog lookup and tests. No Python dependencies, API key or backend required.

```sh
python select_hero.py "Erkek berberi"
python select_hero.py --list
python -m unittest discover -s tests -v
```

Open `examples/index.html` in a modern browser. The HTML is self-contained; the offline browser smoke test used direct HTML-content loading because file-URL navigation was blocked by the test environment. The example is a small implementation specimen, not an award-winning site.

For an AI coding/design assistant, provide `skills/angorastudio-community/SKILL.md` and the catalog as context and ask for the actual deliverable. Example: "Use AngoraStudio Community to create an original, responsive landing page for a barber. Deliver a working single HTML file, with honest content and accessible interactions." Host-specific installation and automatic skill discovery have not been verified. The files can be used as ordinary project instructions without installing a plugin.

## Design principles

- 3: form, function, emotion — establish identity.
- 6: geometry, typography, material, space, motion, interaction — explore formation.
- 9: review identity, originality, composition, typography, imagery, motion, interaction, usability and technical quality.

369 is a creative framework, not numerology or scientifically proven aesthetic superiority. Technical tests do not establish taste, user preference or accessibility compliance. The catalog is a starting point, not a mandatory style.

## Scientific foundations

ANGORA 369 draws on research in perception and Gestalt, neuroaesthetics, cognition, color science, typography, morphogenesis, visual narrative, brand identity, human–computer interaction and independent design evaluation. It translates these findings into contextual design hypotheses rather than fixed templates or a universal aesthetic formula.

Read [Scientific foundations](SCIENTIFIC_FOUNDATIONS.md) for the selected academic and technical references, practical design implications and limitations. Sanzo Wada's color combinations are treated as artistic inspiration, not empirical proof. The Community edition is evidence-informed; the framework itself has not been independently scientifically validated.

## Verification

Nine catalog unit tests and 26 offline Chromium checks passed locally. See [`tests/browser-results.json`](tests/browser-results.json) for the browser test scope. The optional `tests/browser_check.py` needs Playwright and Chromium already installed. The initial GitHub Actions catalog test run completed successfully; full accessibility, cross-browser, host-specific skill integration and real design quality have not been validated.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Only contribute content you have rights to share. Keep suggestions separate from working code, state the test scope and do not introduce paid services or tracking by default.

[Türkçe](docs/README.tr.md) · [License](LICENSE) · [Notice](NOTICE)

Community preview v0.1.0. The catalog was derived from a user-supplied list; confirm redistribution rights before publishing. No affiliation with or endorsement by other design tools is implied.
