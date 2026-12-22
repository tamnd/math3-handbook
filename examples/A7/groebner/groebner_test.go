package groebner

import (
	"fmt"
	"math/big"
	"math/rand"
	"slices"
	"strings"
	"testing"
)

// parse reads polynomials separated by commas; vars is a list such as "x y z".
func parse(t *testing.T, o Order, vars, text string) []Poly {
	t.Helper()
	var out []Poly
	for _, s := range strings.Split(text, ",") {
		f, err := o.Parse(s, strings.Fields(vars)...)
		if err != nil {
			t.Fatal(err)
		}
		out = append(out, f)
	}
	return out
}

func format(fs []Poly, vars string) string {
	var out []string
	for _, f := range fs {
		out = append(out, Format(f, strings.Fields(vars)...))
	}
	return strings.Join(out, ", ")
}

func want(t *testing.T, what, got, expected string) {
	t.Helper()
	if got != expected {
		t.Errorf("%s: got %q, want %q", what, got, expected)
	}
}

var orders = map[string]Order{"lex": Lex, "grlex": GrLex, "grevlex": GrevLex}

func TestOrders(t *testing.T) {
	for name, expected := range map[string]string{
		"lex":     "x^2, x*y, x*z, y^2, y*z, z^2",
		"grlex":   "x^2, x*y, x*z, y^2, y*z, z^2",
		"grevlex": "x^2, x*y, y^2, x*z, y*z, z^2",
	} {
		o := orders[name]
		ms := parse(t, o, "x y z", "z^2, y*z, x*z, y^2, x*y, x^2")
		slices.SortFunc(ms, func(f, g Poly) int { return o(g[0].E, f[0].E) })
		want(t, name, format(ms, "x y z"), expected)
	}
	// The leading monomials of x*z + y^3 + z^2 in the three orders.
	for name, expected := range map[string]string{
		"lex": "x*z", "grlex": "y^3", "grevlex": "y^3",
	} {
		f := parse(t, orders[name], "x y z", "x*z + y^3 + z^2")[0]
		want(t, name, Format(f[:1], "x", "y", "z"), expected)
	}
}

func TestOpening(t *testing.T) {
	for name, o := range orders {
		f := parse(t, o, "x y", "x^2*y + x*y^2 + y^2")[0]
		gs := parse(t, o, "x y", "x*y - 1, y^2 - 1")
		q, r := o.Divide(f, gs)
		want(t, name, format(append(q, r), "x y"), "x + y, 1, x + y + 1")
		q, r = o.Divide(f, []Poly{gs[1], gs[0]})
		want(t, name, format(append(q, r), "x y"), "x + 1, x, 2*x + 1")
	}
}

func TestReduced(t *testing.T) {
	for _, c := range []struct{ order, vars, in, out string }{
		{"lex", "x y z", "y - x^2, z - x^3", "x^2 - y, x*y - z, x*z - y^2, y^3 - z^2"},
		{"lex", "t y z", "y - t^2, z - t^3", "t^2 - y, t*y - z, t*z - y^2, y^3 - z^2"},
		{"lex", "z y x", "y - x^2, z - x^3", "z - x^3, y - x^2"},
		{"grevlex", "x y z", "y - x^2, z - x^3", "x^2 - y, x*y - z, y^2 - x*z"},
		{"lex", "x y", "x*y - 1, y^2 - 1", "x - y, y^2 - 1"},
		{"grevlex", "x y z w", "y^2 - x*z, y*z - x*w, z^2 - y*w", "y^2 - x*z, y*z - x*w, z^2 - y*w"},
		{"grlex", "x y z w", "y^2 - x*z, y*z - x*w, z^2 - y*w", "x*z - y^2, x*w - y*z, y*w - z^2"},
		{"lex", "x y z w", "y^2 - x*z, y*z - x*w, z^2 - y*w", "x*z - y^2, x*w - y*z, y*w - z^2"},
		// Example 1 of Buchberger's thesis.
		{"grlex", "x y z", "x^2 - 2*y + x, x*z - z, z^2 - 2*z + y",
			"x^2 + x - 2*y, x*y - y, x*z - z, y^2 - y, y*z - z, z^2 + y - 2*z"},
		// The certificate for d = 2, and the radical membership of x in (x^2).
		{"lex", "x y", "x^2, 1 - x*y", "1"},
		{"lex", "t x", "x^2, 1 - t*x", "1"},
		{"lex", "t x y", "x^2*y, 1 - t*x", "t*x - 1, y"},
		// The staircase, the four points on a circle, and the exercises.
		{"grlex", "x y", "x^3 - y^2, x*y^2 - x", "y^4 - y^2, x^3 - y^2, x*y^2 - x"},
		{"lex", "x y", "x^2 + y^2 - 5, x*y - 2", "x + 1/2*y^3 - 5/2*y, y^4 - 5*y^2 + 4"},
		{"lex", "t x y", "x - t^2 + 1, y - t^3 + t", "t^2 - x - 1, t*x - y, t*y - x^2 - x, x^3 + x^2 - y^2"},
		{"lex", "t x y", "t*x, x^2 - t*x^2, y - t*y", "t*x, t*y - y, x^2, x*y"},
		{"lex", "t x y", "t*x, y - t*y", "t*x, t*y - y, x*y"},
		{"lex", "t x y", "x - t - 1, y - t^2", "t - x + 1, x^2 - 2*x - y + 1"},
		{"lex", "x y", "2*x + 4*y, x + y", "x, y"},
		{"lex", "x y", "x^2 + 1, x^2 + y^2", "x^2 + 1, y^2 - 1"},
		{"lex", "t x y", "x^2, y^3, 1 - t*x - t*y", "1"},
		{"lex", "x y z w", "x - y^3, y - z^3, z - w^3", "x - w^27, y - w^9, z - w^3"},
		{"grevlex", "x y z w", "x - y^3, y - z^3, z - w^3", "y^3 - x, z^3 - y, w^3 - z"},
		// Edge cases: the zero ideal, the unit ideal, repeats and a generator 0.
		{"lex", "x y", "0", ""},
		{"lex", "x y", "0, 0", ""},
		{"lex", "x y", "3", "1"},
		{"lex", "x y", "x, x + 1/2", "1"},
		{"lex", "x y", "2*x - y, 0, 2*x - y, y - 2*x", "x - 1/2*y"},
	} {
		o := orders[c.order]
		want(t, c.order+": "+c.in, format(o.Reduced(parse(t, o, c.vars, c.in)), c.vars), c.out)
	}
}

