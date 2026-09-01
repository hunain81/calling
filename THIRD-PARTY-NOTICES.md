# Third-Party Notices

This product includes software developed by third parties. The notices below are
reproduced as required by the licences of the components concerned.

Retaining this file is a **condition of use**, not a courtesy. The BSD 2-Clause
licence requires that the copyright notice and disclaimer accompany
redistribution in source and binary form, including "in the documentation and/or
other materials provided with the distribution". Removing or altering these
notices would place this product outside the terms it is distributed under.

---

## ZEN Intelligence — Zansat Technologies Private Limited

Portions of this product are derived from the ZEN Intelligence voice AI platform.

```
BSD 2-Clause License

Copyright (c) 2025, Zansat Technologies Private Limited

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

"ZEN Intelligence" is a trademark of Zansat Technologies Private Limited. It is used in
this file solely to identify the origin of the code, as the licence requires.
No endorsement, affiliation or sponsorship is claimed or implied.

---

## Pipecat — Daily

The real-time media pipeline is built on Pipecat.

```
BSD 2-Clause License

Copyright (c) 2024–2026, Daily

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

---

## Other dependencies

The backend resolves 235 Python packages and the frontend a further set of npm
packages. Their licences are predominantly MIT, Apache-2.0 and BSD. Two carry
terms that need care:

| Component | Licence | Note |
|---|---|---|
| `num2words`, `soxr` | LGPL | Used unmodified, as dynamically imported libraries. Do not vendor or patch them. |
| `azure-cognitiveservices-speech` | Proprietary (Microsoft) | Only required when Azure Speech is selected. Microsoft's own terms apply to redistribution. |

Generate a complete, current bill of materials as part of the build rather than
maintaining that list by hand:

```bash
pip-licenses --format=markdown --with-urls > sbom-python.md
npx license-checker --production --markdown > sbom-node.md
```

Ship the result with each release. Enterprise procurement will ask for it, and
producing it on demand is far easier than reconstructing it later.
