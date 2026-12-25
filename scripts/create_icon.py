#!/usr/bin/env python3
import struct,zlib
from pathlib import Path
n=512;rows=[]
for y in range(n):
 row=bytearray([0])
 for x in range(n):
  rgb=(12,17,27)
  if 34<=x<478 and 34<=y<478:rgb=(24,34,49)
  if 42<=x<470 and 42<=y<470 and (x<52 or x>=460 or y<52 or y>=460):rgb=(58,190,215)
  if 150<=x<362 and 150<=y<362:rgb=(42,76,101) if ((x//32+y//32)%2==0) else (30,56,78)
  if 214<=x<298 and 214<=y<298:rgb=(84,208,224)
  row.extend(rgb)
 rows.append(bytes(row))
def chunk(t,d):return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",n,n,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(b"".join(rows),9))+chunk(b"IEND",b"")
Path("sce_sys").mkdir(parents=True,exist_ok=True);Path("sce_sys/icon0.png").write_bytes(png)
print("Created sce_sys/icon0.png")
