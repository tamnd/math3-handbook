package stablest

import (
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D9/noise"
	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol || math.IsNaN(got) {
		t.Errorf("%s = %.12g, want %.12g within %g", name, got, want, tol)
	}
}

var rhos = []float64{-0.95, -0.689, -0.3, 0.1, 0.5, 0.9, 0.99}

func grid(step float64) []float64 {
	var g []float64
	for a := step; a < 1-step/2; a += step {
		g = append(g, a)
	}
	return g
}

// Section 10.2: the two formulas for Lambda agree, and its values and rules.
func TestLambda(t *testing.T) {
	for _, r := range rhos {
		for _, a := range append(grid(0.05), 0.001, 0.999) {
			for _, b := range append(grid(0.05), 0.002, 0.998) {
				l := Lambda(r, a, b)
				near(t, "two formulas", l, LambdaByX(r, a, b), 1e-12)
				near(t, "symmetry", l, Lambda(r, b, a), 1e-13)
				near(t, "a - Lambda_{-rho}(a, 1-b)", l, a-Lambda(-r, a, 1-b), 1e-12)
				if l < math.Max(0, a+b-1)-1e-14 || l > math.Min(a, b)+1e-14 {
					t.Errorf("Lambda_%v(%v, %v) = %v out of the Frechet bounds", r, a, b, l)
				}
				if r >= 0 && l < a*b-1e-14 || r < 0 && l > a*b+1e-14 {
					t.Errorf("Lambda_%v(%v, %v) = %v on the wrong side of ab", r, a, b, l)
				}
			}
		}
		near(t, "Sheppard", Lambda(r, 0.5, 0.5), 0.25+math.Asin(r)/(2*math.Pi), 1e-14)
	}
	near(t, "Lambda_0", Lambda(0, 0.3, 0.7), 0.21, 1e-15)
	near(t, "Lambda_1/2(1/2, 1/2)", Lambda(0.5, 0.5, 0.5), 1.0/3, 1e-14)
	near(t, "Lambda_1/2(1/10, 1/10)", Lambda(0.5, 0.1, 0.1), 0.0324015, 1e-7)
	near(t, "Lambda_1/2(1/10, 1/10) by x", LambdaByX(0.5, 0.1, 0.1), 0.0324015, 1e-7)
	near(t, "Lambda at the edge", Lambda(0.5, 1, 0.3), 0.3, 0)
	// the derivatives in a and in rho, by central differences
	const h = 1e-5
	for _, r := range []float64{-0.6, 0.2, 0.7} {
		for _, a := range grid(0.1) {
			for _, b := range grid(0.1) {
				p := Partial(r, a, b)
				near(t, "d/da", (Lambda(r, a+h, b)-Lambda(r, a-h, b))/(2*h), p, 1e-8)
				if p < 0 || p > 1 {
					t.Errorf("partial %v out of [0, 1]", p)
				}
				s, u := PhiInv(a), PhiInv(b)
				near(t, "d/drho", (Lambda(r+h, a, b)-Lambda(r-h, a, b))/(2*h), Density2(r, s, u), 1e-8)
			}
		}
	}
}

// Section 10.2: a half-line and an interval round 0, both of measure 1/2, at rho = 1/2.
func TestTwoSets(t *testing.T) {
	c := PhiInv(0.75)
	near(t, "c", c, 0.67449, 5e-6)
	near(t, "interval", IntervalPair(0.5, -c, c, -c, c), 0.27660, 5e-6)
	near(t, "half-line", IntervalPair(0.5, -30, 0, -30, 0), 1.0/3, 1e-13)
}

