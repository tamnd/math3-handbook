package learn

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func f64(r *big.Rat) float64 { x, _ := r.Float64(); return x }

// allFunctions returns the tables of all Boolean functions on n bits.
func allFunctions(n int) [][]int64 {
	var out [][]int64
	for code := 0; code < 1<<(1<<n); code++ {
		v := make([]int64, 1<<n)
		for x := range v {
			v[x] = 1
			if code>>x&1 == 1 {
				v[x] = -1
			}
		}
		out = append(out, v)
	}
	return out
}

func TestBLRExamples(t *testing.T) {
	maj := walsh.Values(3, walsh.Majority(3))
	and := walsh.Values(2, walsh.And(2))
	for name, v := range map[string][]int64{"Maj3": maj, "AND2": and} {
		c := walsh.Coefficients(v)
		if a := BLRAcceptance(v); a.Cmp(rat(5, 8)) != 0 || Half(CubeSum(c)).Cmp(a) != 0 {
			t.Errorf("%s: acceptance %v, formula %v, want 5/8", name, a, Half(CubeSum(c)))
		}
	}
	d, _ := ParityDistance(walsh.Coefficients(maj))
	if d.Cmp(rat(1, 4)) != 0 {
		t.Errorf("distance of Maj3 to parities %v, want 1/4", d)
	}
}

// TestBLRAll checks the formula of the acceptance, the bound Pr[reject] >= dist, and the bound 3e - 6e^2 of the
// exercise, for every function on at most 3 bits.
func TestBLRAll(t *testing.T) {
	for n := 1; n <= 3; n++ {
		for _, v := range allFunctions(n) {
			c := walsh.Coefficients(v)
			a := BLRAcceptance(v)
			if a.Cmp(Half(CubeSum(c))) != 0 {
				t.Fatalf("formula fails for %v", v)
			}
			rej := new(big.Rat).Sub(rat(1, 1), a)
			d, _ := ParityDistance(c)
			if rej.Cmp(d) < 0 {
				t.Errorf("reject %v < dist %v for %v", rej, d, v)
			}
			low := new(big.Rat).Sub(new(big.Rat).Mul(rat(3, 1), d), new(big.Rat).Mul(rat(6, 1), new(big.Rat).Mul(d, d)))
			if rej.Cmp(low) < 0 {
				t.Errorf("reject %v < 3d - 6d^2 = %v for %v", rej, low, v)
			}
		}
	}
}

// TestLeanTwoBits checks 8 A = 64 + sum c_S^3 on 2 bits, where A is the number of accepted pairs and
// c_S = sum_x f(x) chi_S(x).
func TestLeanTwoBits(t *testing.T) {
	for _, v := range allFunctions(2) {
		var acc, cube int64
		for x := range v {
			for y := range v {
				if v[x]*v[y]*v[x^y] == 1 {
					acc++
				}
			}
		}
		w := append([]int64(nil), v...)
		walsh.Transform(w)
		for _, c := range w {
			cube += c * c * c
		}
		if 8*acc != 64+cube {
			t.Errorf("8A = %d, 64 + sum c^3 = %d for %v", 8*acc, 64+cube, v)
		}
	}
}

// TestRandomFunction counts the 4-tuples (x, y, x', y') where every point of x, y, xy, x', y', x'y' appears an even
// number of times; the exercise finds the count 15 * 4^n - 30 * 2^n + 16.
func TestRandomFunction(t *testing.T) {
	for n := 1; n <= 5; n++ {
		N := 1 << n
		var cnt int64
		odd := func(a, b int) [3]int { return [3]int{a, b, a ^ b} }
		for x := 0; x < N; x++ {
			for y := 0; y < N; y++ {
				p := odd(x, y)
				for x2 := 0; x2 < N; x2++ {
					for y2 := 0; y2 < N; y2++ {
						q := odd(x2, y2)
						m := map[int]int{}
						for _, u := range p {
							m[u]++
						}
						for _, u := range q {
							m[u]++
						}
						ok := true
						for _, k := range m {
							if k%2 == 1 {
								ok = false
							}
						}
						if ok {
							cnt++
						}
					}
				}
			}
		}
		if want := 15*int64(N)*int64(N) - 30*int64(N) + 16; cnt != want {
			t.Errorf("n = %d: count %d, want 15 4^n - 30 2^n + 16 = %d", n, cnt, want)
		}
		t.Logf("n = %d: even 4-tuples %d, 4^n = %d, ratio %.3f", n, cnt, N*N, float64(cnt)/float64(N*N))
	}
}

