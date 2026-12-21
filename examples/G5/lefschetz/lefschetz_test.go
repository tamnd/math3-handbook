package lefschetz

import (
	"fmt"
	"math/big"
	"testing"
)

// cells returns the boundaries D_0, ..., D_N (D_0 unused) of a complex with
// the given numbers of cells, from the matrices of D_1, ..., D_N.
func cells(d ...Matrix) []Matrix { return append([]Matrix{{}}, d...) }

func ids(counts ...int) []Matrix {
	var f []Matrix
	for _, c := range counts {
		f = append(f, Identity(c))
	}
	return f
}

func both(t *testing.T, name string, d, f []Matrix, want int64) {
	t.Helper()
	got, err := Number(d, f)
	if err != nil || got != want {
		t.Errorf("%s: Number = %d, %v; want %d", name, got, err, want)
	}
	tr, err := HomologyTraces(d, f)
	if err != nil {
		t.Fatalf("%s: HomologyTraces: %v", name, err)
	}
	if s := Alternating(tr); s.Cmp(new(big.Rat).SetInt64(want)) != 0 {
		t.Errorf("%s: HomologyTraces sum = %v (traces %v), want %d", name, s, tr, want)
	}
}

func TestEuler(t *testing.T) {
	both(t, "S^2", cells(New(1, 0), New(0, 1)), ids(1, 0, 1), 2)
	both(t, "T^2", cells(New(1, 2), New(2, 1)), ids(1, 2, 1), 0)
	both(t, "RP^2", cells(New(1, 1), New(1, 1, 2)), ids(1, 1, 1), 1)
	// The Delta complex of the torus: one vertex, edges a, b, c, two triangles.
	torus := cells(New(1, 3), New(3, 2, 1, 1, 1, 1, -1, -1))
	both(t, "torus Delta", torus, ids(1, 3, 2), 0)
	// The boundary of the 2-simplex, a circle with 3 vertices and 3 edges.
	circle := cells(New(3, 3, -1, 0, 1, 1, -1, 0, 0, 1, -1))
	both(t, "triangle", circle, ids(3, 3), 0)
}

func TestMaps(t *testing.T) {
	for _, deg := range []int64{-2, 0, 1, 3} {
		f := []Matrix{Identity(1), New(1, 1, deg)}
		both(t, fmt.Sprintf("z^%d", deg), cells(New(1, 1)), f, 1-deg)
	}
	// RP^2 with f_1 = f_2 = (m): L = 1 (ex:lef-rp2-cells).
	for _, m := range []int64{-3, 0, 5} {
		f := []Matrix{Identity(1), New(1, 1, m), New(1, 1, m)}
		both(t, "RP^2 map", cells(New(1, 1), New(1, 1, 2)), f, 1)
	}
	// The map a -> ab, b -> b of the wedge of two circles (chk:lef-number).
	f := []Matrix{Identity(1), New(2, 2, 1, 0, 1, 1)}
	both(t, "wedge", cells(New(1, 2)), f, -1)
	// The simplicial map 0 -> 1 -> 2 -> 0 of the triangle: a rotation, L = 0.
	rot := []Matrix{New(3, 3, 0, 0, 1, 1, 0, 0, 0, 1, 0), New(3, 3, 0, 0, 1, 1, 0, 0, 0, 1, 0)}
	both(t, "rotation", cells(New(3, 3, -1, 0, 1, 1, -1, 0, 0, 1, -1)), rot, 0)
	// A constant map of the triangle to the vertex 0: L = 1.
	cst := []Matrix{New(3, 3, 1, 1, 1, 0, 0, 0, 0, 0, 0), New(3, 3)}
	both(t, "constant", cells(New(3, 3, -1, 0, 1, 1, -1, 0, 0, 1, -1)), cst, 1)
}

func TestNotChainMap(t *testing.T) {
	f := []Matrix{Identity(1), New(1, 1, 2), New(1, 1, 3)}
	if _, err := Number(cells(New(1, 1), New(1, 1, 2)), f); err == nil {
		t.Error("RP^2 with f_1 = 2, f_2 = 3 is not a chain map, but Number accepted it")
	}
}

var cat = New(2, 2, 2, 1, 1, 1)

