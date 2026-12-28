package cech

import (
	"slices"
	"testing"
)

func TestThreePieces(t *testing.T) {
	// The table for A^3 without the origin: the places with a negative exponent decide.
	for _, c := range []struct {
		exponents []int
		want      []int
	}{
		{[]int{2, 0, 1}, []int{1, 0, 0}},
		{[]int{-1, 0, 4}, []int{0, 0, 0}},
		{[]int{0, -3, 4}, []int{0, 0, 0}},
		{[]int{-1, -2, 0}, []int{0, 0, 0}},
		{[]int{-1, -2, -1}, []int{0, 0, 1}},
	} {
		for _, p := range []int{2, 3, 7} {
			if got := Monomial(p, c.exponents); !slices.Equal(got, c.want) {
				t.Errorf("p=%d %v: got %v, want %v", p, c.exponents, got, c.want)
			}
		}
	}
}

func TestPuncturedSpaces(t *testing.T) {
	// Only no negative place (H^0) and all places negative (H^(n-1)) give something.
	for n := 2; n <= 5; n++ {
		for set := range 1 << n {
			exponents := make([]int, n)
			for i := range n {
				if set&(1<<i) != 0 {
					exponents[i] = -1
				}
			}
			want := make([]int, n)
			if set == 0 {
				want[0] = 1
			}
			if set == 1<<n-1 {
				want[n-1] = 1
			}
			if got := Monomial(5, exponents); !slices.Equal(got, want) {
				t.Errorf("n=%d set=%b: got %v, want %v", n, set, got, want)
			}
		}
	}
}

func TestPuncturedPlaneDegrees(t *testing.T) {
	// The part of H^1 in degree -d has the dimension d-1.
	for d := 2; d <= 7; d++ {
		sum := 0
		for a := -20; a <= 20; a++ {
			sum += Monomial(3, []int{a, -d - a})[1]
		}
		if sum != d-1 {
			t.Errorf("d=%d: got %d", d, sum)
		}
	}
}

func TestLine(t *testing.T) {
	for m := -8; m <= 8; m++ {
		want := []int{max(m+1, 0), max(-m-1, 0)}
		if got := Line(2, m); !slices.Equal(got, want) {
			t.Errorf("O(%d): got %v, want %v", m, got, want)
		}
	}
}

func TestQuadric(t *testing.T) {
	// The Künneth formula with the numbers of P^1.
	for a := -5; a <= 4; a++ {
		for b := -5; b <= 4; b++ {
			x, y := Line(3, a), Line(3, b)
			want := []int{x[0] * y[0], x[0]*y[1] + x[1]*y[0], x[1] * y[1], 0}
			if got := Quadric(3, a, b); !slices.Equal(got, want) {
				t.Errorf("O(%d,%d): got %v, want %v", a, b, got, want)
			}
		}
	}
	if got := Quadric(3, -2, 3); got[1] != 4 {
		t.Errorf("h^1(O(-2,3)) = %d", got[1])
	}
}

func TestDoubleCover(t *testing.T) {
	genus := map[int]int{3: 1, 4: 1, 5: 2, 6: 2, 7: 3, 8: 3}
	for n, g := range genus {
		if (n-1)/2 != g {
			t.Errorf("degree %d: smallest g is %d", n, (n-1)/2)
		}
		if h0, h1 := DoubleCover(7, g, 0); h0 != 1 || h1 != g {
			t.Errorf("degree %d: h0=%d h1=%d", n, h0, h1)
		}
		for m := -3; m <= 5; m++ {
			h0, h1 := DoubleCover(7, g, m)
			a, b := Line(7, m), Line(7, m-g-1)
			if h0 != a[0]+b[0] || h1 != a[1]+b[1] {
				t.Errorf("g=%d m=%d: got %d %d, want %v + %v", g, m, h0, h1, a, b)
			}
		}
	}
	want0 := []int{0, 0, 0, 1, 2, 3, 5, 7, 9}
	want1 := []int{7, 5, 3, 2, 1, 0, 0, 0, 0}
	for m := -3; m <= 5; m++ {
		if h0, h1 := DoubleCover(5, 2, m); h0 != want0[m+3] || h1 != want1[m+3] {
			t.Errorf("g=2 m=%d: got %d %d", m, h0, h1)
		}
	}
}

func TestPlaneCurves(t *testing.T) {
	for d, want := range []int{1: 0, 2: 0, 3: 1, 4: 3, 5: 6} {
		if d == 0 {
			continue
		}
		// x^d + 2 x y^(d-1) + y + 1 for d > 1, and x + y + 1 for d = 1.
		rest := make([][]int, d)
		for i := range rest {
			rest[i] = make([]int, d+1)
		}
		rest[0][0], rest[0][1] = 1, 1
		if d > 1 {
			rest[1][d-1] = 2
		}
		c := &Curve{P: 5, D: d, Rest: rest}
		if got := c.Genus(); got != want {
			t.Errorf("degree %d: got %d, want %d", d, got, want)
		}
	}
}

func TestCubic(t *testing.T) {
	// y^2 = x^3 + x: y/x = x^2/y + 1/y, so x times the right side is y.
	c := &Curve{P: 7, D: 3, Rest: [][]int{{0, 0, -1}, {1}, {0}}}
	if c.Genus() != 1 {
		t.Errorf("genus %d", c.Genus())
	}
	sum := c.Reduce(3, -1)
	for key, a := range c.Reduce(1, -1) {
		sum[key] = (sum[key] + a) % 7
	}
	for key, a := range sum {
		if want := key == [2]int{0, 1}; (a == 1) != want || (a != 0) != want {
			t.Errorf("x(x^2/y + 1/y) has the coefficient %d at %v", a, key)
		}
	}
}

func TestThreeSetsOnTheLine(t *testing.T) {
	// 1/(xy) = 1/(x(x+y)) + 1/(y(x+y)) at all points of F_11 where the denominators are units.
	const p = 11
	for x := 1; x < p; x++ {
		for y := 1; y < p; y++ {
			if s := (x + y) % p; s != 0 {
				if inverse(p, x*y) != (inverse(p, x*s)+inverse(p, y*s))%p {
					t.Errorf("x=%d y=%d", x, y)
				}
			}
		}
	}
}
