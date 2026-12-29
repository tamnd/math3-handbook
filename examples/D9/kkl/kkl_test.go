package kkl

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D9/influence"
	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

func want(t *testing.T, name string, got, w *big.Rat) {
	t.Helper()
	if got.Cmp(w) != 0 {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

func near(t *testing.T, name string, got, w, tol float64) {
	t.Helper()
	if math.Abs(got-w) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, w)
	}
}

func atMost(t *testing.T, name string, a, b float64) {
	t.Helper()
	if a > b*(1+1e-12)+1e-12 {
		t.Errorf("%s: %.12g > %.12g", name, a, b)
	}
}

func f64(r *big.Rat) float64 {
	x, _ := r.Float64()
	return x
}

func maxOf(r []float64) float64 {
	m := 0.0
	for _, x := range r {
		m = math.Max(m, x)
	}
	return m
}

func randomBoolean(n int, rng *rand.Rand) []int64 {
	v := make([]int64, 1<<n)
	for x := range v {
		v[x] = 1 - 2*int64(rng.IntN(2))
	}
	return v
}

// The numbers of Section 7.1 and of the worked examples of Section 7.2 for tribes.
func TestTribes(t *testing.T) {
	cases := []struct {
		w, s          int
		inf, I, edge  float64
		pTrue, varian float64
	}{
		{3, 5, 0.1465454, 2.19818, 0.0148095, 0.487091, 0.999333},
		{4, 10, 0.0699281, 2.79712, 0.00241658, 0.475540, 0.997607},
		{5, 21, 0.0331218, 3.47779, 0.000354792, 0.486612, 0.999283},
		{10, 709, 0.0009779, 6.93355, 4.529e-8, 0.499787, 1.000000},
	}
	for _, c := range cases {
		if s := influence.TribesS(c.w); s != c.s {
			t.Fatalf("s_%d = %d, want %d", c.w, s, c.s)
		}
		n := c.w * c.s
		inf := f64(influence.TribesInfluence(c.w, c.s))
		pf := f64(influence.TribesFalse(c.w, c.s))
		vr := 1 - (2*pf-1)*(2*pf-1)
		I := float64(n) * inf
		near(t, "influence", inf, c.inf, 5e-8)
		near(t, "total influence", I, c.I, 5e-6)
		near(t, "Pr[true]", 1-pf, c.pTrue, 5e-7)
		near(t, "variance", vr, c.varian, 5e-7)
		near(t, "edge bound", EdgeBound(I, vr), c.edge, c.edge*1e-4)
		if EdgeBound(I, vr) > inf || KKLBound(n, vr) > inf {
			t.Errorf("w = %d: a bound exceeds the influence", c.w)
		}
	}
	// Section 7.1: n = 7090.
	near(t, "1/n", 1.0/7090, 0.000141, 5e-7)
	near(t, "ln n / n", math.Log(7090)/7090, 0.00125, 5e-6)
	near(t, "KKL bound, n = 7090", KKLBound(7090, 1), 0.0002846, 5e-8)
	inf10 := f64(influence.TribesInfluence(10, 709))
	near(t, "Inf / (1/n)", inf10*7090, 6.93, 5e-3)
	near(t, "Inf / (ln n / n)", inf10*7090/math.Log(7090), 0.78, 5e-3)
	near(t, "KKL / Poincare", KKLBound(7090, 1)*7090, 2.02, 5e-3)
	// The exact variance 1 - (2 Pr[false] - 1)^2 of tribes with w = 10 exceeds 0.9999998.
	pf := influence.TribesFalse(10, 709)
	d := new(big.Rat).Sub(new(big.Rat).Mul(big.NewRat(2, 1), pf), big.NewRat(1, 1))
	vr10 := new(big.Rat).Sub(big.NewRat(1, 1), new(big.Rat).Mul(d, d))
	if vr10.Cmp(big.NewRat(9999998, 10000000)) <= 0 {
		t.Errorf("variance of tribes w = 10 is %v", f64(vr10))
	}
	// Section 7.1: the size 27^30 of Friedgut's bound and the total influence of Maj_13.
	near(t, "27^30", math.Pow(27, 30)/1e42, 8.7, 0.05)
	want(t, "I[Maj_13]", new(big.Rat).Mul(big.NewRat(13, 1), Influences(walsh.Values(13, walsh.Majority(13)))[0]), big.NewRat(12012, 4096))
	// The function x1 x2 x3, flipped where x4 = ... = xn = -1: I = 3 + (n - 3) 2^(4 - n).
	for n := 5; n <= 10; n++ {
		v := make([]int64, 1<<n)
		top := (1<<n - 1) &^ 7
		for x := range v {
			y := int64(1 - 2*(bits.OnesCount(uint(x&7))%2))
			if x&top == top {
				y = -y
			}
			v[x] = y
		}
		tot := new(big.Rat)
		for _, r := range Influences(v) {
			tot.Add(tot, r)
		}
		wantI := new(big.Rat).Add(big.NewRat(3, 1), big.NewRat(int64(n-3), int64(1)<<(n-4)))
		want(t, "I of the flipped parity", tot, wantI)
	}
	// The bound of Talagrand for tribes with w = 10: the right side is about 3.1 times the variance.
	inf := f64(influence.TribesInfluence(10, 709))
	tal := 7090 * 4 * inf / (2 - math.Log(inf))
	near(t, "Talagrand, tribes w = 10", tal, 3.10571, 5e-5)
	// Exercise: sum of the squares of the influences.
	near(t, "sum Inf^2, tribes w = 10", 7090*inf*inf, 0.00678, 5e-5)
	for w := 2; w <= 12; w++ {
		s := influence.TribesS(w)
		q := 1 - math.Pow(2, -float64(w))
		atMost(t, "I < 1.233 w", float64(w*s)*math.Pow(2, -float64(w))/(q*q), 1.2323*float64(w))
	}
}

