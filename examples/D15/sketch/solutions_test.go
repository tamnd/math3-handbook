package sketch

import (
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
	"testing"
)

func TestSolutionMomentsSmall(t *testing.T) {
	f := Freq(Items("cabccacdcb"), 4)
	if Moment(f, 0).Int64() != 4 || Moment(f, 1).Int64() != 10 || Moment(f, 2).Int64() != 34 || MaxFreq(f) != 5 {
		t.Errorf("f = %v", f)
	}
	if 2*MaxFreq(f) > 10 {
		t.Error("a majority item exists")
	}
	// Check of Section 6.2: the updates (3, 2), (1, 5), (3, -1) give f = (5, 0, 1), F_0 = 2, F_2 = 26.
	g := []int64{0, 5, 0, 2 - 1}
	if Moment(g, 0).Int64() != 2 || Moment(g, 2).Int64() != 26 {
		t.Error("check 6.2")
	}
}

func TestSolutionMorrisSmall(t *testing.T) {
	p := MorrisLaw(3)
	if p[1].Cmp(big.NewRat(1, 4)) != 0 || p[2].Cmp(big.NewRat(5, 8)) != 0 || p[3].Cmp(big.NewRat(1, 8)) != 0 {
		t.Errorf("law of X_3: %v", p)
	}
	two := big.NewRat(2, 1)
	if MomentPow(MorrisLaw(2), two, 1).Cmp(big.NewRat(3, 1)) != 0 || MomentPow(p, two, 1).Cmp(big.NewRat(4, 1)) != 0 {
		t.Error("means")
	}
}

func TestSolutionThreeWise(t *testing.T) {
	// s_4 = s_1 s_2 s_3 with s_1, s_2, s_3 independent and uniform.
	var s2, s4 int
	triples := map[[3]int]map[[3]int64]int{}
	for m := range 8 {
		s := [4]int64{1, 1, 1, 1}
		for i := range 3 {
			if m>>i&1 == 1 {
				s[i] = -1
			}
		}
		s[3] = s[0] * s[1] * s[2]
		z := int(s[0] + s[1] + s[2] + s[3])
		s2 += z * z
		s4 += z * z * z * z
		for a := 0; a < 4; a++ {
			for b := a + 1; b < 4; b++ {
				for c := b + 1; c < 4; c++ {
					key := [3]int{a, b, c}
					if triples[key] == nil {
						triples[key] = map[[3]int64]int{}
					}
					triples[key][[3]int64{s[a], s[b], s[c]}]++
				}
			}
		}
	}
	if s2 != 4*8 || s4 != 64*8 || 64-16 != 48 {
		t.Errorf("E Z^2 = %d/8, E Z^4 = %d/8", s2, s4)
	}
	for key, m := range triples {
		if len(m) != 8 {
			t.Errorf("triple %v is not independent", key)
		}
	}
	if 4*6 != 24 || 2*16 != 32 {
		t.Error("constants")
	}
}

func TestSolutionInnerProduct(t *testing.T) {
	f := []int64{0, 9, 4, 3, 2, 2}
	g := []int64{0, 1, -2, 3, 5, -4}
	var dot, ff, gg, fg2 int64
	for i := 1; i <= 5; i++ {
		dot += f[i] * g[i]
		ff += f[i] * f[i]
		gg += g[i] * g[i]
		fg2 += f[i] * f[i] * g[i] * g[i]
	}
	var s1, s2 big.Int
	AllSeeds(GF8, func(c []uint64) {
		p := AMS(GF8, c, f) * AMS(GF8, c, g)
		s1.Add(&s1, big.NewInt(p))
		s2.Add(&s2, big.NewInt(p*p))
	})
	mean := new(big.Rat).SetFrac(&s1, big.NewInt(4096))
	m2 := new(big.Rat).SetFrac(&s2, big.NewInt(4096))
	v := new(big.Rat).Sub(m2, new(big.Rat).Mul(mean, mean))
	want := big.NewRat(ff*gg+dot*dot-2*fg2, 1)
	if mean.Cmp(big.NewRat(dot, 1)) != 0 || v.Cmp(want) != 0 {
		t.Errorf("mean %v (want %d), variance %v (want %v)", mean, dot, v, want)
	}
	if v.Cmp(big.NewRat(2*ff*gg, 1)) > 0 {
		t.Error("variance above 2 F_2(f) F_2(g)")
	}
}

