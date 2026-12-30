package sketch

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
	"testing"
)

// round returns x rounded to d digits after the point, as a string.
func round(x float64, d int) string { return fmt.Sprintf("%.*f", d, x) }

func TestOpeningStream(t *testing.T) {
	f := Freq(Items(Opening), 5)
	want := []int64{0, 9, 4, 3, 2, 2}
	for i := range want {
		if f[i] != want[i] {
			t.Fatalf("f = %v, want %v", f, want)
		}
	}
	for k, w := range []int64{5, 20, 114, 836, 6930} {
		if got := Moment(f, k).Int64(); got != w {
			t.Errorf("F_%d = %d, want %d", k, got, w)
		}
	}
	if MaxFreq(f) != 9 {
		t.Errorf("F_inf = %d, want 9", MaxFreq(f))
	}
	// Check of Section 6.1: each letter 4 times gives F_2 = 80.
	if got := Moment([]int64{0, 4, 4, 4, 4, 4}, 2).Int64(); got != 80 {
		t.Errorf("F_2 of the even stream = %d", got)
	}
}

func TestEntropyAndBall(t *testing.T) {
	if round(Entropy(0.25), 6) != "0.811278" || round(1-Entropy(0.25), 6) != "0.188722" {
		t.Errorf("H(1/4) = %.8f", Entropy(0.25))
	}
	// The ball bound V <= 2^(H(1/4) N) for r = floor(N/4), in integers: 2^(H(1/4) N) = 4^N / 3^(3N/4),
	// so the claim is V^4 3^(3N) <= 4^(4N).
	for N := 1; N <= 1000; N++ {
		V := Ball(N, N/4)
		lhs := new(big.Int).Mul(new(big.Int).Exp(V, big.NewInt(4), nil),
			new(big.Int).Exp(big.NewInt(3), big.NewInt(int64(3*N)), nil))
		rhs := new(big.Int).Exp(big.NewInt(4), big.NewInt(int64(4*N)), nil)
		if lhs.Cmp(rhs) > 0 {
			t.Fatalf("ball bound fails at N = %d", N)
		}
	}
	// Check of Section 6.2: N = 8 gives d = 3, r = 2, V = 37 and at least 7 words.
	if V := Ball(8, 2).Int64(); V != 37 || (256+V-1)/V != 7 {
		t.Errorf("V = %d", V)
	}
	// (5/4)/1.1 > 1.136, exactly.
	if big.NewRat(125, 110).Cmp(big.NewRat(1136, 1000)) <= 0 {
		t.Error("5/4 / 1.1 <= 1.136")
	}
}

// polyMod returns a mod m for polynomials over the field with two elements, as bit masks.
func polyMod(a, m uint64) uint64 {
	dm := 63 - leading(m)
	for a != 0 && 63-leading(a) >= dm {
		a ^= m << uint(63-leading(a)-dm)
	}
	return a
}

func leading(v uint64) int {
	n := 0
	for v&(1<<63) == 0 && n < 64 {
		v <<= 1
		n++
	}
	return n
}

func polyGCD(a, b uint64) uint64 {
	for b != 0 {
		a, b = b, polyMod(a, b)
	}
	return a
}

// TestIrreducible runs the test of Rabin: Mod of degree W is irreducible exactly when x^(2^W) = x mod Mod and
// gcd(x^(2^(W/r)) - x, Mod) = 1 for each prime r that divides W.
func TestIrreducible(t *testing.T) {
	for _, tc := range []struct {
		F      Field
		primes []uint
	}{{GF8, []uint{3}}, {GF16, []uint{2}}, {GF31, []uint{31}}} {
		F := tc.F
		if F.XPow2(F.W) != 2 {
			t.Errorf("degree %d: x^(2^W) != x", F.W)
		}
		for _, r := range tc.primes {
			if g := polyGCD(F.Mod, F.XPow2(F.W/r)^2); g != 1 {
				t.Errorf("degree %d: gcd with x^(2^%d) - x is %b", F.W, F.W/r, g)
			}
		}
	}
	// A reducible polynomial fails: x^4 + 1 = (x + 1)^4.
	F := Field{4, 0b10001}
	if polyGCD(F.Mod, F.XPow2(2)^2) == 1 && F.XPow2(4) == 2 {
		t.Error("x^4 + 1 passes the test")
	}
}

