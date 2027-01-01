package structured

import (
	"math"
	"math/rand/v2"
	"testing"
)

// near reports whether got is within tol of want, relative to the size of want when it is above 1.
func near(got, want, tol float64) bool {
	return math.Abs(got-want) <= tol*math.Max(1, math.Abs(want))
}

func check(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !near(got, want, tol) {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

var beetle = Leslie([]float64{0, 0, 6}, []float64{0.5, 1.0 / 3})

// Bernardelli's beetle: L^3 = I, the start 6:3:1 is fixed, and the change f_2 = 1 gives a
// primitive matrix with the root of lambda^3 = lambda/2 + 1.
func TestBeetle(t *testing.T) {
	l3 := Mul(beetle, Mul(beetle, beetle))
	for i := range 3 {
		for j := range 3 {
			want := 0.0
			if i == j {
				want = 1
			}
			check(t, "L^3", l3[i][j], want, 1e-15)
		}
	}
	n := MulVec(beetle, []float64{6, 3, 1})
	for i, x := range []float64{6, 3, 1} {
		check(t, "L(6,3,1)", n[i], x, 1e-15)
	}
	f := []float64{0, 1, 6}
	s := []float64{0.5, 1.0 / 3}
	lambda := EulerLotka(f, s)
	check(t, "root", lambda*lambda*lambda-lambda/2-1, 0, 1e-12)
	check(t, "lambda", lambda, 1.1654, 1e-4)
	p, w, _ := Perron(Leslie(f, s))
	check(t, "Perron", p, lambda, 1e-10)
	x := []float64{1, 0, 0}
	for range 200 {
		x = normal(MulVec(Leslie(f, s), x))
	}
	for i := range 3 {
		check(t, "share", x[i], w[i], 1e-8)
	}
}

// The example f = (0, 3, 4.5), s = (1/2, 1/2): lambda = 3/2, w ~ (9, 3, 1)/13, v = (1, 3, 3),
// T = 7/3, R0 = 2.625, and the elasticities 2/7, 1/7 (fertility), 3/7, 1/7 (survival).
func TestThreeClasses(t *testing.T) {
	f, s := []float64{0, 3, 4.5}, []float64{0.5, 0.5}
	lambda, w, v, gen := LeslieVectors(f, s)
	check(t, "lambda", lambda, 1.5, 1e-12)
	check(t, "T", gen, 7.0/3, 1e-12)
	check(t, "R0", LeslieR0(f, s), 2.625, 1e-15)
	for i, x := range []float64{1, 1.0 / 3, 1.0 / 9} {
		check(t, "w", w[i], x, 1e-12)
	}
	for i, x := range []float64{1, 3, 3} {
		check(t, "v", v[i], x, 1e-12)
	}
	a := Leslie(f, s)
	e := Elasticity(a)
	check(t, "e f2", e[0][1], 2.0/7, 1e-9)
	check(t, "e f3", e[0][2], 1.0/7, 1e-9)
	check(t, "e s1", e[1][0], 3.0/7, 1e-9)
	check(t, "e s2", e[2][1], 1.0/7, 1e-9)
	h := SurvivalElasticity(f, s)
	check(t, "h s1", h[0], 3.0/7, 1e-9)
	check(t, "h s2", h[1], 1.0/7, 1e-9)
	split := Zero(3)
	split[1][0], split[2][1] = 0.5, 0.5
	check(t, "R0 split", R0(Leslie(f, []float64{0, 0}), split), 2.625, 1e-9)
}

// Elasticities sum to 1, the survival elasticities do not increase with age and vanish after
// the last fertile age, for random Leslie matrices with classes after the last fertile age.
func TestHamilton(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 1))
	for range 300 {
		m := 3 + rng.IntN(6)
		last := 1 + rng.IntN(m-1)
		f, s := make([]float64, m), make([]float64, m-1)
		for i := range m {
			if i <= last && rng.Float64() < 0.7 {
				f[i] = 3 * rng.Float64()
			}
		}
		f[last] = 0.1 + rng.Float64()
		for i := range s {
			s[i] = 0.05 + 0.95*rng.Float64()
		}
		a := Leslie(f, s)
		e := Elasticity(a)
		sum := 0.0
		for i := range m {
			for j := range m {
				sum += e[i][j]
			}
		}
		check(t, "sum", sum, 1, 1e-8)
		h := SurvivalElasticity(f, s)
		for k := range s {
			check(t, "matrix and Euler-Lotka", h[k], e[k+1][k], 1e-8)
			if k > 0 && h[k] > h[k-1]+1e-12 {
				t.Errorf("increase at %d: %v", k, h)
			}
			if k >= last && h[k] != 0 {
				t.Errorf("after the last fertile age %d: %v", last, h)
			}
		}
		check(t, "EulerLotka is the radius", EulerLotka(f, s), SpectralRadius(a), 1e-6)
	}
}

