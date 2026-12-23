package systems

import (
	"math"
	"math/rand"
	"testing"
)

// point gives a random point of R^n with 1/4 <= |x| <= 1.
func point(n int, r *rand.Rand) []float64 {
	for {
		x := make([]float64, n)
		for i := range x {
			x[i] = 2*r.Float64() - 1
		}
		if s := Norm(x); s >= 0.25 && s <= 1 {
			return x
		}
	}
}

// scaled is the residual without the scale: |x|^(1+gamma) |R(x)|.
func scaled(b Coupling, gamma float64, x []float64) float64 {
	r := Norm(x)
	return math.Pow(r, 1+gamma) * Norm(Residual(b, Power(gamma), x, 1e-3*r))
}

func TestDeGiorgi(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n, want := range map[int]float64{3: 1.1362, 4: 1.6712, 5: 2.1899} {
		g, m := Exponent(n), float64(n)
		if math.Abs(g-want) > 5e-5 || g <= 1 || 2*g >= m {
			t.Errorf("n = %d: exponent %.5f", n, g)
		}
		if e := g*(m-g)*((2*m-2)*(2*m-2)+1) - m*m*(m-1)*(m-1); math.Abs(e) > 1e-10 {
			t.Errorf("n = %d: identity of the exponent, error %g", n, e)
		}
		for k := 0; k < 20; k++ {
			x := point(n, r)
			if s := scaled(DeGiorgi(n), g, x); s > 1e-6 {
				t.Errorf("n = %d: residual %g at the exponent", n, s)
			}
			for _, d := range []float64{-0.05, -0.02, 0.02, 0.05} {
				p := g + d
				exact := math.Abs((m-1)*(m-1)*(m-2*p)*(m-2*p) - p*(m-p))
				s := scaled(DeGiorgi(n), p, x)
				if math.Abs(s-exact) > 1e-6 || s < 0.1 {
					t.Errorf("n = %d, exponent + %g: residual %g, exact %g", n, d, s, exact)
				}
				if k == 0 {
					t.Logf("n = %d, exponent + %5.2f: residual %.4f", n, d, s)
				}
			}
		}
	}
}

// The largest value of |xi|^2 + (B : xi)^2 for |xi| = 1 is 1 + |B|^2.
func TestLargestValue(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for n, want := range map[int]float64{3: 19, 4: 49, 5: 101} {
		b := DeGiorgi(n)(point(n, r))
		if v := 1 + dot(b, b); math.Abs(v-want) > 1e-10 {
			t.Errorf("n = %d: %g", n, v)
		}
		for k := 0; k < 1000; k++ {
			x := zero(n)
			for i := range x {
				for j := range x {
					x[i][j] = r.NormFloat64()
				}
			}
			c := dot(b, x)
			if v := 1 + c*c/dot(x, x); v < 1 || v > want {
				t.Errorf("n = %d: value %g", n, v)
			}
		}
	}
}

func TestGiustiMiranda(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for n := 3; n <= 6; n++ {
		for k := 0; k < 20; k++ {
			if s := scaled(GiustiMiranda(Power(1)), 1, point(n, r)); s > 1e-6 {
				t.Errorf("n = %d: residual %g", n, s)
			}
		}
	}
}

func TestScaledEnergy(t *testing.T) {
	hedgehog := Power(1)
	for _, r := range []float64{1, 0.5, 0.25, 0.125} {
		zero := ScaledEnergy(hedgehog, []float64{0, 0, 0}, r, 10)
		if math.Abs(zero-8*math.Pi) > 1e-6 {
			t.Errorf("energy at 0, radius %g: %g", r, zero)
		}
		g := Exponent(3)
		rough := ScaledEnergy(Power(g), []float64{0, 0, 0}, r, 12)
		if e := 4 * math.Pi * (2 + (1-g)*(1-g)) / (3 - 2*g) * math.Pow(r, 2-2*g); math.Abs(rough/e-1) > 0.05 {
			t.Errorf("De Giorgi's field, radius %g: %g, exact %g", r, rough, e)
		}
		if r == 1 {
			continue
		}
		// 4 pi / r times the integral of s log((1+s)/(1-s)) from 0 to r
		exact := 4 * math.Pi / r * (r - (1-r*r)/2*math.Log((1+r)/(1-r)))
		one := ScaledEnergy(hedgehog, []float64{0, 0, 1}, r, 24)
		if math.Abs(one/exact-1) > 5e-3 {
			t.Errorf("energy at e_3, radius %g: %g, exact %g", r, one, exact)
		}
		t.Logf("r = %5.3f: %.4f at 0, %.4f at e_3 (exact %.4f)", r, zero, one, exact)
	}
}