func TestSolutionCopies(t *testing.T) {
	for _, tc := range []struct {
		delta    float64
		lnStr    string
		g, total int
	}{{0.01, "36.84", 37, 59200}, {1e-6, "110.52", 111, 177600}} {
		x := 8 * math.Log(1/tc.delta)
		g := int(math.Ceil(x))
		if g%2 == 0 {
			g++
		}
		if round(x, 2) != tc.lnStr || g != tc.g || g*1600 != tc.total {
			t.Errorf("delta %g: %s, g = %d", tc.delta, round(x, 2), g)
		}
	}
	// One mean: c >= 2/(eps^2 delta) is 20000 for delta = 0.01 and 2 10^8 for delta = 10^-6.
	eps2 := big.NewRat(1, 100)
	for _, tc := range []struct {
		delta *big.Rat
		want  int64
	}{{big.NewRat(1, 100), 20000}, {big.NewRat(1, 1000000), 200000000}} {
		c := new(big.Rat).Quo(big.NewRat(2, 1), new(big.Rat).Mul(eps2, tc.delta))
		if c.Cmp(big.NewRat(tc.want, 1)) != 0 {
			t.Errorf("one mean: %v", c)
		}
	}
}

func TestSolutionBase(t *testing.T) {
	for _, a := range []*big.Rat{big.NewRat(1, 2), big.NewRat(1, 4)} {
		b := new(big.Rat).Add(big.NewRat(1, 1), a)
		for n := 0; n <= 30; n++ {
			p := MorrisBaseLaw(n, a)
			e1 := MomentPow(p, b, 1)
			e2 := MomentPow(p, b, 2)
			nn := big.NewRat(int64(n), 1)
			if e1.Cmp(new(big.Rat).Add(big.NewRat(1, 1), new(big.Rat).Mul(a, nn))) != 0 {
				t.Fatalf("a = %v, n = %d: E b^X = %v", a, n, e1)
			}
			// Var((b^X - 1)/a) = a n (n - 1)/2.
			v := new(big.Rat).Sub(e2, new(big.Rat).Mul(e1, e1))
			v.Quo(v, new(big.Rat).Mul(a, a))
			want := new(big.Rat).Mul(a, big.NewRat(int64(n*(n-1)), 2))
			if v.Cmp(want) != 0 {
				t.Fatalf("a = %v, n = %d: variance %v, want %v", a, n, v, want)
			}
			// The closed form of E b^(2X): 1 + (2a + a^2)(n + a n (n-1)/2).
			k := new(big.Rat).Add(new(big.Rat).Mul(big.NewRat(2, 1), a), new(big.Rat).Mul(a, a))
			in := new(big.Rat).Add(nn, new(big.Rat).Mul(a, big.NewRat(int64(n*(n-1)), 2)))
			if e2.Cmp(new(big.Rat).Add(big.NewRat(1, 1), new(big.Rat).Mul(k, in))) != 0 {
				t.Fatalf("a = %v, n = %d: E b^(2X)", a, n)
			}
		}
	}
	// ln(1 + a) >= a/2 on (0, 1].
	for i := 1; i <= 1000; i++ {
		a := float64(i) / 1000
		if math.Log1p(a) < a/2 {
			t.Fatalf("ln(1 + %g) < %g", a, a/2)
		}
	}
}

func TestSolutionLeastHash(t *testing.T) {
	if round(1-math.Exp(-0.5), 4) != "0.3935" {
		t.Error("1 - e^(-1/2)")
	}
	for m := 1; m <= 1000; m++ {
		if 1-math.Pow(1-1/(2*float64(m)), float64(m)) < 1-math.Exp(-0.5)-1e-12 {
			t.Fatalf("m = %d", m)
		}
	}
}

