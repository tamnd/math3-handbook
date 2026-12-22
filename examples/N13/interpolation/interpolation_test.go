package interpolation

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

var inf = math.Inf(1)

// want fails unless x and w differ by at most tol.
func want(t *testing.T, name string, x, w, tol float64) {
	t.Helper()
	if !(math.Abs(x-w) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", name, x, w)
	}
}

// h is the matrix of the examples, with the rows (1, 1) and (1, -1).
var h = Real([]float64{1, 1}, []float64{1, -1})

// Example ex:hip-real-complex and the check of alg:hip-norm.
func TestTwoByTwo(t *testing.T) {
	want(t, "real, inf to 1", Lower(h, inf, 1, false, 20, 50), 2, 1e-12)
	// From l^inf to l^1 each vector of modulus 1 with argument t gives
	// |1+e^{it}| + |1-e^{it}|, which is largest at t = pi/2.
	want(t, "complex, (1, i)", Norm(Mul(h, []complex128{1, 1i}), 1), 2*math.Sqrt2, 1e-12)
	for k := 0; k <= 1000; k++ {
		x := []complex128{1, cmplx.Exp(complex(0, 2*math.Pi*float64(k)/1000))}
		if v := Norm(Mul(h, x), 1); v > 2*math.Sqrt2+1e-12 {
			t.Errorf("value %g above 2 sqrt 2", v)
		}
	}
	want(t, "1 to inf", Lower(h, 1, inf, true, 20, 50), 1, 1e-12)
	want(t, "real, 4 to 4/3", Lower(h, 4, 4.0/3, false, 20, 400), math.Sqrt(3), 1e-10)
	phi := (1 + math.Sqrt(5)) / 2
	x := []complex128{complex(phi, 0), 1}
	want(t, "at (phi, 1)", Norm(Mul(h, x), 4.0/3)/Norm(x, 4), math.Sqrt(3), 1e-12)
	want(t, "complex, 4 to 4/3", Lower(h, 4, 4.0/3, true, 20, 400), 2, 1e-6)
	want(t, "2^(3/4)", math.Pow(2, 0.75), 1.6818, 5e-5)
	want(t, "2 to 2", Lower(h, 2, 2, true, 20, 50), math.Sqrt2, 1e-12)
}

// On a grid of the segment from (0, 1) to (1/2, 1/2) the real norm lies
// between the chord 2^{1-t} and the complex norm 2^{3/2-2t}, with t = 1/p.
func TestSegment(t *testing.T) {
	for k := 1; k < 10; k++ {
		s := float64(k) / 20
		re := Lower(h, 1/s, 1/(1-s), false, 10, 200)
		co := Lower(h, 1/s, 1/(1-s), true, 10, 200)
		want(t, "complex, (1, i)", Norm(Mul(h, []complex128{1, 1i}), 1/(1-s))/math.Pow(2, s), math.Pow(2, 1.5-2*s), 1e-12)
		want(t, "complex", co, math.Pow(2, 1.5-2*s), 1e-3)
		if re < math.Pow(2, 1-s)-1e-12 || re > co {
			t.Errorf("t = %g: real norm %g", s, re)
		}
	}
}

func random(r *rand.Rand, m, n int, cplx bool) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]complex128, n)
		for j := range a[i] {
			if cplx {
				a[i][j] = complex(r.NormFloat64(), r.NormFloat64())
			} else {
				a[i][j] = complex(r.Float64()+0.01, 0)
			}
		}
	}
	return a
}

