"""Independent integer checks for the printed estimates in Erdős 848.
Python 3.10+, standard library. Keep the English TeX file alongside this program.
No third-party modules or network access are needed.
This checks the specified inequalities, not the Lean proof itself.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod, isqrt
from pathlib import Path
import re
from bisect import bisect_right

def check(condition, evidence):
    if not condition:
        raise ArithmeticError(evidence)

M = 5_000_000
rho = F(221926420176,12755647965025)
tau7 = F(263529083909042886517376461184337967,8573456796637692379906289787841000000)
tau19 = F(41495942097528637097197527,4018637606888075085721000000)
tau23 = F(64081802747648035629863,7596668444022826249000000)
T = 3_020_600

def primes_upto(n):
    a = bytearray(b"\1") * (n + 1)
    a[:2] = b"\0\0"
    for q in range(2,isqrt(n)+1):
        if a[q]:
            a[q*q::q] = bytes((n-q*q)//q+1)
    return [q for q,b in enumerate(a) if b]

primes = primes_upto(500_000)
Q = [q for q in primes if q not in (2,5)]

def rows(v):
    # A bound for pi(floor(N/55)) plus a fixed integer cost C.
    # Between consecutive primes, the smallest available space is at the left.
    rate = rho/(6 if v == 0 else 5)
    cap = [0]*(len(primes)+1)
    lo, hi = rate.numerator,rate.denominator
    terminal = 55*500_000
    future = rate-F(1256,1000*55*13)
    cap[-1] = int(terminal*future)
    for j in reversed(range(len(primes))):
        cap[j] = min(cap[j+1], lo*55*primes[j]//hi - j-1)
    def limit(n):
        if n >= terminal:
            return n*future.numerator//future.denominator
        j = bisect_right(primes,n//55)
        return min(lo*n//hi-j,cap[j])
    return limit

def mask(S):
    return sum(1 << i for i in S)

def allowed(m,coset):
    return m%5 in ((1,4),(2,3),(0,))[coset]
def screen():
    pure = [mask(i for i in range(1,677,2) if allowed(i,c)) for c in range(2)]
    mixed = [[mask(i for i in range(1,3026)
                   if (i-1)%(2**v)==0 and allowed(i,c)) for c in range(3)]
             for v in range(4)]
    check(max(a.bit_count() for a in pure)<=135,'parity')
    check(F(8*135,T) <= F(11264064,3125*M),'pure large supports')
    for v in range(4):
        h = 2**max(1,v)
        n = max(a.bit_count() for a in mixed[v])
        check(F(h*(n+1),T)+F(1256,1000*55*11) < rho/(6 if v==0 else 5),'large supports')
    check(prod(Q[:9])>T*2**9,'nine factors')
    limits = [rows(v) for v in range(4)]
    sq={}
    def qr(q):
        if q not in sq:
            residues = {j*j%q for j in range(1,q)}
            sq[q]=mask(i for i in range(1,3026) if i%q in residues)
        return sq[q]
    maxima = [F(0)]*4
    support_table = []
    for k in range(9):
        count = 0
        worst = [F(0)]*5
        def visit(start,left,P,bits):
            nonlocal count
            if left>0:
                j=start
                while P*Q[j]**(left+1)<T*2**k:
                    visit(j+1,left-1,P*Q[j],bits & qr(Q[j]))
                    j+=1
                return
            minprod=P*(Q[start] if k else 1)
            if minprod >= T*2**k: return
            count+=1
            n=max(M,minprod)
            s=max((a&bits).bit_count() for a in pure)
            val=F((8<<k)*s,n)
            check(val <= F(11264064,3125*M),(k,start,P,n,s,'pure'))
            worst[0]=max(worst[0],val)
            for v in range(4):
                n=max(M,minprod*2**v)
                if n>=T*2**k: continue
                s=max((a&bits).bit_count() for a in mixed[v])
                cost=(2**(max(1,v)+k))*(s+1)
                spare=limits[v](n)
                check(cost<=spare,(k,start,P,n,s,v,cost,spare))
                worst[v+1]=max(worst[v+1],F(cost,spare))
        visit(0,max(0,k-1),1,-1)
        support_table.append((k,count,worst[0]))
        maxima = [max(a,b) for a,b in zip(maxima,worst[1:])]
        print('support', k, count, *[str(x) for x in worst])
    check(maxima==[F(5440,5703),F(2752,8603),F(2944,8603),F(3840,8603)], 'mixed maxima')
    print('maxima across all lengths:', *maxima)
    return support_table,maxima

DATA = [
    (20, (25289550, 19671796, 16158563, 15806240, 12646194, 7027715, 6323839, 705249), (8622089, 10006474, 12915119, 10177869)),
    (40, (25288306, 19669629, 16128739, 15777662, 12644928, 7012150, 6323387, 704922), (9677836, 9973185, 10991872, 10396089)),
    (50, (25289177, 19670398, 16131931, 15780966, 12645934, 7011784, 6324212, 705254), (9350108, 9648325, 10405463, 9926965)),
    (70, (25289195, 19670557, 16133338, 15782486, 12646195, 7011939, 6324677, 705450), (8921868, 9135839, 9679089, 9335765)),
    (80, (25289763, 19670912, 16135253, 15784499, 12646399, 7011866, 6324905, 706127), (8771555, 8959044, 9511773, 9134226)),
    (100, (25291155, 19672482, 16141797, 15791002, 12648139, 7012439, 6326632, 707564), (8534837, 8684996, 9127671, 8825297)),
    (150, (25292702, 19673898, 16148259, 15797585, 12649812, 7013162, 6328282, 709139), (8175215, 8275070, 8569448, 8368371)),
    (200, (25590324, 20168539, 16872533, 16041224, 12795680, 7197027, 6399705, 722825), (9000000, 9000000, 9000000, 9000000)),
    (300, (25613263, 20082644, 16697367, 16048295, 12790938, 7163320, 6398197, 721318), (7700000, 7700000, 7700000, 7700000)),
    (500, (25676337, 20053210, 16548570, 16104173, 12792225, 7137947, 6404223, 727777), (6400000, 6400000, 6400000, 6400000)),
    (1000, (25805423, 20154575, 16623300, 16229817, 12806593, 7137733, 6419567, 743132), (5000000, 5000000, 5000000, 5000000)),
    (2000, (26884751, 23947557, 19475963, 18203668, 13760714, 8989887, 7362114, 1674470), (4354261, 4969143, 6198908, 4354261)),
    (2300, (26872271, 23576322, 19224313, 18071603, 13654517, 8764104, 7255917, 1568272), (4748865, 5283545, 6352906, 4748865)),
    (2800, (27135480, 23412443, 19202796, 18192449, 13562850, 8530074, 7164250, 1476605), (5358689, 5797891, 6676294, 5358689)),
    (4200, (27234987, 22857080, 18865723, 18073666, 13384283, 8133218, 6985683, 1298039), (5635470, 5928271, 6513873, 5635470)),
    (6000, (27018604, 23268839, 19140047, 18178056, 13504470, 8390840, 7105870, 1418226), (5766356, 5971317, 6381238, 5766356)),
    (12000, (26925425, 23252487, 19115407, 18106966, 13460034, 8166070, 7061434, 1373789), (5659495, 5761975, 5966936, 5659495)),
    (500000, (26005710, 20944421, 17208292, 16649746, 13003280, 7437057, 6604680, 917036), (8062340, 8062340, 8062340, 8062340)),
]
def independent_counts():
    U=10**14
    zsum=sum((U+p*p-1)//(p*p) for p in primes if p>47)+U//500000
    check(zsum<3887*U//10**6,'reciprocal-square upper bound')
    v=F(3887,10**6)
    for z,a in ((7,tau7),(19,tau19),(23,tau23)):
        check(a==v+sum(F(1,p*p) for p in primes if z<p<=47),('tau',z))
    a=100001*sum(F(1,p*p) for p in primes if 2<p<=47 and p!=5)+13
    check(a/M+v/25+F(59,10000)+F(11264064,3125*M)<F(1,100)-F(1,M),'pure sum')
    for u,f,g in [(612,F(17,1225),F(19601,49)),(228,F(19,3675),F(29203,147))]:
        check(F(u,1764*25)==f and F(u,1764)*(1765-u)==g,'end correction')
        check(all(min(j,u)-F(j*u,1764)<=g-25*f for j in range(1764)),'prefix')
    check(41*41+1==2*29**2 and 41%25 not in (7,18),'admissible')
    check(sum(any((41*x+1)%(p*p)==0 for p in (2,3,7)) for x in range(7,M+1,25))==69388,'example')
    check(69388-F(M*17,1225)==F(12,49),'excess')
    check(F(19,3675)+rho/5<F(17,1225)+rho/6 and F(29203,147)<F(19601,49),'even absorption')
    margin=F(1,50)-F(1,525)-F(17,1225)-tau7/25-rho/6-(1+F(19601,49))/M
    check(margin>0,'degree')
    print('cutoff 7 slack:',margin)
    L=20_000_000
    for P,A,e,d in [([2,3,7,11,13,17,19],F(1203917131975,1881679721922),63,6),
                    ([3,7,11,13,17,19],F(267544043986,313613286987),41,5)]:
        terms=[(-1)**j*F(1,prod(S)**2) for j in range(4) for S in combinations(P,j)]
        check(sum(terms)==A and len(terms)-1==e,'inclusion-exclusion')
        gap=A/25-(A+e)/L-tau19/25-rho/d-F(5569,250000)
        check(gap>0,'cutoff 19')
        print('cutoff 19 slack, denominator',d,':',gap)
    check(2*F(5569,250000)-F(1,25)-F(1,L)>F(45,10000),'defect')
    check(F(45,10000)-3*(F(1,20001)+F(1,L))>F(1,230)+F(2,L),'odd classes')
    u=F(492664032616705,10**17)+2*F(55,196)/25+2*(F(55,196)+F(69795,196))/M+rho/2+3*tau7/25+F(128,M)
    v=F(12644931,500000000)+4*F(5355507302216,165901428816123)/25+F(2428,10**7)+4*tau23/25+F(23691142,3*10**9)
    check(u<F(39932,10**6)<F(39995,10**6)<F(1,25)-F(7,25*M),'5M comparison')
    check(v<F(39945,10**6)<F(1,25)-F(7,25*10**7),'10M comparison')

def ten_cases():
    check([r[0] for r in DATA]==[20,40,50,70,80,100,150,200,300,500,1000,2000,2300,2800,4200,6000,12000,500000],'endpoints')
    z=10**9
    tables=[]
    for j,(l,(A,B,C,D,E,G,H,I),(r,s,t,o)) in enumerate(DATA):
        detail=[]
        L=l*10**6
        target=F(1,25)-F(7,25*L)
        charge=F(1,L)+F(1,20001)
        values=[]
        for i,(a,b,c,f) in enumerate([(A,0,r,8685),(B,0,r,12616),(A,0,s,8685),(C,1,s,12616),
            (D,2,t,8685),(D,2,t,12616),(E,3,o,19420),(G,3,o,20878),(H,3,o,26643),(I,3,o,29459)]):
            total=F(2*a+c+2000*f,2*z)+charge*b+3*(tau23 if i<6 else tau19)/25
            check(total<target,(l,i+1))
            values.append((z*(target-total))//1)
            detail.append((i+1,a,b,f,c,values[-1]))
            if (j,i)==(0,2):
                check(total==F(303791140850460908947114523,7596668444022826249000000000),'row 3 total')
                check(target-total==F(75490557093924693317991,7596668444022826249000000000),'row 3 slack')
        if j==0: check(values==[702129,2388883,9937,5159876,7938829,4007829,1455610,5616089,554965,3357555],'ten rows')
        check(min(values)==[9937,27832,189393,445619,533449,669082,872499,212412,839474,1426400,1997315,247050,420983,268312,103615,219721,289503,265858][j],(l,min(values)))
        print('block starting at',L,'minimum scaled, floored margin:',min(values))
        tables.append(detail)
    print('180 strict comparisons passed')
    return tables

def unbounded():
    L=500_000_000_000
    d=F(105272571449,10**12)
    e=1091427+12467221-16000000*d
    # The analytic estimate is per pivot, the appendix bound is for three.
    A=F(182,5)*120**2*F(841,840**4)+2*(d/120+max(F(),e/L))
    R=F(8062340,10**9)
    gap=R-3*A
    check(840**4<=L and gap==F(22802561627,64312500000000000000)>0, 'three-pivot root sum')
    print('R - 3A =',gap)
    P,u,w=1021020,92160,F(L+1,L)
    for i,(b,a,c,y) in enumerate(zip((1821,2892,2627,2295,3643,4590,3643,3643),
           (1,F(28,36),F(46,72),F(5,8),F(2,4),F(10,36),F(1,4),F(1,36)),(1,4,3,2,1,2,1,1),DATA[-1][1])):
        h=(b+1)**2//(8 if i>=4 else 1)+1
        W=F(u,P)*(F(1,b)+F(1,L))+(2+F(u*(P-u),P))/L
        v=F(46,25)*a*w*F(1391,100000)+F(138,25)*c*W+h*w*F(841,41*840**4)
        check(v<=F(y,10**9),('diagonal',i,v))
    print('unbounded constants passed')
    return gap

def check_manuscript(text, support, maxima, tables, gap):
    """Compare newly computed values with the actual English TeX displays."""
    pure=text.split(r'\label{lem:pure-global-high}')[1].split(r'\end{proof}',1)[0]
    values=re.findall(r'(\d+)\s*&\s*(\d+)\s*&\s*\$(\d+/\d+)\$',pure)
    observed=sorted((int(k),int(n),F(v)) for k,n,v in values)
    check(observed==support,('support table',observed))
    mixed=text.split(r'\label{eq:mixroots}')[1].split(r'\end{enumerate}',1)[1]
    shown=mixed.split(r'\[',1)[1].split(r'\]',1)[0]
    display=[F(int(a),int(b)) for a,b in re.findall(r'\\frac\{(\d+)\}\{(\d+)\}',shown)]
    check(display==maxima,('displayed mixed maximum',display,maxima))
    # The attaining example tests both the prefix rule and the floor at a jump.
    factors=[7,11,13,19]
    a=prod(factors)*23
    check(a==437437 and 8*a<=M,'support product')
    good=[j for j in range(1,3026,8) if all(pow(j,(p-1)//2,p)==1 for p in factors)]
    nums=[sum(allowed(m,c) for m in good) for c in range(3)]
    check(nums==[14,4,7] and rows(3)(M)==8603,'attaining example')
    for n,k in [(M,8604),(55*90911,8603)]:
        check((rho*n/5).__floor__()-bisect_right(primes,n//55)==k,('floor',n))
    check(F(256*(1+max(nums)),8603)==maxima[-1],'last maximum')
    tail=text.split(r'\label{thm:unbounded-high-tail}')[1].split(r'\end{proof}',1)[0]
    expression=r'R-3A=\frac{%d}{%d}>0'%(gap.numerator,gap.denominator)
    flat=''.join(tail.split())
    check(expression in flat and r'R&=\frac{8062340}{10^9}' in flat and
          r'A&=\frac{182}5\,120^2\frac{841}{840^4}+2\left(\fracd{120}+\max(0,e/L)\right)' in flat,
          'unbounded display: sum across three pivots')
    def matrix(body):
        return [tuple(map(int,t.split('&'))) for t in
                re.findall(r'(?m)^[ \t]*(\d+(?:[ \t]*&[ \t]*\d+)+)\\\\',body)]
    first=matrix(text.split(r'\label{tab:complete-ten}')[0].rsplit(r'\begin{tabular}',1)[1])
    check(first==tables[0],'Table 2')
    blocks=text.split(r'\appendix',1)[1].split(r'\begin{tabular}')[1:]
    check(len(blocks)==2,'Appendix A tables')
    a,b=[matrix(t.split(r'\end{tabular}',1)[0]) for t in blocks]
    check(a==[(l,*d) for l,d,r in DATA],'Appendix A diagonal entries')
    check(b==[(l,*r,min(u[-1] for u in tab)) for (l,d,r),tab in zip(DATA,tables)],
          'Appendix A root entries or margins')
    print('TeX displays agree: support counts, four maxima, triple sum, Table 2 and Appendix A.')

def main():
    manuscript=Path(__file__).resolve().with_name('erdos_848_kernel_checked_exact_extremal_bound.tex')
    text=manuscript.read_text(encoding='utf-8')
    independent_counts()
    support,maxima=screen()
    tables=ten_cases()
    gap=unbounded()
    check_manuscript(text,support,maxima,tables,gap)

if __name__ == '__main__':
    main()