// Section 10.3: the formulas for the second derivatives, and the signs of the matrix.
func TestMatrix(t *testing.T) {
	const h = 1e-4
	for _, r := range []float64{-0.7, -0.2, 0.1, 0.5, 0.9} {
		for _, a := range grid(0.1) {
			for _, b := range grid(0.1) {
				aa, ab, bb := Hessian(r, a, b)
				l := func(x, y float64) float64 { return Lambda(r, x, y) }
				faa := (l(a+h, b) - 2*l(a, b) + l(a-h, b)) / (h * h)
				fbb := (l(a, b+h) - 2*l(a, b) + l(a, b-h)) / (h * h)
				fab := (l(a+h, b+h) - l(a+h, b-h) - l(a-h, b+h) + l(a-h, b-h)) / (4 * h * h)
				tol := 1e-4 * (1 + math.Abs(aa) + math.Abs(bb))
				near(t, "J_aa", faa, aa, tol)
				near(t, "J_bb", fbb, bb, tol)
				near(t, "J_ab", fab, ab, tol)
				_, hi, lo := Matrix(r, a, b)
				scale := math.Abs(hi) + math.Abs(lo)
				if r > 0 && (lo >= 0 || hi > 1e-12*scale) {
					t.Errorf("rho = %v at (%v, %v): eigenvalues %v, %v", r, a, b, hi, lo)
				}
				if r < 0 && (hi <= 0 || lo < -1e-12*scale) {
					t.Errorf("rho = %v at (%v, %v): eigenvalues %v, %v", r, a, b, hi, lo)
				}
				// the Hessian of J itself has a negative determinant: J is not concave
				if aa*bb-ab*ab >= 0 {
					t.Errorf("Hessian of J at (%v, %v) has determinant %v", a, b, aa*bb-ab*ab)
				}
			}
		}
	}
	// the example of Section 10.3 at the centre of the square for rho = 1/2
	aa, ab, _ := Hessian(0.5, 0.5, 0.5)
	near(t, "J_aa centre", aa, -0.57735, 5e-6)
	near(t, "J_ab centre", ab, 1.15470, 5e-6)
	m, hi, lo := Matrix(0.5, 0.5, 0.5)
	near(t, "M_ab centre", m[0][1], 0.57735, 5e-6)
	near(t, "M eigenvalue 0", hi, 0, 1e-12)
	near(t, "M eigenvalue", lo, -1.15470, 5e-6)
	near(t, "Hessian eigenvalue +", aa+ab, 0.57735, 5e-6)
	near(t, "Hessian eigenvalue -", aa-ab, -1.73205, 5e-6)
}

// Section 10.4: the function of the proof increases from the interval value to Lambda_{1/2}(1/2, 1/2) = 1/3.
func TestFlow(t *testing.T) {
	c := PhiInv(0.75)
	prev := IntervalPair(0.5, -c, c, -c, c)
	want := []float64{0.3024, 0.3199, 0.3292, 0.3328, 0.3333}
	for i, s := range []float64{0.1, 0.25, 0.5, 1, 2} {
		v := FlowValue(0.5, s, -c, c, -c, c, 0.05)
		near(t, "flow", v, want[i], 5e-5)
		if v <= prev || v > 1.0/3 {
			t.Errorf("flow at t = %v is %v after %v", s, v, prev)
		}
		prev = v
	}
}

// Section 10.5: the smallest value of 4 Lambda_rho(mu, mu) - 4 mu + 1 is at mu = 1/2, for every rho.
func TestMinimum(t *testing.T) {
	for _, r := range rhos {
		m := 4*Lambda(r, 0.5, 0.5) - 1
		near(t, "value at 1/2", m, 2/math.Pi*math.Asin(r), 1e-13)
		for _, mu := range grid(0.01) {
			if v := 4*Lambda(r, mu, mu) - 4*mu + 1; v < m-1e-13 {
				t.Errorf("rho = %v, mu = %v: %v below %v", r, mu, v, m)
			}
		}
	}
	// the promise of the front matter: rho = 1/2 gives Pr[same result] at most 2/3 for small influences
	near(t, "agreement", (1+(4*Lambda(0.5, 0.5, 0.5)-1))/2, 2.0/3, 1e-14)
}

