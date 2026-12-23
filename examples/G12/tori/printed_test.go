package tori

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

// The table of Section 8.9.
var classical = []struct {
	name              string
	basis             []cmat.Matrix
	rank, roots, weyl int
}{
	{"su(2)", SU(2), 1, 2, 2},
	{"su(3)", SU(3), 2, 6, 6},
	{"su(4)", SU(4), 3, 12, 24},
	{"so(2)", SO(2), 1, 0, 1},
	{"so(4)", SO(4), 2, 4, 4},
	{"so(5)", SO(5), 2, 8, 8},
	{"so(6)", SO(6), 3, 12, 24},
	{"sp(2)", SP(2), 2, 8, 8},
	{"sp(3)", SP(3), 3, 18, 48},
}

// The numbers of the solution of the exercise on random elements of SO(5).
func TestRandomAngles(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	const n = 10000
	var trace, square, first, second float64
	walls := 0
	for k := 0; k < n; k++ {
		_, a, err := TorusForm(randomRotation(r, 5))
		if err != nil {
			t.Fatal(err)
		}
		x := 1 + 2*math.Cos(a[0]) + 2*math.Cos(a[1])
		trace += x / n
		square += x * x / n
		first += a[0] * 180 / math.Pi / n
		second += a[1] * 180 / math.Pi / n
		if a[1] < math.Pi/18 || a[0]-a[1] < math.Pi/18 {
			walls++
		}
	}
	near(t, "mean trace", trace, -0.0013, 5e-5)
	near(t, "mean square of the trace", square, 0.9982, 5e-5)
	near(t, "mean of the first angle", first, 151.76, 5e-3)
	near(t, "mean of the second angle", second, 68.89, 5e-3)
	if walls != 33 {
		t.Errorf("%d points near the walls, want 33", walls)
	}
}
