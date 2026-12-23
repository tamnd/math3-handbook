package subgroups

import (
	"errors"
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %g, want %g", name, got, want)
	}
}

func TestReturns(t *testing.T) {
	want := map[int]float64{1: 0.4142, 2: -0.1716, 5: 0.0711, 12: -0.0294, 29: 0.0122, 70: -0.0051}
	for n, h := range want {
		near(t, "return", Return(math.Sqrt2, n), h, 0.5e-4)
	}
	for n := 1; n < 12; n++ {
		if math.Abs(Return(math.Sqrt2, n)) <= math.Abs(Return(math.Sqrt2, 12)) {
			t.Errorf("the return %d is closer than the return 12", n)
		}
	}
	near(t, "length", math.Hypot(3, 2), 3.606, 0.5e-3)
	near(t, "strands", 1/math.Sqrt(13), 0.277, 0.5e-3)
}

func TestDimensions(t *testing.T) {
	for _, c := range []struct {
		name      string
		got, want int
	}{
		{"V_2(R^4)", StiefelDimension(4, 2, false), 5},
		{"V_2(C^3)", StiefelDimension(3, 2, true), 8},
		{"Gr(2,4) over R", FlagDimension([]int{2, 2}, false), 4},
		{"flags in C^3", FlagDimension([]int{1, 1, 1}, true), 6},
		{"flags in R^4", FlagDimension([]int{1, 1, 1, 1}, false), 6},
		{"flags in R^3", FlagDimension([]int{1, 1, 1}, false), 3},
		{"U(4)/(U(2)U(1)U(1))", FlagDimension([]int{2, 1, 1}, true), 10},
	} {
		if c.got != c.want {
			t.Errorf("%s: dimension %d, want %d", c.name, c.got, c.want)
		}
	}
	for n := 1; n < 8; n++ {
		for k := 0; k <= n; k++ {
			if StiefelDimension(n, k, false) != k*(2*n-k-1)/2 || StiefelDimension(n, k, true) != k*(2*n-k) {
				t.Errorf("Stiefel manifold of %d-frames in dimension %d", k, n)
			}
		}
	}
}

// Conjugation of SL(2,R) on its Lie algebra: the orbit dimensions are 0 and 2.
func TestAdjoint(t *testing.T) {
	basis := []Matrix{
		formAction([][]int64{{0, 1}, {0, 0}}, 2, 2),
		formAction([][]int64{{0, 0}, {1, 0}}, 2, 2),
		formAction([][]int64{{1, 0}, {0, -1}}, 2, 2),
	}
	// The forms of degree 2 are the adjoint representation. A form a x^2 + b x y + c y^2.
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 50; i++ {
		f := Form{{2, 0, 0}: r.Int63n(7) - 3, {1, 1, 0}: r.Int63n(7) - 3, {0, 2, 0}: r.Int63n(7) - 3}
		want := 2
		if f[[3]int{2, 0, 0}] == 0 && f[[3]int{1, 1, 0}] == 0 && f[[3]int{0, 2, 0}] == 0 {
			want = 0
		}
		if got := FormOrbitDimension(f, 2, 2); got != want {
			t.Errorf("form %v: %d, want %d", f, got, want)
		}
	}
	if len(basis) != len(slBasis(2)) {
		t.Error("basis of sl(2)")
	}
}

func TestBinaryCubics(t *testing.T) {
	x3, x2y, y3 := [3]int{3, 0, 0}, [3]int{2, 1, 0}, [3]int{0, 3, 0}
	for _, c := range []struct {
		f    Form
		want int
	}{{Form{}, 0}, {Form{x3: 1}, 2}, {Form{x2y: 1}, 3}, {Form{x3: 1, y3: 1}, 3}} {
		if got := FormOrbitDimension(c.f, 2, 3); got != c.want {
			t.Errorf("%v: %d, want %d", c.f, got, c.want)
		}
	}
}