// Sections 10.5 and 10.6: the size of the error term, and the rational result.
func TestNumbers(t *testing.T) {
	near(t, "psi(1e-6)", Psi(1e-6), 0.19006, 5e-6)
	near(t, "psi(e^-e)", Psi(math.Exp(-math.E)), 1/math.E, 1e-14)
	near(t, "Guilbaud", 0.75+3/(2*math.Pi)*math.Asin(1.0/3), 0.91226, 5e-6)
	near(t, "Lambda_{-1/3}", 4*Lambda(-1.0/3, 0.5, 0.5)-1, 2/math.Pi*math.Asin(-1.0/3), 1e-14)
	// Section 10.8: the boundary of a half-line and of an interval of measure 1/2
	c := PhiInv(0.75)
	near(t, "phi(0)", Density(0), 0.39894, 5e-6)
	near(t, "2 phi(c)", 2*Density(c), 0.63555, 5e-6)
	// the lower bound of the proof: (a - Lambda_{cos theta}(a, a))/theta >= exp(-s^2/(1 + cos theta))/(2 pi)
	for _, a := range []float64{0.1, 0.5, 0.8} {
		s := PhiInv(a)
		for _, th := range []float64{0.01, 0.1, 0.5, 1.2} {
			lhs := (a - Lambda(math.Cos(th), a, a)) / th
			if lhs < math.Exp(-s*s/(1+math.Cos(th)))/(2*math.Pi)-1e-12 {
				t.Errorf("a = %v, theta = %v: %v", a, th, lhs)
			}
		}
		near(t, "limit", (a-Lambda(math.Cos(1e-4), a, a))/1e-4, Density(s)/math.Sqrt(2*math.Pi), 1e-6)
	}
}

// Section 10.7: the quotient of the cut test and the constant of Goemans and Williamson.
func TestQuotient(t *testing.T) {
	lo, hi, rho, q := GoemansWilliamson()
	if hi-lo > 1e-15 || lo < 2.3311223 || hi > 2.3311224 {
		t.Errorf("theta* in [%v, %v]", lo, hi)
	}
	near(t, "theta*", (lo+hi)/2, 2.33112237, 1e-8)
	near(t, "rho*", rho, -0.68915774, 1e-8)
	near(t, "q*", q, 0.87856720, 1e-8)
	// on [pi/2, pi], 1 - cos >= 1 and |k| <= 2, so |dq/dtheta| <= 4/pi < 1.3, and the interval moves q by less than 2e-15
	for th := math.Pi / 2; th <= math.Pi; th += 1e-5 {
		if v := 2 * th / (math.Pi * (1 - math.Cos(th))); v < q-1e-13 {
			t.Errorf("theta = %v: %v below q*", th, v)
		}
	}
	near(t, "-1/4", Quotient(-0.25), 0.92869, 5e-6)
	near(t, "-1/2", Quotient(-0.5), 8.0/9, 1e-14)
	near(t, "-0.689", Quotient(-0.689), 0.878567, 5e-7)
	near(t, "-0.9", Quotient(-0.9), 0.90151, 5e-6)
	// for rho >= 0 the quotient is at least 1
	for r := 0.0; r < 1; r += 0.001 {
		if Quotient(r) < 1-1e-14 {
			t.Errorf("quotient %v at %v", Quotient(r), r)
		}
	}
	// the dictator passes with probability (1 - rho)/2: its stability is rho
	d := walsh.Values(4, func(x int) int64 { return 1 - 2*int64(x&1) })
	r := big.NewRat(-2, 3)
	acc := new(big.Rat).Sub(big.NewRat(1, 1), noise.Stability(d, r))
	acc.Mul(acc, big.NewRat(1, 2))
	if acc.Cmp(big.NewRat(5, 6)) != 0 {
		t.Errorf("dictator passes with %v", acc)
	}
}

