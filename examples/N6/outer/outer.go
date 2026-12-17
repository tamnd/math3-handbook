// Package outer computes inner and outer approximations of planar sets by
// dyadic squares, and the Lebesgue-Stieltjes measure of finite unions of
// half-open intervals, as in N6 Chapter 3 (alg:omeas-dyadic and
// alg:omeas-stieltjes). The dyadic counts squeeze the Lebesgue measure of a
// compact set from inside and from outside. The Stieltjes measure is exact:
// it works with big.Rat, so the answers in the text come out as fractions.
package outer

import (
	"errors"
	"math"
	"math/big"
	"sort"
)

// Box is the closed box [X0, X1] x [Y0, Y1] of the plane.
type Box struct{ X0, Y0, X1, Y1 float64 }

// Set is a closed set of the plane that can answer two questions about a
// closed box: does the box lie inside the set, and does it meet the set.
type Set interface {
	Contains(b Box) bool
	Meets(b Box) bool
}

// Disc is the closed disc with centre (CX, CY) and radius R.
type Disc struct{ CX, CY, R float64 }

// Contains reports whether every point of b lies in the disc. The disc is
// convex, so this holds when the corner of b farthest from the centre does.
func (d Disc) Contains(b Box) bool {
	dx := math.Max(math.Abs(b.X0-d.CX), math.Abs(b.X1-d.CX))
	dy := math.Max(math.Abs(b.Y0-d.CY), math.Abs(b.Y1-d.CY))
	return dx*dx+dy*dy <= d.R*d.R
}

// Meets reports whether b and the disc have a common point: the point of b
// nearest to the centre lies in the disc.
func (d Disc) Meets(b Box) bool {
	dx := gap(b.X0, b.X1, d.CX)
	dy := gap(b.Y0, b.Y1, d.CY)
	return dx*dx+dy*dy <= d.R*d.R
}

// gap is the distance from c to the interval [lo, hi].
func gap(lo, hi, c float64) float64 {
	switch {
	case c < lo:
		return lo - c
	case c > hi:
		return c - hi
	}
	return 0
}

// FatCantorStrip is S x [0, 1], where S is the fat Cantor set of N3: start
// with [0, 1] and at stage k remove the open middle interval of length 4^-k
// from each of the 2^(k-1) intervals left. The removed lengths add up to
// 1/2, so S has measure 1/2, but S contains no interval.
type FatCantorStrip struct{}

// Contains is always false for a box of positive width: S contains no
// interval, so no box lies in S x [0, 1].
func (FatCantorStrip) Contains(b Box) bool { return false }

// Meets reports whether b meets S x [0, 1].
func (FatCantorStrip) Meets(b Box) bool {
	if b.Y1 < 0 || b.Y0 > 1 {
		return false
	}
	return fatMeets(0, 1, 1, b.X0, b.X1)
}

// fatMeets reports whether [a, b] meets the part of S in the stage interval
// [lo, hi], whose middle gap at the next stage has length 4^-k. The ends of
// every stage interval lie in S. All the ends are dyadic rationals, so the
// float64 arithmetic here is exact for the depths used.
func fatMeets(lo, hi float64, k int, a, b float64) bool {
	if b < lo || a > hi {
		return false
	}
	if a <= lo || b >= hi || k > 60 {
		return true
	}
	c, g := (lo+hi)/2, math.Pow(4, -float64(k))/2
	return fatMeets(lo, c-g, k+1, a, b) || fatMeets(c+g, hi, k+1, a, b)
}

// DyadicCounts cuts the box r into closed squares of side 2^-k (the corners
// of r must lie on the grid of that side) and returns the number of squares
// that lie in s and the number that meet s. The squares inside give a lower
// bound for the measure of s in r, and the squares that meet s an upper
// bound, each count times 4^-k.
func DyadicCounts(s Set, r Box, k int) (inner, outer int) {
	h := math.Ldexp(1, -k)
	nx := int(math.Round((r.X1 - r.X0) / h))
	ny := int(math.Round((r.Y1 - r.Y0) / h))
	// region dyadic
	for i := 0; i < nx; i++ {
		for j := 0; j < ny; j++ {
			q := Box{r.X0 + float64(i)*h, r.Y0 + float64(j)*h,
				r.X0 + float64(i+1)*h, r.Y0 + float64(j+1)*h}
			if s.Contains(q) {
				inner++
			}
			if s.Meets(q) {
				outer++
			}
		}
	}
	// endregion
	return inner, outer
}

