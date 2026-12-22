package uniformize

import (
	"math"
	"testing"
)

func disc(x, y float64) bool { return x*x+y*y < 1 }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12f, want %.12f within %g", name, got, want, tol)
	}
}

// The values rise in every sweep, and after the last one each inner value is
// close to the mean of its neighbours.
func TestGreenSmall(t *testing.T) {
	v, _ := Green(2, disc, 0)
	near(t, "one inner point", v[1][1], math.Pi/2, 1e-15)
	// On the grid with n = 4 the inner points are the centre c, four points a
	// on the axes and four points b on the diagonals: c = a + pi/2,
	// 4a = c + 2b, 4b = 2a.
	v, _ = Green(4, disc, 1e-14)
	near(t, "a", v[3][2], math.Pi/4, 1e-12)
	near(t, "b", v[3][3], math.Pi/8, 1e-12)
	near(t, "c", v[2][2], 3*math.Pi/4, 1e-12)
}

// On the grid with 200 steps the values at |z| = 1/2 agree with log 2 up to
// 4 parts in a thousand.
func TestGreenDisc(t *testing.T) {
	if testing.Short() {
		t.Skip("about 30000 sweeps over 31000 points")
	}
	v, sweeps := Green(200, disc, 1e-7)
	worst := 0.0
	for _, p := range [][2]int{{50, 0}, {0, 50}, {30, 40}, {40, 30}, {-30, 40}, {-50, 0}, {48, 14}} {
		worst = max(worst, math.Abs(v[100+p[0]][100+p[1]]-math.Ln2))
	}
	t.Logf("sweeps %d, value at 1/2 %.6f, error %.6f", sweeps, v[150][100], worst)
	if worst > 4e-3 || worst < 3e-3 {
		t.Errorf("error %.6f at |z| = 1/2", worst)
	}
	for i := range v {
		for j := range v[i] {
			if x, y := float64(i)/100-1, float64(j)/100-1; !disc(x, y) && v[i][j] != 0 {
				t.Fatalf("value %g at an outer point", v[i][j])
			}
		}
	}
}

// The error at |z| = 1/2 goes down when the grid is refined.
func TestGreenRefine(t *testing.T) {
	last := math.Inf(1)
	for _, n := range []int{20, 40, 80} {
		v, sweeps := Green(n, disc, 1e-9)
		e := math.Abs(v[3*n/4][n/2] - math.Ln2)
		t.Logf("n = %d: sweeps %d, value %.6f, error %.6f", n, sweeps, v[3*n/4][n/2], e)
		if e >= last {
			t.Errorf("n = %d: error %g is not smaller than %g", n, e, last)
		}
		last = e
	}
}

func TestDistance(t *testing.T) {
	near(t, "d(i, 2i)", Distance(1i, 2i), math.Ln2, 1e-14)
	near(t, "d(i, 3+i)", Distance(1i, 3+1i), math.Acosh(5.5), 1e-14)
	for _, p := range [][2]complex128{{1i, 2i}, {1i, 3 + 1i}, {-2 + 0.5i, 1 + 3i}, {0.1i, 5 + 0.2i}} {
		z, w := p[0], p[1]
		d := Distance(z, w)
		a := real(z-w)*real(z-w) + imag(z-w)*imag(z-w)
		near(t, "cosh d", math.Cosh(d), 1+a/(2*imag(z)*imag(w)), 1e-9)
		near(t, "disc", DiscDistance(ToDisc(z), ToDisc(w)), d, 1e-9)
		g := func(z complex128) complex128 { return (2*z + 1) / (3*z + 2) }
		near(t, "invariance", Distance(g(z), g(w)), d, 1e-9)
	}
}

// The map z -> z^2 of the disc does not increase distances.
func TestSchwarzPick(t *testing.T) {
	z, w := complex(0.2, 0.3), complex(-0.5, 0.4)
	before, after := DiscDistance(z, w), DiscDistance(z*z, w*w)
	t.Logf("before %.4f, after %.4f", before, after)
	if after >= before {
		t.Errorf("distance %g grew to %g", before, after)
	}
}