// Section 10.1: the table of balanced functions on 15 bits at rho = 1/2.
func TestTable(t *testing.T) {
	want := []struct {
		stab string
		inf  *big.Rat
	}{
		{"0.500000", big.NewRat(1, 1)},
		{"0.499881", big.NewRat(8191, 8192)},
		{"0.489262", big.NewRat(4043, 4096)},
		{"0.405956", big.NewRat(6721, 8192)},
		{"0.322350", big.NewRat(1641, 8192)},
		{"0.346046", big.NewRat(429, 2048)},
	}
	for i, e := range Table() {
		if Mean(e.Values).Sign() != 0 {
			t.Errorf("%s is not balanced", e.Name)
		}
		s := noise.Stability(e.Values, big.NewRat(1, 2)).FloatString(6)
		if s != want[i].stab {
			t.Errorf("%s: Stab = %s, want %s", e.Name, s, want[i].stab)
		}
		if m := MaxInfluence(e.Values); m.Cmp(want[i].inf) != 0 {
			t.Errorf("%s: MaxInf = %v, want %v", e.Name, m, want[i].inf)
		}
	}
}

// Section 10.5 and the exercise on low-degree influences: their sum is at most k Var[f].
func TestLowDegree(t *testing.T) {
	v := walsh.Values(9, walsh.Majority(9))
	for k := 1; k <= 9; k++ {
		sum := new(big.Rat)
		for _, r := range LowDegreeInfluences(v, k) {
			sum.Add(sum, r)
		}
		if sum.Cmp(big.NewRat(int64(k), 1)) > 0 {
			t.Errorf("k = %d: sum %v", k, sum)
		}
		if k == 9 {
			all := new(big.Rat)
			for _, r := range noise.Influences(v) {
				all.Add(all, r)
			}
			if sum.Cmp(all) != 0 {
				t.Errorf("k = n: %v against %v", sum, all)
			}
		}
	}
}

// Section 10.7 and its exercise: the triangle, and the answer of the check.
func TestCut(t *testing.T) {
	// every cut of the triangle cuts at most 2 of its 3 edges
	best := 0
	for m := 0; m < 8; m++ {
		cut := 0
		for j := 0; j < 3; j++ {
			if (m>>j)&1 != (m>>((j+1)%3))&1 {
				cut++
			}
		}
		if cut > best {
			best = cut
		}
	}
	if best != 2 {
		t.Errorf("Opt(K3) = %d/3", best)
	}
	sdp := (1 - math.Cos(2*math.Pi/3)) / 2
	near(t, "SDP(K3)", sdp, 0.75, 1e-15)
	near(t, "Opt/SDP", (2.0/3)/sdp, 8.0/9, 1e-15)
	near(t, "q(-1/2)", Quotient(-0.5), 8.0/9, 1e-15)
	// the check: x1 x2 and -Maj3 at rho = -1/2
	r := big.NewRat(-1, 2)
	accept := func(v []int64) *big.Rat {
		a := new(big.Rat).Sub(big.NewRat(1, 1), noise.Stability(v, r))
		return a.Mul(a, big.NewRat(1, 2))
	}
	prod := walsh.Values(3, func(x int) int64 { return (1 - 2*int64(x&1)) * (1 - 2*int64((x>>1)&1)) })
	if a := accept(prod); a.Cmp(big.NewRat(3, 8)) != 0 {
		t.Errorf("x1 x2 passes with %v", a)
	}
	maj := walsh.Values(3, func(x int) int64 {
		s := 0
		for j := 0; j < 3; j++ {
			s += 1 - 2*((x>>j)&1)
		}
		if s > 0 {
			return -1
		}
		return 1
	})
	if a := accept(maj); a.Cmp(big.NewRat(45, 64)) != 0 {
		t.Errorf("-Maj3 passes with %v", a)
	}
}

