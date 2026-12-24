mkdir -p son   # betikler klasöründe: bash video_yazili_hepsi.sh [pdf]
if [ "$1" = pdf ]; then for x in $T; do echo $x; done | xargs -P4 -I{} sh -c 'python3 video_yazili.py $(echo {} | tr _ " ") $PWD/son/{}.pdf --pdf | tail -1'
else for x in $T; do s=$(date +%s); python3 video_yazili.py ${x%_*} ${x#*_} $PWD/son/$x.mp4 | tail -1; echo $x $(( $(date +%s)-s )) sn; rm -rf son/$x.mp4_parca; done; echo HEPSI TAMAM; fi