func TestSolutionCVM(t *testing.T) {
	x := 1200 * math.Log2(8e8)
	if round(x, 1) != "35490.5" || math.Ceil(x) != 35491 {
		t.Errorf("T = %v", x)
	}
	if round(12/math.Ln2, 2) != "17.31" {
		t.Error("12/ln 2")
	}
	// (e/4)^(1/2) = e^((1 - ln 4)/2) and (1 - ln 4)/2 <= -0.193; 0.193 * 17.31 >= 3.3.
	if (1-math.Log(4))/2 > -0.193 || 0.193*17.31 < 3.3 {
		t.Error("Chernoff constants")
	}
	// 2x/(1 - x) <= 4x for x <= 1/2, and x <= delta/(8m) <= 1/2.
	for i := 1; i <= 500; i++ {
		x := float64(i) / 1000
		if 2*x/(1-x) > 4*x+1e-15 {
			t.Fatalf("x = %g", x)
		}
	}
	// delta/8 + delta/4 + delta/2 < delta.
	if big.NewRat(1, 8).Add(big.NewRat(1, 8), big.NewRat(3, 4)).Cmp(big.NewRat(1, 1)) >= 0 {
		t.Error("sum of failures")
	}
}

// TestZipfCompute makes the runs of exr:skch-zipf-compute and checks the numbers of its solution.
func TestZipfCompute(t *testing.T) {
	if testing.Short() {
		t.Skip("long run")
	}
	const n, N = 10000, 1000000
	s := Zipf(n, N, rand.New(rand.NewPCG(2026, 6)))
	f := Freq(s, n)
	F0 := Moment(f, 0).Int64()
	F2 := float64(Moment(f, 2).Int64())
	if F0 != 10000 || f[1] != 102716 || f[2] != 51059 || f[10] != 10175 || f[100] != 1016 {
		t.Errorf("F0 %d, f1 %d, f2 %d, f10 %d, f100 %d", F0, f[1], f[2], f[10], f[100])
	}
	if got := big.NewFloat(F2).Text('e', 5); got != "1.72594e+10" {
		t.Errorf("F2 = %s", got)
	}
	var amsErr, kmvErr []float64
	cmShare, cmMax := 0.0, 0.0
	for run := uint64(1); run <= 100; run++ {
		r := rand.New(rand.NewPCG(run, 6))
		y := AMSEstimate(GF16, f, 5, 64, r)
		amsErr = append(amsErr, math.Abs(y-F2)/F2)
		h := make([]Universal, 3)
		for j := range h {
			h[j] = RandUniversal(2147483647, 272, r)
		}
		cm := NewCountMin(h)
		for i := 1; i <= n; i++ {
			if f[i] > 0 {
				cm.Add(uint64(i), f[i])
			}
		}
		bad, mx := 0, 0.0
		for i := 1; i <= n; i++ {
			e := float64(cm.Estimate(uint64(i)) - f[i])
			if e < 0 {
				t.Fatal("Count-Min below the count")
			}
			if e > 0.01*N {
				bad++
			}
			mx = max(mx, e/N)
		}
		cmShare += float64(bad) / n
		cmMax = max(cmMax, mx)
		ests := make([]float64, 9)
		for j := range ests {
			ests[j] = KMV(s, 66, r.Uint64())
		}
		kmvErr = append(kmvErr, math.Abs(Median(ests)-float64(F0))/float64(F0))
	}
	sort.Float64s(amsErr)
	sort.Float64s(kmvErr)
	mean := func(v []float64) float64 {
		s := 0.0
		for _, x := range v {
			s += x
		}
		return s / float64(len(v))
	}
	got := []string{round(mean(amsErr), 4), round(amsErr[49], 4), round(amsErr[89], 4), round(amsErr[99], 4)}
	want := []string{"0.0603", "0.0549", "0.1189", "0.1966"}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("AMS statistic %d: %s, want %s", i, got[i], want[i])
		}
	}
	if round(cmShare/100, 5) != "0.00009" || round(cmMax, 4) != "0.0351" {
		t.Errorf("Count-Min share %.6f, max %.5f", cmShare/100, cmMax)
	}
	got = []string{round(mean(kmvErr), 4), round(kmvErr[49], 4), round(kmvErr[89], 4), round(kmvErr[99], 4)}
	want = []string{"0.0340", "0.0248", "0.0761", "0.1225"}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("KMV statistic %d: %s, want %s", i, got[i], want[i])
		}
	}
	if math.Ceil(math.E/0.01) != 272 || math.Ceil(4/(0.25*0.25))+2 != 66 || round(math.Exp(-3), 4) != "0.0498" {
		t.Error("parameters")
	}
}
