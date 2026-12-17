package conic

import (
	"math/big"
	"testing"
)

func r(n, d int64) *big.Rat { return big.NewRat(n, d) }

func pts(xy ...int64) [5][2]*big.Rat {
	var p [5][2]*big.Rat
	for i := range 5 {
		p[i] = [2]*big.Rat{r(xy[4*i], xy[4*i+1]), r(xy[4*i+2], xy[4*i+3])}
	}
	return p
}

// The nine normal forms of Section 6.4, and the conics of the examples.
func TestClassify(t *testing.T) {
	cases := []struct {
		q    Conic
		want string
	}{
		{New(1, 0, 1, 0, 0, -1), Ellipse},
		{New(1, 0, 1, 0, 0, 1), ImaginaryEllipse},
		{New(1, 0, -1, 0, 0, -1), Hyperbola},
		{New(1, 0, 0, 0, -1, 0), Parabola}, // x^2 - 2y
		{New(1, 0, 1, 0, 0, 0), Point},
		{New(1, 0, -1, 0, 0, 0), CrossingLines},
		{New(1, 0, 0, 0, 0, -1), ParallelLines},
		{New(1, 0, 0, 0, 0, 1), ImaginaryParallels},
		{New(1, 0, 0, 0, 0, 0), DoubleLine},
		{New(5, -2, 8, -3, -6, -27), Ellipse}, // 5x^2 - 4xy + 8y^2 - 6x - 12y - 27
		{New(3, 1, 3, 0, 0, -1), Ellipse},     // 3x^2 + 2xy + 3y^2 = 1
		{New(0, 1, 0, 0, 0, -2), Hyperbola},   // 2xy = 2
		{New(-2, 0, -2, 0, 0, 2), Ellipse},    // the sign of the polynomial does not matter
		{New(1, -1, 2, 1, -1, 1), Point},      // (x - y + 1)^2 + y^2 = 0 at (-1, 0)
		{New(1, -1, 1, -1, 1, 1), DoubleLine}, // (x - y - 1)^2
		{New(1, 1, 1, 0, 0, -1), ParallelLines},
	}
	for _, c := range cases {
		got, err := Classify(c.q)
		if err != nil || got != c.want {
			t.Errorf("Classify(%v) = %q, %v; want %q", c.q, got, err, c.want)
		}
	}
	if _, err := Classify(New(0, 0, 0, 1, 1, 1)); err == nil {
		t.Error("a line is not a conic")
	}
}

func TestThrough(t *testing.T) {
	cases := []struct {
		p    [5][2]*big.Rat
		want Conic
		kind string
	}{
		{pts(5, 1, 0, 1, 0, 1, 5, 1, -5, 1, 0, 1, 3, 1, 4, 1, 4, 1, -3, 1), New(1, 0, 1, 0, 0, -25), Ellipse},
		{pts(1, 1, 1, 1, 2, 1, 1, 2, -1, 1, -1, 1, 3, 1, 1, 3, 1, 2, 2, 1), New(0, 1, 0, 0, 0, -2), Hyperbola},
		{pts(0, 1, 0, 1, 1, 1, 1, 1, -1, 1, 1, 1, 2, 1, 4, 1, 3, 1, 9, 1), New(2, 0, 0, 0, -1, 0), Parabola},
		{pts(0, 1, 0, 1, 1, 1, 0, 1, 2, 1, 0, 1, 0, 1, 1, 1, 0, 1, 2, 1), New(0, 1, 0, 0, 0, 0), CrossingLines},
	}
	for _, c := range cases {
		q, err := Through(c.p)
		if err != nil || !Proportional(q, c.want) {
			t.Errorf("Through = %v, %v; want a multiple of %v", q, err, c.want)
			continue
		}
		for _, pt := range c.p {
			if q.Value(pt[0], pt[1]).Sign() != 0 {
				t.Errorf("the conic %v misses (%v, %v)", q, pt[0], pt[1])
			}
		}
		if got, _ := Classify(q); got != c.kind {
			t.Errorf("the conic through the points is a %s, want %s", got, c.kind)
		}
	}
	// Four points on a line: many conics pass through the five points.
	if _, err := Through(pts(0, 1, 0, 1, 1, 1, 0, 1, 2, 1, 0, 1, 3, 1, 0, 1, 0, 1, 1, 1)); err == nil {
		t.Error("four points on a line give no unique conic")
	}
}

func TestOnLine(t *testing.T) {
	// The line y = 1 meets the circle x^2 + y^2 = 25 where t^2 + 1 - 25 = 0, at x = 4 and x = -4.
	u, w, z := OnLine(New(1, 0, 1, 0, 0, -25), [2]*big.Rat{r(0, 1), r(1, 1)}, [2]*big.Rat{r(1, 1), r(0, 1)})
	if u.Cmp(r(1, 1)) != 0 || w.Sign() != 0 || z.Cmp(r(-24, 1)) != 0 {
		t.Errorf("OnLine = %v, %v, %v", u, w, z)
	}
	// The tangent x = 5 at (5, 0): the double root t = 0.
	u, w, z = OnLine(New(1, 0, 1, 0, 0, -25), [2]*big.Rat{r(5, 1), r(0, 1)}, [2]*big.Rat{r(0, 1), r(1, 1)})
	if u.Cmp(r(1, 1)) != 0 || w.Sign() != 0 || z.Sign() != 0 {
		t.Errorf("tangent: OnLine = %v, %v, %v", u, w, z)
	}
}