// singular returns the largest singular value of A: the square root of the
// largest eigenvalue of the real symmetric matrix of size 2n that stands for
// A*A, by Jacobi rotations.
func singular(a Matrix) float64 {
	n := len(a[0])
	s := make([][]float64, 2*n)
	for i := range s {
		s[i] = make([]float64, 2*n)
	}
	for j := 0; j < n; j++ {
		for k := 0; k < n; k++ {
			var g complex128
			for i := range a {
				g += cmplx.Conj(a[i][j]) * a[i][k]
			}
			s[j][k], s[n+j][n+k] = real(g), real(g)
			s[j][n+k], s[n+j][k] = -imag(g), imag(g)
		}
	}
	for range 12 {
		for p := 0; p < 2*n; p++ {
			for q := p + 1; q < 2*n; q++ {
				if s[p][q] == 0 {
					continue
				}
				th := 0.5 * math.Atan2(2*s[p][q], s[q][q]-s[p][p])
				c, d := math.Cos(th), math.Sin(th)
				for k := range s {
					x, y := s[k][p], s[k][q]
					s[k][p], s[k][q] = c*x-d*y, d*x+c*y
				}
				for k := range s {
					x, y := s[p][k], s[q][k]
					s[p][k], s[q][k] = c*x-d*y, d*x+c*y
				}
			}
		}
	}
	big := 0.0
	for i := range s {
		big = math.Max(big, s[i][i])
	}
	return math.Sqrt(big)
}

func TestSingular(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for range 20 {
		a := random(r, 4, 3, true)
		want(t, "l^2 to l^2", Lower(a, 2, 2, true, 1, 1000), singular(a), 1e-6)
	}
}

// columns is the norm from l^1 to l^q, the largest norm of a column.
func columns(a Matrix, q float64) float64 {
	best := 0.0
	for j := range a[0] {
		c := make([]complex128, len(a))
		for i := range a {
			c[i] = a[i][j]
		}
		best = math.Max(best, Norm(c, q))
	}
	return best
}

// rows is the norm from l^p to l^inf, the largest norm of a row in l^{p'}.
func rows(a Matrix, p float64) float64 {
	best := 0.0
	for _, r := range a {
		best = math.Max(best, Norm(r, Conj(p)))
	}
	return best
}

// The theorem of Riesz and Thorin for a hundred random complex matrices.
func TestRieszThorin(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	worst := 0.0
	for range 100 {
		a := random(r, 3, 3, true)
		ends := []struct{ p0, q0, m0, p1, q1, m1 float64 }{
			{1, 1, columns(a, 1), inf, inf, rows(a, inf)},
			{1, inf, columns(a, inf), 2, 2, singular(a)},
			{1, 1.5, columns(a, 1.5), 3, inf, rows(a, 3)},
			{2, 2, singular(a), inf, inf, rows(a, inf)},
		}
		for _, e := range ends {
			for _, th := range []float64{0.25, 0.5, 0.8} {
				p := 1 / ((1-th)/e.p0 + th/e.p1)
				q := 1 / ((1-th)/e.q0 + th/e.q1)
				v := Lower(a, p, q, true, 2, 40) / (math.Pow(e.m0, 1-th) * math.Pow(e.m1, th))
				worst = math.Max(worst, v)
				if v > 1+1e-9 {
					t.Errorf("ratio %g at p = %g, q = %g", v, p, q)
				}
			}
		}
	}
	t.Logf("largest ratio %.4f", worst)
}

// The values of the method never fall, and for positive entries and p >= q
// all starts lead to one value. The limit satisfies the equation of
// prop:hip-power.
func TestPower(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for range 50 {
		a := random(r, 3, 4, true)
		x := []complex128{1, 0.5, -0.3i, 0.2}
		last := 0.0
		for k := 0; k < 60; k++ {
			v, _ := Power(a, x, 3, 1.7, k)
			if v < last-1e-12 {
				t.Errorf("value falls from %g to %g", last, v)
			}
			last = v
		}
	}
	for range 50 {
		a := random(r, 4, 3, false)
		p, q := 3.0, 2.0
		v, x := Power(a, []complex128{1, 1, 1}, p, q, 200)
		w, _ := Power(a, []complex128{0.01, 1, 5}, p, q, 200)
		want(t, "two starts", w, v, 1e-10)
		if m := Lower(a, p, q, true, 30, 100); m > v+1e-10 {
			t.Errorf("value %g above the norm %g", m, v)
		}
		y := Mul(a, x)
		for i := range y {
			y[i] = complex(math.Pow(real(y[i]), q-1), 0)
		}
		z := MulAdj(a, y)
		for j := range z {
			want(t, "equation", real(z[j]), math.Pow(v, q)*math.Pow(real(x[j]), p-1), 1e-9)
		}
	}
	// For p < q the method can stop below the norm.
	id := Real([]float64{1, 0}, []float64{0, 1})
	v, _ := Power(id, []complex128{1, 1}, 2, 4, 100)
	want(t, "identity, l^2 to l^4", v, math.Pow(2, -0.25), 1e-12)
	want(t, "identity, best start", Lower(id, 2, 4, false, 3, 100), 1, 1e-12)
	want(t, "2^(-1/4)", math.Pow(2, -0.25), 0.8409, 5e-5)
}

