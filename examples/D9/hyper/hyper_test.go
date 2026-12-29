package hyper

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func f64(r *big.Rat) float64 {
	x, _ := r.Float64()
	return x
}

func want(t *testing.T, name string, got, w *big.Rat) {
	t.Helper()
	if got.Cmp(w) != 0 {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

func near(t *testing.T, name string, got, w, tol float64) {
	t.Helper()
	if math.Abs(got-w) > tol {
		t.Errorf("%s = %.9f, want %.9f", name, got, w)
	}
}

func atMost(t *testing.T, name string, a, b float64) {
	t.Helper()
	if a > b*(1+1e-12)+1e-12 {
		t.Errorf("%s: %.12g > %.12g", name, a, b)
	}
}

func floats(v []int64) []float64 {
	f := make([]float64, len(v))
	for i, y := range v {
		f[i] = float64(y)
	}
	return f
}

// randomPoly returns a function on n bits with random coefficients at the sets of size at most k.
func randomPoly(r *rand.Rand, n, k int) []float64 {
	c := make([]float64, 1<<n)
	for s := range c {
		if popcount(s) <= k {
			c[s] = r.NormFloat64()
			if r.IntN(3) == 0 {
				c[s] = 0
			}
		}
	}
	return Values(c)
}

func randomFunc(r *rand.Rand, n int) []float64 {
	v := make([]float64, 1<<n)
	for i := range v {
		v[i] = r.NormFloat64()
		if r.IntN(4) == 0 {
			v[i] = 0
		}
	}
	return v
}

// Section 6.1: the fourth moment against the square of the second moment.
func TestOpening(t *testing.T) {
	for k := 1; k <= 6; k++ {
		prod := walsh.Values(k, func(x int) int64 {
			p := int64(1)
			for i := 0; i < k; i++ {
				p *= 1 + sign(x, i)
			}
			return p
		})
		want(t, "ratio of prod(1+x_i)", FourthRatio(prod), new(big.Rat).SetInt64(1<<k))
	}
	pt := make([]int64, 1<<20)
	pt[0] = 1
	want(t, "ratio of a point", FourthRatio(pt), rat(1<<20, 1))
	want(t, "ratio of parity", FourthRatio(walsh.Values(7, walsh.Parity(7))), rat(1, 1))
	q := SumOfProducts(12)
	want(t, "E Q_12^4", FourthRatio(q), rat(368, 33))
	// Pr[|Q_12| >= 1/2] with Q = S/sqrt(66): |S| >= sqrt(66)/2, that is 4 S^2 >= 66
	cnt := 0
	for _, s := range q {
		if 4*s*s >= 66 {
			cnt++
		}
	}
	want(t, "Pr[|Q_12| >= 1/2]", rat(int64(cnt), 4096), rat(761, 2048))
	near(t, "decimal", 761.0/2048, 0.3716, 5e-5)
	near(t, "bound k=2", 9.0/16/81, 0.00694, 5e-6)
}

// Section 6.2: the lemma of Bonami and its examples.
func TestBonami(t *testing.T) {
	for n := 2; n <= 12; n++ {
		want(t, "E Q_n^4", FourthRatio(SumOfProducts(n)), QFourth(int64(n)))
		N := int64(n * (n - 1) / 2)
		c := new(big.Rat).SetFrac64(12*int64((n-2)*(n-3)), int64(n*(n-1)))
		c.Add(c, rat(3*N-2, N))
		want(t, "3 - 2/N + 12(n-2)(n-3)/(n(n-1))", QFourth(int64(n)), c)
		s := walsh.Values(n, func(x int) int64 {
			v := int64(0)
			for i := 0; i < n; i++ {
				v += sign(x, i)
			}
			return v
		})
		want(t, "E (sum/sqrt n)^4", FourthRatio(s), rat(3*int64(n)-2, int64(n)))
	}
	near(t, "E Q_1000^4", f64(QFourth(1000)), 14.952, 5e-4)
	want(t, "E Q_3^4", QFourth(3), rat(7, 3))
	want(t, "E Q_10^4", QFourth(10), rat(469, 45))
	// a linear form: E l^4 = 3 (sum a^2)^2 - 2 sum a^4
	a := []int64{3, -1, 2, 5}
	l := walsh.Values(4, func(x int) int64 {
		v := int64(0)
		for i, ai := range a {
			v += ai * sign(x, i)
		}
		return v
	})
	want(t, "E l^4", Moment(l, 4), rat(3*39*39-2*(81+1+16+625), 1))
	r := rand.New(rand.NewPCG(6, 2))
	for range 200 {
		n, k := 2+r.IntN(5), r.IntN(4)
		f := randomPoly(r, n, k)
		m2, m4 := math.Pow(Norm(f, 2), 2), math.Pow(Norm(f, 4), 4)
		atMost(t, "Bonami", m4, math.Pow(9, float64(Degree(f, 1e-9)))*m2*m2)
		// Paley and Zygmund with theta = 1/4, for f not 0
		if m2 < 1e-12 {
			continue
		}
		cnt := 0
		for _, y := range f {
			if y*y > m2/4 {
				cnt++
			}
		}
		atMost(t, "anticoncentration", 9.0/16*math.Pow(9, -float64(Degree(f, 1e-9))), float64(cnt)/float64(len(f)))
	}
	want(t, "9/16 * 1/81", new(big.Rat).Mul(rat(9, 16), rat(1, 81)), rat(1, 144))
	// the opening: no for k <= 6, since (9/16) 9^{-k} > 10^{-6} exactly for k <= 6
	for k := 0; k <= 7; k++ {
		if (9.0/16*math.Pow(9, -float64(k)) > 1e-6) != (k <= 6) {
			t.Errorf("the bound at k=%d", k)
		}
	}
	// Example: x1x2 + x2x3 + x3x1 takes 3 and -1
	f3 := SumOfProducts(3)
	want(t, "E f^2", Moment(f3, 2), rat(3, 1))
	want(t, "E f^4", Moment(f3, 4), rat(21, 1))
	want(t, "the check: E l^4", Moment(l, 4), rat(3117, 1))
}

// Section 6.3: the (2,4) and (4/3,2) inequalities.
func TestTwoFour(t *testing.T) {
	rho := 1 / math.Sqrt(3)
	r := rand.New(rand.NewPCG(6, 3))
	for range 300 {
		f := randomFunc(r, 1+r.IntN(6))
		atMost(t, "(2,4)", Norm(Noise(f, rho), 4), Norm(f, 2))
		atMost(t, "(4/3,2)", Norm(Noise(f, rho), 2), Norm(f, 4.0/3))
	}
	for _, ab := range [][2]float64{{1, 0.3}, {-2, 1}, {0.5, 3}} {
		a, b := ab[0], ab[1]
		lhs := math.Pow(a*a+b*b, 2) - math.Pow(OneBitNorm(a, b/math.Sqrt(3), 4), 4)
		near(t, "(a^2+b^2)^2 - E(a+bx/sqrt3)^4", lhs, 8*b*b*b*b/9, 1e-9)
	}
	// the check: rho = 0.6 fails for 1 + b x exactly when b^2 < 0.16/0.8704
	bmax := math.Sqrt(0.16 / 0.8704)
	near(t, "b max", bmax, 0.4287, 5e-5)
	if TwoPointGap(1, 0.99*bmax, 2, 4, 0.6) >= 0 || TwoPointGap(1, 1.01*bmax, 2, 4, 0.6) < 0 {
		t.Errorf("the threshold of b for rho = 0.6")
	}
	// Example 6.3: a point, (1/3)^n against 2^{-3n/2}
	near(t, "2^{-3/2}", math.Pow(2, -1.5), 0.354, 5e-4)
	near(t, "3/2^{3/2}", 3/math.Pow(2, 1.5), 1.061, 5e-4)
	// the coefficient 6 rho^2 = 2 and rho^4 = 1/9
	near(t, "6/3", 6*rho*rho, 2, 1e-12)
	near(t, "rho^4", math.Pow(rho, 4), 1.0/9, 1e-12)
}

// Section 6.4: the two-point inequality on a grid, the binomial coefficients and the sharpness.
func TestTwoPoint(t *testing.T) {
	pairs := [][2]float64{{1.1, 1.3}, {1.2, 2}, {1.5, 2}, {4.0 / 3, 4}, {1.5, 3}, {2, 4}, {2, 6}, {3, 7}, {2.5, 2.6}, {1.01, 50}}
	for _, pq := range pairs {
		p, q := pq[0], pq[1]
		rs := StarRho(p, q)
		for a := -2.0; a <= 2.0; a += 0.05 {
			for b := -3.0; b <= 3.0; b += 0.05 {
				for _, rho := range []float64{0, rs / 2, rs} {
					if g := TwoPointGap(a, b, p, q, rho); g < -1e-12 {
						t.Errorf("two-point p=%v q=%v a=%v b=%v rho=%v gap %v", p, q, a, b, rho, g)
					}
				}
			}
		}
		// the numbers of the first paragraph of Section 6.4
		near(t, "||1+x||_2", OneBitNorm(1, 1, 2), 1.414, 5e-4)
		near(t, "||1+x/sqrt3||_4", OneBitNorm(1, 1/math.Sqrt(3), 4), 1.328, 5e-4)
		near(t, "||1+0.7x||_4", OneBitNorm(1, 0.7, 4), 1.430, 5e-4)
		near(t, "values", 1+1/math.Sqrt(3), 1.577, 5e-4)
		near(t, "rho* (3/2,3)", StarRho(1.5, 3), 0.5, 1e-12)
		near(t, "rho1 rho2", math.Sqrt(0.5)/math.Sqrt(2), 0.5, 1e-12)
		// rho above rho* fails for 1 + eps x with eps small
		if g := TwoPointGap(1, 0.01, p, q, 1.05*rs); g >= 0 {
			t.Errorf("no failure above rho* for p=%v q=%v", p, q)
		}
	}
	// the norm of 1 + t x to second order: 1 + (r-1) t^2 / 2
	for _, r := range []float64{1.5, 2, 3, 4} {
		near(t, "second order", (OneBitNorm(1, 1e-3, r)-1)/1e-6, (r-1)/2, 1e-5)
	}
	// the signs and the term-by-term inequality for 1 < p < q <= 2, exactly
	for pn := int64(11); pn <= 20; pn++ {
		for qn := pn + 1; qn <= 20; qn++ {
			p, q := rat(pn, 10), rat(qn, 10)
			ratio := new(big.Rat).Quo(new(big.Rat).Sub(p, rat(1, 1)), new(big.Rat).Sub(q, rat(1, 1)))
			pow := rat(1, 1)
			for k := 1; k <= 30; k++ {
				pow.Mul(pow, ratio)
				cp, cq := GenBinom(p, 2*k), GenBinom(q, 2*k)
				if cp.Sign() < 0 || cq.Sign() < 0 {
					t.Errorf("C(r,2k) < 0 for r=%v or %v, k=%d", p, q, k)
				}
				lhs := new(big.Rat).Mul(new(big.Rat).Quo(p, q), new(big.Rat).Mul(cq, pow))
				if lhs.Cmp(cp) > 0 {
					t.Errorf("term %d: (p/q) C(q,2k) rho^2k > C(p,2k) for p=%v q=%v", k, p, q)
				}
				if k == 1 && lhs.Cmp(cp) != 0 {
					t.Errorf("k=1 is not an equality for p=%v q=%v", p, q)
				}
			}
		}
	}
	// the series (1/2)((1+t)^r + (1-t)^r) = sum_k C(r,2k) t^{2k}
	tt := 0.6
	s := 0.0
	for k := 0; k <= 60; k++ {
		c, _ := GenBinom(rat(3, 2), 2*k).Float64()
		s += c * math.Pow(tt, float64(2*k))
	}
	near(t, "series r=3/2", s, (math.Pow(1+tt, 1.5)+math.Pow(1-tt, 1.5))/2, 1e-12)
	// eps > 1: |delta + rho x| <= |1 + rho delta x| pointwise, for delta, rho in [0,1]
	for d := 0.0; d <= 1; d += 0.01 {
		for rho := 0.0; rho <= 1; rho += 0.01 {
			atMost(t, "x=1", d+rho, 1+rho*d)
			atMost(t, "x=-1", math.Abs(d-rho), 1-rho*d)
		}
	}
	// conjugates: (q'-1)/(p'-1) = (p-1)/(q-1)
	for _, pq := range [][2]float64{{2, 4}, {3, 7}, {2.5, 9}} {
		p, q := pq[0], pq[1]
		pc, qc := p/(p-1), q/(q-1)
		near(t, "dual exponents", (qc-1)/(pc-1), (p-1)/(q-1), 1e-12)
	}
	// the composition for p < 2 < q
	near(t, "split rho", math.Sqrt(0.5)*math.Sqrt(1.0/3), StarRho(1.5, 4), 1e-12)
}

// Section 6.5: the theorem on n bits, for random functions.
func TestTheorem(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 5))
	pairs := [][2]float64{{1.2, 1.2}, {1.5, 2}, {4.0 / 3, 4}, {2, 4}, {3, 7}, {1.3, 5}, {3, 3}}
	for range 150 {
		f := randomFunc(r, 1+r.IntN(6))
		for _, pq := range pairs {
			p, q := pq[0], pq[1]
			atMost(t, "hypercontractive", Norm(Noise(f, StarRho(p, q)), q), Norm(f, p))
			if p == q {
				atMost(t, "contraction", Norm(Noise(f, 1), q), Norm(f, p))
			}
		}
	}
	// T_rho of a point on 3 bits: ((1+rho^2)/4)^3 against 4^{-3/(1+rho^2)}
	for _, rho := range []float64{0, 0.3, 0.7, 1} {
		pt := make([]float64, 8)
		pt[0] = 1
		atMost(t, "point (p,2)", Norm(Noise(pt, rho), 2), Norm(pt, 1+rho*rho))
		near(t, "||T pt||_2^2", math.Pow(Norm(Noise(pt, rho), 2), 2), math.Pow((1+rho*rho)/4, 3), 1e-12)
	}
}