func signs(F Field, c []uint64) []int64 {
	s := make([]int64, 5)
	for i := range s {
		s[i] = F.Sign(c, uint64(i+1))
	}
	return s
}

func TestGF8Family(t *testing.T) {
	f := Freq(Items(Opening), 5)
	if fmt.Sprint(signs(GF8, []uint64{3, 5, 0, 0})) != "[1 1 -1 -1 1]" {
		t.Errorf("seed (3,5,0,0): %v", signs(GF8, []uint64{3, 5, 0, 0}))
	}
	if fmt.Sprint(signs(GF8, []uint64{1, 2, 3, 4})) != "[1 -1 -1 -1 -1]" {
		t.Errorf("seed (1,2,3,4): %v", signs(GF8, []uint64{1, 2, 3, 4}))
	}
	if AMS(GF8, []uint64{3, 5, 0, 0}, f) != 10 || AMS(GF8, []uint64{1, 2, 3, 4}, f) != -2 {
		t.Error("Z of the two seeds")
	}
	// Mean and variance of Z^2 over all 4096 seeds, and the exact share of seeds with |Z^2 - 114| > 57.
	var s2, s4 big.Int
	bad := 0
	// count[set][pattern] for the 4-element subsets of the 5 items.
	count := map[[4]int]map[int]int{}
	AllSeeds(GF8, func(c []uint64) {
		z := AMS(GF8, c, f)
		s2.Add(&s2, big.NewInt(z*z))
		s4.Add(&s4, big.NewInt(z*z*z*z))
		if math.Abs(float64(z*z)-114) > 57 {
			bad++
		}
		sg := signs(GF8, c)
		for skip := range 5 {
			var key [4]int
			pat, j := 0, 0
			for i := range 5 {
				if i == skip {
					continue
				}
				key[j] = i
				if sg[i] < 0 {
					pat |= 1 << j
				}
				j++
			}
			if count[key] == nil {
				count[key] = map[int]int{}
			}
			count[key][pat]++
		}
	})
	mean := new(big.Rat).SetFrac(&s2, big.NewInt(4096))
	m4 := new(big.Rat).SetFrac(&s4, big.NewInt(4096))
	v := new(big.Rat).Sub(m4, new(big.Rat).Mul(mean, mean))
	if mean.Cmp(big.NewRat(114, 1)) != 0 || v.Cmp(big.NewRat(12132, 1)) != 0 {
		t.Errorf("mean %v, variance %v", mean, v)
	}
	if 2*(114*114-6930) != 12132 {
		t.Error("2(F_2^2 - F_4)")
	}
	if bad != 2560 || round(float64(bad)/4096, 3) != "0.625" {
		t.Errorf("exact share %d/4096", bad)
	}
	for key, m := range count {
		if len(m) != 16 {
			t.Fatalf("set %v: %d patterns", key, len(m))
		}
		for pat, k := range m {
			if k != 256 {
				t.Fatalf("set %v, pattern %b: %d seeds", key, pat, k)
			}
		}
	}
}

func TestAMSTable(t *testing.T) {
	f := Freq(Items(Opening), 5)
	wantBad := map[int]string{1: "0.630", 4: "0.285", 16: "0.044", 64: "0.000"}
	wantCheb := map[int]string{1: "3.734", 4: "0.934", 16: "0.233", 64: "0.058"}
	for _, l := range []int{1, 4, 16, 64} {
		r := rand.New(rand.NewPCG(6, uint64(l)))
		bad := 0
		for range 1000 {
			sm := 0.0
			for range l {
				z := float64(AMS(GF8, RandSeed(GF8, r), f))
				sm += z * z
			}
			if math.Abs(sm/float64(l)-114) > 57 {
				bad++
			}
		}
		if got := round(float64(bad)/1000, 3); got != wantBad[l] {
			t.Errorf("l = %d: share %s, want %s", l, got, wantBad[l])
		}
		if got := round(12132/(float64(l)*57*57), 3); got != wantCheb[l] {
			t.Errorf("l = %d: Chebyshev %s, want %s", l, got, wantCheb[l])
		}
	}
}

