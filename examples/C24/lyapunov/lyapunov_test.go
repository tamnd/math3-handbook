package lyapunov

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The pendulum of ex:lyct-converse-pendulum: P has the rows (3/2, 1/2) and
// (1/2, 1/2).
func TestLyapunovPendulum(t *testing.T) {
	a := linsys.Matrix{{0, 1}, {-1, -2}}
	p := LyapunovSolve(a, linsys.Identity(2))
	want := [][]float64{{1.5, 0.5}, {0.5, 0.5}}
	for i := range want {
		for j := range want[i] {
			if !near(p[i][j], want[i][j], 1e-12) {
				t.Fatalf("P = %v", p)
			}
		}
	}
}

// A random stable 3 by 3 matrix: the residual of the equation is small.
func TestLyapunovResidual(t *testing.T) {
	a := linsys.Matrix{{-2, 1, 0}, {0.5, -3, 1}, {0, -1, -1}}
	q := linsys.Matrix{{2, 0, 1}, {0, 1, 0}, {1, 0, 3}}
	p := LyapunovSolve(a, q)
	r := linsys.Mul(linsys.Transpose(a), p)
	s := linsys.Mul(p, a)
	for i := range r {
		for j := range r[i] {
			if !near(r[i][j]+s[i][j], -q[i][j], 1e-10) {
				t.Fatalf("residual at %d %d", i, j)
			}
		}
	}
}

// eq:lyct-sontag-decrease: a + b k = -sqrt(a^2 + |b|^4), and the two forms
// of phi agree.
func TestSontagDecrease(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for n := 0; n < 1000; n++ {
		a := 4 * (rng.Float64() - 0.5)
		b := []float64{rng.NormFloat64(), rng.NormFloat64()}
		k := Sontag(a, b)
		nb := b[0]*b[0] + b[1]*b[1]
		if got := a + b[0]*k[0] + b[1]*k[1]; !near(got, -math.Sqrt(a*a+nb*nb), 1e-12) {
			t.Fatalf("a = %v, b = %v: %v", a, b, got)
		}
		if a < 0 && !near(Phi(a, nb), (a+math.Hypot(a, nb))/nb, 1e-9) {
			t.Fatalf("forms of phi differ at %v %v", a, nb)
		}
	}
	// chk:lyct-clf: x' = -x + u gives k = -(sqrt 2 - 1) x.
	if k := Sontag(-4, []float64{2}); !near(k[0], -(math.Sqrt2-1)*2, 1e-12) {
		t.Fatalf("k = %v", k)
	}
	// ex:lyct-sontag-linear: x' = x + u gives k = -(1 + sqrt 2) x.
	if k := Sontag(1, []float64{1}); !near(k[0], -(1 + math.Sqrt2), 1e-12) {
		t.Fatalf("k = %v", k)
	}
	if Phi(-1, 0) != 0 {
		t.Fatal("phi(-1, 0) is not 0")
	}
}

// exr:lyct-swing-sharp: the bound (4/3)^{3/2} k is attained at the bottom.
func TestSwingSharp(t *testing.T) {
	k := 0.12
	x := []float64{math.Pi, 2 / math.Sqrt(3)}
	if u := math.Abs(SwingLaw(k, x)); !near(u, math.Pow(4.0/3, 1.5)*k, 1e-12) {
		t.Fatalf("u = %v", u)
	}
	// No state with -2 <= E <= 0 gives more.
	best := 0.0
	for i := 0; i <= 400; i++ {
		for j := 0; j <= 400; j++ {
			y := []float64{2 * math.Pi * float64(i) / 400, -2 + 4*float64(j)/400}
			if e := Energy(y); e >= -2 && e <= 0 {
				best = math.Max(best, math.Abs(SwingLaw(k, y)))
			}
		}
	}
	if best > math.Pow(4.0/3, 1.5)*k+1e-12 {
		t.Fatalf("largest |u| %v", best)
	}
}

