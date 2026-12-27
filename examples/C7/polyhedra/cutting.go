package polyhedra

import (
	"math/big"
	"sort"
)

// Oracle answers the separation problem of a family: it returns an inequality of the family that x violates, or
// false if x satisfies all of them.
type Oracle func(x []*big.Rat) (Row, bool)

// Round is one round of the loop: the solution, its value, and the number of rows and pivots so far.
type Round struct {
	X            []*big.Rat
	Value        *big.Rat
	Rows, Pivots int
	Cut          *Row // the inequality that the round adds, nil in the last round
}

// CuttingLoop maximizes cx over x ≥ 0, the rows of start and all inequalities of the family of the oracle. The
// program of start must have a finite optimum.
func CuttingLoop(c []*big.Rat, start []Row, violated Oracle) ([]Round, *Tableau, error) {
	// region cutting-loop
	t, err := Solve(c, start)
	var rounds []Round
	for err == nil {
		x := t.X()
		rounds = append(rounds, Round{X: x, Value: Dot(c, x), Rows: t.M, Pivots: t.Pivots})
		cut, found := violated(x)
		if !found {
			return rounds, t, nil // x satisfies the whole family
		}
		rounds[len(rounds)-1].Cut = &cut
		t.Add(cut)
		err = t.Dual() // the old tableau still has C ≤ 0
	}
	return rounds, t, err
	// endregion
}

// MostViolated is the oracle of a list of inequalities. It returns the one with the largest ax − b, the first in a
// tie.
func MostViolated(family []Row) Oracle {
	return func(x []*big.Rat) (Row, bool) {
		worst, at := new(big.Rat), -1
		for i, r := range family {
			if d := new(big.Rat).Sub(Dot(r.A, x), r.B); d.Cmp(worst) > 0 {
				worst, at = d, i
			}
		}
		if at < 0 {
			return Row{}, false
		}
		return family[at], true
	}
}

// Staircase is the oracle of the family x(S) ≤ n + (n−1) + … + (n−|S|+1), one inequality for each nonempty set S of
// the n coordinates.
func Staircase(x []*big.Rat) (Row, bool) {
	// region staircase
	n := len(x)
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(i, j int) bool { return x[order[i]].Cmp(x[order[j]]) > 0 })
	worst, size := new(big.Rat), 0
	sum, right := new(big.Rat), int64(0)
	for k, i := range order { // the k+1 largest coordinates have the largest sum
		sum.Add(sum, x[i])
		right += int64(n - k)
		if d := new(big.Rat).Sub(sum, big.NewRat(right, 1)); d.Cmp(worst) > 0 {
			worst, size = d, k+1
		}
	}
	// endregion
	if size == 0 {
		return Row{}, false
	}
	a, b := make([]int64, n), int64(0)
	for k, i := range order[:size] {
		a[i] = 1
		b += int64(n - k)
	}
	return R(b, a...), true
}