// TestBLRSampled runs the BLR test on 20 bits. The function is chi_{1..10} with each value changed with
// probability 0.05, from a fixed seed. The exact acceptance comes from the transform in float64; the sampled one
// comes from 100000 pairs. By Hoeffding the two differ by more than 0.01 with probability at most 2 e^{-20}.
func TestBLRSampled(t *testing.T) {
	n := 20
	N := 1 << n
	rng := rand.New(rand.NewPCG(20, 5))
	v := walsh.Values(n, func(x int) int64 { return walsh.Chi(1023, x) })
	errs := 0
	for x := range v {
		if rng.Float64() < 0.05 {
			v[x] = -v[x]
			errs++
		}
	}
	w := append([]int64(nil), v...)
	walsh.Transform(w)
	var cube, best float64
	for _, c := range w {
		a := float64(c) / float64(N)
		cube += a * a * a
		best = math.Max(best, math.Abs(a))
	}
	exact := 0.5 + 0.5*cube
	acc, pairs := 0, 100000
	for k := 0; k < pairs; k++ {
		x, y := rng.IntN(N), rng.IntN(N)
		if v[x]*v[y]*v[x^y] == 1 {
			acc++
		}
	}
	sampled := float64(acc) / float64(pairs)
	eta := float64(errs) / float64(N)
	dist := (1 - float64(w[1023])/float64(N)) / 2
	t.Logf("n = 20: errors %d (eta = %.4f), dist to chi = %.4f, largest |coef| %.4f, exact acceptance %.4f, sampled %.4f",
		errs, eta, dist, best, exact, sampled)
	if math.Abs(exact-sampled) > 0.01 {
		t.Errorf("sampled acceptance %v far from exact %v", sampled, exact)
	}
	if rej := 1 - exact; rej < 3*dist-6*dist*dist || rej < (1-best)/2 {
		t.Errorf("rejection %v below the bounds", rej)
	}
}

func TestSelfCorrection(t *testing.T) {
	n, s := 5, 3 // f = chi_{1,2} with four errors
	errs := []int{0, 7, 12, 25}
	v := walsh.Values(n, func(x int) int64 { return walsh.Chi(s, x) })
	for _, e := range errs {
		v[e] = -v[e]
	}
	c := walsh.Coefficients(v)
	if c[s].Cmp(rat(3, 4)) != 0 {
		t.Errorf("hat f({1,2}) = %v, want 3/4", c[s])
	}
	min := rat(1, 1)
	for x := range v {
		p := CorrectionProbability(v, s, x)
		if p.Cmp(rat(3, 4)) < 0 {
			t.Errorf("x = %d: %v < 3/4", x, p)
		}
		if p.Cmp(min) < 0 {
			min = p
		}
	}
	for _, e := range errs {
		t.Logf("error point %05b: one vote right with probability %v", e, CorrectionProbability(v, s, e))
	}
	t.Logf("smallest probability over all x: %v", min)
	// The bound 1 - 2 delta holds for every function, every set and every point; we check random tables.
	rng := rand.New(rand.NewPCG(5, 3))
	for trial := 0; trial < 50; trial++ {
		w := make([]int64, 1<<6)
		for x := range w {
			w[x] = 1 - 2*int64(rng.IntN(2))
		}
		cw := walsh.Coefficients(w)
		for set := range w {
			delta := new(big.Rat).Mul(new(big.Rat).Sub(rat(1, 1), cw[set]), rat(1, 2))
			bound := new(big.Rat).Sub(rat(1, 1), new(big.Rat).Mul(rat(2, 1), delta))
			for x := range w {
				if CorrectionProbability(w, set, x).Cmp(bound) < 0 {
					t.Fatalf("self-correction bound fails")
				}
			}
		}
	}
	// Votes needed: the error of a majority of k votes is at most exp(-2k(1/2 - 2 delta)^2).
	t.Logf("delta = 1/8, eta = 0.01: k >= 8 ln 100 = %.2f", 8*math.Log(100))
}

