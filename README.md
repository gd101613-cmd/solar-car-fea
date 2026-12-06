# solar-car-fea

Open-source structural analysis automation for solar car teams (World Solar Challenge and similar).
It automates the repetitive part of chassis FEA: define a load case in YAML, generate a
[CalculiX](http://www.calculix.de/) input, run it, and get a report with deflection, stress and safety factor.

> **Status: v0.1 (early).** The first milestone is a validated cantilever-beam pipeline.
> Real chassis geometry, composite layups and regulation load cases are on the roadmap below.

## Why

Every team re-builds the same FEA setup by hand each season: load cases, material cards, post-processing.
This project aims to be a shared, free, reproducible starting point built only on open tools.

## Quick start

```bash
pip install numpy pyyaml
sudo apt install calculix-ccx        # or any CalculiX build providing `ccx`

python examples/cantilever.py --dry-run   # writes the .inp, prints the analytic answer
python examples/cantilever.py             # runs CalculiX and writes examples/output/report.md
pytest                                    # unit tests (no CalculiX needed)
```

## Layout

```
loadcases/    load case definitions (YAML)
materials/    material database (YAML, SI units)
src/solarcar_fea/
    mesh.py        structured hex mesh (v0.1: beam)
    inp_writer.py  CalculiX input writer
    run.py         run ccx, parse results
    report.py      analytic references + markdown report
examples/     runnable examples
tests/        unit tests
```

## Validation

The cantilever case is compared against the Euler-Bernoulli solution `P L^3 / (3 E I)`.
Expect a few percent difference (shear deformation, mesh density). Results from real runs
will be added under `validation/` as they are produced.

## Roadmap

- [ ] Verify cantilever results with CalculiX and publish the numbers
- [ ] Gmsh-based meshing from STEP files
- [ ] Load cases: static, cornering, braking, bump, rollover
- [ ] Orthotropic composite materials and laminate definitions
- [ ] Regulation-based load cases (roll cage requirements)
- [ ] Stress post-processing from `.frd`

## Material data disclaimer

Values in `materials/materials.yaml` are typical handbook numbers or placeholders. Verify against
your own datasheets and test data. This tool does not replace engineering judgement or physical testing.

## Contributing

Issues and PRs welcome, especially sourced material data, validation cases and regulation load cases.

## License

MIT