// prop:kkln-edge and thm:kkln-kkl on examples.
func TestEdgeAndKKL(t *testing.T) {
	near(t, "dictator", EdgeBound(1, 1), 1, 1e-15)
	maj := walsh.Values(9, walsh.Majority(9))
	inf := Influences(maj)
	want(t, "Inf of Maj_9", inf[0], big.NewRat(70, 256))
	near(t, "formula for Maj_9", MajorityInfluence(9), 70.0/256, 1e-12)
	near(t, "edge bound, Maj_9", EdgeBound(9*70.0/256, 1), 0.00666362, 1e-8)
	near(t, "KKL bound, Maj_9", KKLBound(9, 1), 0.0555556, 1e-7)
	near(t, "1/ln 81", 1/math.Log(81), 0.227560, 1e-6)
	// The two cases of the proof: 9 sqrt(n) >= a^3 (ln n)^3 with a = 1/ln 81, and the largest value of
	// (ln n)^3 / sqrt(n), which is 216 / e^3 at n = e^6.
	a := 1 / math.Log(81)
	near(t, "a^3", a*a*a, 0.011784, 1e-6)
	near(t, "216/e^3", 216*math.Exp(-3), 10.754, 1e-3)
	for n := 1; n <= 1000000; n++ {
		l := math.Log(float64(n))
		atMost(t, "(ln n)^3/sqrt(n)", l*l*l/math.Sqrt(float64(n)), 216*math.Exp(-3))
	}
	// Both bounds hold for all increasing functions on 4 bits that are not constant, for the selector and for
	// the graph property.
	fs := Increasing(4)
	fs = append(fs, walsh.Values(4, Selector), NoIsolated(6), maj)
	for _, v := range fs {
		vr := f64(Variance(v))
		if vr == 0 {
			continue
		}
		in := Floats(Influences(v))
		I := 0.0
		for _, x := range in {
			I += x
		}
		atMost(t, "edge bound", EdgeBound(I, vr), maxOf(in))
		atMost(t, "KKL bound", KKLBound(Dim(v), vr), maxOf(in))
		atMost(t, "Poincare", vr, I)
	}
	// Exercise: n = 1000.
	near(t, "KKL, n = 1000", KKLBound(1000, 1), 0.0015719, 1e-7)
	near(t, "half ln n / n, n = 1000", 0.5*math.Log(1000)/1000, 0.0034539, 1e-7)
	// Exercise: the majority has sum Inf_i^2 near 2/pi.
	m := MajorityInfluence(1001)
	near(t, "n Inf^2, Maj_1001", 1001*m*m, 2/math.Pi, 1e-3)
}

// The graph property "no isolated vertex" on 6 vertices: a transitive function of 15 bits.
func TestNoIsolated(t *testing.T) {
	v := NoIsolated(6)
	inf := Influences(v)
	for e := range inf {
		want(t, "influence of an edge", inf[e], big.NewRat(1577, 16384))
	}
	true_ := 0
	for _, y := range v {
		if y == -1 {
			true_++
		}
	}
	if true_ != 27449 {
		t.Errorf("graphs with no isolated vertex: %d, want 27449", true_)
	}
	vr := f64(Variance(v))
	near(t, "variance", vr, 0.543897, 1e-6)
	I := 15 * f64(inf[0])
	near(t, "total influence", I, 1.44379, 1e-5)
	near(t, "corollary bound", vr*math.Log(15)/math.Log(81), 0.335173, 1e-6)
}

