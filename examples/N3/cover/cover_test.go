package cover

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N3/metrics"
)

func abs(x, y float64) float64 { return math.Abs(x - y) }

// The greedy net of a fine grid of [0, 1] has between 1/(2 eps) and
// 1/eps + 1 points, and its points are eps apart.
func TestGreedyInterval(t *testing.T) {
	var pts []float64
	for i := 0; i <= 1000; i++ {
		pts = append(pts, float64(i)/1000)
	}
	for _, eps := range []float64{0.5, 0.1, 0.01} {
		net := GreedyNet(pts, abs, eps)
		if !Covered(pts, abs, eps, net) {
			t.Fatalf("eps %v: not a net", eps)
		}
		for a := range net {
			for b := a + 1; b < len(net); b++ {
				if abs(pts[net[a]], pts[net[b]]) < eps {
					t.Fatalf("eps %v: net points too close", eps)
				}
			}
		}
		// a ball of radius eps covers less than 2 eps of [0, 1], and points
		// eps apart number at most 1/eps + 1
		if n := float64(len(net)); n < 1/(2*eps) || n > 1/eps+1 {
			t.Errorf("eps %v: %d points", eps, len(net))
		}
	}
}

// The unit vectors of R^n, a piece of the unit ball of l^2, are sqrt 2 apart,
// so each net with eps at most sqrt 2 keeps all of them.
func TestUnitVectors(t *testing.T) {
	const n = 50
	var pts [][]float64
	for i := 0; i < n; i++ {
		e := make([]float64, n)
		e[i] = 1
		pts = append(pts, e)
	}
	if got := len(GreedyNet(pts, metrics.D2, 1.4)); got != n {
		t.Errorf("eps 1.4: %d points, want %d", got, n)
	}
	if got := len(GreedyNet(pts, metrics.D2, 1.5)); got != 1 {
		t.Errorf("eps 1.5: %d points, want 1", got)
	}
}

// The square [0, 1]^2 with the max distance: a net with eps = 1/4 needs at
// least 4 = (1/(2 eps))^2 points, and the greedy net on a grid has at most
// the number of balls of radius eps/2 needed, (1/eps)^2 up to the edges.
func TestSquare(t *testing.T) {
	var pts [][]float64
	for i := 0; i <= 40; i++ {
		for j := 0; j <= 40; j++ {
			pts = append(pts, []float64{float64(i) / 40, float64(j) / 40})
		}
	}
	net := GreedyNet(pts, metrics.DInf, 0.25)
	if !Covered(pts, metrics.DInf, 0.25, net) {
		t.Fatal("not a net")
	}
	if len(net) < 4 || len(net) > 25 {
		t.Errorf("%d points, want between 4 and 25", len(net))
	}
}

func TestCantorLeft(t *testing.T) {
	got := CantorLeft(2)
	want := []int64{0, 2, 6, 8}
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("CantorLeft(2) = %v, want %v", got, want)
		}
	}
	e := CantorLeft(12)
	if len(e) != 1<<12 {
		t.Fatalf("%d ends", len(e))
	}
	for i := 1; i < len(e); i++ {
		if e[i] <= e[i-1] {
			t.Fatal("not increasing")
		}
	}
}

// Boxes of side 3^-n meet exactly 2^n of the left ends of C_m for n <= m,
// counted with integers. Boxes of side 2^-n give counts whose least-squares
// slope is close to log 2 / log 3 = 0.6309.
func TestBoxCount(t *testing.T) {
	const m = 14
	ends := CantorLeft(m)
	q := int64(1)
	for k := 0; k < m; k++ {
		q *= 3
	}
	for n := 0; n <= m; n++ {
		seen := map[int64]bool{}
		for _, a := range ends {
			seen[a/q] = true
		}
		if len(seen) != 1<<n {
			t.Errorf("side 3^-%d: %d boxes, want %d", n, len(seen), 1<<n)
		}
		q /= 3
	}
	xs := make([]float64, len(ends))
	for i, a := range ends {
		xs[i] = float64(a) / math.Pow(3, m)
	}
	if got := BoxCount(xs, 1.0/16); got != 10 {
		t.Errorf("side 1/16: %d boxes, want 10", got)
	}
	if s := Slope(xs, 4, 20); math.Abs(s-math.Log(2)/math.Log(3)) > 0.01 {
		t.Errorf("slope %.4f", s)
	}
}
