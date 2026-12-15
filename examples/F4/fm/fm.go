// Package fm decides systems of linear inequalities over the rationals by
// Fourier-Motzkin elimination. When a system has no solution, it returns a
// certificate: nonnegative multipliers such that the same combination of
// the inequalities reads 0 < 0 or 0 <= c with c < 0. When the system has a
// solution, it returns one.
package fm

import "math/big"

// region types
// An Ineq is a1*x1 + ... + an*xn <= b, or < b when Strict is true.
type Ineq struct {
	A      []*big.Rat
	B      *big.Rat
	Strict bool
}

// A row is an inequality together with the multipliers that give it as a
// combination of the inequalities of the input.
type row struct {
	Ineq
	mult []*big.Rat
}

// endregion

func rat(n int64) *big.Rat { return big.NewRat(n, 1) }

// region combine
// combine returns s*p + t*q for nonnegative s and t, with the multipliers.
// The result is strict when a strict row gets a positive weight.
func combine(s *big.Rat, p row, t *big.Rat, q row) row {
	r := row{Ineq: Ineq{B: new(big.Rat)}}
	for i := range p.A {
		a := new(big.Rat).Mul(s, p.A[i])
		r.A = append(r.A, a.Add(a, new(big.Rat).Mul(t, q.A[i])))
	}
	r.B.Mul(s, p.B).Add(r.B, new(big.Rat).Mul(t, q.B))
	r.Strict = p.Strict && s.Sign() > 0 || q.Strict && t.Sign() > 0
	for i := range p.mult {
		m := new(big.Rat).Mul(s, p.mult[i])
		r.mult = append(r.mult, m.Add(m, new(big.Rat).Mul(t, q.mult[i])))
	}
	return r
}

// eliminate removes variable j. Rows where xj has coefficient zero stay.
// Each row with a positive coefficient (an upper bound on xj) is combined
// with each row with a negative coefficient (a lower bound) so that xj
// cancels.
func eliminate(rows []row, j int) []row {
	var pos, neg, out []row
	for _, r := range rows {
		switch r.A[j].Sign() {
		case 1:
			pos = append(pos, r)
		case -1:
			neg = append(neg, r)
		default:
			out = append(out, r)
		}
	}
	for _, p := range pos {
		for _, q := range neg {
			s := new(big.Rat).Neg(q.A[j]) // s*p.A[j] + t*q.A[j] = 0
			t := new(big.Rat).Set(p.A[j])
			out = append(out, combine(s, p, t, q))
		}
	}
	return out
}

// endregion

// region solve
// Solve eliminates the variables in order. If a row 0 <= b with b < 0, or
// 0 < b with b <= 0, appears, the system has no solution and Solve returns
// the multipliers of that row. Otherwise it returns a solution.
func Solve(sys []Ineq, n int) (x []*big.Rat, cert []*big.Rat) {
	var rows []row
	for i, q := range sys {
		m := make([]*big.Rat, len(sys))
		for k := range m {
			m[k] = rat(0)
		}
		m[i] = rat(1)
		rows = append(rows, row{Ineq: q, mult: m})
	}
	stages := [][]row{rows}
	for j := range n {
		rows = eliminate(rows, j)
		stages = append(stages, rows)
	}
	for _, r := range rows { // all coefficients are now zero
		if r.B.Sign() < 0 || r.B.Sign() == 0 && r.Strict {
			return nil, r.mult
		}
	}
	return backSubstitute(stages, n), nil
}

// endregion

// backSubstitute picks values for x_{n-1}, ..., x_0 in turn. Stage j holds
// rows in x_j, ..., x_{n-1} only; with the later values fixed, these rows
// bound x_j from above and below, and the bounds are consistent because
// stage j+1 holds.
func backSubstitute(stages [][]row, n int) []*big.Rat {
	x := make([]*big.Rat, n)
	for j := n - 1; j >= 0; j-- {
		var lo, hi *big.Rat // the largest lower and the smallest upper bound
		for _, r := range stages[j] {
			if r.A[j].Sign() == 0 {
				continue
			}
			rest := new(big.Rat).Set(r.B) // b - sum of the later terms
			for k := j + 1; k < n; k++ {
				rest.Sub(rest, new(big.Rat).Mul(r.A[k], x[k]))
			}
			v := rest.Quo(rest, r.A[j])
			if r.A[j].Sign() > 0 { // xj <= v
				if hi == nil || v.Cmp(hi) < 0 {
					hi = v
				}
			} else { // xj >= v
				if lo == nil || v.Cmp(lo) > 0 {
					lo = v
				}
			}
		}
		switch {
		case lo != nil && hi != nil && lo.Cmp(hi) < 0:
			x[j] = new(big.Rat).Add(lo, hi)
			x[j].Quo(x[j], rat(2))
		case lo != nil && hi != nil:
			x[j] = lo // lo = hi; stage j+1 holds, so neither bound is strict
		case lo != nil:
			x[j] = new(big.Rat).Add(lo, rat(1))
		case hi != nil:
			x[j] = new(big.Rat).Sub(hi, rat(1))
		default:
			x[j] = rat(0)
		}
	}
	return x
}

// region check
// Check tests a certificate without trusting the code that found it: the
// multipliers are nonnegative, the combination of the left sides is zero,
// and the combination of the right sides is negative, or zero with a
// strict inequality in the combination.
func Check(sys []Ineq, n int, cert []*big.Rat) bool {
	if len(cert) != len(sys) {
		return false
	}
	sum := make([]*big.Rat, n)
	for k := range sum {
		sum[k] = rat(0)
	}
	b, strict := rat(0), false
	for i, q := range sys {
		if cert[i].Sign() < 0 {
			return false
		}
		for k := range n {
			sum[k].Add(sum[k], new(big.Rat).Mul(cert[i], q.A[k]))
		}
		b.Add(b, new(big.Rat).Mul(cert[i], q.B))
		strict = strict || q.Strict && cert[i].Sign() > 0
	}
	for k := range n {
		if sum[k].Sign() != 0 {
			return false
		}
	}
	return b.Sign() < 0 || b.Sign() == 0 && strict
}

// endregion

// Satisfies reports whether x satisfies every inequality of sys.
func Satisfies(sys []Ineq, x []*big.Rat) bool {
	for _, q := range sys {
		s := rat(0)
		for k := range x {
			s.Add(s, new(big.Rat).Mul(q.A[k], x[k]))
		}
		c := s.Cmp(q.B)
		if c > 0 || c == 0 && q.Strict {
			return false
		}
	}
	return true
}
