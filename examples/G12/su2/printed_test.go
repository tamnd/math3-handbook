package su2

import (
	"math"
	"slices"
	"testing"
)

// chi is the character of V_m at the turn by theta = 2t.
func chi(m int, theta float64) float64 {
	var s float64
	for j := 0; j <= m; j++ {
		s += math.Cos(float64(m-2*j) * theta / 2)
	}
	return s
}

const deg = math.Pi / 180

// mean integrates a class function on SU(2) with the density of the text.
// The midpoint rule is exact for the trigonometric polynomials used here.
func mean(f func(t float64) float64) float64 {
	const n = 400
	var s float64
	for i := range n {
		t := (float64(i) + 0.5) * math.Pi / n
		s += f(t) * math.Sin(t) * math.Sin(t)
	}
	return 2 * s / n
}

func TestFormParts(t *testing.T) {
	want := [][]int{
		{0}, {2}, {0, 4}, {2, 6}, {0, 4, 8}, {2, 6, 10}, {0, 4, 8, 12},
		{2, 6, 10, 14}, {0, 4, 8, 12, 16}, {2, 6, 10, 14, 18}, {0, 4, 8, 12, 16, 20},
	}
	for d, w := range want {
		if got := FormParts(d); !slices.Equal(got, w) {
			t.Errorf("degree %d: got %v, want %v", d, got, w)
		}
	}
}

func TestPrintedCharacters(t *testing.T) {
	for _, x := range []struct {
		m           int
		theta, want float64
	}{
		{3, 90, 0}, {6, 90, -1}, {4, 90, -1}, {4, 120, -1}, {4, 180, 1}, {5, 0, 6}, {5, 360, -6},
	} {
		near(t, "character", chi(x.m, x.theta*deg), x.want, 1e-13)
	}
	for m := 0; m <= 8; m++ {
		for n := 0; n <= 8; n++ {
			want := 0.0
			if m == n {
				want = 1
			}
			near(t, "orthonormal", mean(func(t float64) float64 { return chi(m, 2*t) * chi(n, 2*t) }), want, 1e-12)
		}
		sign := 1.0 - 2*float64(m%2)
		near(t, "indicator", mean(func(t float64) float64 { return chi(m, 4*t) }), sign, 1e-12)
	}
	for n, c := range []float64{1, 1, 2, 5, 14, 42} {
		near(t, "Catalan", mean(func(t float64) float64 { return math.Pow(chi(1, 2*t), float64(2*n)) }), c, 1e-11)
	}
}

// The matrix of the turn by 90 degrees on the space of dimension 5.
func TestPrintedMatrix(t *testing.T) {
	q := math.Sqrt(6) / 4
	want := [][]float64{
		{0.25, -0.5, q, -0.5, 0.25},
		{0.5, -0.5, 0, 0.5, -0.5},
		{q, 0, -0.5, 0, q},
		{0.5, 0.5, 0, -0.5, -0.5},
		{0.25, 0.5, q, 0.5, 0.25},
	}
	for j, row := range Wigner(4, TurnY(math.Pi/2)) {
		for k, x := range row {
			near(t, "90 degrees", real(x), want[j][k], 1e-15)
		}
	}
	near(t, "P_2(0)", Legendre(2, 0), -0.5, 1e-15)
	beta := 0.7
	s, c := math.Sincos(beta)
	h := math.Sqrt2
	want = [][]float64{{(1 + c) / 2, -s / h, (1 - c) / 2}, {s / h, c, -s / h}, {(1 - c) / 2, s / h, (1 + c) / 2}}
	for j, row := range Wigner(2, TurnY(beta)) {
		for k, x := range row {
			near(t, "dimension 3", real(x), want[j][k], 1e-15)
		}
	}
}

