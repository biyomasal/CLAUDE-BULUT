param($d,$g)
$app=New-Object -ComObject PowerPoint.Application
try{ foreach($n in $g.Split(',')){ $o="$d\r$n"; if(!(Test-Path $o)){ New-Item -ItemType Directory $o|Out-Null }
 $p=$app.Presentations.Open("$d\s$n.pptx",-1,0,0); $p.Export($o,'PNG',1000,563); "$n $($p.Slides.Count)"; $p.Close() } } finally { if($app.Presentations.Count -eq 0){$app.Quit()} }