func TestDictatorTable(t *testing.T) {
	third := rat(-1, 3)
	type row struct {
		name     string
		n        int
		f        func(int) int64
		blr, nae *big.Rat
	}
	rows := []row{
		{"x1", 3, func(x int) int64 { return walsh.Chi(1, x) }, rat(1, 1), rat(1, 1)},
		{"x1x2x3", 3, walsh.Parity(3), rat(1, 1), rat(7, 9)},
		{"Maj3", 3, walsh.Majority(3), rat(5, 8), rat(17, 18)},
	}
	for _, r := range rows {
		v := walsh.Values(r.n, r.f)
		c := walsh.Coefficients(v)
		b, a := BLRAcceptance(v), NAEAcceptance(v)
		kal := new(big.Rat).Sub(rat(3, 4), new(big.Rat).Mul(rat(3, 4), Stab(c, third)))
		if b.Cmp(r.blr) != 0 || a.Cmp(r.nae) != 0 || kal.Cmp(a) != 0 {
			t.Errorf("%s: BLR %v NAE %v formula %v", r.name, b, a, kal)
		}
		t.Logf("%s: BLR %v, NAE %v, Stab_{-1/3} %v, both %v", r.name, b, a, Stab(c, third), new(big.Rat).Mul(a, b))
	}
	// -x1 passes the election test and fails BLR; a constant passes BLR and fails the election test.
	neg := walsh.Values(3, func(x int) int64 { return -walsh.Chi(1, x) })
	one := walsh.Values(3, func(int) int64 { return 1 })
	if NAEAcceptance(neg).Cmp(rat(1, 1)) != 0 || BLRAcceptance(neg).Sign() != 0 {
		t.Errorf("-x1: NAE %v BLR %v", NAEAcceptance(neg), BLRAcceptance(neg))
	}
	if NAEAcceptance(one).Sign() != 0 || BLRAcceptance(one).Cmp(rat(1, 1)) != 0 {
		t.Errorf("constant: NAE %v BLR %v", NAEAcceptance(one), BLRAcceptance(one))
	}
}

// TestDictatorTheorem checks the theorem of Section 5.4 for every function on 3 and 4 bits: if the pair of tests
// rejects with probability delta < 1/8, then hat f({i}) >= 1 - 2 delta for some i. It also checks
// W^1 >= 1 - (9/2) Pr[NAE rejects], and it reports the smallest delta of a function far from every dictator.
func TestDictatorTheorem(t *testing.T) {
	for n := 3; n <= 4; n++ {
		minFar := 2.0
		for _, v := range allFunctions(n) {
			c := walsh.Coefficients(v)
			b, a := BLRAcceptance(v), NAEAcceptance(v)
			delta := new(big.Rat).Sub(rat(1, 1), new(big.Rat).Mul(a, b))
			naeRej := new(big.Rat).Sub(rat(1, 1), a)
			w1 := walsh.Weights(c)[1]
			if w1.Cmp(new(big.Rat).Sub(rat(1, 1), new(big.Rat).Mul(rat(9, 2), naeRej))) < 0 {
				t.Errorf("W^1 bound fails for %v", v)
			}
			near := false
			for i := 0; i < n; i++ {
				if c[1<<i].Cmp(new(big.Rat).Sub(rat(1, 1), new(big.Rat).Mul(rat(2, 1), delta))) >= 0 {
					near = true
				}
			}
			if !near {
				if delta.Cmp(rat(1, 8)) < 0 {
					t.Errorf("theorem fails: delta %v for %v", delta, v)
				}
				if f64(delta) < minFar {
					minFar = f64(delta)
				}
			}
		}
		t.Logf("n = %d: smallest rejection of a function with no hat f({i}) >= 1 - 2 delta: %.4f", n, minFar)
	}
}

func TestNoiseTest(t *testing.T) {
	half := rat(1, 2)
	for n := 1; n <= 3; n++ {
		for _, v := range allFunctions(n) {
			c := walsh.Coefficients(v)
			if NoiseAcceptance(v, half).Cmp(NoiseFormula(c, half)) != 0 {
				t.Fatalf("noise formula fails for %v", v)
			}
		}
	}
	d := walsh.Values(3, func(x int) int64 { return walsh.Chi(1, x) })
	if got := NoiseAcceptance(d, rat(9, 10)); got.Cmp(rat(19, 20)) != 0 {
		t.Errorf("dictator at rho = 0.9: %v, want 19/20", got)
	}
	t.Logf("parity of 21 bits at rho = 0.9: 1/2 + 0.9^21/2 = %.4f; 0.9^21 = %.4f", 0.5+math.Pow(0.9, 21)/2, math.Pow(0.9, 21))
	t.Logf("eps = 0.05, rho = 0.9: |S| <= ln(1/(2 eps))/ln(1/rho) = %.3f", math.Log(10)/math.Log(1/0.9))
}

