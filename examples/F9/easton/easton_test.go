package easton

import (
	"strings"
	"testing"
)

var (
	w      = Ix(0, 1)       // omega
	w1     = Ix(0, 0, 1)    // omega_1
	w2     = Ix(0, 0, 0, 1) // omega_2
	gch    = Table{}
	twoUp  = Table{{Shift: 2}}                                       // 2^aleph_b = aleph_(b+2)
	three5 = Table{{Value: Ix(3)}, {From: Ix(1), Value: Ix(5)}}      // the model of Section 8.3
	flat   = Table{{Value: w.Plus(1)}}                               // 2^aleph_n = aleph_(w+1)
	mixed  = Table{{Value: Ix(2)}, {From: Ix(3), Value: w1.Plus(4)}, // a longer table
		{From: w.Plus(1), Value: w2.Plus(1)}, {From: w2.Plus(3), Shift: 3}}
)

// one is the model of Section 8.2 with 2^aleph_k = aleph_l.
func one(k, l Index) Table { return Table{{From: k, Value: l}} }

func indices() []Index {
	var all []Index
	for c3 := 0; c3 < 2; c3++ {
		for c2 := 0; c2 < 2; c2++ {
			for c1 := 0; c1 < 2; c1++ {
				for c0 := 0; c0 < 6; c0++ {
					all = append(all, Ix(c0, c1, c2, c3))
				}
			}
		}
	}
	return all
}

func tables() []Table {
	return []Table{gch, twoUp, three5, flat, mixed, one(Ix(0), w1), one(Ix(1), w2), one(Ix(1), w.Plus(1)),
		one(Ix(1), Ix(4)), one(w.Plus(1), w.Plus(3)), {{Shift: 1}, {From: w, Shift: 2}}}
}

func want(t *testing.T, what string, got, exp Index) {
	t.Helper()
	if got.Cmp(exp) != 0 {
		t.Errorf("%s: got aleph_%v, want aleph_%v", what, got, exp)
	}
}

func TestIndex(t *testing.T) {
	all := indices()
	for i, a := range all {
		for j, b := range all {
			if (a.Cmp(b) < 0) != (i < j) || (a.Cmp(b) == 0) != (i == j) {
				t.Fatalf("wrong order of %v and %v", a, b)
			}
		}
		if c := a.Cof(); !c.Regular() || a.Less(c) {
			t.Errorf("cf of aleph_%v is aleph_%v", a, c)
		}
	}
	for _, c := range []struct{ a, cof Index }{{w, Ix(0)}, {w1, Ix(1)}, {w2, Ix(2)}, {Ix(0, 1, 1), Ix(0)},
		{Ix(0, 0, 2), Ix(1)}, {w.Plus(1), w.Plus(1)}, {Ix(7), Ix(7)}, {Ix(), Ix()}} {
		want(t, "cf aleph_"+c.a.String(), c.a.Cof(), c.cof)
	}
	if s := Ix(3, 1, 2).String(); s != "w_1*2+w+3" {
		t.Error(s)
	}
}

// The lists of Section 8.1.
func TestOpening(t *testing.T) {
	for _, c := range []struct {
		list []Index
		ok   bool
	}{
		{[]Index{Ix(1), Ix(2), Ix(3), Ix(4)}, true},
		{[]Index{Ix(3), Ix(5), Ix(5), Ix(7)}, true},
		{[]Index{w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(1)}, true},
		{[]Index{Ix(2), Ix(2), Ix(3), Ix(4)}, true},
		{[]Index{w1, w1.Plus(1), w1.Plus(1), w1.Plus(1)}, true},
		{[]Index{w, Ix(5), Ix(5), Ix(7)}, false},
		{[]Index{Ix(2), Ix(2), Ix(2), Ix(4)}, false},
		{[]Index{w1, w1, w1.Plus(1), w1.Plus(1)}, false},
		{[]Index{Ix(4), Ix(3), Ix(4), Ix(5)}, false},
	} {
		if Allowed(c.list) != c.ok {
			t.Errorf("Allowed(%v) = %v", c.list, !c.ok)
		}
		var table Table
		for n, v := range c.list {
			table = append(table, Rule{From: Ix(n), Value: v})
		}
		if (table.Check() == nil) != c.ok {
			t.Errorf("the table of %v: %v", c.list, table.Check())
		}
	}
}

func TestLists(t *testing.T) {
	binomial := func(n, k int) int {
		b := 1
		if k < 0 {
			return 0
		}
		for i := 1; i <= k; i++ {
			b = b * (n - k + i) / i
		}
		return b
	}
	for m := 1; m <= 7; m++ {
		for k := 1; k <= min(m, 5); k++ {
			sum := 0
			for _, x := range Rows(k, m)[k-1] {
				sum += x
			}
			formula := binomial(m+k-1, k) - binomial(m+k-1, k-2)
			if l := Lists(k, m); l != sum || l != formula {
				t.Errorf("k = %d, m = %d: %d lists, %d by addition, %d by the formula", k, m, l, sum, formula)
			}
		}
	}
	// The rows of the solution in the text.
	exp := [][]int{{0, 1, 1, 1, 1, 1, 1}, {0, 0, 2, 3, 4, 5, 6}, {0, 0, 0, 5, 9, 14, 20}, {0, 0, 0, 0, 14, 28, 48}}
	for n, row := range Rows(4, 6) {
		for v := range row {
			if row[v] != exp[n][v] {
				t.Errorf("row %d, entry %d is %d", n, v, row[v])
			}
		}
	}
	if Lists(4, 6) != 90 {
		t.Error("not 90 lists")
	}
}