func TestCatMap(t *testing.T) {
	if l := TorusL(cat); l.Int64() != -1 {
		t.Errorf("L(cat) = %v, want -1", l)
	}
	want := []int64{1, 5, 16, 45, 121, 320, 841, 2205}
	for n := 1; n <= 20; n++ {
		c := TorusCount(Power(cat, n)).Int64()
		if n <= len(want) && c != want[n-1] {
			t.Errorf("N_%d = %d, want %d", n, c, want[n-1])
		}
		if n == 20 && c != 228826125 {
			t.Errorf("N_20 = %d, want 228826125", c)
		}
		if n <= 8 {
			d, pts, err := TorusFixed(Power(cat, n))
			if err != nil || int64(len(pts)) != c || d != c {
				t.Errorf("TorusFixed(A^%d): %d points, denominator %d, %v; want %d", n, len(pts), d, err, c)
			}
			an := Power(cat, n)
			for _, p := range pts {
				x0 := an.E[0][0]*p[0] + an.E[0][1]*p[1] - p[0]
				x1 := an.E[1][0]*p[0] + an.E[1][1]*p[1] - p[1]
				if x0%d != 0 || x1%d != 0 {
					t.Errorf("(%d, %d)/%d is not fixed by A^%d", p[0], p[1], d, n)
				}
			}
		}
	}
	d, pts, _ := TorusFixed(Power(cat, 2))
	if d != 5 || fmt.Sprint(pts) != "[[0 0] [1 2] [2 4] [3 1] [4 3]]" {
		t.Errorf("fixed points of A^2: %d %v", d, pts)
	}
}

func TestTorus(t *testing.T) {
	cases := []struct {
		a     Matrix
		count int64
	}{
		{New(2, 2, -1, 0, 0, -1), 4},
		{New(2, 2, 1, 2, 3, 4), 6},
		{Power(New(2, 2, 1, 2, 3, 4), 2), 24},
		{New(2, 2, 0, 1, 1, 0), 0},
		{New(1, 1, 3), 2},
		{New(3, 3, 2, 0, 0, 0, 3, 0, 0, 0, 4), 6},
	}
	for _, c := range cases {
		if got := TorusCount(c.a).Int64(); got != c.count {
			t.Errorf("TorusCount(%v) = %d, want %d", c.a.E, got, c.count)
		}
		if c.a.Rows == 2 && c.count > 0 {
			d, pts, err := TorusFixed(c.a)
			if err != nil || int64(len(pts)) != c.count {
				t.Errorf("TorusFixed(%v) = %d points, %v; want %d", c.a.E, len(pts), err, c.count)
			}
			for _, p := range pts {
				x0 := c.a.E[0][0]*p[0] + c.a.E[0][1]*p[1] - p[0]
				x1 := c.a.E[1][0]*p[0] + c.a.E[1][1]*p[1] - p[1]
				if x0%d != 0 || x1%d != 0 {
					t.Errorf("(%d, %d)/%d is not fixed by %v", p[0], p[1], d, c.a.E)
				}
			}
		}
	}
}

// TestOneFixedPoint counts the 2 x 2 matrices with entries in {-2, ..., 2}
// whose map of the torus has exactly one fixed point (exr:lef-compute).
func TestOneFixedPoint(t *testing.T) {
	plus, minus := 0, 0
	for a := int64(-2); a <= 2; a++ {
		for b := int64(-2); b <= 2; b++ {
			for c := int64(-2); c <= 2; c++ {
				for d := int64(-2); d <= 2; d++ {
					switch TorusL(New(2, 2, a, b, c, d)).Int64() {
					case 1:
						plus++
					case -1:
						minus++
					}
				}
			}
		}
	}
	if plus != 60 || minus != 60 {
		t.Errorf("one fixed point: %d with +1, %d with -1; want 60 and 60", plus, minus)
	}
}

func Example() {
	sphere := []Matrix{{}, New(1, 0), New(0, 1)}
	l, _ := Number(sphere, []Matrix{Identity(1), Identity(0), Identity(1)})
	fmt.Println("L(id S^2) =", l)
	fmt.Println("L(cat) =", TorusL(New(2, 2, 2, 1, 1, 1)))
	d, pts, _ := TorusFixed(New(2, 2, 5, 3, 3, 2))
	fmt.Println(len(pts), "fixed points of A^2, with denominator", d)
	// Output:
	// L(id S^2) = 2
	// L(cat) = -1
	// 5 fixed points of A^2, with denominator 5
}