func TestConcentration(t *testing.T) {
	// The constant 2/(1 - e^{-2}) and the parities chi_[k] at delta = 1/k.
	t.Logf("2/(1 - e^-2) = %.4f", 2/(1-math.Exp(-2)))
	for _, k := range []int{2, 3, 10, 100, 1000} {
		ns := (1 - math.Pow(1-2/float64(k), float64(k))) / 2
		t.Logf("k = %d: W^{>=k}/NS_{1/k} = %.4f", k, 1/ns)
	}
	// Tribes_{2,2} as a DNF of width 2.
	tr := walsh.Values(4, func(x int) int64 {
		if x&3 == 3 || x&12 == 12 {
			return -1
		}
		return 1
	})
	c := walsh.Coefficients(tr)
	var tot big.Rat
	for i := 0; i < 4; i++ {
		inf := new(big.Rat)
		for s, a := range c {
			if s>>i&1 == 1 {
				inf.Add(inf, new(big.Rat).Mul(a, a))
			}
		}
		if inf.Cmp(rat(3, 8)) != 0 {
			t.Errorf("Inf_%d[Tribes_{2,2}] = %v", i+1, inf)
		}
		tot.Add(&tot, inf)
	}
	if tot.Cmp(rat(3, 2)) != 0 || c[0].Cmp(rat(1, 8)) != 0 {
		t.Errorf("I = %v, E f = %v", &tot, c[0])
	}
	// The selector of Section 1.6 as a tree with 4 leaves: 1-norm 2.
	sel := walsh.Values(3, func(x int) int64 {
		if x&1 == 0 {
			return walsh.Chi(2, x)
		}
		return walsh.Chi(4, x)
	})
	if OneNorm(walsh.Coefficients(sel)).Cmp(rat(2, 1)) != 0 {
		t.Errorf("1-norm of the selector %v", OneNorm(walsh.Coefficients(sel)))
	}
	for n := 1; n <= 6; n++ {
		want := new(big.Rat).Sub(rat(3, 1), rat(4, 1<<n))
		if got := OneNorm(walsh.Coefficients(walsh.Values(n, walsh.And(n)))); got.Cmp(want) != 0 {
			t.Errorf("1-norm of AND_%d = %v, want %v", n, got, want)
		}
	}
	// A bent function IP_{2k}: 4^k coefficients of absolute value 2^-k.
	ip := walsh.Coefficients(walsh.Values(6, walsh.InnerProduct(3)))
	for _, a := range ip {
		if new(big.Rat).Abs(a).Cmp(rat(1, 8)) != 0 {
			t.Errorf("IP_6 coefficient %v", a)
		}
	}
}

func TestLowDegreeExample(t *testing.T) {
	n, m := 10, 200
	a := []int64{2, 1, 1, 1, 1, 1, 1, 1, 1, 1}
	f := Halfspace(0, a)
	c := walsh.Coefficients(walsh.Values(n, f))
	t.Logf("true hat f: empty %v, {1} %v, {2} %v; W^1 %v", c[0], c[1], c[2], walsh.Weights(c)[1])
	rng := rand.New(rand.NewPCG(2026, 5))
	ex := Examples(rng, n, m, f)
	g := LowDegree(n, 1, ex)
	t.Logf("estimates: empty %.3f, {1} %.3f, {2..10} %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f %.3f", g[0], g[1],
		g[2], g[4], g[8], g[16], g[32], g[64], g[128], g[256], g[512])
	t.Logf("gamma at eta = 0.05: sqrt((2/200) ln 40) = %.4f", math.Sqrt(2.0/200*math.Log(40)))
	t.Logf("error of sgn g: %.4f, mean square error %.4f", Error(n, g, f), SquareError(n, g, f))
	exact := map[int]float64{}
	for _, s := range SetsUpTo(n, 1) {
		exact[s] = f64(c[s])
	}
	t.Logf("error of sgn of the true degree-1 part: %.4f; its mean square error %.4f", Error(n, exact, f), SquareError(n, exact, f))
	// The union bound for all N = 11 estimates at eta = 0.05.
	t.Logf("gamma for 11 estimates at total eta = 0.05: %.4f", math.Sqrt(2.0/200*math.Log(2*11/0.05)))
}

