# bash uret.sh <sınıf>: Word + PDF
mkdir -p cikti/$1; rm -f cikti/$1/*; python3 yazili.py $1 cikti/$1 >/dev/null && cd cikti/$1 && timeout 100 soffice -env:UserInstallation=file:///tmp/claude-0/s/194809667855/scratchpad/lo$1 --headless --convert-to pdf *.docx >/dev/null 2>&1; ls | wc -l