// TestUnsorted gives generators that are sorted for a different order.
func TestUnsorted(t *testing.T) {
	const in, vars = "x*z - y^2, y^3 - x", "x y z"
	for from, p := range orders {
		fs := parse(t, p, vars, in)
		before := format(fs, vars)
		for to, o := range orders {
			got := format(o.Reduced(fs), vars)
			want(t, from+" to "+to, got, format(o.Reduced(parse(t, o, vars, in)), vars))
			if to == "grevlex" {
				want(t, from+" to "+to, got, "x^2*z^2 - x*y, x*y*z - x, y^2 - x*z")
			}
		}
		want(t, from+": eliminate", format(Eliminate(1, fs), vars), "y^3*z - y^2")
		want(t, from+": input", format(fs, vars), before)
	}
}

// TestRemainders checks the divisions of the text and of the exercises.
func TestRemainders(t *testing.T) {
	for _, c := range []struct{ order, vars, f, gs, out string }{
		{"lex", "x y", "x^3 + 2*x*y + y", "x^2 - y, x*y - 1", "x, 3, y + 3"},
		{"lex", "x y", "x^3 + 2*x*y + y", "x*y - 1, x^2 - y", "3, x, y + 3"},
		{"lex", "x y z", "x^2", "x - y, x - z", "x + y, 0, y^2"},
		{"lex", "x y z", "x^2", "x - z, x - y", "x + z, 0, z^2"},
		{"grlex", "x y", "x^2*y + x*y^2 + y^2", "x - y, y^2 - 1", "x*y + 2*y^2, 2*y + 1, 2*y + 1"},
		{"grlex", "x y", "x^2*y^2", "x*y - 1, y^2 - 1", "x*y + 1, 0, 1"},
		{"grlex", "x y", "x^2*y^2", "y^2 - 1, x*y - 1", "x^2, 0, x^2"},
		{"grlex", "x y", "x^4 + y^5", "x^3 - y^2, x*y^2 - x, y^4 - y^2", "x, 1, y, y^3 + x"},
		{"grlex", "x y", "x^3*y^2 - y^2", "x^3 - y^2, x*y^2 - x, y^4 - y^2", "y^2, 0, 1, 0"},
	} {
		o := orders[c.order]
		q, r := o.Divide(parse(t, o, c.vars, c.f)[0], parse(t, o, c.vars, c.gs))
		want(t, c.f+" by "+c.gs, format(append(q, r), c.vars), c.out)
	}
}

