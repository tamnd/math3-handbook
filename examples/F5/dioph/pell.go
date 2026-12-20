// Package dioph holds the examples of F5, Chapter 13: the Pell sequences
// x_n(a), y_n(a) in big integers with their congruences (alg:mrdp-pell), the
// witnesses of the Diophantine definitions of y = y_k(a) and of m = n^k, the
// binomial coefficient, the factorial and the product of an arithmetic
// progression, the packing of a bounded quantifier by the Chinese remainder
// theorem, the exponential Diophantine conditions of a register program on
// its run (alg:mrdp-arithmetize), and the search that lists a Diophantine
// set (alg:mrdp-search).
package dioph

import (
	"fmt"
	"math/big"
)

func bi(n int64) *big.Int        { return big.NewInt(n) }
func add(a, b *big.Int) *big.Int { return new(big.Int).Add(a, b) }
func sub(a, b *big.Int) *big.Int { return new(big.Int).Sub(a, b) }
func mul(a, b *big.Int) *big.Int { return new(big.Int).Mul(a, b) }
func pow(a *big.Int, k int) *big.Int {
	return new(big.Int).Exp(a, bi(int64(k)), nil)
}

// mod is the remainder of a modulo m in [0, m), for m > 0.
func mod(a, m *big.Int) *big.Int { return new(big.Int).Mod(a, m) }

// congruent reports a ≡ b (mod m), for m > 0.
func congruent(a, b, m *big.Int) bool { return mod(sub(a, b), m).Sign() == 0 }

// PellBig returns x_0(a), ..., x_n(a) and y_0(a), ..., y_n(a) for a >= 2,
// by the recurrences u_{k+1} = 2a u_k - u_{k-1} (alg:mrdp-pell).
func PellBig(a *big.Int, n int) (x, y []*big.Int) {
	x = []*big.Int{bi(1), new(big.Int).Set(a)}
	y = []*big.Int{bi(0), bi(1)}
	twoA := mul(bi(2), a)
	// region pell
	for k := 2; k <= n; k++ {
		x = append(x, sub(mul(twoA, x[k-1]), x[k-2]))
		y = append(y, sub(mul(twoA, y[k-1]), y[k-2]))
	}
	// endregion pell
	return x[:n+1], y[:n+1]
}

// Pell is PellBig for a small a.
func Pell(a int64, n int) (x, y []*big.Int) { return PellBig(bi(a), n) }

// CheckPell checks the facts of Section 13.3 on x_i(a), y_i(a) for i <= n:
// the equation, the addition formulas, y_i ≡ i modulo a - 1 and modulo 2,
// gcd(x_i, y_i) = 1, x_i - y_i (a - m) ≡ m^i modulo 2am - m^2 - 1 for
// 1 <= m <= a, the bounds (2a - 1)^i <= y_{i+1} <= (2a)^i, the divisibility
// facts, the periods modulo x_m and the step-down lemma. It returns the
// first failure, or nil.
func CheckPell(a int64, n int) error {
	x, y := Pell(a, n)
	d := bi(a*a - 1)
	one := bi(1)
	for i := 0; i <= n; i++ {
		I := bi(int64(i))
		// region congruences
		if sub(mul(x[i], x[i]), mul(d, mul(y[i], y[i]))).Cmp(one) != 0 {
			return fmt.Errorf("a=%d: x^2 - d y^2 != 1 at %d", a, i)
		}
		if a > 2 && !congruent(y[i], I, bi(a-1)) || !congruent(y[i], I, bi(2)) {
			return fmt.Errorf("a=%d: y_%d not ≡ %d mod a-1 or mod 2", a, i, i)
		}
		for m := int64(1); m <= a; m++ {
			lhs := sub(x[i], mul(y[i], bi(a-m)))
			if !congruent(lhs, pow(bi(m), i), bi(2*a*m-m*m-1)) {
				return fmt.Errorf("a=%d: x - y(a-m) not ≡ m^n at m=%d n=%d", a, m, i)
			}
		}
		// endregion congruences
		if new(big.Int).GCD(nil, nil, x[i], y[i]).Cmp(one) != 0 {
			return fmt.Errorf("a=%d: gcd(x_%d, y_%d) != 1", a, i, i)
		}
		if i+1 <= n && (y[i+1].Cmp(pow(bi(2*a-1), i)) < 0 || y[i+1].Cmp(pow(bi(2*a), i)) > 0) {
			return fmt.Errorf("a=%d: bounds on y_%d", a, i+1)
		}
		for j := 0; i+j <= n; j++ {
			if x[i+j].Cmp(add(mul(x[i], x[j]), mul(d, mul(y[i], y[j])))) != 0 ||
				y[i+j].Cmp(add(mul(x[i], y[j]), mul(x[j], y[i]))) != 0 {
				return fmt.Errorf("a=%d: addition formula at %d+%d", a, i, j)
			}
		}
	}
	for i := 1; i <= n; i++ {
		y3 := pow(y[i], 3)
		for j := 1; j <= n; j++ {
			if (mod(y[j], y[i]).Sign() == 0) != (j%i == 0) {
				return fmt.Errorf("a=%d: y_%d | y_%d iff %d | %d fails", a, i, j, i, j)
			}
			if mod(y[j], mul(y[i], y[i])).Sign() == 0 && mod(bi(int64(j)), y[i]).Sign() != 0 {
				return fmt.Errorf("a=%d: y_%d^2 | y_%d but y_%d does not divide %d", a, i, j, i, j)
			}
		}
		for l := 1; i*l <= n; l++ {
			if !congruent(y[i*l], mul(bi(int64(l)), mul(pow(x[i], l-1), y[i])), y3) {
				return fmt.Errorf("a=%d: y_{%d*%d} mod y_%d^3", a, i, l, i)
			}
		}
	}
	for m := 1; 4*m <= n; m++ {
		if err := checkPeriod(a, m, x); err != nil {
			return err
		}
	}
	return nil
}

// checkPeriod checks x_{2m±j} ≡ -x_j and x_{4m±j} ≡ x_j modulo x_m, and
// the step-down lemma for m, with 4m <= len(x) - 1.
func checkPeriod(a int64, m int, x []*big.Int) error {
	xm := x[m]
	ok := func(k int, want *big.Int) bool { return k >= len(x) || congruent(x[k], want, xm) }
	for j := 0; j <= 2*m; j++ {
		neg := new(big.Int).Neg(x[j])
		if !ok(2*m+j, neg) || !ok(2*m-j, neg) || !ok(4*m-j, x[j]) || !ok(4*m+j, x[j]) {
			return fmt.Errorf("a=%d: periods modulo x_%d at j=%d", a, m, j)
		}
	}
	for i := 1; i <= m; i++ {
		for _, j := range StepDown(x, m, i) {
			if j != i && j != 4*m-i {
				return fmt.Errorf("a=%d: step-down fails at n=%d i=%d j=%d", a, m, i, j)
			}
		}
	}
	return nil
}

// StepDown returns the j with 0 <= j < 4n and x_j ≡ x_i modulo x_n.
func StepDown(x []*big.Int, n, i int) []int {
	var out []int
	for j := 0; j < 4*n; j++ {
		if congruent(x[j], x[i], x[n]) {
			out = append(out, j)
		}
	}
	return out
}

// Residues returns x_0, ..., x_{k-1} modulo q, for the figures.
func Residues(a int64, q int64, k int) []int64 {
	x, _ := Pell(a, k)
	out := make([]int64, k)
	for i := range out {
		out[i] = mod(x[i], bi(q)).Int64()
	}
	return out
}
