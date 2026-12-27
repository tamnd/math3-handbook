package integer

import (
	"math/big"
)

// Line is the function value + slope·price that one point of the easy set gives.
type Line struct {
	Value, Slope int
	X            []int
}

// Lines returns the lines cx + λ(b − ax) for all sets x of things with weight·x ≤ limit.
func Lines(c, weight []int, limit int, a []int, b int) (all []Line) {
	for s := uint(0); s < 1<<len(c); s++ {
		l, w := Line{Slope: b, X: members(s)}, 0
		for _, j := range l.X {
			l.Value += c[j]
			l.Slope -= a[j]
			w += weight[j]
		}
		if w <= limit {
			all = append(all, l)
		}
	}
	return all
}

// Bound returns L(λ), the largest value of the lines at the price λ, and a line that attains it.
func Bound(lines []Line, price *big.Rat) (*big.Rat, Line) {
	var best *big.Rat
	var at Line
	for _, l := range lines {
		v := new(big.Rat).Mul(price, big.NewRat(int64(l.Slope), 1))
		v.Add(v, big.NewRat(int64(l.Value), 1))
		if best == nil || v.Cmp(best) > 0 {
			best, at = v, l
		}
	}
	return best, at
}

// BestPrice returns the price λ ≥ 0 with the smallest bound, and the bound. It takes the crossing of a line that
// falls and a line that rises, and it replaces one of them as long as another line is higher there.
func BestPrice(lines []Line) (price, bound *big.Rat, tried []*big.Rat) {
	// region best-price
	price = new(big.Rat)
	bound, down := Bound(lines, price)
	if down.Slope >= 0 {
		return price, bound, tried // L does not fall at the price 0
	}
	var up *Line
	for i, l := range lines { // a line that rises: a point that satisfies the hard condition with room
		if l.Slope > 0 && (up == nil || l.Value > up.Value) {
			up = &lines[i]
		}
	}
	for up != nil {
		price = big.NewRat(int64(down.Value-up.Value), int64(up.Slope-down.Slope))
		tried = append(tried, price)
		top, l := Bound(lines, price)
		here := new(big.Rat).Mul(price, big.NewRat(int64(up.Slope), 1))
		here.Add(here, big.NewRat(int64(up.Value), 1))
		if top.Cmp(here) == 0 {
			return price, top, tried // no line is higher than the crossing
		}
		if l.Slope < 0 {
			down = l
		} else {
			up = &l
		}
	}
	return nil, nil, tried
	// endregion
}
