package disc

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G2/hyper"
)

var pts = []complex128{0, 0.5, -0.3 + 0.4i, 0.1 - 0.8i, 0.9i, -0.6 - 0.2i}

func near(a, b complex128) bool { return cmplx.Abs(a-b) < 1e-9 }

func TestInvertInvolution(t *testing.T) {
	gs := []GCircle{Circle(0, 1), Circle(1+1i, 0.7), {0, 1 - 2i, 3}}
	for _, g := range gs {
		for _, z := range pts {
			if cmplx.IsInf(Invert(g, z)) {
				continue // z is the centre of g
			}
			if !near(Invert(g, Invert(g, z)), z) {
				t.Errorf("%v: inversion is not an involution at %v", g, z)
			}
		}
	}
	// The points of the circle are fixed.
	g := Circle(1+1i, 0.7)
	z := 1 + 1i + cmplx.Rect(0.7, 0.4)
	if !near(Invert(g, z), z) {
		t.Errorf("a point of the circle moved")
	}
}

func TestOrthogonalFixed(t *testing.T) {
	// The circle with centre 2 and radius sqrt 3 meets the unit circle at
	// right angles, so inversion in the unit circle maps it onto itself.
	o := Circle(2, math.Sqrt(3))
	for k := range 12 {
		z := 2 + cmplx.Rect(math.Sqrt(3), float64(k))
		if w := Invert(Circle(0, 1), z); math.Abs(o.Value(w)) > 1e-9 {
			t.Errorf("the image %v of %v is off the circle", w, z)
		}
	}
}

func TestThreeModels(t *testing.T) {
	for _, z := range pts {
		for _, w := range pts {
			d0 := hyper.Dist(FromDisc(z), FromDisc(w))
			d1 := DistDisc(z, w)
			d2 := DistHalf(ToHalf(z), ToHalf(w))
			if math.Abs(d0-d1) > 1e-9 || math.Abs(d1-d2) > 1e-9 {
				t.Errorf("%v, %v: %v %v %v", z, w, d0, d1, d2)
			}
		}
		if !near(ToDisc(FromDisc(z)), z) || !near(FromHalf(ToHalf(z)), z) {
			t.Errorf("a round trip moved %v", z)
		}
	}
}

func TestGeodesic(t *testing.T) {
	for i, z := range pts {
		for _, w := range pts[i+1:] {
			g := Geodesic(z, w)
			if g.A != g.C {
				t.Errorf("A != C")
			}
			s := math.Hypot(g.A, cmplx.Abs(g.B))
			if math.Abs(g.Value(z))/s > 1e-12 || math.Abs(g.Value(w))/s > 1e-12 {
				t.Errorf("the geodesic misses %v or %v", z, w)
			}
			// The reflection in the geodesic keeps distances.
			for _, u := range pts {
				for _, v := range pts {
					if math.Abs(DistDisc(Invert(g, u), Invert(g, v))-DistDisc(u, v)) > 1e-9 {
						t.Errorf("a reflection changed a distance")
					}
				}
			}
		}
	}
}

func TestDiscIsometry(t *testing.T) {
	a := complex128(0.3 - 0.5i)
	for _, u := range pts {
		for _, v := range pts {
			du := DistDisc(DiscIsometry(a, 0.7, u), DiscIsometry(a, 0.7, v))
			if math.Abs(du-DistDisc(u, v)) > 1e-9 {
				t.Errorf("the isometry changed a distance")
			}
		}
	}
	if DiscIsometry(a, 0.7, a) != 0 {
		t.Errorf("a does not go to 0")
	}
}

func TestTiling(t *testing.T) {
	tiles, counts := Tiling(7, 3, 5)
	want := []int{1, 8, 29, 85, 232, 617}
	for k := range want {
		if counts[k] != want[k] {
			t.Fatalf("counts %v, want %v", counts, want)
		}
	}
	// Each tile is regular with the same side: its sides have equal length.
	side := DistDisc(tiles[0].V[0], tiles[0].V[1])
	for _, tl := range tiles {
		for k := range 7 {
			if d := DistDisc(tl.V[k], tl.V[(k+1)%7]); math.Abs(d-side) > 1e-6 {
				t.Fatalf("a side of length %v, want %v", d, side)
			}
		}
	}
}
