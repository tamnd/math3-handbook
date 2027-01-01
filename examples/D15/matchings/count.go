package matchings

import "math/big"

// region activities

// Activities returns the activities of Proposition canp-activity-steps for
// a graph with n vertices and m >= 1 edges and a target lstar > 0:
// lambda_0 = 0, lambda_1 = min(1/m, lstar), and then lambda_i =
// lambda_{i-1} (1 + 2/n), where the last one is cut down to lstar.
func Activities(n, m int, lstar *big.Rat) []*big.Rat {
	l := []*big.Rat{new(big.Rat), big.NewRat(1, int64(m))}
	if l[1].Cmp(lstar) >= 0 {
		l[1].Set(lstar)
		return l
	}
	f := big.NewRat(int64(n+2), int64(n))
	for {
		next := new(big.Rat).Mul(l[len(l)-1], f)
		if next.Cmp(lstar) >= 0 {
			return append(l, new(big.Rat).Set(lstar))
		}
		l = append(l, next)
	}
}

// endregion
