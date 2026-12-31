#!/usr/bin/env python3
"""Trộn thử một chỗ nối: bài cũ -> drone, riser, hit -> bài mới."""
import argparse, subprocess, wave
import numpy as np

SR = 44100
db = lambda x: 10 ** (x / 20)

def doc(p):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, '<f4').reshape(-1, 2).astype('f8')

def chinh_dinh(y, dbfs):
    return y * db(dbfs) / max(abs(y).max(), 1e-9)

def vuot(y, vao=0.0, ra=0.0):
    y = y.copy()
    a, b = min(int(vao * SR), len(y)), min(int(ra * SR), len(y))
    if a: y[:a] *= np.linspace(0, 1, a)[:, None]
    if b: y[-b:] *= np.linspace(1, 0, b)[:, None]
    return y

def dat(nen, y, t):
    """Đặt y vào nền tại giây t (t âm hoặc quá đuôi thì cắt bớt)."""
    i = int(round(t * SR))
    if i < 0: y, i = y[-i:], 0
    n = min(len(y), len(nen) - i)
    if n > 0: nen[i:i + n] += y[:n]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ('cu', 'moi', 'drone', 'riser', 'hit'):
        p.add_argument('--' + k, required=True)
    p.add_argument('--ra', type=float, required=True, help='giây cú kết bài cũ')
    p.add_argument('--vao', type=float, required=True, help='giây phách 1 bài mới')
    p.add_argument('--hut', type=float, default=0.15, help='khoảng hụt trước điểm nối')
    p.add_argument('--lenngam', type=float, default=1.2)
    p.add_argument('--truoc', type=float, default=8.0)
    p.add_argument('--sau', type=float, default=8.0)
    p.add_argument('-o', default='thu.wav')
    a = p.parse_args()

    T = a.truoc                       # điểm nối trên bản nghe thử
    nen = np.zeros((int((T + a.sau) * SR), 2))
    cu, moi = doc(a.cu), doc(a.moi)

    # Bài cũ: tới cú kết, giữ đuôi ngân thêm 1,5 giây rồi tắt dần
    ket = T - a.lenngam - 1.0
    s = max(0.0, a.ra - ket)
    dat(nen, vuot(cu[int(s * SR):int((a.ra + 1.5) * SR)], ra=1.5), ket - (a.ra - s))

    # Bài mới: lẻn vào ngầm trước điểm nối, bung đủ mức đúng điểm nối
    s = max(0.0, a.vao - a.lenngam)
    m = moi[int(s * SR):int((a.vao + a.sau) * SR)].copy()
    k = min(int((a.vao - s) * SR), len(m))
    m[:k] *= np.linspace(0, db(-12), k)[:, None]
    dat(nen, m, T - (a.vao - s))

    # Lớp tonal. Riser: đặt sao cho ĐỈNH đo được rơi ngay trước khoảng hụt
    r = chinh_dinh(doc(a.riser), -8)
    n = int(0.05 * SR)
    muc = [np.sqrt((r[i:i + n] ** 2).mean()) for i in range(0, len(r), n)]
    dinh = min(len(r), (int(np.argmax(muc)) + 1) * n)
    tonal = np.zeros_like(nen)
    dat(tonal, vuot(r[:dinh], ra=0.02), T - a.hut - dinh / SR)
    dat(tonal, chinh_dinh(doc(a.hit), -6), T)
    dat(tonal, vuot(chinh_dinh(doc(a.drone), -18)[:int(9 * SR)], vao=1.5, ra=2.5), T - 5)
    tonal *= min(1.0, db(-5) / max(abs(tonal).max(), 1e-9))   # cả lớp đỉnh dưới -5 dBFS

    ra = nen + tonal
    ra *= min(1.0, db(-1) / max(abs(ra).max(), 1e-9))
    with wave.open(a.o, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((ra * 32767).astype('<i2').tobytes())
    print(f'{a.o}: điểm nối ở giây {T:.2f}')

if __name__ == '__main__':
    main()
