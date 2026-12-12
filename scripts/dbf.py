# Minimal dBase III reader for the Natural Earth DBF (UTF-8, per the .cpg). No dependencies.
import struct

def read_dbf(path):
    with open(path, 'rb') as f:
        n, header_len, rec_len = struct.unpack('<xxxxIHH20x', f.read(32))
        fields = []
        while True:
            b = f.read(32)
            if b[0] == 0x0D:
                break
            fields.append((b[:11].split(b'\0')[0].decode('ascii'), chr(b[11]), b[16], b[17]))
        f.seek(header_len)
        rows = []
        for _ in range(n):
            rec = f.read(rec_len)
            if rec[0:1] == b'*':
                continue
            pos, row = 1, {}
            for name, typ, ln, dec in fields:
                raw = rec[pos:pos + ln].decode('utf-8').strip()
                pos += ln
                row[name] = raw
            rows.append(row)
    return fields, rows