// thm:kkln-talagrand: the constants of the proof and the inequality on examples.
func TestTalagrand(t *testing.T) {
	best, arg := 0.0, 0.0
	for L := 0.0; L < 20; L += 0.0001 {
		if f := TalagrandFactor(L); f > best {
			best, arg = f, L
		}
		atMost(t, "(1 - e^-L)/L <= 2/(1+L)", TalagrandFactor(L), 2)
	}
	near(t, "largest factor", best, 1.29843, 1e-5)
	near(t, "where", arg, 1.793, 1e-3)
	best = 0
	for L := 0.0; L < 20; L += 0.001 {
		best = math.Max(best, TalagrandExact(L, 4000))
	}
	near(t, "largest factor of the exact integral", best, 1.06335, 1e-4)
	// All increasing functions on 4 bits: 168 of them (the Dedekind number). The largest ratio of the variance to
	// the right side is about 0.505, for the AND of two bits.
	inc := Increasing(4)
	if len(inc) != 168 {
		t.Fatalf("%d increasing functions on 4 bits, want 168", len(inc))
	}
	mr := 0.0
	for _, v := range inc {
		vr := f64(Variance(v))
		if vr == 0 {
			continue
		}
		in := Floats(Influences(v))
		r := vr / TalagrandBoolean(in)
		mr = math.Max(mr, r)
		fv := make([]float64, len(v))
		for x := range v {
			fv[x] = float64(v[x])
		}
		near(t, "real and Boolean forms agree", TalagrandSum(fv), TalagrandBoolean(in), 1e-12)
	}
	near(t, "largest ratio", mr, 0.504965, 1e-6)
	near(t, "AND of two bits", 0.75/(2*4*0.5/(2+math.Ln2)), 0.504965, 1e-6)
	// Real functions with values in [-1, 1] on 6 bits.
	rng := rand.New(rand.NewPCG(7, 7))
	for range 200 {
		v := make([]float64, 64)
		m := 0.0
		for x := range v {
			v[x] = 2*rng.Float64() - 1
			if rng.IntN(3) == 0 {
				v[x] = 0
			}
			m += v[x]
		}
		m /= 64
		vr := 0.0
		for _, y := range v {
			vr += (y - m) * (y - m)
		}
		atMost(t, "Talagrand, real f", vr/64, TalagrandSum(v))
	}
}

// The proof of prop:kkln-noise and lem:kkln-outside-weight on examples.
func TestWeights(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	fs := [][]int64{walsh.Values(4, Selector), walsh.Values(15, influence.Tribes(3, 5))}
	for range 20 {
		fs = append(fs, randomBoolean(8, rng))
	}
	for _, v := range fs {
		n := Dim(v)
		c := Floats(Coefficients(v))
		in := Floats(Influences(v))
		for i := range n {
			s := 0.0
			for S := range c {
				if S>>i&1 == 1 {
					s += math.Pow(3, float64(1-bits.OnesCount(uint(S)))) * c[S] * c[S]
				}
			}
			atMost(t, "3^(1-|S|) weight", s, math.Pow(in[i], 1.5))
		}
		for _, rho2 := range []float64{0.2, 0.5} {
			for k := 1; k <= n; k++ {
				w := 0.0
				for S := range c {
					if d := bits.OnesCount(uint(S)); d >= 1 && d <= k {
						w += c[S] * c[S]
					}
				}
				b := 0.0
				for _, a := range in {
					b += math.Pow(a, 2/(1+rho2))
				}
				atMost(t, "W^[1,k]", w, math.Pow(rho2, float64(1-k))*b)
			}
		}
		if n > 8 {
			continue
		}
		for J := range 1 << n {
			for k := 0; k <= n; k++ {
				w := 0.0
				for S := range c {
					if S&^J != 0 && bits.OnesCount(uint(S)) <= k {
						w += c[S] * c[S]
					}
				}
				b := 0.0
				for i := range n {
					if J>>i&1 == 0 {
						b += math.Pow(in[i], 1.5)
					}
				}
				atMost(t, "outside weight", w, math.Pow(3, float64(k-1))*b)
			}
		}
	}
}

// prop:kkln-best-junta and the worked example of Section 7.5.
func TestJuntas(t *testing.T) {
	v := walsh.Values(4, Selector)
	in := Influences(v)
	for i, w := range []*big.Rat{big.NewRat(1, 4), big.NewRat(3, 4), big.NewRat(1, 4), big.NewRat(1, 4)} {
		want(t, "influence", in[i], w)
	}
	want(t, "variance", Variance(v), big.NewRat(1, 1))
	c := Coefficients(v)
	for S, w := range map[int]*big.Rat{2: big.NewRat(3, 4), 3: big.NewRat(-1, 4), 4: big.NewRat(1, 4), 5: big.NewRat(1, 4),
		8: big.NewRat(1, 4), 9: big.NewRat(1, 4), 14: big.NewRat(-1, 4), 15: big.NewRat(-1, 4)} {
		want(t, "coefficient", c[S], w)
	}
	wr, g := BestJunta(v, 0b0011)
	if wr != 2 {
		t.Errorf("J = {1, 2}: %d wrong points, want 2", wr)
	}
	for x := range g {
		if g[x] != 1-2*int64(x>>1&1) {
			t.Errorf("J = {1, 2}: g is not x_2")
		}
	}
	want(t, "weight outside {1, 2}", OutsideWeight(v, 0b0011), big.NewRat(3, 8))
	if wr, _ := BestJunta(v, 0b0001); wr != 8 {
		t.Errorf("J = {1}: %d wrong points, want 8", wr)
	}
	best, _ := BestBySize(v)
	for k, w := range []int{8, 2, 2, 2, 0} {
		if best[k] != w {
			t.Errorf("best %d-junta: %d wrong points, want %d", k, best[k], w)
		}
	}
	// The bounds of prop:kkln-best-junta for all J, on random functions of 6 bits.
	rng := rand.New(rand.NewPCG(3, 4))
	for range 30 {
		f := randomBoolean(6, rng)
		for J := range 64 {
			wr, _ := BestJunta(f, J)
			d := float64(wr) / 64
			out := f64(OutsideWeight(f, J))
			atMost(t, "dist <= W/2", d, out/2)
			atMost(t, "(1 - sqrt(1 - W))/2 <= dist", (1-math.Sqrt(1-out))/2, d)
			atMost(t, "W/4 <= (1 - sqrt(1 - W))/2", out/4, (1-math.Sqrt(1-out))/2)
		}
	}
}

