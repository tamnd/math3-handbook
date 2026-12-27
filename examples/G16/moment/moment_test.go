package moment

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.15g, want %.15g", name, got, want)
	}
}

func size(m Matrix) float64 {
	s := 0.0
	for _, row := range m {
		for _, z := range row {
			s = math.Max(s, math.Hypot(real(z), imag(z)))
		}
	}
	return s
}

func anti(r *rand.Rand, n int) Matrix {
	g := Gaussian(r, n, n)
	return Combine(0.5, g, -0.5, Adjoint(g))
}

func diag(spec []float64) Matrix {
	m := New(len(spec), len(spec))
	for i, s := range spec {
		m[i][i] = complex(s, 0)
	}
	return m
}

func TestLinearMomentMap(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for n := 1; n <= 4; n++ {
		for k := 1; k <= 3; k++ {
			z, v := Gaussian(r, n, k), Gaussian(r, n, k)
			xi, ze := anti(r, n), anti(r, n)
			mu := Mul(z, Adjoint(z))
			near(t, "zz* is (1/2) omega(xi z, z)", Pair(mu, xi), Omega(Mul(xi, z), z)/2, 1e-12)
			d := Combine(1, Mul(v, Adjoint(z)), 1, Mul(z, Adjoint(v)))
			near(t, "d mu = omega(xi_M, .)", Pair(d, xi), Omega(Mul(xi, z), v), 1e-12)
			near(t, "{mu_xi, mu_ze} = mu_[xi, ze]", Omega(Mul(xi, z), Mul(ze, z)), Pair(mu, Bracket(xi, ze)), 1e-12)
			// The action of U(k) by z g^{-1} has the field -z xi.
			eta := anti(r, k)
			nu := Combine(-1, Mul(Adjoint(z), z), 0, New(k, k))
			near(t, "-z*z", Pair(nu, eta), Omega(Mul(Combine(-1, z, 0, z), eta), z)/2, 1e-12)
			g := RandomUnitary(r, n)
			gz := Mul(g, z)
			e := Combine(1, Mul(gz, Adjoint(gz)), -1, Mul(Mul(g, mu), Adjoint(g)))
			near(t, "equivariance", size(e), 0, 1e-12)
		}
	}
}

func TestUnitary(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n := 1; n <= 6; n++ {
		u := RandomUnitary(r, n)
		near(t, "uu* = 1", size(Combine(1, Mul(u, Adjoint(u)), -1, diag(ones(n)))), 0, 1e-12)
	}
}

func ones(n int) []float64 {
	s := make([]float64, n)
	for i := range s {
		s[i] = 1
	}
	return s
}

// The orbit form on tangent vectors [xi, A]: <A, [xi, ze]>, for diagonal A a
// sum of planes with the factors lambda_j - lambda_k.
func TestOrbitForm(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	spec := []float64{4, 2.5, 1, -1}
	a := diag(spec)
	xi, ze := anti(r, 4), anti(r, 4)
	want := 0.0
	for j := range spec {
		for k := j + 1; k < len(spec); k++ {
			v, w := xi[k][j], ze[k][j]
			want += (spec[j] - spec[k]) * (real(v)*imag(w) - imag(v)*real(w))
		}
	}
	near(t, "orbit form", Pair(a, Bracket(xi, ze)), want, 1e-12)
}

func TestDiagonal(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	spec := []float64{3, 1, 0}
	for i := 0; i < 2000; i++ {
		u := RandomUnitary(r, 3)
		d := Diagonal(u, spec)
		m := Mul(Mul(u, diag(spec)), Adjoint(u))
		for j := range d {
			near(t, "diagonal", d[j], real(m[j][j]), 1e-12)
			if d[j] < 0 || d[j] > 3 {
				t.Errorf("outside the hexagon: %v", d)
			}
		}
		near(t, "trace", d[0]+d[1]+d[2], 4, 1e-12)
	}
}

func TestCloudHull(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	hexagon := Hull([][2]float64{{3, 1}, {3, 0}, {1, 3}, {0, 3}, {1, 0}, {0, 1}, {1, 1}})
	if len(hexagon) != 6 {
		t.Errorf("corners: %v", hexagon)
	}
	near(t, "hexagon", Area(hexagon), 6.5, 1e-12)
	triangle := Hull([][2]float64{{2, 2}, {2, 0}, {0, 2}})
	near(t, "triangle", Area(triangle), 2, 1e-12)
	want := map[int][2]float64{2000: {5.95, 1.98}, 20000: {6.31, 2.00}}
	for _, n := range []int{2000, 20000} {
		a := Area(Hull(Cloud(r, []float64{3, 1, 0}, n)))
		b := Area(Hull(Cloud(r, []float64{2, 2, 0}, n)))
		t.Logf("%d points: hexagon %.4f, triangle %.4f", n, a, b)
		near(t, "hull, spectrum (3, 1, 0)", a, want[n][0], 0.005)
		near(t, "hull, spectrum (2, 2, 0)", b, want[n][1], 0.005)
		if a > 6.5 || b > 2 {
			t.Error("a hull is too large")
		}
	}
}
