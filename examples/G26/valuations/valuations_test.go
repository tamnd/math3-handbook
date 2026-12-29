package valuations

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12f, want %.12f", name, got, want)
	}
	t.Logf("%-40s %.12f", name, got)
}

// Example ex:vltn-rectangle-square.
func TestRectangleToSquare(t *testing.T) {
	c := RectangleToSquare()
	r3 := math.Sqrt(3)
	square := Poly{{0, 0}, {r3, 0}, {r3, r3}, {0, r3}}
	R := Poly{{0, 0}, {3, 0}, {3, 1}, {0, 1}}
	sumA, sumB := 0.0, 0.0
	for i, P := range c.Pieces {
		img := c.Maps[i].Image(P)
		near(t, "piece area kept", Area(img), Area(P), 1e-9)
		if I := Intersect(P, R); I == nil || math.Abs(Area(I)-Area(P)) > 1e-9 {
			t.Errorf("piece %d is not in R", i)
		}
		if I := Intersect(img, square); I == nil || math.Abs(Area(I)-Area(img)) > 1e-9 {
			t.Errorf("image %d is not in the square", i)
		}
		sumA += Area(P)
		sumB += Area(img)
	}
	near(t, "sum of the areas of the pieces", sumA, 3, 1e-9)
	near(t, "sum of the areas of the images", sumB, 3, 1e-9)
	t.Logf("number of pieces: %d", len(c.Pieces))
	if len(c.Pieces) != 6 {
		t.Errorf("got %d pieces", len(c.Pieces))
	}
}

// Section 12.2 and exercise exr:vltn-two-boxes.
func TestBoxes(t *testing.T) {
	// Two unit squares with a common corner: chi = 1, V_1 = 4, V_2 = 2.
	v := BoxUnionV([]Box{{[]float64{0, 0}, []float64{1, 1}}, {[]float64{1, 1}, []float64{2, 2}}})
	near(t, "chi of two squares with a corner", v[0], 1, 1e-12)
	near(t, "V_1 of two squares with a corner", v[1], 4, 1e-12)
	// [0,2]x[0,1]x[0,1] and [1,3]x[0,1]x[0,1]: the union is a 3x1x1 box.
	v = BoxUnionV([]Box{{[]float64{0, 0, 0}, []float64{2, 1, 1}}, {[]float64{1, 0, 0}, []float64{3, 1, 1}}})
	near(t, "V_1 of the union of two boxes", v[1], 5, 1e-12)
	near(t, "V_2 of the union of two boxes", v[2], 7, 1e-12)
	near(t, "V_3 of the union of two boxes", v[3], 3, 1e-12)
	// A ring of four rectangles around a hole: chi = 0.
	ring := []Box{
		{[]float64{0, 0}, []float64{3, 1}}, {[]float64{2, 0}, []float64{3, 3}},
		{[]float64{0, 2}, []float64{3, 3}}, {[]float64{0, 0}, []float64{1, 3}},
	}
	v = BoxUnionV(ring)
	near(t, "chi of the ring", v[0], 0, 1e-12)
	near(t, "area of the ring", v[2], 8, 1e-12)
	near(t, "half perimeter of the ring", v[1], 8, 1e-12)
}

func solid(name string) []Vec {
	p := (1 + math.Sqrt(5)) / 2
	switch name {
	case "tetrahedron":
		return []Vec{{1, 1, 1}, {1, -1, -1}, {-1, 1, -1}, {-1, -1, 1}}
	case "cube":
		var v []Vec
		for _, x := range []float64{-1, 1} {
			for _, y := range []float64{-1, 1} {
				for _, z := range []float64{-1, 1} {
					v = append(v, Vec{x, y, z})
				}
			}
		}
		return v
	case "octahedron":
		return []Vec{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}
	case "icosahedron":
		var v []Vec
		for _, a := range []float64{-1, 1} {
			for _, b := range []float64{-p, p} {
				v = append(v, Vec{0, a, b}, Vec{a, b, 0}, Vec{b, 0, a})
			}
		}
		return v
	case "dodecahedron":
		var v []Vec
		for _, x := range []float64{-1, 1} {
			for _, y := range []float64{-1, 1} {
				for _, z := range []float64{-1, 1} {
					v = append(v, Vec{x, y, z})
				}
			}
		}
		for _, a := range []float64{-1 / p, 1 / p} {
			for _, b := range []float64{-p, p} {
				v = append(v, Vec{0, a, b}, Vec{a, b, 0}, Vec{b, 0, a})
			}
		}
		return v
	}
	return nil
}

