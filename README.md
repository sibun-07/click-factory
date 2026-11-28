# Innodata AI Hackathon — Coding Task Factory (`pallets/click`)

## Overview
This task factory generates and validates five feature tasks built on **`pallets/click`** at tag/commit `8.2.1` (`fd183b2ced1cb5857784fe7fb22f4982f671f098`) using Harbor (`0.25.*`) on Windows PowerShell with Python 3.12 and Docker Desktop (WSL2).

## Generated Task Suite (`generated_tasks/`)
* `task_1_custom_param_type` — Custom `EvenIntParamType` parameter type in `click.types`
* `task_2_env_precedence_rule` — Environment variable precedence logic (`resolve_env_precedence`) in `click.core`
* `task_3_group_hook_state` — Group hook state management (`set_group_hook_state`) in `click.core`
* `task_4_output_formatter_flag` — Output formatter flag handling (`format_output_payload`) in `click.formatting`
* `task_5_option_conflict_rule` — Mutually exclusive option validation (`validate_mutually_exclusive`) in `click.core`

## Validation Results
* **Oracle Run (`out_oracle_all/2026-11-28__18-59-46`):** 5 trials, 0 exceptions, `Mean: 1.000` (`Reward 1.0`: Count 5)
* **No-Op Baseline (`out_nop_all`):** 5 trials, 0 exceptions, `Mean: 0.000` (`Reward 0.0`: Count 5)

## Key Fixes Applied During Verification
* Saved shell scripts (`solve.sh`, `test.sh`), patch files (`fix.patch`), and test files using **UTF-8 (no BOM)** and **Unix LF (`\n`)** line endings instead of Windows CRLF/UTF-16.
* Used single-quoted PowerShell here-strings (`@' ... '@`) so bash variables like `$PATCH_FILE` are preserved rather than expanded to empty strings.
* Replaced placeholder `assert False` checks in Task 3 and Task 4 with real unit tests targeting `set_group_hook_state` and `format_output_payload`.
* Started Docker Desktop (`dockerDesktopLinuxEngine`) on WSL2 so Harbor could execute container trials cleanly.