// Areas returns the inner and outer areas 4^-k times the counts.
func Areas(s Set, r Box, k int) (lo, hi float64) {
	in, out := DyadicCounts(s, r, k)
	a := math.Ldexp(1, -2*k)
	return float64(in) * a, float64(out) * a
}

// Knot is a point X where F may jump: F(X-) = Left and F(X) = Right.
type Knot struct{ X, Left, Right *big.Rat }

// Stieltjes is an increasing right-continuous function F given by its knots.
// F is the constant Left of the first knot before it, the constant Right of
// the last knot after it, and linear between Right of one knot and Left of
// the next.
type Stieltjes struct{ knots []Knot }

// NewStieltjes checks that the knots are in increasing order and that F is
// increasing.
func NewStieltjes(knots []Knot) (Stieltjes, error) {
	for i, k := range knots {
		if k.Left.Cmp(k.Right) > 0 {
			return Stieltjes{}, errors.New("outer: a jump must go up")
		}
		if i > 0 {
			p := knots[i-1]
			if p.X.Cmp(k.X) >= 0 || p.Right.Cmp(k.Left) > 0 {
				return Stieltjes{}, errors.New("outer: knots must increase")
			}
		}
	}
	return Stieltjes{knots}, nil
}

// At returns F(x).
func (f Stieltjes) At(x *big.Rat) *big.Rat {
	ks := f.knots
	if len(ks) == 0 {
		return new(big.Rat)
	}
	if x.Cmp(ks[0].X) < 0 {
		return new(big.Rat).Set(ks[0].Left)
	}
	i := sort.Search(len(ks), func(i int) bool { return ks[i].X.Cmp(x) > 0 }) - 1
	if i == len(ks)-1 || x.Cmp(ks[i].X) == 0 {
		return new(big.Rat).Set(ks[i].Right)
	}
	a, b := ks[i], ks[i+1]
	t := new(big.Rat).Sub(x, a.X)
	t.Quo(t, new(big.Rat).Sub(b.X, a.X))
	t.Mul(t, new(big.Rat).Sub(b.Left, a.Right))
	return t.Add(t, a.Right)
}

// Atom returns the mass F(x) - F(x-) of the point x.
func (f Stieltjes) Atom(x *big.Rat) *big.Rat {
	for _, k := range f.knots {
		if k.X.Cmp(x) == 0 {
			return new(big.Rat).Sub(k.Right, k.Left)
		}
	}
	return new(big.Rat)
}

// Interval is the half-open interval (A, B].
type Interval struct{ A, B *big.Rat }

// Measure returns the Lebesgue-Stieltjes measure of the union of the
// intervals. It first merges intervals that overlap or touch, so that no
// part of the line is counted twice, and then adds F(b) - F(a) over the
// disjoint pieces (a, b].
func (f Stieltjes) Measure(ivs []Interval) *big.Rat {
	// region stieltjes
	var parts []Interval
	for _, iv := range ivs {
		if iv.A.Cmp(iv.B) < 0 {
			parts = append(parts, iv)
		}
	}
	sort.Slice(parts, func(i, j int) bool { return parts[i].A.Cmp(parts[j].A) < 0 })
	total := new(big.Rat)
	for i := 0; i < len(parts); {
		a, b := parts[i].A, parts[i].B
		j := i + 1
		for j < len(parts) && parts[j].A.Cmp(b) <= 0 {
			if parts[j].B.Cmp(b) > 0 {
				b = parts[j].B
			}
			j++
		}
		total.Add(total, new(big.Rat).Sub(f.At(b), f.At(a)))
		i = j
	}
	// endregion
	return total
}