// Section 10.8: the formula a - Lambda_{cos theta}(a, a) = (1/(2 pi)) int_0^theta exp(-s^2/(1 + cos u)) du with
// s = Phi^{-1}(a), its lower bound, and the numbers of the figure and of the check.
func TestBoundary(t *testing.T) {
	for _, a := range []float64{0.1, 0.3, 0.5, 0.8} {
		s := PhiInv(a)
		for _, th := range []float64{0.05, 0.3, 1.0, math.Pi/2 - 0.01} {
			left := a - Lambda(math.Cos(th), a, a)
			right := integrate(func(u float64) float64 { return math.Exp(-s * s / (1 + math.Cos(u))) }, 0, th, 8) /
				(2 * math.Pi)
			near(t, "a - Lambda", left, right, 1e-9)
			if low := th * math.Exp(-s*s/(1+math.Cos(th))) / (2 * math.Pi); left < low-1e-12 {
				t.Errorf("a = %g, theta = %g: %g below the bound %g", a, th, left, low)
			}
		}
	}
	s := PhiInv(0.3)
	r := math.Sqrt(2 * math.Log(1/0.7))
	near(t, "s", s, -0.524401, 1e-6)
	near(t, "R", r, 0.844600, 1e-6)
	near(t, "strip", Phi(s+0.3)-Phi(s), 0.1113, 1e-4)
	near(t, "ring", math.Exp(-r*r/2)-math.Exp(-(r+0.3)*(r+0.3)/2), 0.1806, 1e-4)
	near(t, "phi(s)", Density(s), 0.34769, 1e-5)
	near(t, "disc boundary", r*0.7, 0.59122, 1e-5)
	r2 := math.Sqrt(2 * math.Ln2)
	near(t, "disc of measure 1/2", r2/2, 0.58871, 1e-5)
	near(t, "phi(0)", Density(0), 0.39894, 1e-5)
}

// Section 10.5: the constants of the theorem, the error at eps = 1e-6, and the dictator.
func TestTheorem(t *testing.T) {
	c := func(rho float64) float64 { return 9 + 3/(1-rho) }
	l := math.Log(1e6)
	if k := math.Floor(l / math.Log(81)); k != 3 {
		t.Errorf("k(1e-6) = %v", k)
	}
	near(t, "6 psi(1e-6)", 6*Psi(1e-6), 1.14037, 5e-6)
	near(t, "C_{1/2} psi(1e-6)", c(0.5)*Psi(1e-6), 2.85092, 5e-6)
	// gamma = 6 psi <= 1/2 exactly when L >= L0, and L0 lies in (45, 46)
	if 6*math.Log(45)/45 <= 0.5 || 6*math.Log(46)/46 > 0.5 {
		t.Errorf("the threshold of gamma moved")
	}
	// the case gamma = 6 psi: the error is at most (3 rho/(1 - rho) + 4 sqrt 5) psi <= C_rho psi
	for _, r := range rhos {
		if r < 0 {
			continue
		}
		for _, L := range []float64{46, 100, 1e3, 1e5} {
			psi := math.Log(L) / L
			g := 6 * psi
			err := g*r/(2*(1-r)) + 4*math.Sqrt(5)*math.Exp(-g*L/6)
			if err > c(r)*psi+1e-15 {
				t.Errorf("rho = %v, L = %v: %v > %v", r, L, err, c(r)*psi)
			}
		}
	}
	// the smallest L with C_{1/2} psi <= 1/100, by bisection; then eps = exp(-L)
	lo, hi := 100.0, 1e6
	for i := 0; i < 200; i++ {
		m := (lo + hi) / 2
		if 15*math.Log(m)/m <= 0.01 {
			hi = m
		} else {
			lo = m
		}
	}
	near(t, "L for 1/100", hi, 14358, 1)
	near(t, "digits", hi/math.Log(10), 6236, 1)
	// the dictator (1 + x_1)/2 at rho = 1/2: stability 3/8 against Lambda = 1/3
	near(t, "dictator", (1+0.5)/4-Lambda(0.5, 0.5, 0.5), 1.0/24, 1e-14)
	// F = (1 + r G)/2 with r = 1 - gamma: Pr[F outside [0, 1]] and E[dist^2]
	for _, w := range []struct{ gamma, out, d2 float64 }{{0, 0.31731, 0.037670}, {0.1, 0.26652, 0.023764}} {
		r := 1 - w.gamma
		b := 1 / r
		tail := (1+b*b)*(1-Phi(b)) - b*Density(b) // the integral of (x - b)^2 phi(x) over x > b
		near(t, "outside", 2*(1-Phi(b)), w.out, 5e-6)
		near(t, "dist^2", r*r/2*tail, w.d2, 5e-7)
		if w.gamma == 0.1 {
			near(t, "norm", math.Sqrt(r*r/2*tail), 0.154, 5e-4)
		}
		// the same mean by a sum over a grid
		sum := 0.0
		for _, x := range grid(1e-4) {
			z := PhiInv(x)
			if v := math.Abs(r*z) - 1; v > 0 {
				sum += v * v / 4
			}
		}
		near(t, "dist^2 by grid", sum*1e-4, w.d2, 5e-4)
	}
}