func TestCountMinExample(t *testing.T) {
	h := []Universal{{2, 1, 7, 3}, {3, 2, 7, 3}}
	cm := NewCountMin(h)
	for _, x := range Items(Opening) {
		cm.Add(uint64(x), 1)
	}
	if fmt.Sprint(cm.C) != "[[12 2 6] [4 7 9]]" {
		t.Errorf("table %v", cm.C)
	}
	var est []int64
	for i := uint64(1); i <= 5; i++ {
		est = append(est, cm.Estimate(i))
	}
	if fmt.Sprint(est) != "[9 6 7 4 2]" {
		t.Errorf("estimates %v", est)
	}
	// The cells of c: row 1 cell 0 with a, row 2 cell 1 with b.
	if h[0].At(3) != 0 || h[0].At(1) != 0 || h[1].At(3) != 1 || h[1].At(2) != 1 {
		t.Error("cells of c")
	}
	// Sizes: e/0.1 gives 28 columns and ln 100 gives 5 rows; e/0.01 gives 272 and ln 1000 gives 7.
	if math.Ceil(math.E/0.1) != 28 || math.Ceil(math.Log(100)) != 5 || math.Ceil(math.E/0.01) != 272 ||
		math.Ceil(math.Log(1000)) != 7 {
		t.Error("sizes")
	}
}

func mgString(T map[int]int64) string {
	keys := []int{}
	for k := range T {
		keys = append(keys, k)
	}
	sort.Ints(keys)
	s := ""
	for _, k := range keys {
		s += fmt.Sprintf("%c:%d ", 'a'+k-1, T[k])
	}
	return s
}

func TestMisraGriesTrace(t *testing.T) {
	s := Items(Opening)
	want := []string{"a:1 ", "a:1 b:1 ", "a:2 b:1 ", "a:1 ", "a:2 ", "a:2 d:1 "}
	var decAt []int
	prev := 0
	for j := range s {
		T, dec := MisraGries(s[:j+1], 2)
		if j < len(want) && mgString(T) != want[j] {
			t.Errorf("after %d: %q, want %q", j+1, mgString(T), want[j])
		}
		if dec > prev {
			decAt = append(decAt, j+1)
			prev = dec
		}
	}
	if fmt.Sprint(decAt) != "[4 7 11 14 18]" {
		t.Errorf("decrements at %v", decAt)
	}
	T, dec := MisraGries(s, 2)
	if mgString(T) != "a:4 e:1 " || dec != 5 || 20-3*dec != 5 {
		t.Errorf("final %q, %d decrements", mgString(T), dec)
	}
	if c, k := BoyerMoore(s); c != 1 || k != 0 {
		t.Errorf("Boyer-Moore %d %d", c, k)
	}
	// Space at eps = 0.1: 9 pairs of 32 + 33 bits for n = 2^32 and N = 2^32.
	if 9*(32+33) != 585 {
		t.Error("585")
	}
}

// TestMisraGriesBound checks f_x - N/(k+1) <= estimate <= f_x and the sum of the counters on 1000 streams.
func TestMisraGriesBound(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 5))
	for run := range 1000 {
		n := 2 + r.IntN(12)
		N := r.IntN(300)
		k := 1 + r.IntN(6)
		s := make([]int, N)
		for j := range s {
			// a skewed law: the item min(u, v) for two uniform draws
			s[j] = 1 + min(r.IntN(n), r.IntN(n))
		}
		f := Freq(s, n)
		T, dec := MisraGries(s, k)
		if len(T) > k {
			t.Fatalf("run %d: %d counters", run, len(T))
		}
		sum := int64(0)
		for x := 1; x <= n; x++ {
			e := T[x]
			sum += e
			if e > f[x] || float64(e) < float64(f[x])-float64(N)/float64(k+1) {
				t.Fatalf("run %d: item %d has f %d and estimate %d", run, x, f[x], e)
			}
		}
		if sum != int64(N-(k+1)*dec) {
			t.Fatalf("run %d: sum %d, N %d, dec %d", run, sum, N, dec)
		}
	}
}

