from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from zipfile import ZipFile
from urllib.parse import urlsplit
from io import BytesIO
p=Path('/workspace/V2.2-PETG.zip')
files={'/'+p.name:(p.name,p.read_bytes())}
with ZipFile(BytesIO(files['/'+p.name][1])) as z:
 for n in z.namelist():
  if n.endswith('.3mf'):files['/'+n.split('_')[1]+'.3mf']=(n,z.read(n))
page="""<!doctype html><html lang="zh-CN"><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>下载步进梁遮蔽罩工程</title>
<style>*{box-sizing:border-box}body{background:#eff4f6;color:#142e40;font:16px/1.65 system-ui;margin:0;padding:7vh 16px}main{max-width:520px;margin:auto;border-radius:20px;background:white;padding:clamp(20px,5vw,38px)}h1{font-size:25px;margin:6px 0}b{color:#08736b}p,small{color:#526676}a{color:#075e60;text-underline-offset:4px}#zip,button{display:block;width:100%;text-align:center;background:#08736b;color:white;border-radius:10px;padding:12px;text-decoration:none;font:inherit;border:0;cursor:pointer}button{background:#e7f4f1;color:#085b56;margin-top:10px}hr{margin:24px 0;border:0;border-top:1px solid #dbe5eb}nav{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}small{display:block;margin-top:20px}</style>
<main><b>V2.2　/　PETG HF</b><h1>步进梁遮蔽罩工程包</h1><p>V2.2-PETG.zip · 895 KB · 共 7 个文件</p>
<a id=zip href="/V2.2-PETG.zip" download>下载完整 ZIP</a><button id=save>备用方式 · 另存到电脑</button><div id=info role=status></div>
<hr><p>也可单独下载打印工程</p><nav><a href="/P1S.3mf" download>P1S 工程</a><a href="/P2S.3mf" download>P2S 工程</a><a href="/H2D.3mf" download>H2D 工程</a></nav>
<hr><nav><a href="/V22-Bridge.html">查看遮缝片安装</a><a href="/V22-Bridge.zip" download>补件工程包</a></nav><nav><a href="/M03-logo.html">查看四角 M4 × 20 铭牌</a><a href="/M03-M4x20.zip" download>铭牌工程包</a></nav><small>请在本地电脑浏览器中操作。此版本使用 PETG HF，使用 PLA Basic 需更换材料配置并重新切片。打印前请先确认四角安装孔位。</small></main>
<script>
document.querySelector('button').onclick=async()=>{let t=document.getElementById('info'),n='V2.2-PETG.zip';try{
let h=window.showSaveFilePicker?await window.showSaveFilePicker({suggestedName:n}):null;
let r=await fetch('/'+n),blob=await r.blob();if(!r.ok||blob.size!==916147)throw Error('size');
if(h){let w=await h.createWritable();await w.write(blob);await w.close();t.textContent='文件已保存。'}else{let a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=n;document.body.append(a);a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000);t.textContent='已请求下载，请查看浏览器下载记录。'}
}catch(e){t.textContent=e.name=='AbortError'?'已取消。':'请在本地 Chrome 或 Edge 新标签页打开本页后重试。'}}</script></html>""".encode()
class Handler(BaseHTTPRequestHandler):
 def log_message(self, fmt, *args): pass
 def do_HEAD(self):self.do_GET()
 def do_GET(self):
  path=urlsplit(self.path).path
  if path=='/': name=None;data=page
  elif path in ('/M03-logo.html', '/V22-Bridge.html', '/M03-M4x20.zip', '/V22-Bridge.zip'):
   src=Path('/workspace')/path[1:]
   if not src.is_file():return self.send_error(404)
   name=src.name if src.suffix=='.zip' else None
   data=src.read_bytes()
  elif path in files:name,data=files[path]
  else:return self.send_error(404)
  self.send_response(200)
  self.send_header('Content-Type',('application/zip' if name.endswith('.zip') else 'application/octet-stream') if name else 'text/html; charset=utf-8')
  if name:self.send_header('Content-Disposition','attachment; filename="'+name+'"')
  self.send_header('Cache-Control','private, no-store')
  self.send_header('Content-Length',str(len(data)));self.end_headers()
  if self.command=='GET':self.wfile.write(data)
ThreadingHTTPServer(('0.0.0.0',3000),Handler).serve_forever()
