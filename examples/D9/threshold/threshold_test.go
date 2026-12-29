package threshold

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"sort"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func vals(n int, in func(uint64) bool) Values { return Values{n, Big(Counts(n, in))} }

// ex:shth-two-of-three: the up-set "at least two of three" has mu_p = 3p^2 - 2p^3 and derivative 6p(1 - p).
func TestTwoOfThree(t *testing.T) {
	in := func(x uint64) bool { return bits.OnesCount64(x) >= 2 }
	a := FromCounts(3, Big(Counts(3, in)))
	want := []int64{0, 0, 3, -2}
	for k, w := range want {
		if a[k].Int64() != w {
			t.Errorf("coefficient of p^%d is %v, want %d", k, a[k], w)
		}
	}
	d := a.Deriv()
	for k, w := range []int64{0, 6, -6} {
		if d[k].Int64() != w {
			t.Errorf("derivative: coefficient of p^%d is %v, want %d", k, d[k], w)
		}
	}
	if got := d.EvalRat(rat(1, 2)); got.Cmp(rat(3, 2)) != 0 {
		t.Errorf("derivative at 1/2 is %v, want 3/2", got)
	}
}

// thm:shth-margulis-russo on random up-sets and the signed form of exr:shth-signed on random sets, in exact fractions.
func TestRussoRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.IntN(7)
		var in func(uint64) bool
		if trial%2 == 0 {
			gens := make([]uint64, 1+r.IntN(4))
			for i := range gens {
				gens[i] = r.Uint64N(1 << n)
			}
			in = UpClosure(n, gens)
			if !IsUpSet(n, in) {
				t.Fatalf("UpClosure gave a set that is not an up-set")
			}
		} else {
			m := make([]bool, 1<<n)
			for i := range m {
				m[i] = r.IntN(2) == 1
			}
			in = func(x uint64) bool { return m[x] }
		}
		p := rat(int64(1+r.IntN(98)), 99)
		a := FromCounts(n, Big(Counts(n, in)))
		if got, want := a.Deriv().EvalRat(p), PivotalSum(n, in, p); got.Cmp(want) != 0 {
			t.Errorf("trial %d, n = %d, p = %v: derivative %v, sum over coordinates %v", trial, n, p, got, want)
		}
	}
}

// exr:shth-signed: the exclusive OR of two bits, mu_p = 2p(1 - p), derivative 2 - 4p,
// with both coordinates always pivotal.
func TestParityTwo(t *testing.T) {
	in := func(x uint64) bool { return bits.OnesCount64(x) == 1 }
	a := FromCounts(2, Big(Counts(2, in)))
	for k, w := range []int64{0, 2, -2} {
		if a[k].Int64() != w {
			t.Errorf("parity: coefficient of p^%d is %v, want %d", k, a[k], w)
		}
	}
	if got := PivotalSum(2, in, rat(1, 4)); got.Cmp(rat(1, 1)) != 0 {
		t.Errorf("signed sum at 1/4 is %v, want 1", got)
	}
}

// ex:shth-majority: the derivative of mu_p of the majority, and its value at p = 1/2 against eq:infl-majority-total.
func TestMajority(t *testing.T) {
	for _, n := range []int{3, 11, 101} {
		a := FromCounts(n, Majority(n))
		d := a.Deriv()
		for _, p := range []*big.Rat{rat(1, 2), rat(1, 3), rat(7, 10)} {
			if got, want := d.EvalRat(p), MajorityDerivative(n, p); got.Cmp(want) != 0 {
				t.Errorf("Maj%d at %v: %v, want %v", n, p, got, want)
			}
		}
		m := (n - 1) / 2
		inf := new(big.Rat).SetFrac(new(big.Int).Mul(big.NewInt(int64(n)), Binom(n-1, m)),
			new(big.Int).Lsh(big.NewInt(1), uint(n-1)))
		if got := d.EvalRat(rat(1, 2)); got.Cmp(inf) != 0 {
			t.Errorf("Maj%d: derivative at 1/2 is %v, want I[Maj] = %v", n, got, inf)
		}
	}
	want := map[int]float64{3: 1.5, 11: 2.70703, 101: 8.03851}
	for n, w := range want {
		f, _ := MajorityDerivative(n, rat(1, 2)).Float64()
		if !near(f, w, 5e-6) {
			t.Errorf("Maj%d: derivative at 1/2 is %.6f, want %.5f", n, f, w)
		}
	}
	// Windows of the majority at eps = 0.1, quoted in sec:shth-russo.
	for n, w := range map[int]float64{3: 0.6084, 11: 0.3646, 101: 0.1267} {
		v := Values{n, Majority(n)}
		lo, hi := Window(v.Mu, 0.1)
		if !near(hi-lo, w, 5e-5) {
			t.Errorf("Maj%d: window %.5f, want %.4f", n, hi-lo, w)
		}
	}
}

