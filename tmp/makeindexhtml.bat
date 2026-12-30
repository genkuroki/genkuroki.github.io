@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

set F=index.html
if exist "%F%" del "%F%"

echo ^<!DOCTYPE html^> > "%F%"
echo ^<html lang="ja"^> >> "%F%"
echo ^<head^> >> "%F%"
echo ^<meta charset="UTF-8"^> >> "%F%"
rem echo ^<title^>生成AIで作ったノート群^</title^> >> "%F%"
echo ^<title^>genkuroki.github.io/tmp^</title^> >> "%F%"
echo ^<link rel=^"stylesheet^" type=^"text/css^" href=^"../default.css^"^> >> "%F%"
echo ^</head^> >> "%F%"
echo ^<body^> >> "%F%"
rem echo ^<h1^>生成AIで作ったファイル群^</h1^> >> "%F%"
rem echo ^<p^>内容の正しさは保証されません。試行錯誤の途中のひどい内容のノートも結構あります。^</p^> >> "%F%"
echo ^<ul^> >> "%F%"

dir /A:-D /B /O:-D | nkf -w > list.txt
for /F "delims=" %%A in (list.txt) do (
    set N=%%A
    if not "!N!"=="run.bat" if not "!N!"=="list.txt" if not "!N!"=="%F%" (
       echo ^<li^>^<a href=^"!N!^"^>!N!^</a^> >> "%F%"
    )
)

echo ^</ul^> >> "%F%"
echo ^</body^> >> "%F%"
echo ^</html^> >> "%F%"

if exist list.txt del list.txt
pause
