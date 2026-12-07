# Learning design / Proposta educativa

## Sources consulted, 7 December 2026
- [CERN: The Standard Model](https://home.cern/science/physics/standard-model). Read successfully. Supports distinguishing composite matter particles from elementary quarks and leptons, and explaining that the model is not a complete description of nature.
- [PhET: Build an Atom](https://phet.colorado.edu/en/simulations/build-an-atom) and [States of Matter: Basics](https://phet.colorado.edu/en/simulations/states-of-matter-basics): relevant simulation references. Direct pages blocked automated access (403). Public repository README files were accessible but only reported that the repositories are archived; they were not treated as current pedagogical evidence.
- Searches for preschool inquiry guidance were attempted; NAEYC pages blocked access and search results did not provide usable evidence. The preschool interaction choices below are design recommendations, not claims of a validated curriculum.

## Implemented / Implementado
- English and Brazilian Portuguese for every in-game text, caption, accessible label and speech request. Language preference persists locally.
- Context-specific “What am I seeing?” text, color legends and parent-child observation prompts.
- Pause/resume of ambient and water motion for inspection; controls remain usable.
- Prediction and feedback about spacing in vapor, without scoring or punishment.
- Optional fifth level comparing proton (uud), neutron (udd) and elementary electron. Quarks are explicitly a valence-quark schematic, not isolated removable balls or a full quantum simulation.
- Correct example nuclei: oxygen-16 (8p/8n), carbon-12 (6p/6n), aluminum-27 (13p/14n).
- No planet-like electron orbits. Cloud dots describe a region rather than electron counts.

## How to use at age five / Como usar aos cinco anos
Explore together, one object at a time. Ask “What do you notice?” / “O que você percebe?” before naming particles. Invite a prediction, try a control, then describe what changed. Treat quarks as optional curiosity; do not test vocabulary. The illustrations are not real size or color. Material composition and chain diagrams are simplified and explicitly labeled.

## Good next features / Próximos recursos possíveis
These are suggestions, not included features:
1. A matching activity connecting a real object to its internal structure.
2. A side-by-side material comparison, with one question at a time.
3. Recorded bilingual narration with synchronized highlighting, for consistent voices across devices.
4. A gentle scale journey with explicit discontinuities, to avoid implying atoms are only slightly smaller than objects.
5. Adult-guided real-world observation cards (ice melting in a cup, wood grain, reflections), without heating equipment.

## Verification
TypeScript/production build and exhaustive language-key/content parity checks pass. The browser regression script includes both languages, prediction feedback, pause state, molecule assembly, all three particles, language persistence and mobile overflow. The managed preview relay failed during this update, so that expanded browser suite was not executed in this environment.

## Fifth example: our body
A fully clothed, stylized avatar leads to a schematic group of animal cells, then one example of their many molecules (water), then oxygen-16 and subatomic particles. Cell nuclei are explicitly distinguished from atomic nuclei. The geometry does not represent the photographed child's anatomy, health or exact composition. The supplied photo is not embedded or published. Content parity includes all five examples; the browser regression script now includes the body/cell/water/oxygen path.