// Section 10.6: the constant of the corollary on elections, and the machine of the front matter.
func TestElections(t *testing.T) {
	c := 9 + 3/(1-1.0/3)
	near(t, "C'", c, 13.5, 1e-14)
	near(t, "3 C'", 3*c, 40.5, 1e-14)
	near(t, "Stab_{1/2} bound", 4*Lambda(0.5, 0.5, 0.5)-1, 1.0/3, 1e-14)
	near(t, "agreement", (1+1.0/3)/2+30.0/900, 0.7, 1e-14)
	near(t, "alike gap", 7.0/9+4/(9*math.Pi)-(0.75+3/(2*math.Pi)*math.Asin(1.0/3)), 0.00699, 5e-6)
}

// The numbers of Section 10.1, of the checks and of the exercises.
func TestExercises(t *testing.T) {
	// the column "same result" of the table of Section 10.1 is (1 + Stab)/2
	for _, w := range [][2]float64{{0.5, 0.75}, {0.499881, 0.749941}, {0.489262, 0.744631}, {0.405956, 0.702978}, {0.346046, 0.673023}, {0.322350, 0.661175}} {
		near(t, "agreement", (1+w[0])/2, w[1], 1e-6)
	}
	near(t, "machine 0.9", 0.5+math.Asin(0.8)/math.Pi, 0.79517, 5e-6)
	near(t, "Lambda_{-1/2}(1/2, 1/2)", Lambda(-0.5, 0.5, 0.5), 1.0/6, 1e-14)
	near(t, "rational bound", 0.75+3/(2*math.Pi)*math.Asin(1.0/3), 0.912260, 5e-7)
	near(t, "Lambda_0.9(1/2, 1/2)", Lambda(0.9, 0.5, 0.5), 0.42822, 5e-6)
	near(t, "Stab_0.9[(1 + x1 x2)/2]", 0.25+0.81/4, 0.4525, 1e-15)
	near(t, "psi(0.01)", Psi(0.01), 0.33162, 5e-6)
	near(t, "C_0.9 psi(0.01)", (9+3/(1-0.9))*Psi(0.01), 12.93, 5e-3)
	for _, w := range []struct{ eps, k float64 }{{0.01, 1}, {1e-4, 2}, {1e-6, 3}} {
		if k := math.Floor(math.Log(1/w.eps) / math.Log(81)); k != w.k {
			t.Errorf("k(%v) = %v", w.eps, k)
		}
	}
	// two half-lines |z| >= c with measure 1/2: 1 - 2/2 + Pr[G in I, G' in I]
	c := PhiInv(0.75)
	near(t, "half-lines", 1-1+IntervalPair(0.5, -c, c, -c, c), 0.27660, 5e-6)
	// (a - Lambda_rho(a, a))/sqrt(1 - rho) tends to I(a)/sqrt(pi)
	a := 0.3
	limit := Density(PhiInv(a)) / math.Sqrt(math.Pi)
	near(t, "I(0.3)/sqrt(pi)", limit, 0.196165, 5e-7)
	rho := 1 - 1e-8
	near(t, "surface limit", (a-Lambda(rho, a, a))/math.Sqrt(1-rho), limit, 1e-4)
}