// Section 6.6: the consequences.
func TestConsequences(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 6))
	for range 200 {
		n, k := 2+r.IntN(5), 1+r.IntN(3)
		f := randomPoly(r, n, k)
		k = Degree(f, 1e-9)
		for _, q := range []float64{2, 3, 4, 6} {
			atMost(t, "q-norm", Norm(f, q), math.Pow(q-1, float64(k)/2)*Norm(f, 2))
		}
		atMost(t, "e^k", Norm(f, 2), math.Pow(math.E, float64(k))*Norm(f, 1))
		atMost(t, "3^k", Norm(f, 2), math.Pow(3, float64(k))*Norm(f, 1))
	}
	// h(eps) = ((1+eps)/(1-eps)) ln(1/eps) decreases to 2
	prev := math.Inf(1)
	for e := 0.05; e < 0.999; e += 0.01 {
		h := (1 + e) / (1 - e) * math.Log(1/e)
		if h > prev || h < 2 {
			t.Errorf("h(%v) = %v", e, h)
		}
		prev = h
	}
	near(t, "h(1-d)", (2-1e-3)/1e-3*math.Log(1/(1-1e-3)), 2+1e-6/6, 1e-8)
	// a subcube of codimension 10
	alpha := math.Pow(2, -10)
	type row struct{ rho, stab, bound float64 }
	for _, w := range []row{{0, 9.537e-7, 9.537e-7}, {0.2, 5.905e-6, 9.612e-6}, {0.5, 5.499e-5, 9.689e-5}, {0.8, 3.405e-4, 4.521e-4}, {0.9, 5.847e-4, 6.781e-4}, {1, 9.766e-4, 9.766e-4}} {
		near(t, "Stab subcube", SubcubeStab(10, w.rho)/w.stab, 1, 5e-4)
		near(t, "small-set bound", SmallSetBound(alpha, w.rho)/w.bound, 1, 5e-4)
		atMost(t, "subcube below bound", SubcubeStab(10, w.rho), SmallSetBound(alpha, w.rho))
	}
	// Maj_101 and balls
	c := walsh.MajorityCoefficient(101, 1)
	near(t, "hat Maj101(i)", f64(c), 0.0795892, 5e-8)
	w := new(big.Rat).Mul(c, c)
	w.Mul(w, rat(101, 1))
	near(t, "W1 Maj101", f64(w), 0.639779, 5e-7)
	near(t, "2/pi", 2/math.Pi, 0.63662, 5e-6)
	type ball struct {
		t                       int
		alpha, w1, bound, sharp float64
	}
	for _, b := range []ball{{1, 0.5, 0.159945, 0.942085, 0.346574}, {11, 0.159864, 0.0593314, 0.254735, 0.0937119}, {21, 0.023022, 0.00296913, 0.0108668, 0.00399769}, {31, 0.00132689, 1.88427e-5, 6.34128e-5, 2.33282e-5}} {
		a, w1 := Ball(101, b.t)
		near(t, "alpha", f64(a)/b.alpha, 1, 5e-6)
		near(t, "W1 ball", f64(w1)/b.w1, 1, 5e-6)
		near(t, "level-1 bound", LevelBound(f64(a), 1)/b.bound, 1, 5e-6)
		near(t, "sharp level-1", SharpLevelOne(f64(a))/b.sharp, 1, 5e-6)
		atMost(t, "ball below sharp bound", f64(w1), SharpLevelOne(f64(a)))
	}
	// the tail bound for k = 2 and t = 30 >= 2e, against Chebyshev
	atMost(t, "t >= 2e", 2*math.E, 30)
	near(t, "tail k=2 t=30", math.Exp(-2.0/(2*math.E)*30), 1.6e-5, 5e-7)
	near(t, "Chebyshev t=30", 1.0/900, 1.1e-3, 5e-5)
	// the largest ratio of bound to Stab for the subcube of codimension 10
	g := func(s float64) float64 { return 2*math.Ln2 - 2*math.Ln2/s - math.Log(s) }
	best, rhoBest := 0.0, 0.0
	for i := 0; i <= 100000; i++ {
		rho := float64(i) / 100000
		if v := SmallSetBound(alpha, rho) / SubcubeStab(10, rho); v > best {
			best, rhoBest = v, rho
		}
	}
	near(t, "best rho", rhoBest, 2*math.Ln2-1, 1e-4)
	near(t, "2 ln 2 - 1", 2*math.Ln2-1, 0.386, 5e-4)
	near(t, "largest ratio", best, math.Exp(10*g(2*math.Ln2)), 1e-6)
	near(t, "largest ratio value", best, 1.82, 5e-3)
	near(t, "Stab at 1/2", SubcubeStab(10, 0.5), 5.50e-5, 5e-8)
	near(t, "bound at 1/2", SmallSetBound(alpha, 0.5), 9.69e-5, 5e-8)
	// check of the section: E f^6 <= 5^{3k} for k = 2; the subcube {x1 = x2 = 1} at rho = 1/2
	near(t, "125^2", math.Pow(5, 6), 15625, 0)
	near(t, "Stab x1=x2=1", SubcubeStab(2, 0.5), 9.0/64, 1e-15)
	near(t, "4^{-4/3}", SmallSetBound(0.25, 0.5), math.Pow(4, -4.0/3), 1e-15)
	atMost(t, "9/64 below 4^{-4/3}", 9.0/64, math.Pow(4, -4.0/3))
	// the ball of t = 1 is the majority set: W^1[1_A] = W^1[Maj]/4
	a1, w1 := Ball(101, 1)
	near(t, "alpha t=1", f64(a1), 0.5, 0)
	near(t, "W1 ball 1", f64(w1), f64(w)/4, 1e-12)
	near(t, "W1 ball 1 value", f64(w1), 0.160, 5e-4)
}

