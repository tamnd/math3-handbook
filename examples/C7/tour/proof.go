package tour

import (
	"fmt"
	"math/big"
)

// rest returns the cost of a pair minus the prices of its two towns and the widths of the sets that separate them.
func (l Node) rest(d [][]int, e [2]int) *big.Rat {
	r := big.NewRat(int64(d[e[0]][e[1]]), 1)
	r.Sub(r, l.Prices[e[0]]).Sub(r, l.Prices[e[1]])
	for i, in := range l.Sets {
		if in[e[0]] != in[e[1]] {
			r.Sub(r, l.Widths[i])
		}
	}
	return r
}

// CheckProof returns nil only if each tour costs at least length. It does not use the simplex method or any result of
// the search except the nodes themselves. It also returns the smallest bound of a leaf.
func CheckProof(d [][]int, nodes []Node, length int) (*big.Rat, error) {
	var smallest *big.Rat
	fixed := map[[2]int]bool{} // true: the tours of this node use the pair; false: they do not
	// region proof
	var visit func(k int) error
	visit = func(k int) error {
		node := nodes[k]
		if node.In > 0 { // each tour uses the pair or does not use it
			if _, twice := fixed[node.Branch]; twice || node.In <= k || node.Out <= k || node.In == node.Out {
				return fmt.Errorf("node %d does not split its tours", k)
			}
			for child, in := range map[int]bool{node.In: true, node.Out: false} {
				fixed[node.Branch] = in
				if err := visit(child); err != nil {
					return err
				}
			}
			delete(fixed, node.Branch)
			return nil
		}
		bound := new(big.Rat)
		for _, p := range node.Prices {
			bound.Add(bound, p).Add(bound, p)
		}
		for i, y := range node.Widths {
			if y.Sign() < 0 || !splits(node.Sets[i]) {
				return fmt.Errorf("the set %d of the leaf %d is not allowed", i, k)
			}
			bound.Add(bound, y).Add(bound, y)
		}
		for _, e := range AllPairs(len(d)) { // all pairs, also those that no program has seen
			r := node.rest(d, e)
			if in, chosen := fixed[e]; chosen && in || !chosen && r.Sign() < 0 {
				bound.Add(bound, r)
			}
		}
		if smallest == nil || bound.Cmp(smallest) < 0 {
			smallest = bound
		}
		if !enough(bound, length) {
			return fmt.Errorf("the leaf %d gives only %s", k, bound.RatString())
		}
		return nil
	}
	// endregion
	err := visit(0)
	return smallest, err
}

// splits says if some town is in the set and some town is not.
func splits(in []bool) bool {
	inside := 0
	for _, b := range in {
		if b {
			inside++
		}
	}
	return inside > 0 && inside < len(in)
}
