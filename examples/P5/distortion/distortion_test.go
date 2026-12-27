package distortion

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

var share = [][]float64{{0, 1}, {1, 0}}

// The table of Section 11.1: half a bit for each bit.
func TestTableError(t *testing.T) {
	for _, c := range []struct {
		n    int
		want float64
	}{{10, 1.84475}, {20, 3.06190}, {100, 12.18913}, {1000, 111.72036}, {10000, 1102.529}} {
		near(t, "table", TableError(c.n, float64(c.n)/2), c.want, 1e-5*c.want)
	}
	near(t, "two words of two bits", TableError(2, 1), 0.625, 1e-12)
	// The mean over 2000 tables with 16 words of 7 bits. The exact mean share
	// is 0.1792.
	r := rand.New(rand.NewPCG(11, 1))
	sum := 0.0
	for range 2000 {
		sum += MeanError(7, Random(r, 7, 16))
	}
	near(t, "random tables", sum/2000, TableError(7, 4)/7, 0.001)
	near(t, "exact share", TableError(7, 4)/7, 0.17922, 1e-5)
}

func TestSmallCodes(t *testing.T) {
	near(t, "majority", MeanError(3, Span(0b111)), 0.25, 1e-12)
	hamming := Span(0b1000011, 0b0100101, 0b0010110, 0b0001111)
	near(t, "Hamming code", MeanError(7, hamming), 0.125, 1e-12)
	near(t, "bound for the rate 4/7", 1-H(0.0876484), 4.0/7, 1e-6)
}

// The iteration for the coin with the chance 0.2 and the slope -log 9.
func TestStep(t *testing.T) {
	p, s, r := []float64{0.8, 0.2}, math.Log2(9), []float64{0.5, 0.5}
	want := map[int][3]float64{
		1: {0.5, 0.84800, 0.28240}, 2: {0.26, 0.61272, 0.46816}, 3: {0.1820, 0.57840, 0.52760},
		5: {0.1394, 0.57051, 0.55942}, 10: {0.1257, 0.56993, 0.56939}, 20: {0.1250, 0.56993, 0.56992},
	}
	for i := 1; i <= 20; i++ {
		next, value, low := Step(p, share, s, r)
		if w, ok := want[i]; ok {
			near(t, "weight", r[1], w[0], 5e-5)
			near(t, "value", value, w[1], 5e-6)
			near(t, "low", low, w[2], 5e-6)
		}
		r = next
	}
	_, dist, info, _, _ := Solve(p, share, s, 1e-9)
	near(t, "D", dist, 0.1, 1e-6)
	near(t, "R(0.1)", info, H(0.2)-H(0.1), 1e-6)
	near(t, "R(0.1)", info, 0.2529, 5e-5)
}

func TestSolve(t *testing.T) {
	// A fair coin at D = 0.1.
	_, dist, info, _, _ := Solve([]float64{0.5, 0.5}, share, math.Log2(9), 1e-9)
	near(t, "fair D", dist, 0.1, 1e-9)
	near(t, "fair R", info, 0.5310, 5e-5)
	// The answer "unknown" costs 1 and a wrong bit 3: only a slope above
	// 0.694 leaves it out.
	d := [][]float64{{0, 3, 1}, {3, 0, 1}}
	r, _, _, _, _ := Solve([]float64{0.5, 0.5}, d, 0.75, 1e-9)
	near(t, "unknown", r[2], 0, 1e-6)
	r, dist, info, _, _ = Solve([]float64{0.5, 0.5}, d, 0.64, 1e-9)
	near(t, "always unknown", r[2], 1, 1e-6)
	near(t, "D", dist, 1, 1e-6)
	near(t, "R", info, 0, 1e-6)
}

// The die of the last exercise, with the damage |x - a|.
func TestDie(t *testing.T) {
	p := make([]float64, 6)
	d := make([][]float64, 6)
	for x := range d {
		p[x] = 1.0 / 6
		for a := range 6 {
			d[x] = append(d[x], math.Abs(float64(x-a)))
		}
	}
	r, dist, info, value, _ := Solve(p, d, 1, 1e-7)
	for a, w := range []float64{0, 1. / 3, 1. / 6, 1. / 6, 1. / 3, 0} {
		near(t, "law", r[a], w, 1e-3)
	}
	near(t, "D", dist, 1, 1e-3)
	near(t, "R(1)", info, 1.0/3, 1e-3)
	near(t, "A(1)", value, 4.0/3, 1e-6)
}

func TestQuantizers(t *testing.T) {
	// The grid of the width w loses about a quarter of a bit.
	for _, c := range [][2]float64{{1, 0.312}, {0.5, 0.269}, {0.25, 0.258}, {0.01, 0.2546}} {
		near(t, "loss", Loss(Grid(c[0])), c[1], 6e-4)
	}
	near(t, "limit", math.Log2(2*math.Pi*math.E/12)/2, 0.2546, 5e-5)
	near(t, "fourth", Loss(Grid(0.25)), 0.2584, 5e-5)
	// Two cells.
	_, err := Lloyd([]float64{-math.Sqrt(2 / math.Pi), math.Sqrt(2 / math.Pi)})
	near(t, "two cells", err, 1-2/math.Pi, 1e-12)
	// Four levels from the start 0, 1, 2, 3.
	points := []float64{0, 1, 2, 3}
	want := map[int]float64{0: 0.5418, 1: 0.3117, 10: 0.1363, 20: 0.1192, 200: 0.1175}
	last := math.Inf(1)
	for i := 0; i <= 200; i++ {
		next, err := Lloyd(points)
		if w, ok := want[i]; ok {
			near(t, "four levels", err, w, 5e-5)
		}
		if err > last+1e-15 {
			t.Errorf("step %d raises the error from %v to %v", i, last, err)
		}
		points, last = next, err
	}
	for i, w := range []float64{-1.5104, -0.4528, 0.4528, 1.5104} {
		near(t, "point", points[i], w, 1e-4)
	}
}