// Section 6.7: the theorem of Friedgut, Kalai and Naor.
func TestFKN(t *testing.T) {
	near(t, "(1+3^{1/4})^2", math.Pow(1+math.Pow(3, 0.25), 2), 5.36420, 5e-6)
	near(t, "9 (1+3^{1/4})^2", FKNConst, 48.2778, 5e-5)
	near(t, "bound at eps=1/28", FKNDistance(1.0/28)*28, 13.02, 5e-3)
	for e := 1e-6; e <= 1.0/28; e += 1e-4 {
		atMost(t, "(1-m)/2 <= 14 eps", FKNDistance(e), 14*e)
	}
	near(t, "slope at 0", FKNDistance(1e-9)/1e-9, (1+FKNConst/2)/2, 1e-4)
	near(t, "slope decimal", (1+FKNConst/2)/2, 12.57, 5e-3)
	// every Boolean function on 4 bits
	for code := 0; code < 1<<16; code++ {
		v := make([]int64, 16)
		for x := range v {
			v[x] = 1 - 2*int64(code>>x&1)
		}
		eps := 1 - LevelOne(v)
		d := Dist(v)
		atMost(t, "FKN on 4 bits", d, 14*eps)
		if eps < 1 {
			atMost(t, "the bound (1-m)/2", d, math.Max(FKNDistance(eps), 0))
		}
		// Var[l^2] <= 9 (1+3^{1/4})^2 eta
		c := Coeffs(floats(v))
		l := make([]float64, 16)
		for i := 0; i < 4; i++ {
			l[1<<i] = c[1<<i]
		}
		lv := Values(l)
		m2, m4 := 0.0, 0.0
		for _, y := range lv {
			m2 += y * y / 16
			m4 += y * y * y * y / 16
		}
		atMost(t, "Var[l^2]", m4-m2*m2, FKNConst*eps)
	}
	type ex struct {
		m, t               int
		f1, fj, w1, eps, d float64
	}
	for _, e := range []ex{{20, 9, 0.958611, 0.0221786, 0.928772, 0.071228, 0.0206947}, {100, 25, 0.987967, 0, 0.977234, 0.0227656, 0.00601649}} {
		f1, fj, w1, eps, d := Threshold(e.m, e.t)
		near(t, "hat f(1)", f64(f1), e.f1, 5e-7)
		if e.fj > 0 {
			near(t, "hat f(j)", f64(fj), e.fj, 5e-8)
		}
		near(t, "W1", f64(w1), e.w1, 5e-7)
		near(t, "eps", f64(eps), e.eps, 5e-7)
		near(t, "dist", f64(d), e.d, 5e-8)
		atMost(t, "dist <= 14 eps", f64(d), 14*f64(eps))
	}
	for _, e := range [][4]float64{{20, 7, 0.163777, 0.0576591}, {20, 5, 0.272357, 0.131588}, {40, 13, 0.0667426, 0.0192387}, {100, 21, 0.0616356, 0.0176001}} {
		_, _, _, eps, d := Threshold(int(e[0]), int(e[1]))
		near(t, "eps", f64(eps), e[2], 5e-7)
		near(t, "dist", f64(d), e[3], 5e-7)
	}
	// the robust Arrow: 14 * 9/2 = 63
	near(t, "63", 14*4.5, 63, 0)
	// the last line of the proof: (1 + 28 C/54)/2 <= 13.02, and the slope 56 = 14 / (1/4)
	atMost(t, "(1+28C/54)/2", (1+28*FKNConst/54)/2, 13.02)
	near(t, "56", 14/0.25, 56, 0)
	// the example of the section: ratio d/eps and d = Pr[|Y| >= 10]/2
	_, _, _, eps, d := Threshold(20, 9)
	near(t, "d/eps", f64(d)/f64(eps), 0.29, 5e-3)
	tail := new(big.Rat)
	for s := 10; s <= 20; s += 2 {
		tail.Add(tail, SumEquals(20, s))
		tail.Add(tail, SumEquals(20, -s))
	}
	near(t, "d as a tail", f64(d), f64(tail)/2, 1e-15)
	// the figure: ratio to eps/4 for m = 100, below 1.15 from t = 21 on
	_, _, _, e19, d19 := Threshold(100, 19)
	_, _, _, e21, d21 := Threshold(100, 21)
	atMost(t, "t=21 within 15%", 4*f64(d21)/f64(e21), 1.15)
	atMost(t, "t=19 not within 15%", 1.15, 4*f64(d19)/f64(e19))
	// Threshold against a direct Fourier computation: m = 6, t = 3, on 7 bits
	v := make([]float64, 1<<7)
	for x := range v {
		s := 0
		for i := 0; i < 7; i++ {
			w := 1
			if i == 0 {
				w = 3
			}
			s += w * int(sign(x, i))
		}
		v[x] = float64(s / int(math.Abs(float64(s))))
	}
	c := Coeffs(v)
	f1, fj, w1, _, _ := Threshold(6, 3)
	near(t, "hat f(1) direct", c[1], f64(f1), 1e-12)
	near(t, "hat f(j) direct", c[1<<3], f64(fj), 1e-12)
	near(t, "W1 direct", LevelOne(int64s(v)), f64(w1), 1e-12)
}

