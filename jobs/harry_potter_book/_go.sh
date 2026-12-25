J=jobs/harry_potter_book
time python make_short.py render $J > $J/render.log 2>&1; tail -40 $J/render.log
python tools/verify_sync.py $J > $J/vs.log 2>&1 &
python tools/lipsync_check.py $J > $J/ls.log 2>&1 &
python tools/framing_sheet.py $J > $J/fs.log 2>&1 &
python tools/frame_sheet.py harry_potter_book $J/qa_frames.jpg > $J/fr.log 2>&1 &
wait; tail -12 $J/vs.log; grep -v OK $J/ls.log; ls $J/qa_*