// The values 2^aleph_a of the tables in Sections 8.1, 8.2, 8.3, 8.6 and 8.8, and of the exercises.
func TestValues(t *testing.T) {
	for _, c := range []struct {
		name  string
		table Table
		a     []Index
		two   []Index
	}{
		{"8.2, aleph_4", one(Ix(1), Ix(4)), []Index{Ix(0), Ix(1), Ix(2), Ix(3), Ix(4), w}, []Index{Ix(1), Ix(4), Ix(4), Ix(4), Ix(5), w.Plus(1)}},
		{"8.2, aleph_(w+1)", one(Ix(1), w.Plus(1)), []Index{Ix(0), Ix(1), Ix(2), Ix(3), Ix(4), w, w.Plus(1)},
			[]Index{Ix(1), w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(2)}},
		{"8.2, aleph_w2", one(Ix(1), w2), []Index{Ix(0), Ix(1), Ix(2), Ix(3), Ix(4), w, w.Plus(1), w2},
			[]Index{Ix(1), w2, w2.Plus(1), w2.Plus(1), w2.Plus(1), w2.Plus(1), w2.Plus(1), w2.Plus(1)}},
		{"8.3", three5, []Index{Ix(0), Ix(1), Ix(2), Ix(3), Ix(4), Ix(5), w}, []Index{Ix(3), Ix(5), Ix(5), Ix(5), Ix(5), Ix(6), w.Plus(1)}},
		{"two steps", twoUp, []Index{Ix(0), Ix(7), w, w.Plus(1), w1}, []Index{Ix(2), Ix(9), w.Plus(1), w.Plus(3), w1.Plus(1)}},
		{"constant", flat, []Index{Ix(0), Ix(9), w, w.Plus(1)}, []Index{w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(2)}},
		{"continuum aleph_w1", one(Ix(0), w1), []Index{Ix(0), Ix(1), w, w1}, []Index{w1, w1.Plus(1), w1.Plus(1), w1.Plus(1)}},
		{"constant, aleph_(w+5)", one(Ix(0), w.Plus(5)), []Index{Ix(3), w}, []Index{w.Plus(5), w.Plus(5)}},
	} {
		if err := c.table.Check(); err != nil {
			t.Error(c.name, err)
		}
		for i, a := range c.a {
			want(t, c.name+": 2^aleph_"+a.String(), c.table.Two(a), c.two[i])
		}
	}
	// The first failure of GCH in four models of Section 8.6.
	for _, c := range []struct {
		table Table
		first Index
	}{{three5, Ix(0)}, {one(Ix(3), Ix(5)), Ix(3)}, {one(w.Plus(1), w.Plus(3)), w.Plus(1)},
		{Table{{From: Ix(1), Value: Ix(2)}, {From: Ix(2), Value: w1.Plus(1)}}, Ix(2)}} {
		for _, a := range indices() {
			if c.table.Two(a).Cmp(a.Plus(1)) != 0 {
				want(t, "first failure", a, c.first)
				break
			}
		}
	}
}

// The powers in Sections 8.3 and 8.9 and in the exercises.
func TestPowers(t *testing.T) {
	two2 := one(Ix(0), Ix(2))
	for _, c := range []struct {
		name      string
		table     Table
		a, b, exp Index
	}{
		{"8.3", three5, Ix(2), Ix(0), Ix(3)},
		{"8.3", three5, Ix(4), Ix(1), Ix(5)},
		{"8.3", three5, Ix(4), Ix(0), Ix(4)},
		{"8.3", three5, w, Ix(0), w.Plus(1)},
		{"8.3", three5, w, Ix(1), w.Plus(1)},
		{"8.3", three5, w.Plus(1), Ix(0), w.Plus(1)},
		{"8.3", three5, w1, Ix(0), w1},
		{"8.3", three5, w1, Ix(1), w1.Plus(1)},
		{"8.3", three5, Ix(7), Ix(5), Ix(7)},
		{"aleph_3^aleph_0", two2, Ix(3), Ix(0), Ix(3)},
		{"flat", flat, w, Ix(0), w.Plus(1)},
		{"flat", flat, w.Plus(1), Ix(4), w.Plus(1)},
		{"two steps", twoUp, w, Ix(0), w.Plus(1)},
		{"two steps", twoUp, w1, Ix(1), w1.Plus(1)},
		{"two steps", twoUp, w1, Ix(0), w1},
	} {
		want(t, c.name+": aleph_"+c.a.String()+"^aleph_"+c.b.String(), c.table.Power(c.a, c.b), c.exp)
	}
}