// exr:shth-and, exr:shth-dictator and exr:shth-or-coefficients: AND, dictator and OR.
func TestSmallSets(t *testing.T) {
	n := 10
	and := func(x uint64) bool { return x == 1<<n-1 }
	or := func(x uint64) bool { return x != 0 }
	p := rat(1, 3)
	q := rat(2, 3)
	pow := func(r *big.Rat, k int) *big.Rat {
		s := rat(1, 1)
		for range k {
			s.Mul(s, r)
		}
		return s
	}
	if got, want := PivotalSum(n, and, p), new(big.Rat).Mul(rat(int64(n), 1), pow(p, n-1)); got.Cmp(want) != 0 {
		t.Errorf("AND: %v, want n p^(n-1) = %v", got, want)
	}
	if got, want := PivotalSum(n, or, p), new(big.Rat).Mul(rat(int64(n), 1), pow(q, n-1)); got.Cmp(want) != 0 {
		t.Errorf("OR: %v, want n (1-p)^(n-1) = %v", got, want)
	}
	dict := vals(n, func(x uint64) bool { return x&1 == 1 })
	if pc := Root(dict.Mu, 0.5); !near(pc, 0.5, 1e-12) {
		t.Errorf("dictator: p_c = %v", pc)
	}
	lo, hi := Window(dict.Mu, 0.1)
	if !near(hi-lo, 0.8, 1e-12) {
		t.Errorf("dictator: window %v, want 0.8", hi-lo)
	}
	for _, n := range []int{2, 10, 100, 1000} {
		mu := func(p float64) float64 { return math.Pow(p, float64(n)) }
		lo, hi := Window(mu, 0.1)
		w := math.Pow(0.9, 1/float64(n)) - math.Pow(0.1, 1/float64(n))
		if !near(hi-lo, w, 1e-12) {
			t.Errorf("AND_%d: window %v, want %v", n, hi-lo, w)
		}
	}
	// exr:shth-phi: the two values of phi at p = 1/4 are sqrt 3 and -1/sqrt 3.
	one, zero := Phi(0.25)
	if !near(one, math.Sqrt(3), 1e-15) || !near(zero, -1/math.Sqrt(3), 1e-15) {
		t.Errorf("phi at 1/4: %v, %v", one, zero)
	}
}

// prop:shth-basis: the basis is orthonormal, Parseval holds, and the weight of the sets that contain i is
// sigma^2 times the probability that i is a pivotal coordinate.
func TestBasis(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for trial := 0; trial < 30; trial++ {
		n := 1 + r.IntN(6)
		p := 0.05 + 0.9*r.Float64()
		f := make([]float64, 1<<n)
		for i := range f {
			f[i] = float64(r.IntN(2))
		}
		c := Coeffs(n, f, p)
		mu, sq := 0.0, 0.0
		for x, v := range f {
			k := bits.OnesCount(uint(x))
			w := math.Pow(p, float64(k)) * math.Pow(1-p, float64(n-k))
			mu += w * v
			sq += w * v * v
		}
		tot := 0.0
		for _, v := range c {
			tot += v * v
		}
		if !near(c[0], mu, 1e-12) || !near(tot, sq, 1e-12) {
			t.Errorf("Parseval: %v %v %v %v", c[0], mu, tot, sq)
		}
		for i := 0; i < n; i++ {
			wi := 0.0
			for s, v := range c {
				if s>>i&1 == 1 {
					wi += v * v
				}
			}
			piv := 0.0
			for x := range f {
				if x>>i&1 == 1 {
					continue
				}
				if f[x] != f[x|1<<i] {
					k := bits.OnesCount(uint(x))
					piv += math.Pow(p, float64(k)) * math.Pow(1-p, float64(n-1-k))
				}
			}
			if !near(wi, p*(1-p)*piv, 1e-12) {
				t.Errorf("weight of coordinate %d: %v, want %v", i, wi, p*(1-p)*piv)
			}
		}
	}
}