func TestKMVExample(t *testing.T) {
	var vals []float64
	items := []int{}
	for x := 1; x <= 40; x++ {
		vals = append(vals, Unit(SplitMix(6, uint64(x))))
		items = append(items, x)
	}
	sort.Float64s(vals)
	want := []string{"0.012", "0.034", "0.056", "0.121", "0.122", "0.143", "0.153", "0.199", "0.203", "0.205"}
	for j, w := range want {
		if round(vals[j], 3) != w {
			t.Errorf("value %d: %.4f, want %s", j+1, vals[j], w)
		}
	}
	if round(vals[7], 4) != "0.1988" || round(7/vals[7], 2) != "35.21" {
		t.Errorf("V_(8) = %.5f, estimate %.3f", vals[7], 7/vals[7])
	}
	// The streaming sketch gives the same report, also with repeated items.
	if KMV(items, 8, 6) != 7/vals[7] {
		t.Error("streaming KMV differs")
	}
	twice := append(append([]int{}, items...), items...)
	for i := len(twice) - 1; i > 0; i-- {
		twice[i], twice[i/2] = twice[i/2], twice[i]
	}
	if KMV(twice, 8, 6) != 7/vals[7] {
		t.Error("KMV changes with repeats")
	}
	if KMV(items[:5], 8, 6) != 5 {
		t.Error("fewer than k distinct items")
	}
	if 7/0.01 != 700 {
		t.Error("check answer")
	}
}

// TestKMVBeta checks the steps of the proof of prop:skch-kmv-mean exactly, for 1 <= k <= m <= 30.
func TestKMVBeta(t *testing.T) {
	for m := 1; m <= 30; m++ {
		for k := 1; k <= m; k++ {
			// cdf(x) = sum_{j=k}^m C(m,j) x^j (1-x)^(m-j) as a polynomial; its derivative must equal
			// m C(m-1,k-1) x^(k-1) (1-x)^(m-k).
			cdf := make([]*big.Int, m+1)
			for i := range cdf {
				cdf[i] = new(big.Int)
			}
			for j := k; j <= m; j++ {
				addTerm(cdf, new(big.Int).Binomial(int64(m), int64(j)), j, m-j)
			}
			der := make([]*big.Int, m)
			for i := range der {
				der[i] = new(big.Int).Mul(cdf[i+1], big.NewInt(int64(i+1)))
			}
			dens := make([]*big.Int, m)
			for i := range dens {
				dens[i] = new(big.Int)
			}
			coef := new(big.Int).Mul(big.NewInt(int64(m)), new(big.Int).Binomial(int64(m-1), int64(k-1)))
			addTerm(dens, coef, k-1, m-k)
			for i := range der {
				if der[i].Cmp(dens[i]) != 0 {
					t.Fatalf("m=%d k=%d: derivative differs at x^%d", m, k, i)
				}
			}
			// The density integrates to 1, and m C(m-1,k-1) = 1/B(k, m-k+1) = m!/((k-1)!(m-k)!).
			if integral(dens, 0).Cmp(big.NewRat(1, 1)) != 0 {
				t.Fatalf("m=%d k=%d: density does not integrate to 1", m, k)
			}
			fact := func(a int) *big.Int { return new(big.Int).MulRange(1, int64(max(a, 1))) }
			if new(big.Int).Mul(coef, new(big.Int).Mul(fact(k-1), fact(m-k))).Cmp(fact(m)) != 0 {
				t.Fatalf("m=%d k=%d: beta constant", m, k)
			}
			if k >= 2 {
				// E[1/V] = integral of density/x = m/(k-1).
				if integral(dens, 1).Cmp(big.NewRat(int64(m), int64(k-1))) != 0 {
					t.Fatalf("m=%d k=%d: E[1/V]", m, k)
				}
			}
			if k >= 3 {
				e2 := integral(dens, 2)
				want := big.NewRat(int64(m*(m-1)), int64((k-1)*(k-2)))
				if e2.Cmp(want) != 0 {
					t.Fatalf("m=%d k=%d: E[1/V^2]", m, k)
				}
				// Var((k-1)/V) = (k-1)^2 E[1/V^2] - m^2 = m(m-k+1)/(k-2) <= m^2/(k-2).
				v := new(big.Rat).Mul(big.NewRat(int64((k-1)*(k-1)), 1), e2)
				v.Sub(v, big.NewRat(int64(m*m), 1))
				if v.Cmp(big.NewRat(int64(m*(m-k+1)), int64(k-2))) != 0 ||
					v.Cmp(big.NewRat(int64(m*m), int64(k-2))) > 0 {
					t.Fatalf("m=%d k=%d: variance %v", m, k, v)
				}
				// The identity in the proof: (k-1)m(m-1)/(k-2) - m^2.
				w := new(big.Rat).Sub(big.NewRat(int64((k-1)*m*(m-1)), int64(k-2)), big.NewRat(int64(m*m), 1))
				if w.Cmp(v) != 0 {
					t.Fatalf("m=%d k=%d: identity", m, k)
				}
			}
		}
	}
	// Mean 1/3 and variance 2/63 of V_(2) for m = 5, and P(V_(2) <= 1/2) = 13/16.
	e := big.NewRat(2, 6)
	if e.Cmp(big.NewRat(1, 3)) != 0 || big.NewRat(2*4, 36*7).Cmp(big.NewRat(2, 63)) != 0 {
		t.Error("beta moments")
	}
	if big.NewRat(32-6, 32).Cmp(big.NewRat(13, 16)) != 0 {
		t.Error("13/16")
	}
	// The pairwise bound: (1 + eps)/(eps^2 k) + (1 - eps)/(eps^2 k) = 2/(eps^2 k), at most 1/4 at k = 8/eps^2.
	for _, eps := range []*big.Rat{big.NewRat(1, 10), big.NewRat(1, 4), big.NewRat(1, 2)} {
		e2 := new(big.Rat).Mul(eps, eps)
		k := new(big.Rat).Quo(big.NewRat(8, 1), e2)
		den := new(big.Rat).Mul(e2, k)
		a := new(big.Rat).Quo(new(big.Rat).Add(big.NewRat(1, 1), eps), den)
		b := new(big.Rat).Quo(new(big.Rat).Sub(big.NewRat(1, 1), eps), den)
		if new(big.Rat).Add(a, b).Cmp(big.NewRat(1, 4)) != 0 {
			t.Errorf("pairwise bound at eps %v", eps)
		}
	}
}