// Best juntas of each size for tribes and the majority on 15 bits; the exercise and the figure use them.
func TestBestBySize(t *testing.T) {
	tr, _ := BestBySize(walsh.Values(15, influence.Tribes(3, 5)))
	wantT := []int{15961, 13983, 12571, 11865, 10543, 9499, 8281, 8239, 6811, 5145, 5145, 4459, 2401, 2401, 2401, 0}
	mj, _ := BestBySize(walsh.Values(15, walsh.Majority(15)))
	wantM := []int{16384, 12952, 12952, 11104, 11104, 9592, 9592, 8192, 8192, 6792, 6792, 5280, 5280, 3432, 3432, 0}
	for k := range 16 {
		if tr[k] != wantT[k] || mj[k] != wantM[k] {
			t.Errorf("k = %d: tribes %d (want %d), majority %d (want %d)", k, tr[k], wantT[k], mj[k], wantM[k])
		}
	}
}

// TribesCut agrees with the direct computation, and the numbers of Section 7.7.
func TestTribesCut(t *testing.T) {
	v := walsh.Values(15, influence.Tribes(3, 5))
	rng := rand.New(rand.NewPCG(5, 6))
	for range 40 {
		J := rng.IntN(1 << 15)
		wr, _ := BestJunta(v, J)
		r := make([]int, 5)
		for i := range 15 {
			if J>>i&1 == 0 {
				r[i/3]++
			}
		}
		want(t, "TribesCut", TribesCut(3, r), big.NewRat(int64(wr), 1<<15))
	}
	one := TribesCut(4, []int{1, 1, 1, 1, 1, 1, 1, 1, 1, 1})
	block := TribesCut(4, []int{4, 4, 2, 0, 0, 0, 0, 0, 0, 0})
	near(t, "one bit of each tribe", f64(one), 0.261385, 1e-6)
	near(t, "two and a half tribes", f64(block), 0.112040, 1e-6)
	near(t, "bound, t = 10", SharpBound(4, 10, 10), 0.244748, 1e-6)
	near(t, "bound, t = 3", SharpBound(4, 10, 3), 0.097899, 1e-6)
	near(t, "q^10, w = 4", math.Pow(15.0/16, 10), 0.5245, 1e-4)
	// The constants of the proof of prop:kkln-sharp, for w = 2, ..., 12 and each t.
	for w := 2; w <= 12; w++ {
		s := influence.TribesS(w)
		if s < 2 || float64(s) > float64(int64(1)<<w)*math.Ln2 {
			t.Errorf("w = %d: s = %d", w, s)
		}
		for tt := 1; tt <= s; tt++ {
			atMost(t, "0.0749 t/s", 0.0749*float64(tt)/float64(s), SharpBound(w, s, tt))
		}
	}
}

// thm:kkln-friedgut with I = 2 and eps = 1/10.
func TestFriedgut(t *testing.T) {
	k, tau, size := Friedgut(big.NewRat(2, 1), big.NewRat(1, 10))
	if k != 19 {
		t.Errorf("k = %d, want 19", k)
	}
	near(t, "tau", tau, 0.01*math.Pow(9, -18)/4, 1e-30)
	near(t, "size", size/1e20, 1.2008, 1e-4)
	near(t, "27^20", math.Pow(27, 20)/1e28, 4.2391, 1e-4)
	if k, _, _ := Friedgut(big.NewRat(1, 2), big.NewRat(1, 2)); k != 0 {
		t.Errorf("I = eps: k = %d, want 0", k)
	}
	for x := 0.0; x < 200; x += 0.01 {
		atMost(t, "x^3 <= 9 * 3^x", x*x*x, 9*math.Pow(3, x))
	}
}