func TestTernaryCubics(t *testing.T) {
	for _, c := range []struct {
		name string
		f    Form
		want int
	}{
		{"0", Form{}, 0},
		{"x^3", Form{{3, 0, 0}: 1}, 3},
		{"x^2 y", Form{{2, 1, 0}: 1}, 5},
		{"x^3 + y^3", Form{{3, 0, 0}: 1, {0, 3, 0}: 1}, 6},
		{"xyz", Form{{1, 1, 1}: 1}, 6},
		{"x(x^2 + yz)", Form{{3, 0, 0}: 1, {1, 1, 1}: 1}, 7},
		{"y(x^2 - yz)", Form{{2, 1, 0}: 1, {0, 2, 1}: -1}, 7},
		{"y^2 z - x^3 - x^2 z", Form{{0, 2, 1}: 1, {3, 0, 0}: -1, {2, 0, 1}: -1}, 8},
		{"y^2 z - x^3", Form{{0, 2, 1}: 1, {3, 0, 0}: -1}, 8},
		{"x^3 + y^3 + z^3", Form{{3, 0, 0}: 1, {0, 3, 0}: 1, {0, 0, 3}: 1}, 8},
	} {
		if got := FormOrbitDimension(c.f, 3, 3); got != c.want {
			t.Errorf("%s: %d, want %d", c.name, got, c.want)
		}
	}
}

func TestPolarExample(t *testing.T) {
	a := Mat{{2, 1}, {0, 1}}
	h := 1 / math.Sqrt(10)
	want := Mat{{complex(3*h, 0), complex(h, 0)}, {complex(-h, 0), complex(3*h, 0)}}
	near(t, "entry 1", 3*h, 0.9487, 0.5e-4)
	near(t, "entry 2", h, 0.3162, 0.5e-4)
	s := []float64{(math.Sqrt(10) + math.Sqrt2) / 2, (math.Sqrt(10) - math.Sqrt2) / 2}
	near(t, "singular value 1", s[0], 2.2882, 0.5e-4)
	near(t, "singular value 2", s[1], 0.8740, 0.5e-4)
	near(t, "tau", (s[0]-1)/(s[0]+1), 0.39177, 0.5e-5)
	table := []float64{0.3626, 0.04825, 1.111e-3, 6.160e-7, 1.897e-13}
	x := a
	for k := 1; k <= 5; k++ {
		var err error
		if x, err = step(x); err != nil {
			t.Fatal(err)
		}
		e := NewtonError(s, k)
		near(t, "table", e/table[k-1], 1, 5e-4)
		if k <= 4 {
			// the operator norm of the error, from the largest eigenvalue of E*E
			near(t, "operator norm", opNorm2(x, want)/e, 1, 1e-6)
		}
	}
	if d := x.Dist(want); d > 1e-12 {
		t.Errorf("after five steps the error is %g", d)
	}
	u, k, err := Polar(a, 1e-6)
	if err != nil || k != 5 || u.Dist(want) > 1e-12 {
		t.Errorf("Polar: %d steps, error %v", k, err)
	}
	p := u.Star().Mul(a)
	near(t, "P11", real(p[0][0]), 6*h, 1e-12)
	near(t, "P12", real(p[0][1]), 2*h, 1e-12)
	near(t, "P22", real(p[1][1]), 4*h, 1e-12)
}

// opNorm2 returns the operator norm of the real 2 by 2 matrix a - b.
func opNorm2(a, b Mat) float64 {
	var e [2][2]float64
	for i := range e {
		for j := range e {
			e[i][j] = real(a[i][j] - b[i][j])
		}
	}
	s := e[0][0]*e[0][0] + e[0][1]*e[0][1] + e[1][0]*e[1][0] + e[1][1]*e[1][1]
	d := e[0][0]*e[1][1] - e[0][1]*e[1][0]
	return math.Sqrt((s + math.Sqrt(math.Max(0, s*s-4*d*d))) / 2)
}