func TestMajorityFive(t *testing.T) {
	n, m := 15, 2000
	maj := walsh.Majority(5)
	f := func(x int) int64 { return maj(x & 31) }
	rng := rand.New(rand.NewPCG(15, 2000))
	ex := Examples(rng, n, m, f)
	g := LowDegree(n, 1, ex)
	var worst float64
	for i := 5; i < n; i++ {
		worst = math.Max(worst, math.Abs(g[1<<i]))
	}
	t.Logf("Maj5 of 15 bits: estimates {1..5} %.3f %.3f %.3f %.3f %.3f, largest |estimate| outside %.3f, empty %.3f",
		g[1], g[2], g[4], g[8], g[16], worst, g[0])
	var dev float64
	for s, a := range g {
		exact := 0.0
		if s != 0 && s < 32 {
			exact = 0.375
		}
		dev += math.Abs(a - exact)
	}
	t.Logf("error of sgn g: %.5f; sum of |a_S - hat f(S)| over %d sets: %.3f; theorem m for eps = 19/64, eta = 0.1: %.2f",
		Error(n, g, f), len(g), dev, 2*16/(19.0/64)*math.Log(2*16/0.1))
	if Error(n, g, f) != 0 {
		t.Errorf("Maj5 not learned exactly")
	}
}

func TestGoldreichLevinExample(t *testing.T) {
	v := walsh.Values(3, walsh.Majority(3))
	v[4] = -v[4] // the point (1, 1, -1)
	c := walsh.Coefficients(v)
	want := []*big.Rat{rat(-1, 4), rat(1, 4), rat(1, 4), rat(-1, 4), rat(3, 4), rat(1, 4), rat(1, 4), rat(-1, 4)}
	for s := range c {
		if c[s].Cmp(want[s]) != 0 {
			t.Errorf("hat f(%03b) = %v, want %v", s, c[s], want[s])
		}
	}
	for k := 0; k <= 3; k++ {
		for s := 0; s < 1<<k; s++ {
			t.Logf("W_{%0*b|%d} = %v", k, s, k, PrefixWeight(c, k, s))
		}
	}
	t.Logf("theta = 0.6, eta = 0.1, n = 3: m = %d, query bound %d", GLSamples(3, 0.6, 0.1),
		int(16*3/0.36*float64(GLSamples(3, 0.6, 0.1))))
	rng := rand.New(rand.NewPCG(3, 6))
	r := GoldreichLevin(rng, 3, 0.6, 0.1, func(x int) int64 { return v[x] })
	t.Logf("search: list %v, levels %v, queries %d, estimates %d", r.List, r.Levels, r.Queries, r.Estimates)
	if len(r.List) != 1 || r.List[0] != 4 {
		t.Errorf("search returns %v, want [{3}]", r.List)
	}
}

func TestGoldreichLevinTwelve(t *testing.T) {
	n := 12
	maj := walsh.Majority(3)
	f := func(x int) int64 { return maj(x&1 | (x>>4&1)<<1 | (x>>8&1)<<2) }
	rng := rand.New(rand.NewPCG(12, 12))
	r := GoldreichLevin(rng, n, 0.5, 0.1, f)
	want := []int{1, 16, 256, 273}
	if r.Failed || len(r.List) != len(want) {
		t.Fatalf("search returns %v", r.List)
	}
	for i := range want {
		if r.List[i] != want[i] {
			t.Errorf("search returns %v, want %v", r.List, want)
		}
	}
	t.Logf("12 bits: m = %d, estimates %d (bound %d), queries %d", GLSamples(n, 0.5, 0.1), r.Estimates, 8*n*4, r.Queries)
}