// addTerm adds c x^a (1-x)^b to the polynomial p.
func addTerm(p []*big.Int, c *big.Int, a, b int) {
	for i := 0; i <= b; i++ {
		t := new(big.Int).Mul(c, new(big.Int).Binomial(int64(b), int64(i)))
		if i%2 == 1 {
			t.Neg(t)
		}
		p[a+i].Add(p[a+i], t)
	}
}

// integral returns the integral over (0, 1) of p(x)/x^s; p must have no terms below x^s.
func integral(p []*big.Int, s int) *big.Rat {
	r := new(big.Rat)
	for i, c := range p {
		if c.Sign() == 0 {
			continue
		}
		if i < s {
			panic("pole")
		}
		r.Add(r, new(big.Rat).SetFrac(c, big.NewInt(int64(i-s+1))))
	}
	return r
}

func TestMorrisLaws(t *testing.T) {
	p := MorrisLaw(8)
	want := map[int]*big.Rat{
		0: big.NewRat(0, 1), 1: big.NewRat(1, 128), 2: big.NewRat(2059, 8192), 3: big.NewRat(137277, 262144),
		4: big.NewRat(832211, 4194304), 5: big.NewRat(614269, 33554432),
	}
	for x, w := range want {
		if p[x].Cmp(w) != 0 {
			t.Errorf("P(X_8 = %d) = %v, want %v", x, p[x], w)
		}
	}
	tail := new(big.Rat).Add(p[6], new(big.Rat).Add(p[7], p[8]))
	if tail.Cmp(big.NewRat(15211, 1<<25)) != 0 || tail.Cmp(big.NewRat(46, 100000)) >= 0 {
		t.Errorf("P(X_8 >= 6) = %v", tail)
	}
	two, four := big.NewRat(2, 1), big.NewRat(4, 1)
	if MomentPow(p, two, 1).Cmp(big.NewRat(9, 1)) != 0 || MomentPow(p, two, 2).Cmp(big.NewRat(109, 1)) != 0 {
		t.Error("moments for n = 8")
	}
	for n := 0; n <= 30; n++ {
		p := MorrisLaw(n)
		total := new(big.Rat)
		for _, v := range p {
			total.Add(total, v)
		}
		if total.Cmp(big.NewRat(1, 1)) != 0 {
			t.Fatalf("n = %d: total %v", n, total)
		}
		e2 := MomentPow(p, two, 1)
		e4 := MomentPow(p, four, 1)
		if e2.Cmp(big.NewRat(int64(n+1), 1)) != 0 || e4.Cmp(big.NewRat(int64(2+3*n*(n+1)), 2)) != 0 {
			t.Fatalf("n = %d: E 2^X = %v, E 4^X = %v", n, e2, e4)
		}
		v := new(big.Rat).Sub(e4, new(big.Rat).Mul(e2, e2))
		if v.Cmp(big.NewRat(int64(n*(n-1)), 2)) != 0 {
			t.Fatalf("n = %d: variance %v", n, v)
		}
		// The tail: P(X_n >= log2(n+1) + lambda) <= 2^-lambda for lambda = 1, ..., 10; X_n >= t with t the least integer
		// with 2^t >= 2^lambda (n+1).
		for lambda := 1; lambda <= 10; lambda++ {
			tt := 0
			for (1 << tt) < (1<<lambda)*(n+1) {
				tt++
			}
			s := new(big.Rat)
			for x := tt; x < len(p); x++ {
				s.Add(s, p[x])
			}
			if s.Cmp(big.NewRat(1, 1<<lambda)) > 0 {
				t.Fatalf("n = %d, lambda = %d: tail %v", n, lambda, s)
			}
		}
	}
	// Bits for n = 2^32 and lambda = 10: ceil(log2(log2(n+1) + lambda + 1)) = 6.
	b := math.Ceil(math.Log2(math.Log2(math.Pow(2, 32)+1) + 11))
	if b != 6 {
		t.Errorf("bits %v", b)
	}
	// The simulated step has the law of the exact step: 200000 steps from x = 3, seed (6, 7).
	r := rand.New(rand.NewPCG(6, 7))
	up := 0
	for range 200000 {
		if MorrisStep(3, r) == 4 {
			up++
		}
	}
	if math.Abs(float64(up)/200000-0.125) > 0.005 {
		t.Errorf("step rate %d", up)
	}
}

