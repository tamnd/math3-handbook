package peano

import (
	"math"
	"testing"
)

func sqrtAbs(t, y float64) float64 { return math.Sqrt(math.Abs(y)) }

// For y' = y, y(0) = 1 on [0, 1], the polygon with m steps ends at
// (1 + 1/m)^m, and the gaps shrink about by half at each level.
func TestExponential(t *testing.T) {
	f := func(t, y float64) float64 { return y }
	rep, err := Refine(f, 0, 1, 1, 2, 3, 4, 10)
	if err != nil {
		t.Fatal(err)
	}
	for l, m := range rep.Steps {
		want := math.Pow(1+1/float64(m), float64(m))
		if math.Abs(rep.End[l]-want) > 1e-12 {
			t.Errorf("m = %d: end %v, want %v", m, rep.End[l], want)
		}
		if l > 1 && rep.Gap[l] > 0.6*rep.Gap[l-1] {
			t.Errorf("m = %d: gap %v after %v", m, rep.Gap[l], rep.Gap[l-1])
		}
	}
	if d := math.Abs(rep.Last.At(0.5) - math.Exp(0.5)); d > 1e-3 {
		t.Errorf("error at 1/2 is %v", d)
	}
}

// For y' = sqrt|y| from y(0) = 0 every polygon is 0. From y(0) = 10^-k the
// polygons approach (t/2 + 10^(-k/2))^2, which tends to t^2/4 as k grows.
func TestSqrt(t *testing.T) {
	rep, err := Refine(sqrtAbs, 0, 2, 0, 2, 1.5, 4, 8)
	if err != nil || rep.End[len(rep.End)-1] != 0 || rep.Last.MaxSlope() != 0 {
		t.Fatalf("from 0: %v %v", rep.End, err)
	}
	for k := 2; k <= 12; k += 2 {
		y0 := math.Pow(10, -float64(k))
		rep, err := Refine(sqrtAbs, 0, 2, y0, 2, 1.5, 10, 12)
		if err != nil {
			t.Fatal(err)
		}
		n := len(rep.End) - 1
		exact := math.Pow(1+math.Sqrt(y0), 2)
		t.Logf("k = %2d: ends %.6f (m=%d) %.6f (m=%d) %.6f (m=%d), exact %.6f",
			k, rep.End[0], rep.Steps[0], rep.End[4], rep.Steps[4], rep.End[n], rep.Steps[n], exact)
		if math.Abs(rep.End[n]-exact) > 5e-3 {
			t.Errorf("k = %d: end %v, exact %v", k, rep.End[n], exact)
		}
		if rep.Slope[n] > 1+math.Sqrt(y0)+1e-12 {
			t.Errorf("k = %d: slope %v", k, rep.Slope[n])
		}
	}
}

// A bound M that is too small is reported.
func TestSlopeBound(t *testing.T) {
	if _, err := Refine(sqrtAbs, 0, 2, 1, 3, 1, 4, 3); err != ErrSlope {
		t.Errorf("err = %v, want ErrSlope", err)
	}
	if _, err := Refine(sqrtAbs, 0, 2, 1, 0.5, 5, 4, 3); err != ErrBox {
		t.Errorf("err = %v, want ErrBox", err)
	}
}

// The distance of two polygons is found at their nodes.
func TestDist(t *testing.T) {
	p := Polygon{T: []float64{0, 1, 2}, Y: []float64{0, 1, 0}}
	q := Polygon{T: []float64{0, 2}, Y: []float64{0, 0}}
	if d := Dist(p, q); d != 1 {
		t.Errorf("Dist = %v", d)
	}
	if v := p.At(1.5); v != 0.5 {
		t.Errorf("At(1.5) = %v", v)
	}
}