func TestKushilevitzMansour(t *testing.T) {
	n := 6
	f := func(x int) int64 {
		if x&1 == 0 {
			return walsh.Chi(8, x)
		}
		return walsh.Chi(32, x)
	}
	rng := rand.New(rand.NewPCG(6, 4))
	g, sr, m2 := KushilevitzMansour(rng, n, 2, 0.5, 0.1, f)
	t.Logf("KM: list %v, estimates %v, m2 = %d, queries in the search %d", sr.List, g, m2, sr.Queries)
	if Error(n, g, f) > 0.5 {
		t.Errorf("KM error %v", Error(n, g, f))
	}
	t.Logf("KM error %.4f, mean square error %.4f", Error(n, g, f), SquareError(n, g, f))
}

// TestCNF checks the bound I[f] <= w of Amano for random CNFs of width w on at most 7 bits.
func TestCNF(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 17))
	worst := 0.0
	for trial := 0; trial < 3000; trial++ {
		n := 2 + rng.IntN(6)
		w := 1 + rng.IntN(3)
		k := 1 + rng.IntN(8)
		var cl []Clause
		for j := 0; j < k; j++ {
			var c Clause
			used := map[int]bool{}
			for len(c) < w && len(c) < n {
				i := 1 + rng.IntN(n)
				if used[i] {
					continue
				}
				used[i] = true
				if rng.IntN(2) == 0 {
					c = append(c, i)
				} else {
					c = append(c, -i)
				}
			}
			cl = append(cl, c)
		}
		v := walsh.Values(n, CNF(cl))
		var tr, piv int
		for x := range v {
			if v[x] == -1 {
				tr++
				for i := 0; i < n; i++ {
					if v[x^1<<i] == 1 {
						piv++
					}
				}
			}
		}
		if tr == 0 {
			continue
		}
		inf := 2 * float64(piv) / float64(len(v))
		if inf > float64(w)+1e-12 {
			t.Errorf("I > w: %v > %d", inf, w)
		}
		worst = math.Max(worst, inf/float64(w))
	}
	t.Logf("largest I/w over 3000 random CNFs: %.4f", worst)
}

func TestBounds(t *testing.T) {
	// Sample sizes quoted in the text.
	t.Logf("one coefficient, gamma = 0.1, eta = 0.01: m = %.1f", 2/0.01*math.Log(200))
	t.Logf("monotone n = 100, eps = 0.1: d = 2 sqrt(n)/eps = %.0f", 2*math.Sqrt(100)/0.1)
	t.Logf("halfspace eps = 0.1: 27/(2 eps^2) = %.0f, delta = %.6f", 27/(2*0.01), 2*0.01/27)
	for _, n := range []int{10, 100} {
		var N float64
		for k := 0; k <= 2; k++ {
			N += float64(new(big.Int).Binomial(int64(n), int64(k)).Int64())
		}
		t.Logf("n = %d, d = 2: N = %.0f", n, N)
	}
}

// TestTails computes the tails W^{>k} of the three functions on 12 bits in the figure of Section 5.5, and their
// total influences, so that the bound of the influence can be compared with the true tail.
func TestTails(t *testing.T) {
	n := 12
	weights := make([]int64, n)
	weights[0] = 2
	for i := 1; i < n; i++ {
		weights[i] = 1
	}
	rng := rand.New(rand.NewPCG(12, 2026))
	rnd := make([]int64, 1<<n)
	for x := range rnd {
		rnd[x] = 1 - 2*int64(rng.IntN(2))
	}
	fns := []struct {
		name string
		v    []int64
	}{
		{"halfspace", walsh.Values(n, Halfspace(0, weights))},
		{"tribes", walsh.Values(n, func(x int) int64 {
			for g := 0; g < 4; g++ {
				if x>>(3*g)&7 == 7 {
					return -1
				}
			}
			return 1
		})},
		{"random", rnd},
	}
	for _, f := range fns {
		c := walsh.Coefficients(f.v)
		w := walsh.Weights(c)
		inf := new(big.Rat)
		for k, a := range w {
			inf.Add(inf, new(big.Rat).Mul(big.NewRat(int64(k), 1), a))
		}
		tl := Tail(c)
		t.Logf("%s: I = %.4f, W^{>k} for k = 0..5: %.4f %.4f %.4f %.4f %.4f %.4f", f.name, f64(inf), tl[0], tl[1], tl[2], tl[3], tl[4], tl[5])
	}
}
