# Development

Report dimensions in mm, include the revision, print orientation, slicer compensation and observed fit. Distinguish proposals from hardware observations. No private order details or credentials in photos. For electrical issues provide references, nets, operating conditions, model provenance and evidence. Do not reproduce hazardous faults.

- Viewer: Node 24, `cd viewer`, `npm ci`, `npm run build`. Open `Slim.html` locally. Test all six views. The build embeds the Three.js license and has no runtime network dependency. Screenshots are documentation, not CAD.
- Current fit model: [P09](mechanical/P09/README.md). Preserve its fixed-holder, supports and switch-harness dependencies; use inert gauges for trials. Earlier bay blockers belong to older revisions, not the current build instructions.
- Readable schematic: [documentation project](docs/schematic/README.md). Run `uv run docs/schematic/export.py` to regenerate the PDF and verify it against the frozen E08 pin/net map. Do not update the manufactured PCB from the documentation project's new hierarchy.
- Documentation images: `uv run docs/render_images.py` renders the existing P09 STEP without changing CAD. Distinguish concept art, partial CAD envelopes, CAM views and hardware photographs.
- Manufacturing sources remain frozen during documentation work. Keep historical paths and packaged files intact; put proposed electrical changes in an explicitly separate revision.
- Development baseline: [original Slim study](https://github.com/Simao-Lopes/Audio-Designs/tree/b1a58ed8abb33e8a0f96f7c479387f917e9a7bc4/Tubes/Tube%20Headphone%20project%20V3/Slim-Study-01).

## Rights and credits

Original design and direction by Simão Lopes, with AI-assisted development. Public viewing does not grant a blanket reuse license for original project materials. No project-wide license has been selected. Ask the author before redistribution. [Three.js](viewer/THREE-LICENSE.txt) retains its MIT license; third-party sources and linked materials retain their own terms.