// The coalition of the exercise: the constant, and the greedy bribe on tribes and on the majority.
func TestCoalition(t *testing.T) {
	near(t, "constant", 0.98*math.Log(81)/(1-0.98*0.98), 108.7515, 1e-4)
	for _, v := range [][]int64{walsh.Values(15, influence.Tribes(3, 5)), walsh.Values(15, walsh.Majority(15))} {
		n := Dim(v)
		f := append([]int64(nil), v...)
		steps := 0
		for {
			var s int64
			for _, y := range f {
				s += y
			}
			if float64(s)/float64(len(f)) <= -0.98 {
				break
			}
			in := Floats(Influences(f))
			i := 0
			for j := range in {
				if in[j] > in[i] {
					i = j
				}
			}
			for x := range f {
				f[x] = f[x|1<<i] // bribe bit i to -1
			}
			steps++
		}
		atMost(t, "steps", float64(steps), 108.76*float64(n)/math.Log(float64(n))+1)
	}
}

// Section 7.2: the table of prop:kkln-edge, the graph example and the check questions.
func TestSection2(t *testing.T) {
	for _, c := range []struct {
		w      int
		iPrime float64
	}{{3, 2.1996}, {4, 2.8038}, {5, 3.4803}} {
		s := influence.TribesS(c.w)
		inf := f64(influence.TribesInfluence(c.w, s))
		pf := f64(influence.TribesFalse(c.w, s))
		vr := 1 - (2*pf-1)*(2*pf-1)
		near(t, "I' of tribes", float64(c.w*s)*inf/vr, c.iPrime, 5e-5)
	}
	near(t, "edge bound for x1 x2", EdgeBound(2, 1), 1.0/36, 1e-15)
	near(t, "ln 499500 / ln 81", math.Log(499500)/math.Log(81), 2.99, 5e-3)
	near(t, "ln 10^6 / ln 81", math.Log(1e6)/math.Log(81), 3.1439, 5e-5)
	near(t, "1/ln 9", 1/math.Log(9), 0.455, 5e-4)
	near(t, "a^3 * 216/e^3", 216*math.Exp(-3)/math.Pow(math.Log(81), 3), 0.127, 5e-4)
	// The lemma fails for 1/2 x1: the left side 1/4 exceeds Inf^{3/2} = 1/8.
	near(t, "(1/4)^{3/2}", math.Pow(0.25, 1.5), 0.125, 1e-15)
}

func TestSection3(t *testing.T) {
	for _, c := range []struct {
		w            int
		vr, tot, rhs float64
	}{{3, 0.9993, 2.1982, 2.2428}, {10, 1.0000, 6.9335, 3.1057}} {
		s := influence.TribesS(c.w)
		n := float64(c.w * s)
		inf := f64(influence.TribesInfluence(c.w, s))
		pf := f64(influence.TribesFalse(c.w, s))
		near(t, "Var of tribes", 1-(2*pf-1)*(2*pf-1), c.vr, 5e-5)
		near(t, "I of tribes", n*inf, c.tot, 5e-5)
		near(t, "Talagrand right side", n*4*inf/math.Log(math.E*math.E/inf), c.rhs, 5e-5)
		if c.w == 3 && (s != 5 || inf <= math.Exp(-2)) {
			t.Fatalf("w = 3: s = %d, Inf = %v", s, inf)
		}
	}
	near(t, "e^-2", math.Exp(-2), 0.135, 5e-4)
	r := 49.0 / 128
	L := math.Log(1 / r)
	near(t, "L", L, 0.96021, 5e-6)
	near(t, "area of r^(2(1-u)/(1+u))", TalagrandExact(L, 4000)/(1+L), 0.5421, 5e-5)
	near(t, "area of r^(1-u)", (1-r)/L, 0.6428, 5e-5)
	near(t, "2/(1+L)", 2/(1+L), 1.0203, 5e-5)
	near(t, "1/ln 81", 1/math.Log(81), 0.2276, 5e-5)
	m := 0.0
	for x := 1.0; x < 1e4; x += 0.001 {
		m = math.Max(m, math.Log(x)/math.Sqrt(x))
	}
	near(t, "max ln x / sqrt x", m, 2/math.E, 1e-9)
	atMost(t, "2/e < 1", 2/math.E, 1)
}

