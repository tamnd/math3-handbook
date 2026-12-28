package chow

import (
	"errors"
	"testing"
)

// pow returns x^n.
func pow(n int) Poly { return Term(1, n, 0) }

// double returns the curve y^2 = x^(2m) (1 + x).
func double(m int) Poly { return Sum(Term(1, 0, 2), Term(-1, 2*m, 0), Term(-1, 2*m+1, 0)) }

var y = Term(1, 0, 1)

// TestOrder has the numbers of Sections 12.1 and 12.2 and of the exercise on two branches.
func TestOrder(t *testing.T) {
	one, node := Term(1, 0, 0), double(1)
	cusp := Sum(Term(1, 0, 2), Term(-1, 3, 0))
	five := Sum(Term(1, 0, 2), Term(-1, 5, 0))
	parabola := Sum(y, Term(-1, 2, 0))
	circle := func(b, d int64) Poly { return Sum(pow(2), Term(1, 0, 2), Term(b-1, 0, 1), Term(d, 0, 0)) }
	for _, c := range []struct {
		name    string
		f, g, h Poly
		want    int
	}{
		{"node x", node, pow(1), one, 2},
		{"node y", node, y, one, 2},
		{"node y/x", node, y, pow(1), 0},
		{"cusp x", cusp, pow(1), one, 2},
		{"cusp y", cusp, y, one, 3},
		{"cusp y/x", cusp, y, pow(1), 1},
		{"y^2 = x^5, y", five, y, one, 5},
		{"y^2 = x^5, x", five, pow(1), one, 2},
		{"y^2 = x^5, y/x^2", five, y, pow(2), 1},
		{"x^2 + y^2, x", Sum(pow(2), Term(1, 0, 2)), pow(1), one, 2},
		{"tacnode (y - x^2)/x^2", double(2), Sum(y, Term(-1, 2, 0)), pow(2), 1},
		{"tacnode (y - x^2)/(y + x^2)", double(2), Sum(y, Term(-1, 2, 0)), Sum(y, pow(2)), 0},
		{"circle 2 at 0", parabola, circle(-1, 0), one, 2},
		{"circle 2 at 1", parabola.Shift(1, 1), circle(-1, 0).Shift(1, 1), one, 1},
		{"circle 2 at -1", parabola.Shift(-1, 1), circle(-1, 0).Shift(-1, 1), one, 1},
		{"circle 3 at 1", parabola.Shift(1, 1), circle(-2, 1).Shift(1, 1), one, 2},
		{"circle 3 at -1", parabola.Shift(-1, 1), circle(-2, 1).Shift(-1, 1), one, 2},
	} {
		if got, err := Order(c.f, c.g, c.h); err != nil || got != c.want {
			t.Errorf("%s: %d, %v, want %d", c.name, got, err, c.want)
		}
	}
}

// branches returns the sum of the orders of g(t^2-1, t(t^2-1)^m) at t = 1 and t = -1. The polynomial in t is
// computed as a Poly in x alone.
func branches(g Poly, m int) int {
	x := Sum(pow(2), Term(-1, 0, 0))
	yt := pow(1)
	for range m {
		yt = yt.Mul(x)
	}
	p := Poly{}
	for e, c := range g {
		q := Poly{{0, 0}: c}
		for range e[0] {
			q = q.Mul(x)
		}
		for range e[1] {
			q = q.Mul(yt)
		}
		p = Sum(p, q)
	}
	_, a := p.Shift(1, 0).axis()
	_, b := p.Shift(-1, 0).axis()
	return a + b
}

// TestNormalization compares lengths with the sum over the normalization on y^2 = x^(2m) (1 + x).
func TestNormalization(t *testing.T) {
	for m := 1; m <= 5; m++ {
		for _, c := range []struct {
			g    Poly
			want int
		}{
			{pow(1), 2},
			{y, 2 * m},
			{Sum(y, Term(-1, m, 0)), 2*m + 1},
			{Sum(y, pow(m)), 2*m + 1},
			{Sum(y, Term(3, 1, 1), Term(-2, m+1, 0)), 2 * m},
		} {
			got, err := Intersection(double(m), c.g)
			if err != nil || got != c.want || branches(c.g, m) != c.want {
				t.Errorf("m = %d, %v: %d, %d, %v, want %d", m, c.g, got, branches(c.g, m), err, c.want)
			}
		}
	}
}

// TestCommon has curves with a common component through the origin.
func TestCommon(t *testing.T) {
	node := double(1)
	for _, g := range []Poly{node.Mul(Sum(y, pow(3))), {}, node} {
		if _, err := Intersection(node, g); !errors.Is(err, ErrCommon) {
			t.Errorf("%v: %v", g, err)
		}
	}
	line := Sum(pow(1), Term(1, 0, 0)) // it does not contain the origin
	if n, err := Intersection(y.Mul(line), pow(4).Mul(line)); err != nil || n != 4 {
		t.Errorf("%d, %v", n, err)
	}
}

func TestMonomialCycle(t *testing.T) {
	for _, c := range []struct {
		gens [][2]int
		x, y int
	}{
		{[][2]int{{0, 2}}, 0, 2},
		{[][2]int{{1, 1}, {0, 2}}, 0, 1},
		{[][2]int{{2, 3}}, 2, 3},
		{[][2]int{{2, 3}, {3, 2}}, 2, 2},
	} {
		if x, y := MonomialCycle(c.gens); x != c.x || y != c.y {
			t.Errorf("%v: %d, %d", c.gens, x, y)
		}
	}
}

func TestProduct(t *testing.T) {
	x := Whole(1, 1)
	if d := x.Cut(1, 1); d[0][1] != 1 || d[1][0] != 1 {
		t.Errorf("diagonal: %v", d)
	}
	if n := x.Cut(1, 1).Cut(1, 1).Degree(); n != 2 {
		t.Errorf("O(1, 1) twice: %d", n)
	}
	// The degree of the Segre embedding of a product is a binomial coefficient.
	for _, c := range [][3]int{{1, 2, 3}, {2, 2, 6}, {3, 2, 10}} {
		k := Whole(c[0], c[1])
		for range c[0] + c[1] {
			k = k.Cut(1, 1)
		}
		if k.Degree() != c[2] {
			t.Errorf("Segre %v: %d", c, k.Degree())
		}
	}
	// Two cuts commute.
	a, b := Whole(2, 2).Cut(2, -1).Cut(3, 5), Whole(2, 2).Cut(3, 5).Cut(2, -1)
	for i := range a {
		for j := range a[i] {
			if a[i][j] != b[i][j] {
				t.Errorf("%v and %v", a, b)
			}
		}
	}
}
