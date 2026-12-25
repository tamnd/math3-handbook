package singular

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func total(a []float64) float64 {
	s := 0.0
	for _, v := range a {
		s += math.Abs(v)
	}
	return s
}

func TestDecomposition(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 400; i++ {
		kids := 2 << (i % 2)
		a := make([]float64, 256)
		for j := range a {
			if r.Intn(3) == 0 {
				a[j] = r.NormFloat64() * r.ExpFloat64()
			}
		}
		alpha := math.Exp(r.Float64()*6 - 4)
		g, stop := Decompose(a, kids, alpha)
		for len(a) < len(g) {
			a = append(a, 0)
		}
		norm, size, inside := total(a), 0, make([]bool, len(a))
		for _, q := range stop {
			size += q.Size
			s, m := 0.0, 0.0
			for j := q.Lo; j < q.Lo+q.Size; j++ {
				if inside[j] {
					t.Fatal("two stopping cubes meet")
				}
				inside[j] = true
				s += a[j] - g[j]
				m += math.Abs(a[j])
			}
			near(t, "mean of a bad part", s, 0, 1e-10)
			if m /= float64(q.Size); m <= alpha || m > float64(kids)*alpha*(1+1e-12) {
				t.Errorf("mean %v at the height %v", m, alpha)
			}
		}
		for j := range a {
			if math.Abs(g[j]) > float64(kids)*alpha*(1+1e-12) {
				t.Errorf("good part %v at the height %v", g[j], alpha)
			}
			if !inside[j] && (g[j] != a[j] || math.Abs(a[j]) > alpha) {
				t.Error("g is not f outside the cubes")
			}
		}
		if float64(size) > norm/alpha {
			t.Errorf("measure %v above %v", size, norm/alpha)
		}
		if total(g) > norm*(1+1e-12) {
			t.Error("the norm of g is above the norm of f")
		}
	}
}

func equal(t *testing.T, got, want []float64) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("got %v, want %v", got, want)
	}
	for j := range got {
		near(t, "entry", got[j], want[j], 1e-14)
	}
}

func TestExamples(t *testing.T) {
	// ex:hcz-one-cube on [0, 1) with steps of length 1/8, and its check.
	f := []float64{8, 0, 0, 0, 0, 0, 0, 0}
	g, stop := Decompose(f, 2, 1)
	equal(t, g, []float64{2, 2, 2, 2, 0, 0, 0, 0})
	if len(stop) != 1 || stop[0] != (Run{0, 4}) {
		t.Error(stop)
	}
	g, _ = Decompose(f, 2, 3)
	equal(t, g, []float64{4, 4, 0, 0, 0, 0, 0, 0})
	g, stop = Decompose(f, 2, 9)
	equal(t, g, f)
	if len(stop) != 0 {
		t.Error(stop)
	}
	// fig:hcz-good-bad.
	g, stop = Decompose([]float64{0.5, 2.5, 0.5, 0, 0, 0.5, 4, 0}, 2, 1)
	equal(t, g, []float64{1.5, 1.5, 0.5, 0, 1.125, 1.125, 1.125, 1.125})
	if len(stop) != 2 {
		t.Error(stop)
	}
	// exr:hcz-block: the cube [0, 4) is larger than the table.
	g, stop = Decompose([]float64{1}, 2, 0.125)
	equal(t, g, []float64{0.25, 0.25, 0.25, 0.25, 0, 0, 0, 0})
	if len(stop) != 1 || stop[0] != (Run{0, 4}) {
		t.Error(stop)
	}
	// chk:hcz-computing.
	g, stop = Decompose([]float64{3, -1, 0, 0}, 2, 1.5)
	equal(t, g, []float64{1, 1, 0, 0})
	if len(stop) != 1 || stop[0] != (Run{0, 2}) {
		t.Error(stop)
	}
}

func TestMorton(t *testing.T) {
	want := [][]int{{0, 1, 4, 5}, {2, 3, 6, 7}, {8, 9, 12, 13}, {10, 11, 14, 15}}
	for y, row := range want {
		for x, j := range row {
			if Morton(x, y) != j {
				t.Errorf("Morton(%d, %d) = %d", x, y, Morton(x, y))
			}
		}
	}
}