func TestSection4(t *testing.T) {
	// The generating function against the Walsh transform for tribes(3, 5).
	v := make([]int64, 1<<15)
	for x := range v {
		v[x] = 1
		for k := 0; k < 5; k++ {
			if (x>>(3*k))&7 == 7 {
				v[x] = -1
			}
		}
	}
	co := Coefficients(v)
	lev := make([]float64, 16)
	for S, c := range co {
		lev[bits.OnesCount(uint(S))] += f64(new(big.Rat).Mul(c, c))
	}
	tw := TribesWeights(3, 5, 15)
	for k := range lev {
		near(t, "tribes weight", tw[k], lev[k], 1e-12)
	}
	// w = 10, n = 7090.
	s := influence.TribesS(10)
	n := float64(10 * s)
	inf := f64(influence.TribesInfluence(10, s))
	near(t, "Inf", inf, 0.000978, 5e-7)
	tw = TribesWeights(10, s, 3)
	near(t, "sum Inf^2", n*inf*inf, 0.00678, 5e-6)
	near(t, "W^1 = sum Inf^2", tw[1], n*inf*inf, 1e-12)
	for _, c := range []struct {
		k           int
		w, bound, u float64
		tw, tb, tu  float64
	}{{2, 0.0373, 0.236, 0.085, 5e-5, 5e-4, 5e-3}, {3, 0.119, 1.70, 0.21, 5e-4, 5e-3, 5e-3}} {
		wk := 0.0
		for j := 1; j <= c.k; j++ {
			wk += tw[j]
		}
		best, arg := math.Inf(1), 0.0
		for u := 0.0001; u <= 1; u += 0.0001 {
			if b := math.Pow(u, float64(1-c.k)) * n * math.Pow(inf, 2/(1+u)); b < best {
				best, arg = b, u
			}
		}
		near(t, "W^[1,k]", wk, c.w, c.tw)
		near(t, "best bound", best, c.bound, c.tb)
		near(t, "best u", arg, c.u, c.tu)
		atMost(t, "W^[1,k] <= bound", wk, best)
	}
	// Majority: sum of squares of the influences is I^2/n >= 1/2, near 2/pi.
	for _, m := range []int{9, 101, 1001} {
		i := MajorityInfluence(m) * float64(m)
		atMost(t, "1/2 <= I^2/n", 0.5, i*i/float64(m))
		atMost(t, "I^2/n <= 1", i*i/float64(m), 1)
	}
	near(t, "Maj_1001", math.Pow(MajorityInfluence(1001), 2)*1001, 2/math.Pi, 1e-3)
}

func TestSection5(t *testing.T) {
	v := walsh.Values(4, Selector)
	for J, w := range map[int]int{0b0011: 2, 0b0110: 2, 0b1010: 2, 0b0101: 6, 0b1001: 6, 0b1100: 6, 0b0111: 2, 0b0001: 8} {
		if wr, _ := BestJunta(v, J); wr != w {
			t.Errorf("J = %04b: %d wrong points, want %d", J, wr, w)
		}
	}
	want(t, "weight outside {1, 2, 3}", OutsideWeight(v, 0b0111), big.NewRat(1, 4))
	W := 3.0 / 8
	near(t, "W/4", W/4, 0.094, 5e-4)
	near(t, "(1 - sqrt(1 - W))/2", (1-math.Sqrt(1-W))/2, 0.105, 5e-4)
	near(t, "W/2", W/2, 0.1875, 1e-15)
}

func TestSection6(t *testing.T) {
	_, tau, _ := Friedgut(big.NewRat(2, 1), big.NewRat(1, 10))
	near(t, "tau for I = 2, eps = 1/10", tau/1e-20, 1.67, 5e-3)
	near(t, "800 * 9^18", 800*math.Pow(9, 18)/1e20, 1.2008, 1e-4)
	m := math.Pow(3/(math.E*math.Log(3)), 3)
	atMost(t, "(3/(e ln 3))^3 < 1.02", m, 1.02)
	for x := 0.01; x < 100; x += 0.001 {
		atMost(t, "x^3 3^-x <= max", x*x*x*math.Pow(3, -x), m+1e-12)
	}
	k, tau, size := Friedgut(big.NewRat(1, 1), big.NewRat(1, 2))
	if k != 1 || tau != 0.25 || size != 4 {
		t.Errorf("I = 1, eps = 1/2: k = %d, tau = %v, size = %v", k, tau, size)
	}
	// f = Maj(x1, x2, Tribes_{3,5}): I = 1 + 15 * 2401/32768, and eps = 1/4.
	tot := new(big.Rat).Add(big.NewRat(1, 1), big.NewRat(15*2401, 32768))
	near(t, "I", f64(tot), 2.0991, 5e-5)
	near(t, "Inf of a tribes bit", 2401.0/32768, 0.0733, 5e-5)
	k, tau, _ = Friedgut(tot, big.NewRat(1, 4))
	if k != 8 {
		t.Errorf("k = %d, want 8", k)
	}
	near(t, "tau", tau/1e-9, 2.97, 5e-3)
	near(t, "best function of x1, x2", 0.5*(1-math.Pow(7.0/8, 5)), 0.2435, 5e-5)
}