func int64s(v []float64) []int64 {
	u := make([]int64, len(v))
	for i, y := range v {
		u[i] = int64(y)
	}
	return u
}

// biasedTable returns the probabilities of the 2^n points and the values of phi_S at them, for the bit that is
// sqrt((1-p)/p) with probability p.
func biased(n int, p float64, c []float64) (prob, val []float64) {
	a, b := math.Sqrt((1-p)/p), -math.Sqrt(p/(1-p))
	prob, val = make([]float64, 1<<n), make([]float64, 1<<n)
	for x := range prob {
		prob[x] = 1
		for i := 0; i < n; i++ {
			if x>>i&1 == 1 {
				prob[x] *= p
			} else {
				prob[x] *= 1 - p
			}
		}
		for s, cs := range c {
			term := cs
			for i := 0; i < n; i++ {
				if s>>i&1 == 1 {
					if x>>i&1 == 1 {
						term *= a
					} else {
						term *= b
					}
				}
			}
			val[x] += term
		}
	}
	return
}

func pmoment(prob, val []float64, k float64) float64 {
	m := 0.0
	for i := range prob {
		m += prob[i] * math.Pow(math.Abs(val[i]), k)
	}
	return m
}

// Section 6.8: biased bits.
func TestBiased(t *testing.T) {
	m3, m4 := BiasedBit(0.01)
	near(t, "E X^4", m4, 9703.0/99, 1e-9)
	near(t, "E X^4 decimal", m4, 98.0101, 5e-5)
	near(t, "E X^3", m3, 9.84937, 5e-6)
	near(t, "best rho (2,4)", BestBiasedRho(0.01, 4), 0.300823, 5e-6)
	near(t, "our rho", math.Pow(0.01, 0.25)/2, 0.158114, 5e-7)
	near(t, "near 1/2", BestBiasedRho(0.4999999, 4), 1/math.Sqrt(3), 1e-6)
	// the constants of the proof
	near(t, "2 sqrt(1/2)", 2*math.Sqrt(0.5), 1.4142, 1e-4)
	near(t, "2 (1/2)^{1/4} / 9^{3/4}", 2*math.Pow(0.5, 0.25)/math.Pow(9, 0.75), 0.3237, 5e-5)
	near(t, "6 rho^2 at lambda=1/2", 6*math.Sqrt(0.5)/4, 1.0607, 5e-5)
	near(t, "(1/2)^{1/4}/2", math.Pow(0.5, 0.25)/2, 0.4204, 5e-5)
	r := rand.New(rand.NewPCG(6, 8))
	for range 300 {
		n, p := 1+r.IntN(4), []float64{0.5, 0.3, 0.1, 0.02}[r.IntN(4)]
		k := 0
		c := make([]float64, 1<<n)
		for s := range c {
			if r.IntN(2) == 0 {
				c[s] = r.NormFloat64()
				k = max(k, popcount(s))
			}
		}
		prob, val := biased(n, p, c)
		e2, e4 := pmoment(prob, val, 2), pmoment(prob, val, 4)
		atMost(t, "biased Bonami", e4, math.Pow(9/p, float64(k))*e2*e2)
		rho := math.Pow(p, 0.25) / 2
		tc := make([]float64, len(c))
		for s := range c {
			tc[s] = c[s] * math.Pow(rho, float64(popcount(s)))
		}
		_, tv := biased(n, p, tc)
		atMost(t, "biased noise", math.Pow(pmoment(prob, tv, 4), 0.25), math.Sqrt(e2))
	}
}

