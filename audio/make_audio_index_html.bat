@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

set F=index.html
if exist "%F%" del "%F%"

echo ^<!DOCTYPE html^> > "%F%"
echo ^<html lang="ja"^> >> "%F%"
echo ^<head^> >> "%F%"
echo ^<meta charset="UTF-8"^> >> "%F%"
echo ^<title^>生成AIで作ったノート群^</title^> >> "%F%"
echo ^<link rel=^"stylesheet^" type=^"text/css^" href=^"../default.css^"^> >> "%F%"
echo ^</head^> >> "%F%"
echo ^<body^> >> "%F%"
echo ^<h1^>音声解説集^</h1^> >> "%F%"
echo ^<p^>特定の番号のm4aファイル達をまとめてダウンロードしたい人は、zipファイルをダウンロードして下さい。。^</p^> >> "%F%"
echo ^<p^>m4aファイルのタグにソースの情報があります。^</p^> >> "%F%"
echo ^<ul^> >> "%F%"

rem dir /A:-D /B /O:-N | nkf -w > ___list.txt
dir /A:-D /B /O:N | nkf -w > ___list.txt
for /F "delims=" %%A in (___list.txt) do (
    set N=%%A
    if not "!N!"=="run.bat" if not "!N!"=="___list.txt" if not "!N!"=="%F%" (
       echo ^<li^>^<a href=^"!N!^"^>!N!^</a^> >> "%F%"
    )
)

echo ^</ul^> >> "%F%"
echo ^</body^> >> "%F%"
echo ^</html^> >> "%F%"

if exist ___list.txt del ___list.txt
pause