// svd returns the singular values of a and the unitary factor V W* of a = V S W*,
// by the one-sided method of Jacobi: turns of pairs of columns until all columns
// are orthogonal.
func svd(a Mat) ([]float64, Mat) {
	n := len(a)
	b, w := newMat(n), newMat(n)
	for i := range a {
		copy(b[i], a[i])
		w[i][i] = 1
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				var pp, qq float64
				var pq complex128
				for i := 0; i < n; i++ {
					pp += real(b[i][p] * cmplx.Conj(b[i][p]))
					qq += real(b[i][q] * cmplx.Conj(b[i][q]))
					pq += cmplx.Conj(b[i][p]) * b[i][q]
				}
				r := cmplx.Abs(pq)
				if r <= 1e-17*math.Sqrt(pp*qq) {
					continue
				}
				off = math.Max(off, r/math.Sqrt(pp*qq))
				phase := pq / complex(r, 0)
				z := (qq - pp) / (2 * r)
				tn := 1 / (math.Abs(z) + math.Hypot(1, z))
				if z < 0 {
					tn = -tn
				}
				c := 1 / math.Hypot(1, tn)
				s := c * tn
				for _, m := range []Mat{b, w} {
					for i := 0; i < n; i++ {
						x, y := m[i][p], m[i][q]*cmplx.Conj(phase)
						m[i][p] = complex(c, 0)*x - complex(s, 0)*y
						m[i][q] = complex(s, 0)*x + complex(c, 0)*y
					}
				}
			}
		}
		if off < 1e-15 {
			break
		}
	}
	values := make([]float64, n)
	for j := 0; j < n; j++ {
		for i := 0; i < n; i++ {
			values[j] = math.Hypot(values[j], cmplx.Abs(b[i][j]))
		}
		for i := 0; i < n; i++ {
			b[i][j] /= complex(values[j], 0)
		}
	}
	return values, b.Mul(w.Star())
}

func TestPolarAgreesWithSVD(t *testing.T) {
	r := rand.New(rand.NewSource(12))
	done := 0
	for done < 1000 {
		n := 1 + done%6
		a := newMat(n)
		for i := range a {
			for j := range a {
				a[i][j] = complex(r.NormFloat64(), 0)
				if done%2 == 1 {
					a[i][j] += complex(0, r.NormFloat64())
				}
			}
		}
		s, want := svd(a)
		lo, hi := math.Inf(1), 0.0
		for _, x := range s {
			lo, hi = math.Min(lo, x), math.Max(hi, x)
		}
		if hi > 100*lo {
			continue
		}
		done++
		u, _, err := Polar(a, 1e-8)
		if err != nil {
			t.Fatal(err)
		}
		if d := u.Dist(want); d > 1e-12 {
			t.Fatalf("matrix %d of size %d: the two factors differ by %g", done, n, d)
		}
		if d := u.Star().Mul(u).Dist(eye(n)); d > 1e-12 {
			t.Fatalf("the factor is not unitary: %g", d)
		}
	}
}

func eye(n int) Mat {
	m := newMat(n)
	for i := range m {
		m[i][i] = 1
	}
	return m
}

func TestSingular(t *testing.T) {
	if _, _, err := Polar(Mat{{1, 2}, {2, 4}}, 1e-8); !errors.Is(err, ErrSingular) {
		t.Errorf("error %v", err)
	}
}

// For a matrix of SO(1,3) the iterates leave the group, and the limit is in K.
func TestLorentz(t *testing.T) {
	c, s := math.Cosh(1.2), math.Sinh(1.2)
	boost := Mat{{complex(c, 0), complex(s, 0), 0, 0}, {complex(s, 0), complex(c, 0), 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}
	turn := Mat{{-1, 0, 0, 0}, {0, 0, 1, 0}, {0, 1, 0, 0}, {0, 0, 0, 1}} // diag(det B, B)
	a := turn.Mul(boost)
	u, _, err := Polar(a, 1e-8)
	if err != nil || u.Dist(turn) > 1e-12 {
		t.Errorf("the factor of k e^X is not k: %v", err)
	}
	x, _ := step(a)
	i13 := Mat{{1, 0, 0, 0}, {0, -1, 0, 0}, {0, 0, -1, 0}, {0, 0, 0, -1}}
	if x.Star().Mul(i13).Mul(x).Dist(i13) < 0.1 {
		t.Error("the first iterate should not be in the group")
	}
}
