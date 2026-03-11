#!/usr/bin/env python3
"""hexview - Hex dump viewer. Zero deps."""
import sys
def hexdump(data,offset=0,width=16):
    for i in range(0,len(data),width):
        chunk=data[i:i+width]
        hexpart=' '.join(f'{b:02x}' for b in chunk)
        ascpart=''.join(chr(b) if 32<=b<127 else '.' for b in chunk)
        print(f'{offset+i:08x}  {hexpart:<{width*3}}  |{ascpart}|')
def main():
    if len(sys.argv)<2:print('Usage: hexview.py <file> [-n bytes]');sys.exit(1)
    n=int(sys.argv[sys.argv.index('-n')+1]) if '-n' in sys.argv else -1
    with open(sys.argv[1],'rb') as f:data=f.read(n) if n>0 else f.read()
    hexdump(data)
    print(f'
{len(data)} bytes')
if __name__=='__main__':main()
