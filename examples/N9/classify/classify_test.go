package classify

import (
	"math"
	"math/rand"
	"testing"
)

const eps = 1e-12

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.15g, want %.15g", name, got, want)
	}
}

func two(a, b, c float64) Matrix { return Matrix{{a, b}, {b, c}} }

// The table of Section 1.8, and the checks of Sections 1.3 and 1.4.
func TestTable(t *testing.T) {
	for _, c := range []struct {
		m    Matrix
		lam  []float64
		name string
	}{
		{two(1, 2, 1), []float64{3, -1}, "hyperbolic"},
		{two(1, -1, 1), []float64{2, 0}, "parabolic"},
		{two(-0.25, 0, 1), []float64{1, -0.25}, "hyperbolic"},
		{Matrix{{0, 1, 1}, {1, 0, 1}, {1, 1, 0}}, []float64{2, -1, -1}, "hyperbolic"},
		{two(1-0.8*0.8, 0, 1), []float64{1, 0.36}, "elliptic"},
		{two(1, 2, 1), []float64{3, -1}, "hyperbolic"},
		{two(1, 1, 1), []float64{2, 0}, "parabolic"},
		{two(1, 0, 1), []float64{1, 1}, "elliptic"},
		{Matrix{{1, 2, 0}, {2, 1, 0}, {0, 0, 2}}, []float64{3, 2, -1}, "hyperbolic"},
		{Matrix{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, -1, 0}, {0, 0, 0, -1}}, []float64{1, 1, -1, -1}, "none"},
		{two(0, 0, 0), []float64{0, 0}, "not of order 2"},
	} {
		lam, _ := Eigen(c.m)
		for i := range lam {
			near(t, "eigenvalue", lam[i], c.lam[i], 1e-14)
		}
		if name, _, _, _ := Type(c.m, eps); name != c.name {
			t.Errorf("%v: type %s, want %s", c.m, name, c.name)
		}
	}
}

// prop:pcl-invariant and prop:pcl-sylvester: the type of M and of J M J^T
// agree in 100 random cases. The matrices M have chosen signs, with zero
// eigenvalues in some cases, and J has a determinant of size at least 0.1.
func TestInvariance(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	seen := map[string]int{}
	for done := 0; done < 100; {
		n := 2 + r.Intn(3)
		base, first, second := make(Matrix, n), make(Matrix, n), make(Matrix, n)
		for i := 0; i < n; i++ {
			base[i], first[i], second[i] = make([]float64, n), make([]float64, n), make([]float64, n)
			sign := float64(1 - 2*r.Intn(2))
			if i == 0 && r.Intn(3) == 0 {
				sign = 0
			}
			base[i][i] = sign * (0.5 + r.Float64())
			for k := 0; k < n; k++ {
				first[i][k], second[i][k] = 2*r.Float64()-1, 2*r.Float64()-1
			}
		}
		if math.Abs(det(first)) < 0.1 || math.Abs(det(second)) < 0.1 {
			continue
		}
		done++
		m := Transform(first, base)
		name0, p0, n0, z0 := Type(base, eps)
		name1, p1, n1, z1 := Type(m, eps)
		name2, p2, n2, z2 := Type(Transform(second, m), eps)
		if name0 != name1 || name1 != name2 || p0 != p1 || p1 != p2 || n0 != n1 || n1 != n2 || z0 != z1 || z1 != z2 {
			t.Errorf("case %d: %s, %s and %s", done, name0, name1, name2)
		}
		seen[name0]++
	}
	for _, name := range []string{"elliptic", "parabolic", "hyperbolic", "none"} {
		if seen[name] == 0 {
			t.Errorf("no case of type %s", name)
		}
	}
}

func det(m Matrix) float64 {
	n := len(m)
	if n == 1 {
		return m[0][0]
	}
	sum, sign := 0.0, 1.0
	for k := 0; k < n; k++ {
		var minor Matrix
		for i := 1; i < n; i++ {
			row := append([]float64(nil), m[i][:k]...)
			minor = append(minor, append(row, m[i][k+1:]...))
		}
		sum += sign * m[0][k] * det(minor)
		sign = -sign
	}
	return sum
}

