#!/bin/bash
# 一鍵重產（12/20）：bash gen/build.sh gen/envXXXX.sh
# 順序固定：live → cards → today → injuries → fatool → pldata → roster → mvtab/patch_moves → advice → gm → patch_live → power → i18n → verify
set -euo pipefail
cd "$(dirname "$0")/.."; source "$1"
python3 gen/live.py "$RAW"
python3 gen/cards.py; python3 gen/today.py
python3 gen/injuries.py; python3 gen/patch_inj.py
python3 gen/fatool_d.py "$READ_AT" "${MV_TODAY:8:2}"
python3 gen/pldata.py; python3 gen/roster.py; python3 gen/patch_roster.py
python3 gen/mvtab.py >/dev/null; python3 gen/patch_moves.py
python3 gen/advice.py >/dev/null; python3 gen/patch_advice.py
python3 gen/gm.py >/dev/null; python3 gen/patch_gm.py
python3 gen/patch_live.py "$LIVE_TEXT" "$READ_AT"
python3 gen/power.py >/dev/null
(cd i18n && python3 i18n.py apply en)
python3 gen/verify.py && python3 gen/selftest.py