func TestClampedBody(t *testing.T) {
	const lambda, mu = 1.5, 1.0
	old := 0.0
	for n := 8; n <= 64; n *= 2 {
		p := Body{n, lambda, mu}
		v := p.Solve(func(x, y float64) [2]float64 {
			s, c := math.Sin(math.Pi*x)*math.Sin(math.Pi*y), math.Cos(math.Pi*x)*math.Cos(math.Pi*y)
			return [2]float64{(lambda + 3*mu) * math.Pi * math.Pi * s, -(lambda + mu) * math.Pi * math.Pi * c}
		})
		worst := 0.0
		for k := range v {
			x, y := float64(k%(n+1))/float64(n), float64(k/(n+1))/float64(n)
			worst = math.Max(worst, math.Hypot(v[k][0]-math.Sin(math.Pi*x)*math.Sin(math.Pi*y), v[k][1]))
		}
		t.Logf("N = %d: error %.6f", n, worst)
		if n > 8 && (old/worst < 3.6 || old/worst > 4.4) {
			t.Errorf("N = %d: the error falls by the factor %g", n, old/worst)
		}
		old = worst
	}
}

// Korn's inequality with the constant 2, in the discrete space: with lambda = 0
// and mu = 1/2 the energy is the integral of |e(v)|^2.
func TestKorn(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	const n = 16
	for k := 0; k < 50; k++ {
		v := make([][2]float64, (n+1)*(n+1))
		for j := 1; j < n; j++ {
			for i := 1; i < n; i++ {
				v[j*(n+1)+i] = [2]float64{r.NormFloat64(), r.NormFloat64()}
			}
		}
		w := Body{n, 0, 0.5}.Forces(v)
		strain, full := 0.0, 0.0
		for a := range v {
			strain += v[a][0]*w[a][0] + v[a][1]*w[a][1]
		}
		for j := 0; j < n; j++ {
			for i := 0; i < n; i++ {
				q := j*(n+1) + i
				for c := 0; c < 2; c++ {
					for _, d := range []float64{v[q+1][c] - v[q][c], v[q+n+1][c] - v[q][c],
						v[q+n+2][c] - v[q+n+1][c], v[q+n+2][c] - v[q+1][c]} {
						full += d * d / 2
					}
				}
			}
		}
		if full > 2*strain*(1+1e-12) || strain > full*(1+1e-12) {
			t.Errorf("energies %g and %g", full, strain)
		}
	}
}

// The exponent as the zero of the residual, for the coupling k B with
// k = 1/2, 1 and 2. The sign of the residual is its direction along x.
func TestExponentByBisection(t *testing.T) {
	x := []float64{0.3, 0.5, 0.4, 0.2, 0.1}
	for n := 3; n <= 5; n++ {
		m := float64(n)
		for _, k := range []float64{0.5, 1, 2} {
			lo, hi := 0.1, m/2
			for hi-lo > 1e-9 {
				p := (lo + hi) / 2
				y := x[:n]
				if dot([][]float64{Residual(Radial(k*(m-2), k*m), Power(p), y, 1e-3*Norm(y))}, [][]float64{y}) > 0 {
					lo = p
				} else {
					hi = p
				}
			}
			want := m / 2 * (1 - 1/math.Sqrt(4*k*k*(m-1)*(m-1)+1))
			t.Logf("n = %d, k = %g: exponent %.5f", n, k, lo)
			if math.Abs(lo-want) > 1e-6 {
				t.Errorf("n = %d, k = %g: exponent %.6f, exact %.6f", n, k, lo, want)
			}
		}
	}
}