// sec:shth-kkl: the hypercontractive step of the proof of thm:shth-kkl,
// sum over S containing i of rho^(2(|S|-1)) hat f(S)^2 <= sigma^2 delta_i^(3/2), for
// rho = lambda^(1/4)/2, on random up-sets.
func TestHypercontractiveStep(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	for trial := 0; trial < 100; trial++ {
		n := 1 + r.IntN(7)
		gens := make([]uint64, 1+r.IntN(4))
		for i := range gens {
			gens[i] = r.Uint64N(1 << n)
		}
		in := UpClosure(n, gens)
		p := 0.02 + 0.96*r.Float64()
		rho := math.Pow(math.Min(p, 1-p), 0.25) / 2
		f := make([]float64, 1<<n)
		for x := range f {
			if in(uint64(x)) {
				f[x] = 1
			}
		}
		c := Coeffs(n, f, p)
		for i := 0; i < n; i++ {
			lhs := 0.0
			for s, v := range c {
				if s>>i&1 == 1 {
					lhs += math.Pow(rho, float64(2*(bits.OnesCount(uint(s))-1))) * v * v
				}
			}
			piv := 0.0
			for x := range f {
				if x>>i&1 == 0 && f[x] != f[x|1<<i] {
					k := bits.OnesCount(uint(x))
					piv += math.Pow(p, float64(k)) * math.Pow(1-p, float64(n-1-k))
				}
			}
			if lhs > p*(1-p)*math.Pow(piv, 1.5)+1e-12 {
				t.Errorf("trial %d coordinate %d: %v > %v", trial, i, lhs, p*(1-p)*math.Pow(piv, 1.5))
			}
		}
	}
}

type example struct {
	name string
	n    int
	v    Values
}

func examples() []example {
	var ex []example
	for _, ws := range [][2]int{{2, 2}, {2, 4}, {3, 3}, {3, 6}, {4, 4}} {
		w, s := ws[0], ws[1]
		ex = append(ex, example{"tribes", w * s, vals(w*s, Tribes(w, s))})
	}
	for _, n := range []int{8, 12, 16} {
		r := int(math.Ceil(math.Log2(float64(n))))
		ex = append(ex, example{"run", n, vals(n, Run(n, r))})
	}
	for _, n := range []int{3, 11, 101} {
		ex = append(ex, example{"majority", n, Values{n, Majority(n)}})
	}
	for v := 4; v <= 6; v++ {
		n := v * (v - 1) / 2
		ex = append(ex, example{"triangle", n, Values{n, Big(GraphCounts(v, Triangle))}},
			example{"connected", n, Values{n, Big(GraphCounts(v, Connected))}},
			example{"hamilton", n, Values{n, Big(GraphCounts(v, Hamiltonian))}})
	}
	return ex
}

// thm:shth-kkl with the constant 1/40, cor:shth-influence-fourier (the inequality of Poincare),
// and thm:shth-friedgut-kalai with the constant 320 on transitive up-sets.
func TestTheorems(t *testing.T) {
	for _, e := range examples() {
		for i := 1; i < 400; i++ {
			p := float64(i) / 400
			mu, d := e.v.Mu(p), e.v.Dmu(p)
			if mu < 1e-12 || 1-mu < 1e-12 {
				continue
			}
			if p*(1-p)*d < mu*(1-mu)*(1-1e-9) {
				t.Errorf("%s n=%d p=%v: Poincare fails", e.name, e.n, p)
			}
			if KKLRatio(e.n, p, mu, d) < 1.0/40 {
				t.Errorf("%s n=%d p=%v: ratio %v < 1/40", e.name, e.n, p, KKLRatio(e.n, p, mu, d))
			}
		}
		pc := Root(e.v.Mu, 0.5)
		for _, eps := range []float64{0.3, 0.1, 0.01, 1e-4} {
			lo, hi := Window(e.v.Mu, eps)
			if hi-lo > FKBound(e.n, pc, eps) {
				t.Errorf("%s n=%d eps=%v: window %v above the bound", e.name, e.n, eps, hi-lo)
			}
			// cor:shth-window: logit(p_{1-eps}) - logit(p_eps) <= 2 ln((1-eps)/eps).
			lg := func(x float64) float64 { return math.Log(x / (1 - x)) }
			if lg(hi)-lg(lo) > 2*math.Log((1-eps)/eps)+1e-9 {
				t.Errorf("%s n=%d eps=%v: logit window too wide", e.name, e.n, eps)
			}
		}
	}
}

