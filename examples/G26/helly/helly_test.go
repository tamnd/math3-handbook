package helly

import (
	"fmt"
	"math/big"
	"testing"
)

func show(p Vec) string {
	return fmt.Sprintf("(%s, %s)", p[0].RatString(), p[1].RatString())
}

func pts(xy ...int64) []Vec {
	var out []Vec
	for i := 0; i+1 < len(xy); i += 2 {
		out = append(out, V(xy[i], xy[i+1]))
	}
	return out
}

var (
	square   = pts(0, 0, 2, 0, 0, 2, 2, 2)
	exercise = pts(0, 0, 4, 0, 0, 4, 1, 1)
	hexagon  = pts(2, 0, 1, 2, -1, 2, -2, 0, -1, -2, 1, -2)
	seven    = pts(1, 5, 2, 2, 4, 1, 6, 1, 6, 4, 5, 6, 4, 7)
	ten      = pts(0, 0, 9, 1, 10, 6, 6, 10, 1, 8, 3, 3, 7, 4, 4, 7, 2, 5, 8, 8)
)

// nine has three clusters of three points. No point has depth 4: each
// point fails one of 10x - 7y <= 10, 10x + 7y >= 110 and y <= 1, and the
// other side of that line holds only one cluster.
var nine = pts(0, 0, 1, 0, 0, 1, 12, 0, 11, 0, 11, 1, 6, 10, 5, 9, 7, 9)

func TestNine(t *testing.T) {
	if _, d := Centerpoint(nine); d != 3 {
		t.Errorf("nine: best depth %d, want 3", d)
	}
}

func TestRadon(t *testing.T) {
	cases := []struct {
		name string
		pts  []Vec
		pos  int
		want Vec
	}{
		{"square", square, 2, V(1, 1)},
		{"exercise", exercise, 1, V(1, 1)},
		{"line", []Vec{V(0), V(3), V(1)}, 1, V(1)},
		{"space", []Vec{V(0, 0, 0), V(2, 0, 0), V(0, 2, 0), V(0, 0, 2), V(1, 1, 1)}, 2, Vec{big.NewRat(2, 3), big.NewRat(2, 3), big.NewRat(2, 3)}},
	}
	for _, c := range cases {
		pos, rest, p, ok := Radon(c.pts)
		if !ok || len(pos) != c.pos || len(pos)+len(rest) != len(c.pts) || !Equal(p, c.want) {
			t.Errorf("%s: got %v %v %v", c.name, pos, rest, p)
		}
	}
	if _, _, _, ok := Radon(pts(0, 0, 1, 0, 0, 1)); ok {
		t.Errorf("a triangle has no affine relation")
	}
}

func TestCaratheodory(t *testing.T) {
	w := make([]*big.Rat, len(hexagon))
	for i := range w {
		w[i] = big.NewRat(1, 6)
	}
	idx, wt := Caratheodory(hexagon, w)
	if len(idx) > 3 {
		t.Fatalf("kept %d points", len(idx))
	}
	sum, x, y := new(big.Rat), new(big.Rat), new(big.Rat)
	for i, j := range idx {
		if wt[i].Sign() <= 0 {
			t.Errorf("weight %v", wt[i])
		}
		sum.Add(sum, wt[i])
		x.Add(x, new(big.Rat).Mul(wt[i], hexagon[j][0]))
		y.Add(y, new(big.Rat).Mul(wt[i], hexagon[j][1]))
	}
	if sum.Cmp(big.NewRat(1, 1)) != 0 || x.Sign() != 0 || y.Sign() != 0 {
		t.Errorf("got %v %v: sum %v point (%v, %v)", idx, wt, sum, x, y)
	}
}

func TestDepth(t *testing.T) {
	cases := []struct {
		name string
		q    Vec
		pts  []Vec
		want int
	}{
		{"square centre", V(1, 1), square, 2},
		{"square corner", V(0, 0), square, 1},
		{"outside", V(5, 5), square, 0},
		{"Tverberg point", V(4, 3), seven, 3},
		{"repeated", V(0, 0), pts(0, 0, 0, 0, 1, 0), 2},
		{"ten points", V(5, 5), ten, 4},
	}
	for _, c := range cases {
		if got := Depth(c.q, c.pts); got != c.want {
			t.Errorf("%s: got %d, want %d", c.name, got, c.want)
		}
	}
}

func TestCenterpoint(t *testing.T) {
	for _, s := range [][]Vec{square, hexagon, seven, ten} {
		q, d := Centerpoint(s)
		if 3*d < len(s) {
			t.Errorf("%v: depth %d of %d points", show(q), d, len(s))
		}
	}
}

func TestTverberg(t *testing.T) {
	parts, q, ok := Tverberg(seven, 3)
	if !ok || !Equal(q, V(4, 3)) {
		t.Fatalf("got %v %v %v", parts, q, ok)
	}
	if _, _, ok := Tverberg(seven[:6], 3); ok {
		t.Errorf("six points in convex position have no Tverberg partition into 3 parts")
	}
}

func ExampleRadon() {
	pos, rest, p, _ := Radon(exercise)
	fmt.Println(pos, rest, show(p))
	// Output: [3] [0 1 2] (1, 1)
}

func ExampleCaratheodory() {
	w := make([]*big.Rat, len(hexagon))
	for i := range w {
		w[i] = big.NewRat(1, 6)
	}
	idx, wt := Caratheodory(hexagon, w)
	fmt.Println(idx, wt)
	// Output: [0 3] [1/2 1/2]
}

func ExampleCenterpoint() {
	q, d := Centerpoint(ten)
	fmt.Println(show(q), d)
	// Output: (71/15, 71/15) 4
}

func ExampleTverberg() {
	parts, q, _ := Tverberg(seven, 3)
	fmt.Println(parts, show(q))
	// Output: [[0 3 5] [1 4] [2 6]] (4, 3)
}