// law is a finite law of a real random variable.
type law struct{ val, prob []float64 }

// standard returns the law with the given weights on the given points, moved and scaled to mean 0, variance 1.
func standard(pts, w []float64) law {
	tot, mu, v := 0.0, 0.0, 0.0
	for i := range w {
		tot += w[i]
	}
	p := make([]float64, len(w))
	for i := range w {
		p[i] = w[i] / tot
		mu += p[i] * pts[i]
	}
	for i := range w {
		v += p[i] * (pts[i] - mu) * (pts[i] - mu)
	}
	x := make([]float64, len(pts))
	for i := range pts {
		x[i] = (pts[i] - mu) / math.Sqrt(v)
	}
	return law{x, p}
}

// productMoments returns E[F^2] and E[F^4] for F = sum_S c_S X^S with independent X_i of the given laws.
func productMoments(laws []law, c []float64) (e2, e4 float64) {
	n := len(laws)
	idx := make([]int, n)
	for {
		pr, f := 1.0, 0.0
		for i := 0; i < n; i++ {
			pr *= laws[i].prob[idx[i]]
		}
		for s, cs := range c {
			term := cs
			for i := 0; i < n; i++ {
				if s>>i&1 == 1 {
					term *= laws[i].val[idx[i]]
				}
			}
			f += term
		}
		e2 += pr * f * f
		e4 += pr * f * f * f * f
		i := 0
		for i < n {
			idx[i]++
			if idx[i] < len(laws[i].val) {
				break
			}
			idx[i] = 0
			i++
		}
		if i == n {
			return
		}
	}
}