// The canonical forms of the text to 1e-12: ex:pcl-wave-variables for c = 3,
// the exercises exr:pcl-parabolic-form and exr:pcl-hyperbolic-form at
// x = 0.7, ex:pcl-tricomi at y = -0.25, and ex:pcl-three.
func TestCanonicalForms(t *testing.T) {
	same := func(name string, got, want Matrix) {
		t.Helper()
		for i := range want {
			for k := range want {
				near(t, name, got[i][k], want[i][k], eps)
			}
		}
	}
	same("wave", Transform(two2(1, 3, 1, -3), two(9, 0, -1)), two(0, 18, 0))
	same("parabolic", Transform(two2(1, 1, 1, 0), two(1, -1, 1)), two(0, 0, 1))
	same("parabolas", Transform(two2(-0.7, 1, 0.7, 1), two(1, 0, -0.49)), two(0, -0.98, 0))
	same("Tricomi", Transform(two2(1, -0.5, 1, 0.5), two(-0.25, 0, 1)), two(0, -0.5, 0))
	three := Matrix{{0, 1, 1}, {1, 0, 1}, {1, 1, 0}}
	same("three", Transform(Normal(three, eps), three), Matrix{{1, 0, 0}, {0, -1, 0}, {0, 0, -1}})
	for _, m := range []Matrix{two(1, 2, 1), two(1, -1, 1), two(2, 1, 3)} {
		lam, _ := Eigen(m)
		got := Transform(Normal(m, eps), m)
		want := two(0, 0, 0)
		for i, l := range lam {
			if math.Abs(l) > eps {
				want[i][i] = math.Copysign(1, l)
			}
		}
		same("normal form", got, want)
	}
}

func two2(a, b, c, d float64) Matrix { return Matrix{{a, b}, {c, d}} }

// pit:pcl-sign: slopes 3 and -1 for u_xx + 2u_xy - 3u_yy = 0. Then
// exr:pcl-type-constant and the grid of exr:pcl-mach with its angles.
func TestSlopes(t *testing.T) {
	low, high, _ := Slopes(1, 1, -3)
	near(t, "low", low, -1, 1e-15)
	near(t, "high", high, 3, 1e-15)
	low, high, _ = Slopes(1, 2, 1)
	near(t, "low", low, 2-math.Sqrt(3), 1e-14)
	near(t, "high", high, 2+math.Sqrt(3), 1e-14)
	slope := map[int][2]float64{6: {1.508, 56.4}, 7: {1.021, 45.6}, 8: {0.801, 38.7}, 9: {0.668, 33.7}, 10: {0.577, 30.0}}
	for i := 0; i <= 10; i++ {
		mach := 0.2 * float64(i)
		a := 1 - mach*mach
		name, _, _, _ := Type(two(a, 0, 1), eps)
		want := "elliptic"
		if i == 5 {
			want = "parabolic"
		} else if i > 5 {
			want = "hyperbolic"
			_, m, ok := Slopes(a, 0, 1)
			if !ok {
				t.Fatalf("M = %.1f: no slopes", mach)
			}
			near(t, "slope", m, slope[i][0], 5e-4)
			angle := math.Atan(m)
			near(t, "angle", angle*180/math.Pi, slope[i][1], 0.05)
			near(t, "sine of the angle", math.Sin(angle), 1/mach, 1e-12)
		}
		if name != want {
			t.Errorf("M = %.1f: type %s, want %s", mach, name, want)
		}
	}
}

// Sections 1.5 and 1.8: the sizes in Hadamard's example and the growth
// factors, with two digits.
func TestGrowth(t *testing.T) {
	for _, c := range []struct{ n, y, want float64 }{
		{10, 1, 1.1e3}, {100, 1, 1.3e41}, {31, 1, 4.7e11}, {314, 1, 3.7e133}, {100, 0.1, 1.1e2},
	} {
		near(t, "growth factor", math.Pow(10, Growth(c.n, c.y))/c.want, 1, 0.05)
	}
	near(t, "small argument", math.Pow(10, Growth(1, 1)), math.Sinh(1), 1e-14)
	near(t, "size at y = 1", math.Exp(-10)*math.Pow(10, Growth(100, 1))/6.10e36, 1, 1e-3)
	near(t, "size at y = 0.1", math.Exp(-10)*math.Pow(10, Growth(100, 0.1)), 0.0050, 5e-5)
	near(t, "size of the data", math.Exp(-10), 4.54e-5, 5e-8)
	near(t, "rounding error, n = 41", 1e-16*math.Pow(10, Growth(41, 1)), 0.78, 5e-3)
	near(t, "rounding error, n = 42", 1e-16*math.Pow(10, Growth(42, 1)), 2.1, 5e-2)
	if g := Growth(1e6, 1); math.IsInf(g, 0) || math.IsNaN(g) {
		t.Errorf("overflow for n = 1e6: %v", g)
	}
}