func TestRieszSquares(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	const n = 64
	f := make([]complex128, n*n)
	for i := range f {
		f[i] = complex(r.NormFloat64(), r.NormFloat64())
	}
	f = Center(f)
	a, b := Riesz(Riesz(f, n, 1), n, 1), Riesz(Riesz(f, n, 2), n, 2)
	for i := range f {
		near(t, "sum of the squares", cmplx.Abs(a[i]+b[i]+f[i]), 0, 1e-12)
	}
	a, b = Riesz(f, n, 1), Riesz(f, n, 2)
	near(t, "energy", math.Pow(Norm(a, 2), 2)+math.Pow(Norm(b, 2), 2), math.Pow(Norm(f, 2), 2), 1e-12)
}

func TestRieszWave(t *testing.T) {
	// R_1 of cos(2 pi (3x + 4y)) is (3/5) sin(2 pi (3x + 4y)).
	const n = 32
	f, g := make([]complex128, n*n), make([]complex128, n*n)
	for i := range f {
		s := 2 * math.Pi * float64(3*(i/n)+4*(i%n)) / n
		f[i], g[i] = complex(math.Cos(s), 0), complex(0.6*math.Sin(s), 0)
	}
	for i, v := range Riesz(f, n, 1) {
		near(t, "wave", cmplx.Abs(v-g[i]), 0, 1e-13)
	}
}

func TestSecondDerivative(t *testing.T) {
	// u = exp(cos 2 pi x + cos 2 pi (x + y)): the mixed derivative from the
	// Laplacian, against the exact formula.
	const n = 64
	lap, mix := make([]complex128, n*n), make([]complex128, n*n)
	for i := range lap {
		x, y := 2*math.Pi*float64(i/n)/n, 2*math.Pi*float64(i%n)/n
		u := math.Exp(math.Cos(x) + math.Cos(x+y))
		a, b := -math.Sin(x)-math.Sin(x+y), -math.Sin(x+y)
		c := -math.Cos(x + y)
		lap[i] = complex(u*(a*a-math.Cos(x)+c+b*b+c), 0)
		mix[i] = complex(u*(a*b+c), 0)
	}
	for i, v := range Riesz(Riesz(lap, n, 1), n, 2) {
		near(t, "mixed derivative", cmplx.Abs(v+mix[i]), 0, 1e-11)
	}
}

// The table in the solution of exr:hcz-compute. The grid of 256^2 points there
// is slow in a test, so half the number is used here.
func TestRatios(t *testing.T) {
	const n = 128
	for _, c := range []struct {
		e             float64
		point, corner [3]float64
	}{
		{0.4, [3]float64{0.406, 0.310, 0.158}, [3]float64{0.486, 0.487, 0.625}},
		{0.2, [3]float64{0.567, 0.342, 0.157}, [3]float64{0.477, 0.481, 0.732}},
		{0.1, [3]float64{0.728, 0.351, 0.157}, [3]float64{0.470, 0.477, 0.838}},
	} {
		p := Ratios(Point(n, c.e), n, 1.1, 2, 8)
		q := Ratios(Corner(n, c.e), n, 1.1, 2, 8)
		for i := range p {
			near(t, "point", p[i], c.point[i], 3e-3)
			near(t, "corner", q[i], c.corner[i], 1e-3)
		}
	}
}

func TestNumbers(t *testing.T) {
	for i, want := range []float64{0.3183, 0.1592, 0.1013} {
		n := float64(i + 1)
		near(t, "c_n", math.Gamma((n+1)/2)*math.Pow(math.Pi, -(n+1)/2), want, 5e-5)
	}
	S := func(a, x2 float64) float64 {
		return math.Asinh(x2/math.Abs(a)) + math.Asinh((1-x2)/math.Abs(a))
	}
	near(t, "square", (S(-0.01, 0.5)-S(0.99, 0.5))/(2*math.Pi), 1.31, 5e-3)
	near(t, "center", S(-0.5, 0.5)-S(0.5, 0.5), 0, 0)
	near(t, "2/e", 2/math.E, 0.736, 5e-4)
	// The symbol of (x^2 - y^2)/|x|^4 by the formula of prop:hcz-symbol.
	const N = 1 << 20
	s := 0.0
	for k := 0; k < N; k++ {
		x := 2 * math.Pi * (float64(k) + 0.5) / N
		s += math.Cos(2*x) * math.Log(math.Abs(math.Cos(x))) * 2 * math.Pi / N
	}
	near(t, "symbol", s, math.Pi, 1e-5)
}