// Section 6.8 with laws of three or four values, and the numbers of the text.
func TestBiasedGeneral(t *testing.T) {
	near(t, "sqrt 99", math.Sqrt(99), 9.950, 5e-4)
	near(t, "1/sqrt 99", 1/math.Sqrt(99), 0.1005, 5e-5)
	m3, m4 := BiasedBit(0.01)
	atMost(t, "E X^4 <= 1/lambda", m4, 100)
	atMost(t, "E X^3 <= 1/sqrt lambda", m3, 10)
	m3, m4 = BiasedBit(0.1)
	near(t, "E X^3 p=0.1", m3, 0.8/0.3, 1e-12)
	near(t, "E X^4 p=0.1", m4, 0.73/0.09, 1e-12)
	m3, m4 = BiasedBit(0.5)
	near(t, "fair m3", m3, 0, 1e-15)
	near(t, "fair m4", m4, 1, 1e-15)
	// the constants of the two proofs
	a := 2*math.Sqrt(0.5) + 2*math.Pow(0.5, 0.25)/math.Pow(9, 0.75)
	b := 1.0/9 + 2*math.Pow(0.5, 0.25)/math.Pow(9, 0.75)
	atMost(t, "1.7380", a, 1.7380)
	atMost(t, "0.4349", b, 0.4349)
	atMost(t, "0.2103", math.Pow(0.5, 0.25)/4, 0.2103)
	atMost(t, "1.0607", 1.5*math.Sqrt(0.5), 1.0607)
	atMost(t, "1.2710", 1.5*math.Sqrt(0.5)+math.Pow(0.5, 0.25)/4, 1.2710)
	atMost(t, "0.2728", 1.0/16+math.Pow(0.5, 0.25)/4, 0.2728)
	near(t, "uniform fourth moment", 9.0/5, math.Pow(math.Sqrt(3), 4)/5, 1e-12)
	near(t, "best rho / lambda^{1/4} as lambda -> 0", BestBiasedRho(1e-12, 4)/1e-3, 1, 1e-3)
	near(t, "0.3008", BestBiasedRho(0.01, 4), 0.3008, 5e-5)
	near(t, "0.1581", math.Pow(0.01, 0.25)/2, 0.1581, 5e-5)
	// check 3: the bound (16/lambda)^k = 1600^k
	near(t, "rho^-4", math.Pow(math.Pow(0.01, 0.25)/2, -4), 1600, 1e-9)
	r := rand.New(rand.NewPCG(6, 9))
	for range 400 {
		n := 1 + r.IntN(3)
		laws := make([]law, n)
		lambda := 1.0
		for i := range laws {
			m := 2 + r.IntN(3)
			pts, w := make([]float64, m), make([]float64, m)
			for j := range pts {
				pts[j] = r.NormFloat64()
				w[j] = 0.05 + r.Float64()
			}
			laws[i] = standard(pts, w)
			for _, p := range laws[i].prob {
				lambda = math.Min(lambda, p)
			}
		}
		c := make([]float64, 1<<n)
		k := 0
		for s := range c {
			if r.IntN(2) == 0 {
				c[s] = r.NormFloat64()
				k = max(k, popcount(s))
			}
		}
		e2, e4 := productMoments(laws, c)
		atMost(t, "part 1", e4, math.Pow(9/lambda, float64(k))*e2*e2*(1+1e-9))
		rho := math.Pow(lambda, 0.25) / 2
		tc := make([]float64, len(c))
		for s := range c {
			tc[s] = c[s] * math.Pow(rho, float64(popcount(s)))
		}
		_, t4 := productMoments(laws, tc)
		atMost(t, "biased noise", t4, e2*e2*(1+1e-9))
		// part 2: symmetric laws 0 and +-1/sqrt(q) with q >= 1/9, so E X^3 = 0 and E X^4 = 1/q <= 9
		sym := make([]law, n)
		for i := range sym {
			q := 1.0/9 + r.Float64()*(1-1.0/9)
			s := 1 / math.Sqrt(q)
			sym[i] = law{[]float64{-s, 0, s}, []float64{q / 2, 1 - q, q / 2}}
		}
		e2, e4 = productMoments(sym, c)
		atMost(t, "part 2", e4, math.Pow(9, float64(k))*e2*e2*(1+1e-9))
	}
	// part 2 at the edge: q = 1/9 gives E X^4 = 9 exactly
	edge := law{[]float64{-3, 0, 3}, []float64{1.0 / 18, 8.0 / 9, 1.0 / 18}}
	e2, e4 := productMoments([]law{edge}, []float64{0, 1})
	near(t, "edge variance", e2, 1, 1e-12)
	near(t, "edge fourth moment", e4, 9, 1e-12)
}
