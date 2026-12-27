package approx

import "math/big"

// Clause is a list of literals, joined by "or", with a weight that is not negative. The literal v+1 is the variable v,
// and −(v+1) is its negation. No variable appears twice.
type Clause struct {
	Lits   []int
	Weight int
}

func split(l int) (v int, positive bool) { return max(l, -l) - 1, l > 0 }

// SatProgram returns values x of the n variables at an optimal corner of the program of Section 10.4, and the optimal
// value.
func SatProgram(n int, clauses []Clause) (x []*big.Rat, value *big.Rat) {
	// The unknowns are x and z. The rows are: Σ x_v + Σ (1 − x_v) − z_j ≥ 0, −x_v ≥ −1 and −z_j ≥ −1.
	N := n + len(clauses)
	zero := func() []*big.Rat {
		a := make([]*big.Rat, N)
		for i := range a {
			a[i] = new(big.Rat)
		}
		return a
	}
	c := zero()
	var rows [][]*big.Rat
	var b []*big.Rat
	for j, cl := range clauses {
		a, right := zero(), 0
		c[n+j] = rat(-cl.Weight)
		a[n+j] = rat(-1)
		for _, l := range cl.Lits {
			if v, pos := split(l); pos {
				a[v] = rat(1)
			} else {
				a[v], right = rat(-1), right-1
			}
		}
		rows, b = append(rows, a), append(b, rat(right))
	}
	for i := range N {
		a := zero()
		a[i] = rat(-1)
		rows, b = append(rows, a), append(b, rat(-1))
	}
	x, _, value, err := minimize(c, rows, b)
	if err != nil {
		panic(err) // x = 0 and z = 0 is a solution, and z ≤ 1
	}
	return x[:n], value.Neg(value)
}

// Expected returns the expected weight of the satisfied clauses if each variable v is true with the probability p[v],
// independently of the others.
func Expected(clauses []Clause, p []*big.Rat) *big.Rat {
	sum, one := new(big.Rat), rat(1)
	for _, cl := range clauses {
		fail := rat(1) // the probability that each literal is false
		for _, l := range cl.Lits {
			v, pos := split(l)
			q := new(big.Rat).Set(p[v])
			if pos {
				q.Sub(one, q)
			}
			fail.Mul(fail, q)
		}
		sum.Add(sum, fail.Mul(rat(cl.Weight), fail.Sub(one, fail)))
	}
	return sum
}

// Decide replaces the coins p by fixed values, one variable after the other. The expected value never goes down.
func Decide(clauses []Clause, p []*big.Rat) (values []bool, weight *big.Rat) {
	// region decide
	q := append([]*big.Rat(nil), p...)
	for v := range q {
		q[v] = rat(1)
		yes := Expected(clauses, q)
		q[v] = rat(0)
		no := Expected(clauses, q)
		if yes.Cmp(no) >= 0 {
			q[v] = rat(1)
		}
		values = append(values, q[v].Sign() > 0)
	}
	// endregion decide
	return values, Expected(clauses, q)
}

// Fair returns the probabilities 1/2 for n variables.
func Fair(n int) []*big.Rat {
	p := make([]*big.Rat, n)
	for v := range p {
		p[v] = big.NewRat(1, 2)
	}
	return p
}

// Coins returns the two bounds for a clause with k literals, 1 − 2^(−k) and 1 − (1 − 1/k)^k.
func Coins(k int) (fair, program *big.Rat) {
	a, b := rat(1), rat(1)
	for range k {
		a.Mul(a, big.NewRat(1, 2))
		b.Mul(b, big.NewRat(int64(k-1), int64(k)))
	}
	return a.Sub(rat(1), a), b.Sub(rat(1), b)
}

// MostSatisfied returns the largest weight of satisfied clauses among all values of n variables.
func MostSatisfied(n int, clauses []Clause) int {
	best := 0
	for mask := range 1 << n {
		sum := 0
		for _, cl := range clauses {
			for _, l := range cl.Lits {
				if v, pos := split(l); (mask>>v&1 == 1) == pos {
					sum += cl.Weight
					break
				}
			}
		}
		best = max(best, sum)
	}
	return best
}