// The matrix of ex:hip-power, and its values.
func TestPowerExample(t *testing.T) {
	a := Real([]float64{1, 2}, []float64{3, 4})
	for k, w := range []float64{3.162278, 6.089615, 6.089672} {
		v, _ := Power(a, []complex128{1, 0}, 3, 2, k)
		want(t, "value", v, w, 5e-7)
	}
	v, x := Power(a, []complex128{1, 0}, 3, 2, 50)
	want(t, "limit", v, 6.089671801, 5e-10)
	want(t, "x_1", real(x[0]), 0.719185, 5e-7)
	want(t, "x_2", real(x[1]), 0.856362, 5e-7)
	n, _ := Power(a, []complex128{1, 1}, 2, 2, 50)
	want(t, "l^2", n, math.Sqrt(15+math.Sqrt(221)), 1e-12)
	// The bound of the theorem of Riesz and Thorin between (2, 2) and (inf, 2).
	m, _ := Power(a, []complex128{1, 1}, inf, 2, 5)
	want(t, "l^inf to l^2", m, math.Sqrt(58), 1e-12)
	want(t, "bound", math.Pow(n, 2.0/3)*math.Pow(m, 1.0/3), 6.1042, 5e-5)
}

func TestConstants(t *testing.T) {
	want(t, "Beckner 4/3", Beckner(4.0/3, 1), 0.9367, 5e-5)
	want(t, "Beckner 3/2", Beckner(1.5, 1), 0.9532, 5e-5)
	want(t, "Beckner 2", Beckner(2, 1), 1, 1e-15)
	for _, c := range [][2]float64{{1.01, 194.91}, {1.1, 19.469}, {4.0 / 3, 7.6673}, {1.5, 6.6039}, {1.75, 7.1670}, {1.9, 9.9573}} {
		_, _, v := Marcinkiewicz(1, 1, 2, 2, 2-2/c[0])
		want(t, "constant", v, c[1], 6e-3)
		want(t, "closed form", v, 2*math.Pow(c[0]/(c[0]-1)+c[0]/(2-c[0]), 1/c[0]), 1e-9)
	}
	low, at := inf, 0.0
	for k := 1; k < 10000; k++ {
		p := 1 + float64(k)/10000
		if _, _, c := Marcinkiewicz(1, 1, 2, 2, 2-2/p); c < low {
			low, at = c, p
		}
	}
	want(t, "least constant", low, 6.5275, 5e-5)
	want(t, "its exponent", at, 1.567, 5e-4)
	// The end points (1, 1) and (inf, inf) give 2 p'^{1/p}.
	_, _, c := Marcinkiewicz(1, 1, inf, inf, 0.5)
	want(t, "maximal function, p = 2", c, 2*math.Sqrt2, 1e-12)
}

// exr:hip-hilbert-compute: the Hilbert matrix of size n on l^p.
func TestHilbert(t *testing.T) {
	table := map[float64][]float64{2: {1.7519, 2.1827, 2.3220}, 3: {1.8337, 2.3538, 2.5287}}
	for p, row := range table {
		lim := math.Pi / math.Sin(math.Pi/p)
		for i, n := range []int{10, 100, 300} {
			ones := make([]complex128, n)
			for j := range ones {
				ones[j] = 1
			}
			v, _ := Power(Hilbert(n), ones, p, p, 40)
			want(t, "norm", v, row[i], 6e-5)
			if v >= lim {
				t.Errorf("norm %g above the limit %g", v, lim)
			}
		}
	}
	want(t, "limit, p = 3", math.Pi/math.Sin(math.Pi/3), 3.6276, 5e-5)
}
