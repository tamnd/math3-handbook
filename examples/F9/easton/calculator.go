package easton

import "fmt"

// A Rule says something about the regular cardinals aleph_b from b = From on. With Shift = k > 0 it says that
// 2^aleph_b = aleph_(b+k), up to the start of the next rule. With Shift = 0 it says that 2^aleph_From = aleph_Value.
type Rule struct {
	From  Index
	Value Index
	Shift int
}

// A Table is a list of rules with increasing starts. It describes an Easton function E over a model of GCH. The
// domain of E has the starts of the rules with Shift = 0, and each regular cardinal under a rule with Shift > 0.
type Table []Rule

// last gives the last rule that starts at or below b, or strictly below b.
func (t Table) last(b Index, strict bool) (Rule, bool) {
	for i := len(t) - 1; i >= 0; i-- {
		if d := t[i].From.Cmp(b); d < 0 || d == 0 && !strict {
			return t[i], true
		}
	}
	return Rule{}, false
}

// least gives the least cardinal above aleph_b that is at least aleph_v and has cofinality greater than aleph_b.
func least(v, b Index) Index {
	if v.Cmp(b) <= 0 {
		v = b.Plus(1)
	}
	if v.Cof().Cmp(b) <= 0 {
		v = v.Plus(1)
	}
	return v
}

// regular gives 2^aleph_b for a regular aleph_b.
func (t Table) regular(b Index) Index {
	r, ok := t.last(b, false)
	switch {
	case !ok:
		return b.Plus(1)
	case r.Shift > 0:
		return b.Plus(r.Shift)
	}
	return least(r.Value, b)
}

// below gives the supremum of 2^aleph_b for b < a, where a is a limit ordinal.
func (t Table) below(a Index) Index {
	r, ok := t.last(a, true)
	switch {
	case !ok || r.Shift > 0 || r.Value.Less(a):
		return a
	case r.Value.Cof().Less(a):
		return r.Value.Plus(1)
	}
	return r.Value
}

// Check tests the two laws, and names the first rule that breaks one of them.
func (t Table) Check() error {
	// region laws
	for i, r := range t {
		first, value := r.From, r.Value
		if !first.Regular() && r.Shift > 0 {
			first = first.Plus(1)
		}
		if r.Shift > 0 {
			value = first.Plus(r.Shift)
		}
		if !first.Regular() || i > 0 && !t[i-1].From.Less(r.From) {
			return fmt.Errorf("rule %d: the start is not regular, or the starts do not increase", i)
		}
		if value.Cof().Cmp(first) <= 0 {
			return fmt.Errorf("rule %d: cf(aleph_%v) is not greater than aleph_%v", i, value, first)
		}
		if i > 0 && value.Less(t[:i].sup(first)) {
			return fmt.Errorf("rule %d: aleph_%v is less than an earlier value", i, value)
		}
	}
	// endregion
	return nil
}

// sup gives the supremum of the values that the table prescribes below aleph_b. The table is not empty, and b is 0 or
// a successor.
func (t Table) sup(b Index) Index {
	r := t[len(t)-1]
	if r.Shift == 0 {
		return r.Value
	}
	c := append(Index(nil), b...)
	c[0]-- // b = c + 1
	c = Ix(c...)
	if c.Regular() {
		return c.Plus(r.Shift)
	}
	return c
}

// Two gives the index of 2^aleph_a.
func (t Table) Two(a Index) Index {
	// region two
	if a.Regular() {
		return t.regular(a)
	}
	s := t.below(a) // aleph_s is the supremum of 2^aleph_b for b < a
	if a.Less(s.Cof()) {
		return s
	}
	return s.Plus(1)
	// endregion
}

// Power gives the index of aleph_a^aleph_b.
func (t Table) Power(a, b Index) Index {
	// region power
	p := t.Two(b)
	switch {
	case a.Cmp(p) <= 0: // aleph_a <= 2^aleph_b
		return p
	case b.Less(a.Cof()): // aleph_b < cf(aleph_a)
		return a
	default:
		return a.Plus(1)
	}
	// endregion
}