// exr:shth-hamilton-six: the Hamilton cycles on 6 vertices, by a count over all 2^15 graphs.
func TestHamiltonSix(t *testing.T) {
	c := GraphCounts(6, Hamiltonian)
	want := []int64{0, 0, 0, 0, 0, 0, 60, 540, 1890, 3070, 2607, 1335, 455, 105, 15, 1}
	var tot int64
	for k := range want {
		if c[k] != want[k] {
			t.Errorf("Hamilton cycles on 6 vertices, %d edges: %d graphs, want %d", k, c[k], want[k])
		}
		tot += c[k]
	}
	if tot != 10078 {
		t.Errorf("total %d, want 10078", tot)
	}
	v := Values{15, Big(c)}
	pc := Root(v.Mu, 0.5)
	lo, hi := Window(v.Mu, 0.1)
	if !near(pc, 0.5756, 5e-5) || !near(lo, 0.3846, 5e-5) || !near(hi, 0.7543, 5e-5) {
		t.Errorf("Hamilton 6: p_c %.5f, p_0.1 %.5f, p_0.9 %.5f", pc, lo, hi)
	}
	if c5 := GraphCounts(5, Hamiltonian); c5[5] != 12 {
		t.Errorf("Hamilton cycles on 5 vertices with 5 edges: %d, want 12", c5[5])
	}
}

// exr:shth-tribes: the formula for the tribes against counts, and the derivative at p_c.
func TestTribes(t *testing.T) {
	for _, ws := range [][2]int{{2, 3}, {3, 4}, {4, 4}} {
		w, s := ws[0], ws[1]
		v := vals(w*s, Tribes(w, s))
		for _, p := range []float64{0.1, 0.5, 0.8} {
			if !near(v.Mu(p), TribesMu(w, s, p), 1e-12) || !near(v.Dmu(p), TribesDmu(w, s, p), 1e-10) {
				t.Errorf("tribes %d %d at %v", w, s, p)
			}
		}
	}
	for _, ws := range [][2]int{{3, 3}, {5, 20}, {10, 700}} {
		w, s := ws[0], ws[1]
		pc := math.Pow(1-math.Pow(2, -1/float64(s)), 1/float64(w))
		mu := func(p float64) float64 { return TribesMu(w, s, p) }
		if !near(Root(mu, 0.5), pc, 1e-12) {
			t.Errorf("tribes p_c")
		}
		want := float64(w*s) * (math.Pow(2, 1/float64(s)) - 1) / (2 * pc)
		if !near(TribesDmu(w, s, pc), want, 1e-9*want) {
			t.Errorf("tribes derivative at p_c: %v, want %v", TribesDmu(w, s, pc), want)
		}
	}
}

// The run property: the formula against counts, p_c > 1/4, and the numbers of sec:shth-coarse.
func TestRuns(t *testing.T) {
	for _, nr := range [][2]int{{5, 2}, {8, 3}, {12, 4}, {16, 4}, {9, 8}} {
		n, r := nr[0], nr[1]
		v := vals(n, Run(n, r))
		for _, p := range []float64{0.1, 0.4, 0.7, 0.95} {
			if !near(v.Mu(p), RunMu(n, r, p), 1e-12) {
				t.Errorf("run n=%d r=%d p=%v: %v, formula %v", n, r, p, v.Mu(p), RunMu(n, r, p))
			}
		}
	}
	want := map[int][3]float64{ // n: p_c, window at 0.1, window at 0.01
		1 << 6:  {0.5266, 0.2916, 0.5101},
		1 << 10: {0.5182, 0.1716, 0.3141},
		1 << 14: {0.5127, 0.1189, 0.2225},
	}
	for n, w := range want {
		r := int(math.Ceil(math.Log2(float64(n))))
		mu := func(p float64) float64 { return RunMu(n, r, p) }
		pc := Root(mu, 0.5)
		lo, hi := Window(mu, 0.1)
		lo2, hi2 := Window(mu, 0.01)
		if !near(pc, w[0], 1e-4) || !near(hi-lo, w[1], 1e-4) || !near(hi2-lo2, w[2], 1e-4) {
			t.Errorf("run n=%d: p_c %.5f, windows %.5f %.5f", n, pc, hi-lo, hi2-lo2)
		}
		if pc <= 0.25 || RunMu(n, r, 0.25) > 1/float64(n) {
			t.Errorf("run n=%d: p_c = %v", n, pc)
		}
	}
}