// The numbers of Section 7.7: the constants of prop:kkln-sharp, the worked example with w = 4, and the formula phi of
// fig:kkln-close.
func TestSection7(t *testing.T) {
	ln2 := math.Ln2
	atMost(t, "ln 2 / 2 < 0.3466", ln2/2, 0.3466)
	atMost(t, "0.4034 <= 3/4 - 0.3466", 0.4034, 0.75-0.3466)
	atMost(t, "0.3753 < ln 2 / 1.8466", 0.3753, ln2/1.8466)
	atMost(t, "1 + (1 + ln 2)/2 <= 1.8466", 1+(1+ln2)/2, 1.8466)
	atMost(t, "0.075 < 0.2017 * 0.3753", 0.075, 0.2017*0.3753)
	atMost(t, "1/0.075 < 13.4", 1/0.075, 13.4)
	atMost(t, "ln 2 / (7/8)^2 < 0.906", ln2*64/49, 0.906)
	atMost(t, "3 ln 2 - 1 > 1", 1, 3*ln2-1)
	for w := 2; w <= 12; w++ {
		s := influence.TribesS(w)
		p := math.Pow(2, -float64(w))
		q := 1 - p
		inf := 2 * p * math.Pow(q, float64(s-1)) // Inf_i = 2^(1-w) q^(s-1)
		atMost(t, "Inf < 2^-w / q^2", inf, p/(q*q))
		atMost(t, "I < w", float64(w*s)*inf, float64(w)-1e-9)
		atMost(t, "2^w <= ws", 1/p, float64(w*s))
		if w >= 3 {
			atMost(t, "2^w < 3 ln 2 (2^w - 1) - 3", 1/p, 3*ln2*(1/p-1)-3)
		}
		for tt := 1; tt <= s; tt++ {
			atMost(t, "0.075 t/s", 0.075*float64(tt)/float64(s), SharpBound(w, s, tt))
		}
	}
	if influence.TribesS(2) != 2 || influence.TribesS(4) != 10 {
		t.Errorf("s_2 = %d, s_4 = %d", influence.TribesS(2), influence.TribesS(4))
	}
	q := big.NewRat(15, 16)
	whole := TribesCut(4, []int{4, 0, 0, 0, 0, 0, 0, 0, 0, 0})
	want(t, "one whole tribe", whole, new(big.Rat).Mul(big.NewRat(1, 16), ratPow(q, 9)))
	near(t, "one whole tribe", f64(whole), 0.034964, 5e-7)
	near(t, "bound, t = 1", SharpBound(4, 10, 1), 0.034964, 5e-7)
	near(t, "(ln 2)/(2s), s = 10", ln2/20, 0.0347, 1e-4)
	near(t, "I, w = 4", 5*math.Pow(15.0/16, 9), 2.7972, 1e-4)
	near(t, "2401/32768 = (7/8)^4 / 8", 2401.0/32768, math.Pow(7.0/8, 4)/8, 1e-15)
	v, text := Formula(15, 7)
	if text != "(x12 & ((((x8 & x10) | x1) & x2) | ((((x15 & (x13 & x6)) & x3) | ((x14 & x5) | (x4 & x7))) | (x9 & x11))))" {
		t.Errorf("phi = %s", text)
	}
	inf := Floats(Influences(v))
	tot := 0.0
	for _, x := range inf {
		tot += x
	}
	near(t, "I[phi]", tot, 1.5916, 5e-5)
	near(t, "Inf_12[phi]", inf[11], 0.7281, 5e-5)
	best, arg := BestBySize(v)
	wantB := []int{11929, 4455, 4455, 4231, 3623, 3207, 2583, 2439, 1431, 729, 675, 297, 297, 297, 297, 0}
	for k := range 16 {
		if best[k] != wantB[k] {
			t.Errorf("phi, k = %d: %d, want %d", k, best[k], wantB[k])
		}
	}
	if arg[1] != 1<<11 {
		t.Errorf("best bit of phi: %b", arg[1])
	}
	near(t, "phi, best constant", 11929.0/32768, 0.364, 5e-4)
	near(t, "phi, best bit", 4455.0/32768, 0.136, 5e-4)
	near(t, "phi at k = 11", 297.0/32768, 0.009, 5e-4)
	near(t, "majority at k = 14", 3432.0/32768, 0.10, 5e-3)
}