// TestPairs replays runs of the algorithm that skip the pairs with coprime
// leading monomials. It lists the pairs with a new remainder and the skipped
// pairs, and checks that the end is a Gröbner basis.
func TestPairs(t *testing.T) {
	for _, c := range []struct{ order, in, added, coprime string }{
		{"lex", "x^2 - y, x^3 - z", "12 13 24", "15 25 45"},
		{"grlex", "x^2 - 2*y + x, x*z - z, z^2 - 2*z + y", "12 23 34", "13 14 35 16 26 36"},
	} {
		o := orders[c.order]
		g := parse(t, o, "x y z", c.in)
		var added, coprime []string
		for j := 1; j < len(g); j++ {
			for i := 0; i < j; i++ {
				pair := fmt.Sprint(i+1) + fmt.Sprint(j+1)
				if e, f := g[i][0].E, g[j][0].E; e[0]*f[0]+e[1]*f[1]+e[2]*f[2] == 0 {
					coprime = append(coprime, pair)
					continue
				}
				if _, r := o.Divide(o.SPoly(g[i], g[j]), g); len(r) > 0 {
					g, added = append(g, r), append(added, pair)
				}
			}
		}
		for i := range g {
			for j := range i {
				if _, r := o.Divide(o.SPoly(g[j], g[i]), g); len(r) > 0 {
					t.Errorf("%s: pair %d %d has a remainder", c.in, j+1, i+1)
				}
			}
		}
		want(t, c.in, strings.Join(added, " "), c.added)
		want(t, c.in, strings.Join(coprime, " "), c.coprime)
	}
}

func TestEliminate(t *testing.T) {
	for _, c := range []struct {
		l             int
		vars, in, out string
	}{
		{1, "t y z", "y - t^2, z - t^3", "y^3 - z^2"},
		{1, "t x y", "x - t^2 + 1, y - t^3 + t", "x^3 + x^2 - y^2"},
		{1, "x y", "x*y - 1", ""},
		{0, "x y", "x - y", "x - y"},
		{1, "t x y", "t*x, x^2 - t*x^2, y - t*y", "x^2, x*y"},
		{1, "x y", "x*y - 1, y^2 - 1", "y^2 - 1"},
		{2, "x y z", "x + y + z - 6, x - y, x - z", "z - 2"},
	} {
		want(t, c.in, format(Eliminate(c.l, parse(t, Lex, c.vars, c.in)), c.vars), c.out)
	}
}

func TestTwistedCubic(t *testing.T) {
	for name, o := range orders {
		fs := parse(t, o, "x y z w", "y^2 - x*z, y*z - x*w, z^2 - y*w")
		for d := 0; d <= 8; d++ {
			if got := o.Hilbert(4, fs, d); got != 3*d+1 {
				t.Errorf("%s: degree %d: got %d", name, d, got)
			}
		}
	}
	if got := Order(Lex).Hilbert(2, nil, 3); got != 4 {
		t.Errorf("zero ideal: got %d", got)
	}
}

// TestRandom checks the defining properties of division, Buchberger's
// criterion, and that the reduced basis does not depend on the generators.
func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(13))
	random := func(o Order) Poly {
		var f Poly
		for i := 0; i < 1+rng.Intn(3); i++ {
			c := big.NewRat(int64(rng.Intn(7)-3), int64(1+rng.Intn(2)))
			if c.Sign() != 0 {
				f = o.add(f, Poly{{c, []int{rng.Intn(3), rng.Intn(3), rng.Intn(2)}}})
			}
		}
		return f
	}
	one := func() Term { return Term{big.NewRat(1, 1), []int{0, 0, 0}} }
	for run := 0; run < 60; run++ {
		for name, o := range orders {
			fs := []Poly{random(o), random(o)}
			g := o.Buchberger(fs)
			for _, f := range append([]Poly{random(o)}, fs...) {
				q, r := o.Divide(f, g)
				sum := r
				for i := range g {
					for _, s := range q[i] {
						sum = o.add(sum, mul(s, g[i]))
					}
					if len(q[i]) > 0 && len(f) > 0 && o(mul(q[i][0], g[i])[0].E, f[0].E) > 0 {
						t.Fatalf("%s: quotient too large", name)
					}
					for _, s := range r {
						if divides(g[i][0].E, s.E) {
							t.Fatalf("%s: remainder not reduced", name)
						}
					}
				}
				if len(o.sub(sum, one(), f)) != 0 {
					t.Fatalf("%s: division identity fails", name)
				}
			}
			for i := range g {
				for j := range i {
					if _, r := o.Divide(o.SPoly(g[i], g[j]), g); len(r) != 0 {
						t.Fatalf("%s: criterion fails", name)
					}
				}
			}
			a := format(o.Reduced(fs), "x y z")
			other := []Poly{o.sub(fs[1], one(), fs[0]), fs[1], fs[0]}
			want(t, name, format(o.Reduced(other), "x y z"), a)
		}
	}
}

func TestParse(t *testing.T) {
	for _, bad := range []string{"x^-1", "u", "x*"} {
		if _, err := Order(Lex).Parse(bad, "x"); err == nil {
			t.Errorf("%q accepted", bad)
		}
	}
	f := parse(t, Lex, "x y", "-1/2*x*y^2 - 3 + x + 3 - x")[0]
	want(t, "format", Format(f, "x", "y"), "-1/2*x*y^2")
}
