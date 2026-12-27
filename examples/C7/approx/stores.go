package approx

import (
	"math/big"
	"sort"
)

// Stores is an instance of facility location: opening place i costs Open[i], and Dist[i][j] is the distance from
// place i to client j. The ratio 3 needs the three-part inequality, which Metric tests.
type Stores struct {
	Open []int
	Dist [][]int
}

// Plan is the result of the algorithm of Jain and Vazirani.
type Plan struct {
	Alpha   []*big.Rat // the time at which a client stops, its dual value
	Paid    []*big.Rat // the time at which a place was paid, or nil
	Witness []int      // the place that stopped a client
	Order   []int      // the places in the order in which they were paid
	Open    []int      // the places that open in the end
	At      []int      // a nearest open place for each client
	Cost    int
}

// Metric reports whether d(i,j) ≤ d(i,k) + d(l,k) + d(l,j) for all places i, l and clients j, k.
func (s Stores) Metric() bool {
	for i := range s.Dist {
		for l := range s.Dist {
			for j := range s.Dist[i] {
				for k := range s.Dist[i] {
					if s.Dist[i][j] > s.Dist[i][k]+s.Dist[l][k]+s.Dist[l][j] {
						return false
					}
				}
			}
		}
	}
	return true
}

// Beta returns what client j pays for place i.
func (s Stores) Beta(alpha []*big.Rat, i, j int) *big.Rat {
	b := new(big.Rat).Sub(alpha[j], rat(s.Dist[i][j]))
	if b.Sign() < 0 {
		b.SetInt64(0)
	}
	return b
}

// payday returns the time at which place i is paid if no further client stops before.
func (s Stores) payday(i int, now *big.Rat, alpha []*big.Rat) *big.Rat {
	rest := rat(s.Open[i])
	var d []int // the distances of the clients that go on
	for j := range alpha {
		if alpha[j] == nil {
			d = append(d, s.Dist[i][j])
		} else {
			rest.Sub(rest, s.Beta(alpha, i, j))
		}
	}
	if rest.Sign() == 0 {
		return now
	}
	sort.Ints(d)
	for r := range d { // the r+1 nearest clients pay the rest
		rest.Add(rest, rat(d[r]))
		t := new(big.Rat).Quo(rest, rat(r+1))
		if r+1 == len(d) || t.Cmp(rat(d[r+1])) <= 0 {
			return t
		}
	}
	panic("approx: no client goes on")
}

// Locate runs both phases. There must be at least one place.
func (s Stores) Locate() Plan {
	m, n := len(s.Open), len(s.Dist[0])
	p := Plan{Alpha: make([]*big.Rat, n), Paid: make([]*big.Rat, m), Witness: make([]int, n), At: make([]int, n)}
	now := new(big.Rat)
	// region phase-one
	for going := n; going > 0; {
		var next *big.Rat
		place, client := -1, -1 // the next event: a place is paid, or a client reaches a paid place
		for i := range m {
			if p.Paid[i] == nil {
				if t := s.payday(i, now, p.Alpha); next == nil || t.Cmp(next) < 0 {
					next, place, client = t, i, -1
				}
				continue
			}
			for j := range n {
				if t := rat(s.Dist[i][j]); p.Alpha[j] == nil && (next == nil || t.Cmp(next) < 0) {
					next, place, client = t, i, j
				}
			}
		}
		now = next
		if client < 0 {
			p.Paid[place], p.Order = now, append(p.Order, place)
		}
		for j := range n {
			if p.Alpha[j] == nil && (j == client || client < 0 && rat(s.Dist[place][j]).Cmp(now) <= 0) {
				p.Alpha[j], p.Witness[j] = now, place
				going--
			}
		}
	}
	// endregion phase-one
	// region phase-two
	for _, i := range p.Order {
		free := true
		for _, l := range p.Open {
			free = free && !s.Conflict(p.Alpha, i, l)
		}
		if free {
			p.Open = append(p.Open, i)
		}
	}
	// endregion phase-two
	p.At, p.Cost = s.Nearest(p.Open)
	return p
}

// Conflict reports whether some client pays for both places.
func (s Stores) Conflict(alpha []*big.Rat, i, l int) bool {
	for j := range alpha {
		if s.Beta(alpha, i, j).Sign() > 0 && s.Beta(alpha, l, j).Sign() > 0 {
			return true
		}
	}
	return false
}

// Nearest returns a nearest place of the list open for each client, and the cost of this plan.
func (s Stores) Nearest(open []int) (at []int, cost int) {
	for _, i := range open {
		cost += s.Open[i]
	}
	for j := range s.Dist[0] {
		if len(open) == 0 {
			break
		}
		best := open[0]
		for _, i := range open {
			if s.Dist[i][j] < s.Dist[best][j] {
				best = i
			}
		}
		at, cost = append(at, best), cost+s.Dist[best][j]
	}
	return at, cost
}

// Best returns a cheapest plan among all sets of places that are not empty.
func (s Stores) Best() (open []int, cost int) {
	for mask := 1; mask < 1<<len(s.Open); mask++ {
		var list []int
		for i := range s.Open {
			if mask>>i&1 == 1 {
				list = append(list, i)
			}
		}
		if _, c := s.Nearest(list); open == nil || c < cost {
			open, cost = list, c
		}
	}
	return open, cost
}
