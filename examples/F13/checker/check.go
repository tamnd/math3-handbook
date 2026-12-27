package checker

import "fmt"

// Eq is the equation L = R between closed terms.
type Eq struct{ L, R *Term }

func (e Eq) String() string { return e.L.String() + " = " + e.R.String() }

// Line is one line of a derivation: an equation, the name of a rule, and the numbers of the earlier lines that the rule
// uses, counted from 0.
type Line struct {
	Eq
	Rule string
	From []int
}

// region check

// Check tests a derivation of the calculus. It returns nil if each line follows by its rule from earlier lines.
func Check(d []Line) error {
	for i, l := range d {
		var p []Eq // the premises of line i
		for _, j := range l.From {
			if j < 0 || j >= i {
				return fmt.Errorf("line %d uses line %d", i, j)
			}
			p = append(p, d[j].Eq)
		}
		if !follows(l.Rule, p, l.Eq) {
			return fmt.Errorf("line %d: %v does not follow by %s", i, l.Eq, l.Rule)
		}
	}
	return nil
}

// follows decides whether the equation e comes from the premises p by one rule.
func follows(rule string, p []Eq, e Eq) bool {
	l, r := e.L, e.R
	switch {
	case rule == "refl" && len(p) == 0:
		return Same(l, r)
	case rule == "sym" && len(p) == 1:
		return Same(l, p[0].R) && Same(r, p[0].L)
	case rule == "trans" && len(p) == 2:
		return Same(l, p[0].L) && Same(p[0].R, p[1].L) && Same(r, p[1].R)
	case rule == "succ" && len(p) == 1:
		return Same(l, S(p[0].L)) && Same(r, S(p[0].R))
	case rule == "left" && len(p) == 1:
		return l.Op == '+' && Same(l.L, p[0].L) && Same(r, Add(p[0].R, l.R))
	case rule == "right" && len(p) == 1:
		return l.Op == '+' && Same(l.R, p[0].L) && Same(r, Add(l.L, p[0].R))
	case rule == "add0" && len(p) == 0:
		return Same(l, Add(r, Zero))
	case rule == "addS" && len(p) == 0:
		return l.Op == '+' && l.R.Op == 'S' && Same(r, S(Add(l.L, l.R.L)))
	}
	return false
}

// endregion

// Derive gives a derivation of t = Num(t.CountS()), as in the proof of Proposition prop:hilp-toy-consistent.
func Derive(t *Term) []Line {
	var d []Line
	derive(t, &d)
	return d
}

// derive adds lines that end with the value of t, and returns the number of the last line.
func derive(t *Term, d *[]Line) int {
	put := func(l, r *Term, rule string, from ...int) int {
		*d = append(*d, Line{Eq{l, r}, rule, from})
		return len(*d) - 1
	}
	switch t.Op {
	case 'S':
		i := derive(t.L, d)
		return put(t, S((*d)[i].R), "succ", i)
	case '+':
		i := derive(t.L, d)
		j := derive(t.R, d)
		m, n := t.L.CountS(), t.R.CountS()
		a := put(t, Add(Num(m), t.R), "left", i)
		b := put(Add(Num(m), t.R), Add(Num(m), Num(n)), "right", j)
		c := put(t, Add(Num(m), Num(n)), "trans", a, b)
		return put(t, Num(m+n), "trans", c, sum(m, n, put))
	}
	return put(t, t, "refl")
}

// sum adds lines that end with Num(m) + Num(n) = Num(m+n).
func sum(m, n int, put func(l, r *Term, rule string, from ...int) int) int {
	if n == 0 {
		return put(Add(Num(m), Zero), Num(m), "add0")
	}
	a := put(Add(Num(m), Num(n)), S(Add(Num(m), Num(n-1))), "addS")
	b := put(S(Add(Num(m), Num(n-1))), Num(m+n), "succ", sum(m, n-1, put))
	return put(Add(Num(m), Num(n)), Num(m+n), "trans", a, b)
}

// Search applies the eight rules again and again to the terms with at most n signs, until no new equation appears, and
// returns the equations that it found. It knows nothing about numbers: it is a search for derivations.
func Search(n int) []Eq {
	ts := Terms(n)
	at := map[string]int{}
	for i, t := range ts {
		at[t.String()] = i
	}
	known := make([][]bool, len(ts))
	for i := range known {
		known[i] = make([]bool, len(ts))
	}
	var queue [][2]int
	add := func(i, j int, ok bool) {
		if ok && !known[i][j] {
			known[i][j] = true
			queue = append(queue, [2]int{i, j})
		}
	}
	for i, t := range ts {
		add(i, i, true) // refl
		if t.Op == '+' && t.R.Op == '0' {
			add(i, at[t.L.String()], true) // add0
		}
		if t.Op == '+' && t.R.Op == 'S' {
			add(i, at[S(Add(t.L, t.R.L)).String()], true) // addS
		}
	}
	for len(queue) > 0 {
		i, j := queue[0][0], queue[0][1]
		queue = queue[1:]
		add(j, i, true) // sym
		for k := range ts {
			add(i, k, known[j][k]) // trans, with the new equation first or second
			add(k, j, known[k][i])
		}
		two := func(t, u *Term) {
			a, ok := at[t.String()]
			b, ok2 := at[u.String()]
			if ok && ok2 {
				add(a, b, true)
			}
		}
		two(S(ts[i]), S(ts[j])) // succ
		for _, u := range ts {
			two(Add(ts[i], u), Add(ts[j], u)) // left
			two(Add(u, ts[i]), Add(u, ts[j])) // right
		}
	}
	var out []Eq
	for i := range ts {
		for j := range ts {
			if known[i][j] {
				out = append(out, Eq{ts[i], ts[j]})
			}
		}
	}
	return out
}
