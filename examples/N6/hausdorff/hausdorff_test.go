package hausdorff

import (
	"math"
	"testing"
)

func rep(r float64, m int) []float64 {
	out := make([]float64, m)
	for i := range out {
		out[i] = r
	}
	return out
}

func TestSimilarityDim(t *testing.T) {
	cases := []struct {
		name string
		r    []float64
		want float64
	}{
		{"Cantor", rep(1.0/3, 2), math.Log(2) / math.Log(3)},
		{"Sierpinski triangle", rep(0.5, 3), math.Log(3) / math.Log(2)},
		{"Sierpinski carpet", rep(1.0/3, 8), math.Log(8) / math.Log(3)},
		{"Koch curve", rep(1.0/3, 4), math.Log(4) / math.Log(3)},
		{"middle-half Cantor", rep(0.25, 2), 0.5},
		{"even digits", rep(0.1, 5), math.Log(5) / math.Log(10)},
		{"ratios 1/2 and 1/4", []float64{0.5, 0.25}, math.Log((1+math.Sqrt(5))/2) / math.Log(2)},
		{"interval", rep(0.5, 2), 1},
	}
	for _, c := range cases {
		got := SimilarityDim(c.r, 1e-13)
		if math.Abs(got-c.want) > 1e-12 {
			t.Errorf("%s: got %.15f, want %.15f", c.name, got, c.want)
		}
		t.Logf("%-20s s = %.12f", c.name, got)
	}
}

func TestBoxDim(t *testing.T) {
	cases := []struct {
		name string
		maps []Map
		base float64
		ks   []int
		n    int
		want float64
	}{
		{"Cantor", CantorMaps(), 3, []int{2, 3, 4, 5, 6, 7}, 200000, math.Log(2) / math.Log(3)},
		{"Sierpinski triangle", SierpinskiMaps(), 2, []int{3, 4, 5, 6, 7, 8}, 500000, math.Log(3) / math.Log(2)},
		{"Sierpinski carpet", CarpetMaps(), 3, []int{1, 2, 3, 4, 5}, 1000000, math.Log(8) / math.Log(3)},
		{"Koch curve", KochMaps(), 3, []int{2, 3, 4, 5, 6}, 500000, math.Log(4) / math.Log(3)},
		{"ratios 1/2, 1/4", []Map{Scale(0.5, 0, 0), Scale(0.25, 0.75, 0)}, 2, []int{4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}, 1000000, math.Log((1+math.Sqrt(5))/2) / math.Log(2)},
	}
	for _, c := range cases {
		pts := ChaosGame(c.maps, c.n, 100, 1)
		slope, counts := BoxDim(pts, c.base, c.ks)
		if math.Abs(slope-c.want) > 0.05 {
			t.Errorf("%s: slope %.4f, want %.4f", c.name, slope, c.want)
		}
		t.Logf("%-20s slope %.4f (similarity %.4f) counts %v", c.name, slope, c.want, counts)
	}
}

func TestCantorCounts(t *testing.T) {
	// Boxes of side 3^-k: the points of the chaos game lie in the 2^k
	// intervals of level k, one box each, but they never hit a right end
	// point of an interval, so they miss the boxes that meet C only there.
	// So the count is 2^k, not the true 2^(k+1). The test accepts the
	// range 2^k <= N <= 2^(k+1) that exr:haus-cantor-box gives.
	pts := ChaosGame(CantorMaps(), 200000, 100, 2)
	for k := 1; k <= 7; k++ {
		n := BoxCount(pts, math.Pow(3, -float64(k)))
		if n < 1<<k || n > 1<<(k+1) {
			t.Errorf("k = %d: %d boxes", k, n)
		}
	}
}

func TestInverse(t *testing.T) {
	// The set {1/n} has box dimension 1/2.
	var x, y []float64
	for k := 10; k <= 24; k += 2 {
		n := InverseCount(k)
		x = append(x, float64(k)*math.Log(2))
		y = append(y, math.Log(float64(n)))
		t.Logf("k = %2d: N = %d, N / 2^(k/2) = %.4f", k, n, float64(n)/math.Pow(2, float64(k)/2))
	}
	s := Slope(x, y)
	if math.Abs(s-0.5) > 0.02 {
		t.Errorf("slope %.4f, want 0.5", s)
	}
	t.Logf("slope %.4f", s)
}

func TestKochOSC(t *testing.T) {
	// The open triangle V with corners (0,0), (1,0), (1/2, sqrt(3)/6)
	// serves for the open set condition of the Koch curve. Each map sends
	// the corners of V into the closed triangle, so it sends V into V.
	h := math.Sqrt(3) / 6
	in := func(p Point) bool {
		const e = 1e-12
		return p.Y >= -e && p.Y <= h*2*p.X+e && p.Y <= h*2*(1-p.X)+e
	}
	corners := []Point{{0, 0}, {1, 0}, {0.5, h}}
	for i, f := range KochMaps() {
		for _, c := range corners {
			if !in(f.Apply(c)) {
				t.Errorf("map %d sends %v outside V", i, c)
			}
		}
	}
}