// irreducible reports whether a >= 0 is irreducible: (I + a)^{n-1} > 0.
func irreducible(a Mat) bool {
	n := len(a)
	b := Identity(n)
	for range n - 1 {
		b = Mul(b, Add(Identity(n), a, 1))
	}
	for i := range n {
		for j := range n {
			if b[i][j] <= 0 {
				return false
			}
		}
	}
	return true
}

// For 1000 random splits A = F + S with A irreducible, rho(S) < 1 and F != 0 (often with
// zero rows), exactly one of 1 < lambda < R0, lambda = R0 = 1, R0 < lambda < 1 holds when
// S != 0, and lambda = R0 when S = 0.
func TestR0Order(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 2))
	done := 0
	for done < 1000 {
		n := 2 + rng.IntN(4)
		f, s := Zero(n), Zero(n)
		zeroS := rng.Float64() < 0.1
		wantZero := zeroS
		for i := range n {
			rowF := rng.Float64() < 0.6
			for j := range n {
				if rowF && rng.Float64() < 0.6 {
					f[i][j] = 2 * rng.Float64()
				}
				if !wantZero && rng.Float64() < 0.5 {
					s[i][j] = rng.Float64() / float64(n)
				}
			}
		}
		if done%5 == 0 && !wantZero { // tune to R0 = 1
			r := R0(f, s)
			if r > 0 {
				f = Add(Zero(n), f, 1/r)
			}
		}
		a := Add(f, s, 1)
		nonzero := false
		zeroS = true
		for i := range n {
			for j := range n {
				nonzero = nonzero || f[i][j] > 0
				zeroS = zeroS && s[i][j] == 0
			}
		}
		if !nonzero || !irreducible(a) || SpectralRadius(s) >= 1 {
			continue
		}
		done++
		lambda, _, v := Perron(a)
		r := R0(f, s)
		// the left vector v of A is a left eigenvector of F (lambda I - S)^{-1} for 1
		m := VecMul(v, Mul(f, Inverse(Add(Add(Zero(n), Identity(n), lambda), s, -1))))
		for i := range n {
			check(t, "v M", m[i], v[i], 1e-7)
		}
		switch {
		case zeroS:
			check(t, "S = 0", r, lambda, 1e-7)
		case math.Abs(r-1) < 1e-9:
			check(t, "lambda = 1", lambda, 1, 1e-7)
		case r > 1:
			if !(1 < lambda && lambda < r) {
				t.Errorf("R0 = %g, lambda = %g", r, lambda)
			}
		default:
			if !(r < lambda && lambda < 1) {
				t.Errorf("R0 = %g, lambda = %g", r, lambda)
			}
		}
	}
}

