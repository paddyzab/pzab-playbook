# Testing Principles — The 4-Layer Testing Trophy (Template)

Adapt the commands below to match the repository's build system and platforms.

```text
                _________________________________________
               /  4. Real-Backend UI UAT & Explorations  \
               \_________________________________________/
                 \   3. Mock-Backed UI Wiring UAT       /
                  \____________________________________/
         __________|  2. Headless Protocol Flows      |__________
        |                                                        |
        |          1. Unit & Contract Tests (Most Logic)         |
        |________________________________________________________|
                     |  0. Static Checks & Privacy Gate  |
                     |___________________________________|
```

## Layer Commands

- **Layer 0 (Static & Privacy):** `<vet / lint / cross-compile / secret-scan command>`
- **Layer 1 (Unit & Contract):** `<offline unit tests with race detector & coverage gate>`
- **Layer 2 (Headless Protocol Flows):** `<end-to-end core + DB + API/CLI integration suite>`
- **Layer 3 (Mock UI Wiring UAT):** `<UI rendering / headless browser CDP sweep at desktop + compact viewports>`
- **Layer 4 (Real-Backend UI UAT):** `<isolated throwaway data-dir real-backend walkthrough>`

## Release Readiness Gate
A release candidate is ready only when Layers 0–3 pass with:
- Zero compiler warnings or race detector findings
- Zero API/FFI contract drift
- Zero JS/console/API errors and `0px` horizontal overflow at desktop and compact viewports
- Verified clean cross-compilation for every shipped target platform
