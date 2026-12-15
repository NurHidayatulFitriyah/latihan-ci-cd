
# Automasi CI/CD Python

## Identitas

- Nama: Nur Hidayatul Fitriyah
- NIM: E41250360
- Mata Kuliah: Standarisasi Coding
- Pertemuan: 12

## Deskripsi

Project penerapan automasi CI/CD menggunakan Python,
Ruff, Black, Pytest, Pre-commit, dan GitHub Actions.

## Fitur

- Fungsi penjumlahan.
- Fungsi pengurangan.
- Automated linting.
- Automated formatting check.
- Unit testing.
- Coverage quality gate.
- Branch protection.

## Instalasi

```bash
python -m venv venv
```

Aktifkan virtual environment pada Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies dan pre-commit:

```bash
pip install -r requirements.txt
pre-commit install
```

## Menjalankan Pemeriksaan Lokal

```bash
ruff check .
black --check .
pytest --cov=main --cov-fail-under=80
```

## Pipeline CI

Pipeline GitHub Actions menjalankan:

1. Checkout repository.
2. Setup Python 3.11.
3. Install dependencies.
4. Lint menggunakan Ruff.
5. Format check menggunakan Black.
6. Unit testing menggunakan Pytest.
7. Pemeriksaan minimum coverage.

## Quality Gate

Minimum code coverage: 80%.

Pull request hanya dapat di-merge apabila seluruh
required status check berhasil.

## Branch Protection

Branch main dilindungi menggunakan:

- Require pull request before merging.
- Require status checks to pass.
- Require branches to be up to date.
- Do not allow bypassing the above settings.

## Repository

https://github.com/NurHidayatulFitriyah/latihan-ci-cd