// The sign of s(F - V) is the sign of rho(F V^{-1}) - 1.
func TestMetzler(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 4))
	for k := range 500 {
		n := 2 + rng.IntN(3)
		f, vm := Zero(n), Zero(n)
		for i := range n {
			for j := range n {
				if rng.Float64() < 0.5 {
					f[i][j] = rng.Float64()
				}
				if i != j && rng.Float64() < 0.5 {
					vm[i][j] = -rng.Float64() / float64(n)
				}
			}
			vm[i][i] = 0.3 + rng.Float64()
			sum := 0.0
			for j := range n {
				if j != i {
					sum -= vm[j][i]
				}
			}
			vm[i][i] += sum // columns of V dominate: V is an M-matrix
		}
		if k%3 == 0 {
			if r := SpectralRadius(Mul(f, Inverse(vm))); r > 0 {
				f = Add(Zero(n), f, 1/r)
			}
		}
		a := Add(f, vm, -1)
		c := 0.0
		for i := range n {
			c = math.Max(c, -a[i][i])
		}
		if !irreducible(Add(a, Identity(n), c+1)) {
			continue
		}
		top := math.Inf(-1)
		for _, z := range Eigenvalues(a) {
			top = math.Max(top, real(z))
		}
		r := SpectralRadius(Mul(f, Inverse(vm)))
		if (top > 1e-9 && r <= 1) || (top < -1e-9 && r >= 1) {
			t.Errorf("s = %g, rho = %g", top, r)
		}
	}
}

// The general relative entropy does not increase along an orbit of a primitive matrix.
func TestEntropyDecreases(t *testing.T) {
	a := Leslie([]float64{0, 1, 6}, []float64{0.5, 1.0 / 3})
	lambda, w, v := Perron(a)
	hs := []func(float64) float64{
		func(x float64) float64 { return x * x },
		func(x float64) float64 { return math.Abs(x - 0.3) },
		func(x float64) float64 { return x * math.Log(x+1e-300) },
	}
	for _, h := range hs {
		n := []float64{10, 0.01, 0.01}
		c := 1.0
		last := Entropy(h, n, v, w, c)
		for range 60 {
			n, c = MulVec(a, n), c*lambda
			e := Entropy(h, n, v, w, c)
			if e > last+1e-12 {
				t.Fatalf("entropy rises from %g to %g", last, e)
			}
			last = e
		}
	}
}

// Loggerhead turtles: lambda = 0.9450 and the stage formulas of Crouse et al. (1987).
func TestTurtle(t *testing.T) {
	lambda, _, _ := Perron(Turtle())
	check(t, "lambda", lambda, 0.9450, 5e-5)
	p, g := Stage(0.7857, 7)
	check(t, "P2", p, 0.7370, 2e-4)
	check(t, "G2", g, 0.0486, 1e-4)
	p, g = Stage(0.6758, 8)
	check(t, "P3", p, 0.6610, 1e-4)
	check(t, "G3", g, 0.0147, 1e-4)
	l1, _, _ := Perron(TurtleWith(3, 0.77, 8))
	check(t, "stage 3 at 0.77", l1, 1, 3e-3)
}

// e^{-rt} B(t) tends to 1 - e^{-beta}(1 + beta/2) for k(a) = c a e^{-a} and a young start.
func TestRenewal(t *testing.T) {
	c := 2.25
	k, r, kappa := Gamma(c)
	check(t, "r", r, 0.5, 1e-15)
	check(t, "kappa", kappa, 4.0/3, 1e-15)
	g, limit := YoungStart(c)
	kt := func(a float64) float64 { return math.Exp(-r*a) * k(a) }
	z := Renewal(g, kt, 0.002, 15000)
	check(t, "limit", z[15000], limit, 2e-5)
	check(t, "limit value", limit, 0.6095, 1e-4)
}

// Two sorts of years: the mean factor 1.225 and the mean logarithm ln(0.9)/2 < 0.
func TestYears(t *testing.T) {
	x, p := []float64{2, 0.45}, []float64{0.5, 0.5}
	mean, ml := Years(x, p)
	check(t, "mean", mean, 1.225, 1e-15)
	check(t, "mean log", ml, math.Log(0.9)/2, 1e-15)
	path := Path(x, p, 100000, rand.New(rand.NewPCG(5, 5)))
	check(t, "slope", path[100000]/100000, ml, 0.01)
}

// The seed bank with a good year in two of three.
func TestSeedBank(t *testing.T) {
	y, p := []float64{3, 0.1}, []float64{2.0 / 3, 1.0 / 3}
	check(t, "best g", BestG(1, y, p), 31.0/54, 1e-8)
	if g := BestG(0.2, y, []float64{0.99, 0.01}); g < 1-1e-6 {
		t.Errorf("E(sigma/Y) <= 1 but g = %g", g)
	}
}