func TestSpace(t *testing.T) {
	// AMS at eps = 0.1, delta = 0.01, n = N = 2^32: g = 37, c = 1600, u = 32, 4u + 1 + 33 bits per copy.
	g := int(math.Ceil(8 * math.Log(100)))
	if g%2 == 0 {
		g++
	}
	if g != 37 || g*1600*(4*32+1+33) != 9590400 {
		t.Errorf("AMS %d", g*1600*(4*32+1+33))
	}
	// Count-Min: 5 rows of 28 counters of 33 bits and a pair (a, b) modulo a prime of 33 bits.
	if 5*(28*33+2*33) != 4950 {
		t.Error("Count-Min 4950")
	}
	if !big.NewInt(1<<32 + 15).ProbablyPrime(20) {
		t.Error("2^32 + 15 is not prime")
	}
	for q := int64(1<<32 + 1); q < 1<<32+15; q++ {
		if big.NewInt(q).ProbablyPrime(20) {
			t.Errorf("%d is prime", q)
		}
	}
	// Check of Section 6.3: eps = 0.2, delta = 0.05.
	if big.NewRat(16*25, 1).Cmp(new(big.Rat).Quo(big.NewRat(16, 1), big.NewRat(4, 100))) != 0 || round(8*math.Log(20), 2) != "23.97" {
		t.Error("check answer 6.3")
	}
}
