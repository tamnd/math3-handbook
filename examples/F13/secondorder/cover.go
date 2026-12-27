package secondorder

import "math/big"

// Interval is an open interval with rational ends. Why says from which node
// it comes: "gap" or "out", and the node.
type Interval struct {
	A, B *big.Rat
	Why  string
}

// closed gives the left end and the length of the closed interval of a node.
// In each step the interval is cut into base equal parts, and the digit d
// takes part number part[d].
func closed(node string, base int64, part [2]int64) (a, length *big.Rat) {
	digits(node)
	a, length = new(big.Rat), big.NewRat(1, 1)
	for _, d := range node {
		length = new(big.Rat).Quo(length, big.NewRat(base, 1))
		a = new(big.Rat).Add(a, new(big.Rat).Mul(length, big.NewRat(part[d-'0'], 1)))
	}
	return a, length
}

// finite gives the nodes of a finite tree, and the strings just outside. It
// stops at the first empty level and does not look above it.
func finite(t Tree, limit int) (in, out []string, err error) {
	must(limit >= 0 && limit <= maxLevel, "the limit %d", limit)
	level := Level(t, 0)
	if len(level) == 0 {
		return nil, []string{""}, nil
	}
	for n := range limit {
		in = append(in, level...)
		have := map[string]bool{}
		next := Level(t, n+1)
		for _, s := range next {
			have[s] = true
		}
		for _, s := range level {
			for _, d := range []string{"0", "1"} {
				if !have[s+d] {
					out = append(out, s+d)
				}
			}
		}
		if level = next; len(level) == 0 {
			return in, out, nil
		}
	}
	return nil, nil, ErrLimit
}

func at(a, length *big.Rat, from, to *big.Rat, why string) Interval {
	p := func(c *big.Rat) *big.Rat { return new(big.Rat).Add(a, new(big.Rat).Mul(length, c)) }
	return Interval{p(from), p(to), why}
}

// region thirds

// Thirds gives the cover of the interval from 0 to 1 that belongs to a
// finite tree: the open middle third of each node, and for each string just
// outside the tree its interval with a third of its length more on each side.
// It stops at the first empty level and does not look above it.
func Thirds(t Tree, limit int) ([]Interval, error) {
	in, out, err := finite(t, limit)
	var cover []Interval
	for _, s := range in {
		a, length := closed(s, 3, [2]int64{0, 2})
		cover = append(cover, at(a, length, big.NewRat(1, 3), big.NewRat(2, 3), "gap "+s))
	}
	for _, s := range out {
		a, length := closed(s, 3, [2]int64{0, 2})
		cover = append(cover, at(a, length, big.NewRat(-1, 3), big.NewRat(4, 3), "out "+s))
	}
	return cover, err
}

// endregion thirds

// Quarters is the cover of the exercise. The digits 0 and 1 stand for the
// second and the third quarter. The first and the last quarter of each node,
// and the quarter of each string just outside the tree, get a quarter of
// their length more on each side. It stops at the first empty level and does
// not look above it.
func Quarters(t Tree, limit int) ([]Interval, error) {
	in, out, err := finite(t, limit)
	var cover []Interval
	for _, s := range in {
		a, length := closed(s, 4, [2]int64{1, 2})
		cover = append(cover,
			at(a, length, big.NewRat(-1, 16), big.NewRat(5, 16), "first "+s),
			at(a, length, big.NewRat(11, 16), big.NewRat(17, 16), "last "+s))
	}
	for _, s := range out {
		a, length := closed(s, 4, [2]int64{1, 2})
		cover = append(cover, at(a, length, big.NewRat(-1, 4), big.NewRat(5, 4), "out "+s))
	}
	return cover, err
}

// Covers says if the open intervals cover the closed interval from 0 to 1,
// and gives the first point that is not covered if they do not.
func Covers(list []Interval) (bool, *big.Rat) {
	for _, i := range list {
		must(i.A != nil && i.B != nil && i.A.Cmp(i.B) < 0, "an interval without two ends in order")
	}
	x, one := new(big.Rat), big.NewRat(1, 1)
	for {
		far := x
		for _, i := range list {
			if i.A.Cmp(x) < 0 && x.Cmp(i.B) < 0 && far.Cmp(i.B) < 0 {
				far = i.B
			}
		}
		if far == x {
			return false, x // no interval has the point x
		}
		if far.Cmp(one) > 0 {
			return true, nil
		}
		x = far
	}
}
