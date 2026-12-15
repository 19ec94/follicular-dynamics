# Follicular Dynamics

[![arXiv](https://shields.io)](https://doi.org/10.48550/arXiv.2609.32578)

This project studies ovarian follicle development in mammals in response to interactions between various hormones. The complex dynamics between hormones and their effects on follicular development are the central theme of this work.

This repository contains the source code for the simulations presented in the accompanying research paper:

> Christhuraj E, Iuliano C, Lange A (2026) *Structured population models for follicular development*. https://doi.org/10.48550/arXiv.2609.32578

## Overview

This work derives low-dimensional ordinary differential equation (ODE) reductions from physiologically structured population models (PSPMs) using perturbative moment closure. By projecting continuous follicle maturation onto zero- and first-order moments, the resulting models capture recruitment, dominance selection, and atresia while simulating follicle sizes and blood estradiol dynamics across a single follicular wave, validated against bovine data.

## Bridge between PDE and ODE Models

This repository contains simulations based on PDE models as well as their corresponding ODE models. The application is built using CMake, C++, and Python.

The source code for this project can be found under:

```bash
src/bridge-ode-pde
```
```bash
src/pcos
```
```bash
src/cow
```

## Requirements

- CMake
- C++ compiler (C++17 or later)
- Python

## How to Compile

From the project root, run:

```bash
mkdir build
cmake -S . -B build
cmake --build build
```

This will configure the project in the `build` directory and then compile the application.

## Run the Code

After building the project, run the desired simulation binary from the project root:

* **Bridge PDE-ODE simulations:**
  ```bash
  ./build/bin/bridge-pde-ode
  ```
* **PCOS simulations:**
  ```bash
  ./build/bin/pcos
  ```
* **Cow simulations:**
  ```bash
  ./build/bin/cow
  ```

## Citation

If you use this code in your research, please cite:

```bibtex
@misc{christhuraj2026follicular,
  title         = {Structured Population Models for Follicular Development},
  author        = {Edilbert Christhuraj and Claudio Iuliano and Alexander Lange},
  year          = {2026},
  eprint        = {2609.32578},
  archivePrefix = {arXiv},
  primaryClass  = {q-bio.QM},
  doi           = {10.48550/arXiv.2609.32578}
}
```

## Contact

| Name | Email |
| :--- | :--- |
| Dr. Edilbert Christhuraj | [edilbert.christhuraj@hs-anhalt.de](mailto:edilbert.christhuraj@hs-anhalt.de) |
| Prof. Alexander Lange | [alexander.lange@hs-anhalt.de](mailto:alexander.lange@hs-anhalt.de) |
| Dr. Claudio Iuliano | [claudio.iuliano@hs-anhalt.de](mailto:claudio.iuliano@hs-anhalt.de) |

## Acknowledgements

This work was supported by the European Regional Development Fund (ERDF) and the State of Saxony-Anhalt within the program *Sachsen-Anhalt WISSENSCHAFT – Forschung und Innovation* under project number `ZS/2024/01/183368`.