// Section 12.3, Example ex:vltn-hilbert-pair and exercise exr:vltn-regular-solids.
func TestDehn(t *testing.T) {
	counts := map[string]int{"tetrahedron": 6, "cube": 12, "octahedron": 12, "icosahedron": 30, "dodecahedron": 30}
	cosines := map[string]float64{"tetrahedron": 1.0 / 3, "cube": 0, "octahedron": -1.0 / 3,
		"icosahedron": -math.Sqrt(5) / 3, "dodecahedron": -1 / math.Sqrt(5)}
	for name, m := range counts {
		E := Dihedral(solid(name))
		if len(E) != m {
			t.Errorf("%s: %d edges", name, len(E))
		}
		near(t, name+": cos of the angle", math.Cos(E[0].Angle), cosines[name], 1e-9)
		near(t, name+": angle / pi", E[0].Angle/math.Pi, E[0].Angle/math.Pi, 0)
	}
	near(t, "arccos(1/3) / pi", math.Acos(1.0/3)/math.Pi, 0.391826552031, 1e-11)
	// T1 = conv(0, e1, e2, e3) and the orthoscheme O.
	T1 := Dehn(Dihedral([]Vec{{0, 0, 0}, {1, 0, 0}, {0, 1, 0}, {0, 0, 1}}))
	O := Dehn(Dihedral([]Vec{{0, 0, 0}, {1, 0, 0}, {1, 1, 0}, {1, 1, 1}}))
	for _, k := range SortedKeys(T1) {
		t.Logf("T1: angle/pi %.9f  total length %.9f", k, T1[k])
	}
	for _, k := range SortedKeys(O) {
		t.Logf("O:  angle/pi %.9f  total length %.9f", k, O[k])
	}
	near(t, "T1: length at pi/2", T1[0.5], 3, 1e-9)
	near(t, "T1: length at arccos(1/sqrt 3)", T1[math.Round(math.Acos(1/math.Sqrt(3))/math.Pi*1e9)/1e9], 3*math.Sqrt2, 1e-9)
	for _, k := range SortedKeys(O) {
		if math.Abs(k*12-math.Round(k*12)) > 1e-6 {
			t.Errorf("O has the angle %.9f pi", k)
		}
	}
	// Lemma lem:vltn-arccos and the residues for the other solids.
	for k, r := range CosSeq(1, 3, 3, 30) {
		if k > 0 && r == 0 {
			t.Errorf("a_%d = 0 mod 3", k)
		}
	}
	// cos 2 theta = -3/5 for the dodecahedron: q = 5, mod 5.
	for k, r := range CosSeq(-3, 5, 5, 30) {
		if k > 0 && r == 0 {
			t.Errorf("b_%d = 0 mod 5", k)
		}
	}
	// cos 2 theta = 1/9 for the icosahedron: q = 9, mod 3.
	for k, r := range CosSeq(1, 9, 3, 30) {
		if k > 0 && r == 0 {
			t.Errorf("c_%d = 0 mod 3", k)
		}
	}
}

// Corollary cor:vltn-buffon and exercise exr:vltn-buffon-test.
func TestNeedle(t *testing.T) {
	hit, mean := Needle(1000000, 1, 1, 12)
	near(t, "share of hits, l = d = 1", hit, 2/math.Pi, 0.003)
	near(t, "mean crossings, l = d = 1", mean, 2/math.Pi, 0.003)
	_, mean = Needle(1000000, 3, 1, 12)
	near(t, "mean crossings, l = 3, d = 1", mean, 6/math.Pi, 0.01)
}

// Section 12.7: the constants of the kinematic formula.
func TestConstants(t *testing.T) {
	near(t, "plane: c_{2,0,1}", KinematicConstant(2, 0, 1), 2/math.Pi, 1e-12)
	near(t, "space: c_{3,0,1}", KinematicConstant(3, 0, 1), 0.5, 1e-12)
	near(t, "space: c_{3,0,2}", KinematicConstant(3, 0, 2), 0.5, 1e-12)
	near(t, "space: c_{3,1,2}", KinematicConstant(3, 1, 2), math.Pi/4, 1e-12)
	near(t, "space: c_{3,1,3}", KinematicConstant(3, 1, 3), 1, 1e-12)
	// The principal formula for two balls: vol(rB + sB) = sum c V_k V_{n-k}.
	for n := 2; n <= 5; n++ {
		r, s := 0.7, 1.9
		sum := 0.0
		for k := 0; k <= n; k++ {
			sum += KinematicConstant(n, 0, k) * BallV(n, k, r) * BallV(n, n-k, s)
		}
		near(t, "balls, principal formula", sum, Kappa(n)*math.Pow(r+s, float64(n)), 1e-9)
	}
	// The slice integral of Section 12.7.
	for m := 1; m <= 4; m++ {
		for j := 0; j <= 3; j++ {
			near(t, "slice integral", SliceIntegral(m, j, 200000), Kappa(m+j)/Kappa(j), 1e-6)
		}
	}
	// The plane formula 2 pi (A + A') + L L' for a square and a segment.
	near(t, "square and segment of length 2", SegmentMeasure(2, 100000), 2*math.Pi+8*2, 1e-6)
}