// The parts of |z| on the sphere. A mean over the sphere is a mean over the
// height z.
func TestPartialSums(t *testing.T) {
	parts := []func(z float64) float64{
		func(z float64) float64 { return 0.5 },
		func(z float64) float64 { return 5.0 / 16 * (3*z*z - 1) },
		func(z float64) float64 { return -3.0 / 128 * (35*z*z*z*z - 30*z*z + 3) },
	}
	mean := func(f func(z float64) float64) float64 {
		const n = 200000
		var s float64
		for i := range n {
			s += f((float64(i) + 0.5) / n)
		}
		return s / n
	}
	for l, p := range parts {
		want := []float64{1.0 / 4, 5.0 / 64, 1.0 / 256}[l]
		near(t, "square", mean(func(z float64) float64 { return p(z) * p(z) }), want, 1e-9)
		near(t, "projection", mean(func(z float64) float64 { return p(z) * z }), want, 1e-9)
		near(t, "harmonic", p(0.3)/p(1), Legendre(2*l, 0.3), 1e-14)
	}
	e := mean(func(z float64) float64 {
		d := z - parts[0](z) - parts[1](z) - parts[2](z)
		return d * d
	})
	near(t, "error", e, 1.0/768, 1e-9)
	near(t, "root", math.Sqrt(e), 0.036, 0.5e-3)
}

func TestFiniteGroups(t *testing.T) {
	type class struct{ angle, size float64 }
	average := func(g []class, f func(theta float64) float64) float64 {
		var s, n float64
		for _, c := range g {
			s += c.size * f(c.angle*deg)
			n += c.size
		}
		return s / n
	}
	cube := []class{{0, 1}, {90, 6}, {120, 8}, {180, 9}}
	for _, x := range []struct {
		m    int
		row  []float64
		norm float64
		inv  float64
	}{
		{0, []float64{1, 1, 1, 1}, 1, 1},
		{2, []float64{3, 1, 0, -1}, 1, 0},
		{4, []float64{5, -1, -1, 1}, 2, 0},
		{6, []float64{7, -1, 1, -1}, 3, 0},
		{8, []float64{9, 1, 0, 1}, 4, 1},
		{10, []float64{11, 1, -1, -1}, 6, 0},
	} {
		for i, c := range cube {
			near(t, "row", chi(x.m, c.angle*deg), x.row[i], 1e-13)
		}
		near(t, "norm", average(cube, func(a float64) float64 { return chi(x.m, a) * chi(x.m, a) }), x.norm, 1e-12)
		near(t, "fixed vectors", average(cube, func(a float64) float64 { return chi(x.m, a) }), x.inv, 1e-12)
	}
	ico := []class{{0, 1}, {72, 12}, {144, 12}, {120, 20}, {180, 15}}
	var first []int
	for m := 2; m <= 36; m += 2 {
		x := average(ico, func(a float64) float64 { return chi(m, a) })
		near(t, "whole", x, math.Round(x), 1e-12)
		if math.Round(x) > 0 {
			first = append(first, m)
		}
	}
	if !slices.Equal(first, []int{12, 20, 24, 30, 32, 36}) {
		t.Errorf("icosahedron: got %v", first)
	}
	near(t, "chi_12", average(ico, func(a float64) float64 { return chi(12, a) }), 1, 1e-12)
}

// The closed formula of the exercise on the coefficients.
func TestClosedFormula(t *testing.T) {
	fact := func(n int) float64 { return math.Gamma(float64(n + 1)) }
	binom := func(n, k int) float64 {
		if k < 0 || k > n {
			return 0
		}
		return math.Round(fact(n) / fact(k) / fact(n-k))
	}
	for a := 0; a <= 6; a++ {
		for b := 0; b <= 6; b++ {
			for r := 0; r <= min(a, b); r++ {
				m := a + b - 2*r
				nu := math.Sqrt(fact(r) * fact(r) * fact(a-r) * fact(b-r) / fact(m) * binom(a+b-r+1, r))
				for j, row := range Couple(a, b, r) {
					for i, got := range row {
						k := j + r - i
						if k < 0 || k > b {
							near(t, "zero", got, 0, 0)
							continue
						}
						var s float64
						for q := 0; q <= r; q++ {
							x := binom(r, q) * binom(a-r, i-q) * binom(b-r, j-i+q)
							if q%2 != 0 {
								x = -x
							}
							s += x
						}
						s *= math.Sqrt(fact(m-j) * fact(j) * fact(a-i) * fact(i) * fact(b-k) * fact(k))
						near(t, "closed formula", got, s/(fact(m)*nu), 1e-13)
					}
				}
			}
		}
	}
}