// The laws of ZFC must be true in the answers for each table.
func TestLaws(t *testing.T) {
	all := indices()
	for i, table := range tables() {
		if err := table.Check(); err != nil {
			t.Fatal(i, err)
		}
		for j, b := range all {
			p := table.Two(b)
			if j > 0 && p.Less(table.Two(all[j-1])) {
				t.Errorf("table %d: the value at aleph_%v is too small", i, b)
			}
			if p.Cof().Cmp(b) <= 0 {
				t.Errorf("table %d: cf(2^aleph_%v) is too small", i, b)
			}
			want(t, "aleph_a^aleph_a", table.Power(b, b), p)
			if table.Power(b, b.Cof()).Cmp(b) <= 0 {
				t.Errorf("table %d: aleph_%v to its cofinality is too small", i, b)
			}
			for k, a := range all {
				q := table.Power(a, b)
				if q.Less(a) || q.Less(p) || q.Cof().Cmp(b) <= 0 || k > 0 && q.Less(table.Power(all[k-1], b)) {
					t.Errorf("table %d: aleph_%v^aleph_%v = aleph_%v breaks a law", i, a, b, q)
				}
				want(t, "the power of a power", table.Power(q, b), q)
				if s := a.Plus(1); s.Less(q) { // Hausdorff's formula
					want(t, "Hausdorff", table.Power(s, b), q)
				} else {
					want(t, "Hausdorff", table.Power(s, b), s)
				}
			}
		}
	}
}

func TestRefused(t *testing.T) {
	for _, c := range []struct {
		table Table
		say   string
	}{
		{one(Ix(0), w), "rule 0: cf(aleph_w) is not greater than aleph_0"},
		{one(Ix(1), w1), "rule 0: cf(aleph_w_1) is not greater than aleph_1"},
		{Table{{Value: Ix(4)}, {From: Ix(1), Value: Ix(3)}}, "rule 1: aleph_3 is less"},
		{Table{{Shift: 3}, {From: Ix(4), Value: Ix(5)}}, "rule 1: aleph_5 is less"},
		{Table{{Value: Ix(9)}, {From: Ix(2), Shift: 1}}, "rule 1: aleph_3 is less"},
		{one(w, w.Plus(1)), "rule 0: the start"},
		{Table{{Value: Ix(2)}, {Value: Ix(2)}}, "rule 1: the start"},
	} {
		if err := c.table.Check(); err == nil || !strings.HasPrefix(err.Error(), c.say) {
			t.Errorf("got %v, want %q", err, c.say)
		}
	}
}

// Every cell of the table in Section 8.9.
func TestTable(t *testing.T) {
	columns := []Index{Ix(0), Ix(1), Ix(3), w, w.Plus(1)}
	for _, c := range []struct {
		name  string
		table Table
		two   []Index
	}{
		{"GCH", gch, []Index{Ix(1), Ix(2), Ix(4), w.Plus(1), w.Plus(2)}},
		{"3 and 5", three5, []Index{Ix(3), Ix(5), Ix(5), w.Plus(1), w.Plus(2)}},
		{"two steps", twoUp, []Index{Ix(2), Ix(3), Ix(5), w.Plus(1), w.Plus(3)}},
		{"flat", flat, []Index{w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(1), w.Plus(2)}},
		{"aleph_w1", one(Ix(0), w1), []Index{w1, w1.Plus(1), w1.Plus(1), w1.Plus(1), w1.Plus(1)}},
	} {
		for i, a := range columns {
			want(t, c.name+": 2^aleph_"+a.String(), c.table.Two(a), c.two[i])
		}
	}
}

// Other values in the solutions of the exercises.
func TestSolutions(t *testing.T) {
	opening := Table{{Value: Ix(3)}, {From: Ix(1), Value: Ix(5)}, {From: Ix(3), Value: Ix(7)}}
	for n := 3; n < 20; n++ {
		want(t, "3, 5, 5, 7", opening.Two(Ix(n)), Ix(max(7, n+1)))
	}
	w3, w4 := Ix(0, 0, 0, 0, 1), Ix(0, 0, 0, 0, 0, 1)
	jump := Table{{Value: Ix(2)}, {From: Ix(2), Value: w3}}
	for n, exp := range []Index{Ix(2), Ix(2), w3, w3.Plus(1), w3.Plus(1)} {
		want(t, "2 and aleph_w3", jump.Two(Ix(n)), exp)
	}
	upper := one(Ix(2), w4)
	for n, exp := range []Index{Ix(1), Ix(2), w4, w4, w4.Plus(1), w4.Plus(1)} {
		want(t, "aleph_w4", upper.Two(Ix(n)), exp)
	}
	want(t, "constant", one(Ix(0), w.Plus(3)).Two(w), w.Plus(3))
}
