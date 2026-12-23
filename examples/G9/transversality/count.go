package transversality

import "errors"

// ErrUndecided says that a box became too small without a certificate. This
// happens near a tangency.
var ErrUndecided = errors.New("transversality: a box stays undecided")

// Crossing is a certified crossing. The box Unique contains exactly one zero
// of F, and this zero lies in the box At.
type Crossing struct{ At, Unique Box }

// Count returns the crossings of the two closed curves. If the error is nil,
// then the curves are transverse, the list is complete, and every pair of
// curves within Mu has the same number of crossings.
func (p Pair) Count(minWidth float64) ([]Crossing, error) {
	const n = 16
	var todo []Box
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			todo = append(todo, Box{cell(i, n), cell(j, n)})
		}
	}
	var found []Crossing
	for len(todo) > 0 {
		b := todo[len(todo)-1]
		todo = todo[:len(todo)-1]
		if p.excluded(b) {
			continue
		}
		// The box is made larger, so that a zero on its edge is inside.
		big := Box{grow(b[0]), grow(b[1])}
		if k, ok := p.krawczyk(big); ok {
			if !k[0].Meets(big[0]) || !k[1].Meets(big[1]) {
				continue
			}
			if k[0].Inside(big[0]) && k[1].Inside(big[1]) {
				fresh, err := isNew(found, k, big)
				if err != nil {
					return nil, err
				}
				if fresh {
					found = append(found, Crossing{k, big})
				}
				continue
			}
		}
		if b[0].Hi-b[0].Lo < minWidth {
			return nil, ErrUndecided
		}
		m0, m1 := b[0].Mid(), b[1].Mid()
		for _, s := range []Interval{{b[0].Lo, m0}, {m0, b[0].Hi}} {
			for _, t := range []Interval{{b[1].Lo, m1}, {m1, b[1].Hi}} {
				todo = append(todo, Box{s, t})
			}
		}
	}
	return found, nil
}

func cell(i, n int) Interval {
	return Interval{float64(i) / float64(n), float64(i+1) / float64(n)}
}

func grow(a Interval) Interval { return a.Widen((a.Hi - a.Lo) / 4) }

// excluded reports a proof that F has no zero in b. It encloses F(b) in two
// ways: directly, and by F(c) + DF(b) (b - c).
func (p Pair) excluded(b Box) bool {
	direct, d := p.at(b)
	if !direct[0].Contains(0) || !direct[1].Contains(0) {
		return true
	}
	c := Box{Point(b[0].Mid()), Point(b[1].Mid())}
	f, _ := p.at(c)
	for i := range f {
		v := f[i]
		for j := range b {
			v = v.Add(d[i][j].Mul(b[j].Sub(c[j])))
		}
		if !v.Contains(0) {
			return true
		}
	}
	return false
}

// isNew reports whether the zero in k is different from the zeros found
// before. The parameters s and s + 1 give the same point.
func isNew(found []Crossing, k, big Box) (bool, error) {
	for _, z := range found {
		for i := -1.0; i <= 1; i++ {
			for j := -1.0; j <= 1; j++ {
				at, unique := shift(z.At, i, j), shift(z.Unique, i, j)
				if !at[0].Meets(k[0]) || !at[1].Meets(k[1]) {
					continue // disjoint boxes, so different zeros
				}
				if inside(k, unique) || inside(at, big) {
					return false, nil // both zeros lie where only one is
				}
				return false, ErrUndecided
			}
		}
	}
	return true, nil
}

func shift(b Box, i, j float64) Box {
	return Box{b[0].Add(Point(i)), b[1].Add(Point(j))}
}

func inside(a, b Box) bool { return a[0].Inside(b[0]) && a[1].Inside(b[1]) }