// ex:lyct-swing-weak and exr:lyct-swing-compute.
func TestSwingUp(t *testing.T) {
	cases := []struct {
		k, theta, omega, enter float64
	}{
		{0.12, 3, 0, 138},
		{0.12, math.Pi, 0.1, 137.354},
		{0.06, math.Pi, 0.1, 269.814},
	}
	for _, c := range cases {
		r := SwingUp(c.k, c.theta, c.omega, 1e-3, 600, 20)
		if !r.Entered || !r.Monotone || math.Abs(r.Enter-c.enter) > 0.5 {
			t.Fatalf("%+v: %+v", c, r)
		}
		if r.MaxU > math.Pow(4.0/3, 1.5)*c.k || r.MaxULin > 0.2 {
			t.Fatalf("controls %v %v", r.MaxU, r.MaxULin)
		}
		if math.Hypot(r.End[0], r.End[1]) > 1e-3 {
			t.Fatalf("end %v", r.End)
		}
	}
	r := SwingUp(0.12, math.Pi, 0.1, 1e-3, 600, 1)
	if !near(r.MaxU, 0.18245, 5e-5) || !near(r.FirstPass[0], 29.46, 0.01) || !near(r.FirstPass[1], 62.51, 0.01) {
		t.Fatalf("%+v", r)
	}
	r = SwingUp(0.12, 3, 0, 1e-3, 600, 1)
	if !near(r.MaxU, 0.1846, 5e-5) || !near(r.FirstPass[0], 25, 0.5) || !near(r.FirstPass[1], 57, 0.5) {
		t.Fatalf("%+v", r)
	}
	if !near(r.AtEnter[0], -0.069, 5e-4) || !near(r.AtEnter[1], 0.048, 5e-4) {
		t.Fatalf("enters at %v", r.AtEnter)
	}
}

// The filter is the projection on the half space of eq:lyct-filter.
func TestFilterProjection(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for n := 0; n < 1000; n++ {
		w := []float64{rng.NormFloat64(), rng.NormFloat64()}
		b := []float64{rng.NormFloat64(), rng.NormFloat64()}
		a, ah := rng.NormFloat64(), rng.NormFloat64()
		k := Filter(w, a, b, ah)
		g := a + b[0]*k[0] + b[1]*k[1] + ah
		if g < -1e-12 {
			t.Fatal("k is not in K(x)")
		}
		// Each point of K(x) is as far from w as k, or further.
		for m := 0; m < 20; m++ {
			z := []float64{k[0] + rng.NormFloat64(), k[1] + rng.NormFloat64()}
			if a+b[0]*z[0]+b[1]*z[1]+ah >= 0 &&
				math.Hypot(z[0]-w[0], z[1]-w[1]) < math.Hypot(k[0]-w[0], k[1]-w[1])-1e-12 {
				t.Fatal("a nearer point of K(x)")
			}
		}
	}
	if k := Filter([]float64{3}, -1, []float64{0}, 0.5); k[0] != 3 {
		t.Fatal("b = 0 must give w")
	}
}

// ex:lyct-car: the strongest braking -2.66 at t = 3.6 + 2.25 ln 1.8, the gap
// tends to 36, and h stays nonnegative up to rounding.
func TestCar(t *testing.T) {
	r := RunCar(100, 30, 1, 1e-3, 60)
	umin := -50.0 / 9 * math.Pow(1.8, -1.25)
	if !near(r.MinU, umin, 1e-3) || !near(r.AtMin, 3.6+2.25*math.Log(1.8), 0.01) {
		t.Fatalf("%+v, want %v", r, umin)
	}
	if !near(r.D, 36, 1e-3) || !near(r.V, 20, 1e-3) || r.MinH < -1e-9 {
		t.Fatalf("%+v", r)
	}
	// chk:lyct-safety: at d = 50 and v = 25 with lambda = 0.5 the bound is
	// -2.5 / 1.8.
	k := Filter([]float64{0}, 20-25, []float64{-1.8}, 0.5*(50-1.8*25))
	if !near(k[0], -2.5/1.8, 1e-12) {
		t.Fatalf("k = %v", k)
	}
}
