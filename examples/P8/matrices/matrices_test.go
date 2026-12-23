package matrices

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func TestSingularKnown(t *testing.T) {
	for _, c := range []struct {
		name string
		a    [][]float64
		s, r float64
	}{
		{"identity", [][]float64{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, 1, 1},
		{"diagonal", [][]float64{{3, 0, 0}, {0, -5, 0}, {0, 0, 2}}, 5, 2},
		{"two columns", [][]float64{{3, 0}, {4, 5}}, 3 * math.Sqrt(5), math.Sqrt(5)},
		{"tall", [][]float64{{1, 1}, {1, -1}, {1, 1}, {1, -1}}, 2, 2},
		{"one column", [][]float64{{1}, {2}, {2}}, 3, 3},
	} {
		s, r := Singular(seeded(1), c.a, 60)
		near(t, c.name+", largest", s, c.s, 1e-9)
		near(t, c.name+", smallest", r, c.r, 1e-9)
	}
}

// The matrix of the opening section, with the interval from 15.8 to 47.4, and
// the bounds of the proposition on the power method.
func TestSingularSigns(t *testing.T) {
	const n = 250
	near(t, "root of m less root of n", math.Sqrt(1000)-math.Sqrt(n), 15.8, 0.05)
	near(t, "root of m plus root of n", math.Sqrt(1000)+math.Sqrt(n), 47.4, 0.05)
	for seed := range uint64(5) {
		rng := seeded(seed)
		a := Signs(rng, 1000, n)
		s, r := Singular(rng, a, 100)
		near(t, "largest singular value", s, 47.4, 1.2)
		near(t, "smallest singular value", r, 15.8, 1.0)
		s2, r2 := Singular(rng, a, 1000)
		if s < math.Pow(4*n, -1.0/402)*s2 || r > math.Pow(4*n, 1.0/400)*r2 {
			t.Errorf("seed %d: the errors of the power method are too large", seed)
		}
	}
	near(t, "factor for k = 100", math.Pow(4*n, -1.0/402), 0.983, 5e-4)
	bound := func(k float64) float64 { return math.Pow(4*n, -1/(4*k+2)) }
	if bound(171) >= 0.99 || bound(172) < 0.99 {
		t.Errorf("the factor 0.99 needs another number of steps than 172")
	}
}

func TestNet(t *testing.T) {
	const eps = 0.25
	for i, c := range []struct{ size, far int }{{18, 0}, {136, 0}, {808, 4}} {
		n := i + 2
		rng := seeded(1)
		net := Net(rng, n, eps, 10000)
		if len(net) != c.size {
			t.Errorf("n = %d: %d points, want %d", n, len(net), c.size)
		}
		if bound := math.Pow(1+2/eps, float64(n)); float64(len(net)) > bound {
			t.Errorf("n = %d: more than %v points", n, bound)
		}
		for j, x := range net {
			if Distance(x, net[:j]) < eps {
				t.Fatalf("n = %d: two points are too near", n)
			}
		}
		far := 0
		for range 10000 {
			if Distance(Direction(rng, n), net) >= eps {
				far++
			}
		}
		if far != c.far {
			t.Errorf("n = %d: %d of 10,000 points are not covered, want %d", n, far, c.far)
		}
	}
	if d := Net(seeded(1), 1, 1, 50); len(d) != 2 {
		t.Errorf("the net of two points has %d points", len(d))
	}
}

func TestUnionCost(t *testing.T) {
	pairs := 1250 * math.Log10(9)
	if math.Floor(pairs)+1 != 1193 {
		t.Errorf("9^1250 has %v digits", math.Floor(pairs)+1)
	}
	logBound := func(u float64) float64 { return 1250*math.Log(9) + math.Log(2) - u*u/2 }
	if logBound(74.1) <= 0 || logBound(74.2) >= math.Log(0.01) {
		t.Errorf("the bound changes at another place than between 74.1 and 74.2")
	}
	near(t, "ratio of the bounds", 148.4/47.4, 3.1, 0.05)
	near(t, "exponent of 9^100", 100*math.Log10(9), 95.4, 0.05)
	near(t, "constant for the radius 1/8", 8.0/3*math.Sqrt(math.Log(17)), 4.4885, 5e-4)
	near(t, "constant of the theorem", 4*math.Sqrt(2/math.Pi), 3.19, 5e-3)
	near(t, "arc sine", 2/math.Pi*math.Asin(1/(2*math.Sqrt2)), 0.23, 5e-3)
	near(t, "root of log 2", math.Sqrt(math.Log(2)), 0.83, 5e-3)
	near(t, "steps for the factor 0.99", math.Log(1000)/-math.Log(0.99), 687.3, 0.05)
	if d := 3 / math.Sqrt2; d <= 2 {
		t.Errorf("rows of different groups have the distance %v", d)
	}
}

// The cube with ten signs: the sizes of the balls and the two bounds.
func TestCube(t *testing.T) {
	var ball [3]int
	for p := range 1 << 10 {
		for r := bits.OnesCount(uint(p)); r < 3; r++ {
			ball[r]++
		}
	}
	if ball[1] != 11 || ball[2] != 56 {
		t.Errorf("the balls have %d and %d points", ball[1], ball[2])
	}
	if low, high := (1023+ball[2])/ball[2], 1024/ball[1]; low != 19 || high != 93 {
		t.Errorf("the bounds are %d and %d", low, high)
	}
}

func TestMeanTable(t *testing.T) {
	const n, p, q = 400, 0.3, 0.1
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = q
			if (i < n/2) == (j < n/2) {
				a[i][j] = p
			}
		}
	}
	e := make([]float64, n)
	for i := range e {
		e[i] = 1
	}
	for _, y := range Apply(a, e) {
		near(t, "first eigenvalue", y, 80, 1e-9)
	}
	v, w := Second(seeded(1), a, 20)
	near(t, "second eigenvalue", v, 40, 1e-8)
	if k := Errors(w); k != 0 {
		t.Errorf("%d errors for the table of means", k)
	}
}

func TestNetworkErrors(t *testing.T) {
	const n = 400
	for _, c := range []struct{ d, mean float64 }{{0.20, 0}, {0.16, 0}, {0.12, 0.65}, {0.08, 14.5}, {0.04, 147.05}} {
		sum := 0
		for seed := range uint64(20) {
			rng := seeded(seed)
			a := Network(rng, n, 0.2+c.d/2, 0.2-c.d/2)
			v, w := Second(rng, a, 140)
			r := Apply(a, w)
			for i := range r {
				r[i] -= v * w[i]
			}
			if res := math.Sqrt(Dot(r, r)); res > 1e-4 {
				t.Errorf("d = %v, seed %d: the residual is %v", c.d, seed, res)
			}
			sum += Errors(w)
		}
		near(t, "mean number of errors", float64(sum)/20, c.mean, 1e-9)
	}
}
