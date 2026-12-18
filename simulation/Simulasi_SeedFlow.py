"""Contoh keputusan dua tenggat SeedFlow. Jalankan dengan Python 3.10+ tanpa dependensi.
Seluruh parameter hipotetis. Pengalokasian awal tidak boleh melihat hasil lot masuk.
"""
from dataclasses import dataclass
from statistics import median
from time import perf_counter_ns
import json

@dataclass(frozen=True)
class Kasus:
    stok: int = 100
    reservasi_luar: int = 20
    a: int = 80
    b: int = 60
    bobot_a: int = 3
    bobot_b: int = 2
    jaga_a: int = 0  # minimal dari stok bebas kini yang harus disisakan untuk A
    # (kemasan yang siap sebelum batas kirim A, bobot skenario persen)
    skenario: tuple = ((80,60),(40,25),(0,15))

    @property
    def bebas(self):
        return self.stok-self.reservasi_luar

    def cek(self):
        if not self.skenario or sum(p for q,p in self.skenario)!=100:
            raise ValueError('Bobot skenario harus berjumlah 100')
        if any(type(v)!=int or v<0 for v in (self.stok,self.reservasi_luar,self.a,self.b,self.jaga_a,self.bobot_a,self.bobot_b,*[x for s in self.skenario for x in s])):
            raise ValueError('Data kemasan atau bobot tidak sah')
        if self.jaga_a>min(self.bebas,self.a) or min(self.bobot_a,self.bobot_b)<1:
            raise ValueError('Eskalasi, batas keras tidak terpenuhi')

def prioritas(k):
    k.cek()
    return min(k.b,max(0,k.bebas-k.a))

def tenggat(k):
    k.cek()
    return min(k.b,k.bebas-k.jaga_a)

def nilai(k,x):
    # x diberikan kepada B hari ini. Sisa stok ditahan sampai tenggat A.
    if not 0<=x<=tenggat(k):
        raise ValueError('Alokasi melanggar batas')
    cabang=[]
    for q,p in k.skenario:
        a=min(k.a,k.bebas-x+q)
        ua,ub=k.a-a,k.b-x
        assert a+x<=k.bebas+q and a<=k.a and x<=k.b
        cabang.append(dict(q=q,p=p/100,a=a,b=x,kurang_a=ua,kurang_b=ub,
                            rugi=k.bobot_a*ua+k.bobot_b*ub))
    def rata(f):
        return round(sum(s['p']*f(s) for s in cabang),6)
    return dict(x=x,skor=rata(lambda s:s['rugi']),unit_kurang=rata(lambda s:s['kurang_a']+s['kurang_b']),
                risiko_a=rata(lambda s:s['kurang_a']>0),risiko_b=rata(lambda s:s['kurang_b']>0),
                risiko_total=rata(lambda s:s['rugi']>0),terburuk=max(s['rugi'] for s in cabang if s['p']>0),cabang=cabang)

def optimal(k):
    # Pencarian eksak satu variabel bilangan bulat. Seri dipecahkan dengan perubahan terkecil.
    awal=prioritas(k)
    return min(range(tenggat(k)+1), key=lambda x:(nilai(k,x)['skor'],abs(x-awal)))

def ukur(f,k,n=301):
    durasi=[]
    for _ in range(n):
        mulai=perf_counter_ns()
        f(k)
        durasi.append((perf_counter_ns()-mulai)/1e6)
    return {'n':n,'median_ms':round(median(durasi),6),'p95_ms':round(sorted(durasi)[int(0.95*n)],6)}

if __name__=='__main__':
    k=Kasus()
    assert [nilai(k,x)['skor'] for x in (0,40,60)]==[120,58,42]
    assert optimal(k)==60 and optimal(Kasus(jaga_a=40))==40
    assert optimal(Kasus(skenario=((0,100),)))==0
    try:
        optimal(Kasus(stok=10))
    except ValueError:
        pass
    else:
        raise AssertionError('Reservasi berlebih harus menghalangi rencana')
    kasus={'utama':k,'lindungi_40':Kasus(jaga_a=40),'tidak_masuk':Kasus(skenario=((0,100),)),
           'risiko_tinggi':Kasus(skenario=((80,20),(40,20),(0,60))),
           'menengah':Kasus(skenario=((80,25),(40,45),(0,30))),
           'cukup':Kasus(stok=160),'semua_terikat':Kasus(jaga_a=80)}
    hasil={}
    for nama,c in kasus.items():
        hasil[nama]={f.__name__:nilai(c,f(c)) for f in (prioritas,tenggat,optimal)}
    hasil['utama']['kompromi']=nilai(k,40)
    hasil['waktu_komputasi_lokal']={f.__name__:ukur(f,k) for f in (prioritas,tenggat,optimal)}
    print(json.dumps(hasil,indent=2))
