#!/bin/bash
# 重產分三段（12/20）。環境變數都在 gen/envXXXX.sh，全部必填。
#   第一段  bash gen/build.sh data   gen/envXXXX.sh   產資料＋事實清單 gen/facts_<RAW>.md
#   第二段  （LLM）讀事實清單與資料檔，照 fantasy-weekly-voice／broadcast 規則手寫本版文字：
#           text<MMDD>.json（戰況重點、轉播、今日、lede）、text_mv（四期間小標＋近 7 天說明）、text_adv、text_gm、text_inj、text_wk（換週：上週回顧重點、歷史分析說明、計算方式），
#           查時事梗、寫英文轉播（gen/bcast.py）、翻譯新句子（i18n extract → 翻譯 → merge）。不准打開上一版文字改寫。
#   第三段  bash gen/build.sh render gen/envXXXX.sh   套文字、產英文版、跑 verify（14 項）＋ selftest
set -euo pipefail
cd "$(dirname "$0")/.."; MODE=$1; source "$2"
if [ "$MODE" = data ]; then
  python3 gen/daycheck.py "data/raw/$RAW/dayraw.txt" >/dev/null || { python3 gen/daycheck.py "data/raw/$RAW/dayraw.txt"; exit 1; }
  python3 gen/live.py "$RAW"; python3 gen/cards.py; python3 gen/today.py
  python3 gen/injsrc.py >/dev/null; python3 gen/injuries.py; python3 gen/fatool_d.py "$READ_AT" "${MV_TODAY:8:2}"
  python3 gen/pldata.py; python3 gen/roster.py; python3 gen/weeks.py; python3 gen/mvtab.py >/dev/null
  python3 gen/advice.py >/dev/null; python3 gen/gm.py >/dev/null; python3 gen/fatool_adds.py
  python3 gen/power.py >/dev/null; python3 gen/history.py >/dev/null; python3 gen/gmhist.py >/dev/null; python3 gen/facts.py
  echo "第一段完成：接著寫本版文字（第二段），再跑 render"
elif [ "$MODE" = render ]; then
  for f in "$LIVE_TEXT" "gen/$MV_TEXT" "gen/$ADV_TEXT" "gen/$GM_TEXT" "gen/$INJ_TEXT" "gen/$WK_TEXT"; do [ -f "$f" ] || { echo "缺本版文字 $f"; exit 1; }; done
  python3 gen/patch_inj.py; python3 gen/patch_roster.py; python3 gen/patch_moves.py
  python3 gen/patch_advice.py; python3 gen/patch_gm.py; python3 gen/patch_weeks.py; python3 gen/patch_hist.py; python3 gen/patch_gmtrend.py
  python3 gen/cards.py; python3 gen/patch_live.py "$LIVE_TEXT" "$READ_AT"; python3 gen/power.py >/dev/null
  python3 gen/pldata.py --extra   # 12/29：頁面上出現的球員全部要有卡（文字都套完才掃得到）
  (cd i18n && python3 i18n.py apply en); python3 gen/en_fix.py
  HIST_LAST=7 python3 gen/history.py >/dev/null && python3 gen/history_check.py   # 新程式重算第 1–7 週要和舊版一致
  python3 gen/verify.py && python3 gen/selftest.py
else echo "用法：bash gen/build.sh data|render gen/envXXXX.sh"; exit 1; fi