// The numbers of the exercises and of the answers to the checks.
func TestExercises(t *testing.T) {
	ln81 := math.Log(81)
	near(t, "KKL, n = 1000", math.Log(1000)/(1000*ln81), 0.0015719, 5e-8)
	near(t, "ln n/(2n), n = 1000", 0.5*math.Log(1000)/1000, 0.0034539, 5e-8)
	near(t, "KKL, n = 100", math.Log(100)/(100*ln81), 0.0104795, 5e-8)
	near(t, "transitive, n = 10^6", math.Log(1e6)/ln81, 3.1439, 5e-5)
	near(t, "edge bound, I' = 1", EdgeBound(1, 1), 1, 1e-12)
	near(t, "edge bound, I' = 2", EdgeBound(2, 1), 1.0/36, 1e-12)
	// Maj_3: the best juntas of 0, 1, 2 and 3 bits are wrong at 4, 2, 2 and 0 of the 8 points.
	b, _ := BestBySize(walsh.Values(3, walsh.Majority(3)))
	for k, w := range []int{4, 2, 2, 0} {
		if b[k] != w {
			t.Errorf("Maj_3, k = %d: %d, want %d", k, b[k], w)
		}
	}
	near(t, "(1 - sqrt(1/2))/2", 0.5*(1-math.Sqrt(0.5)), 0.1464, 5e-5)
	// Friedgut for I = 2 and eps = 1/10.
	k, tau, bound := Friedgut(big.NewRat(2, 1), big.NewRat(1, 10))
	if k != 19 {
		t.Errorf("k = %d, want 19", k)
	}
	near(t, "tau", tau/1e-20, 1.67, 5e-3)
	near(t, "bound", bound/1e20, 1.20, 5e-3)
	near(t, "800 * 9^18", 800*math.Pow(9, 18)/1e20, 1.20, 5e-3)
	near(t, "27^20", math.Pow(27, 20)/1e28, 4.24, 5e-3)
	near(t, "3^24/800", math.Pow(3, 24)/800/1e8, 3.5, 0.05)
	// exr:kkln-friedgut-numbers: I = 3 and eps = 1/2.
	k, tau, bound = Friedgut(big.NewRat(3, 1), big.NewRat(1, 2))
	if k != 5 {
		t.Errorf("k = %d, want 5", k)
	}
	near(t, "1/tau", 1/tau, 236196, 1e-3)
	near(t, "bound for |J|", bound, 708588, 1e-3)
	near(t, "27^6 / bound", math.Pow(27, 6)/bound, 546.75, 1e-6)
	// No isolated vertex, N = 5.
	v := NoIsolated(5)
	c := 0
	for _, y := range v {
		if y == -1 {
			c++
		}
	}
	if c != 768 {
		t.Errorf("N = 5: %d graphs with no isolated vertex, want 768", c)
	}
	for _, r := range Influences(v) {
		want(t, "N = 5, influence of an edge", r, big.NewRat(43, 256))
	}
	want(t, "N = 5, variance", Variance(v), big.NewRat(3, 4))
	near(t, "N = 5, total influence", 430.0/256, 1.6797, 5e-5)
	b5 := 0.75 * math.Log(10) / (10 * ln81)
	near(t, "N = 5, bound per edge", b5, 0.0393, 5e-5)
	near(t, "N = 5, ratio", 43.0/256/b5, 4.3, 0.05)
	v6 := NoIsolated(6)
	for _, r := range Influences(v6) {
		want(t, "N = 6, influence of an edge", r, big.NewRat(1577, 16384))
	}
	var6, _ := Variance(v6).Float64()
	near(t, "N = 6, variance", var6, 0.543897, 5e-7)
	b6 := 0.543897 * math.Log(15) / (15 * ln81)
	near(t, "N = 6, bound per edge", b6, 0.0223, 5e-5)
	near(t, "N = 6, ratio", 1577.0/16384/b6, 4.3, 0.05)
	near(t, "ln 15 / ln 81", math.Log(15)/ln81, 0.616, 5e-4)
	// Tribes and noise sensitivity.
	near(t, "4/(2 + ln 2)", 4/(2+math.Ln2), 1.485251, 5e-7)
	near(t, "3/ln 2", 3/math.Ln2, 4.33, 5e-3)
	// TribesS steps through s, so we stop at w = 14; the solution proves the cases w > 7 by hand.
	for w := 6; w <= 14; w++ {
		s := influence.TribesS(w)
		p := math.Pow(2, -float64(w))
		q := 1 - p
		inf := 2 * p * math.Pow(q, float64(s-1))
		m := float64(w * s)
		lhs := math.Pow(float64(w)*math.Ln2, 1.5) * math.Pow(2, -float64(w)/2)
		if w == 6 {
			near(t, "w = 6, sum of squares", m*inf*inf, 0.0665, 5e-5)
			near(t, "w = 6, m^-1/2", 1/math.Sqrt(m), 0.0615, 5e-5)
			continue
		}
		atMost(t, "sum of squares < w ln 2 2^-w / q^4", m*inf*inf, float64(w)*math.Ln2*p/(q*q*q*q))
		atMost(t, "(w ln 2)^(3/2) 2^(-w/2) <= q^4", lhs, q*q*q*q)
		atMost(t, "sum of squares <= m^-1/2", m*inf*inf, 1/math.Sqrt(m))
		if w == 7 {
			near(t, "w = 7, left side", lhs, 0.9447, 5e-5)
			near(t, "w = 7, q^4", q*q*q*q, 0.9691, 5e-5)
		}
	}
	near(t, "2/e", 2/math.E, 0.736, 5e-4)
	near(t, "ln 27", math.Log(27), 3.30, 5e-3)
	near(t, "0.98 ln 81 / 0.0396", 0.98*ln81/0.0396, 108.7515, 5e-5)
}