// lem:shth-union on random up-sets: 1 - mu_{min(1,kq)} <= (1 - mu_q)^k.
func TestUnion(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.IntN(8)
		gens := make([]uint64, 1+r.IntN(4))
		for i := range gens {
			gens[i] = r.Uint64N(1 << n)
		}
		v := vals(n, UpClosure(n, gens))
		q := r.Float64()
		k := 1 + r.IntN(6)
		if 1-v.Mu(math.Min(1, float64(k)*q)) > math.Pow(1-v.Mu(q), float64(k))+1e-12 {
			t.Errorf("trial %d: union bound fails", trial)
		}
	}
}

// exr:shth-isoperimetric: p mu' >= mu log_p mu on random up-sets, and the two-variable inequality of its step 2.
func TestIsoperimetric(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 10))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.IntN(8)
		gens := make([]uint64, 1+r.IntN(4))
		for i := range gens {
			gens[i] = r.Uint64N(1 << n)
		}
		v := vals(n, UpClosure(n, gens))
		for i := 1; i < 50; i++ {
			p := float64(i) / 50
			mu := v.Mu(p)
			if mu == 0 {
				continue
			}
			if p*v.Dmu(p) < mu*math.Log(mu)/math.Log(p)-1e-12 {
				t.Errorf("trial %d p=%v: p mu' = %v < %v", trial, p, p*v.Dmu(p), mu*math.Log(mu)/math.Log(p))
			}
		}
	}
	h := func(x float64) float64 {
		if x == 0 {
			return 0
		}
		return -x * math.Log(x)
	}
	for i := 1; i < 100; i++ {
		p := float64(i) / 100
		for a := 0; a <= 50; a++ {
			for b := a; b <= 50; b++ {
				x, y := float64(a)/50, float64(b)/50
				mu := (1-p)*x + p*y
				if (1-p)*h(x)+p*h(y)+p*(y-x)*math.Log(1/p) < h(mu)-1e-12 {
					t.Errorf("two-variable inequality fails at p=%v a=%v b=%v", p, x, y)
				}
			}
		}
	}
}

// sec:shth-coarse: the limits of the triangle and of connectivity, and samples of G(n, p) for sec:shth-opening.
func TestLimits(t *testing.T) {
	c := func(t float64) float64 { return math.Cbrt(6 * math.Log(1/(1-t))) }
	if !near(c(0.5), 1.6081, 5e-5) || !near(c(0.1), 0.8582, 5e-5) || !near(c(0.9), 2.3995, 5e-5) ||
		!near((c(0.9)-c(0.1))/c(0.5), 0.9584, 5e-5) {
		t.Errorf("triangle constants %v %v %v", c(0.5), c(0.1), c(0.9))
	}
	ce := func(t float64) float64 { return -math.Log(math.Log(1 / t)) }
	if !near(ce(0.1), -0.8340, 5e-5) || !near(ce(0.9), 2.2504, 5e-5) || !near(ce(0.5), 0.3665, 5e-5) {
		t.Errorf("connectivity constants %v %v %v", ce(0.1), ce(0.9), ce(0.5))
	}
	// Samples: the median hitting time of a triangle in G(500, p) is near 1.6081/500, and the median hitting
	// time of connectivity is near (ln 500 + 0.3665)/500.
	n := 500
	tri := HittingTimes(n, 400, false, 0.01, 11)
	con := HittingTimes(n, 400, true, 0.03, 12)
	sort.Float64s(tri)
	sort.Float64s(con)
	if m := tri[200] * float64(n); !near(m, 1.6081, 0.12) {
		t.Errorf("triangle: median n p = %v", m)
	}
	if m := con[200]*float64(n) - math.Log(float64(n)); !near(m, 0.3665, 0.3) {
		t.Errorf("connectivity: median n p - ln n = %v", m)
	}
}
