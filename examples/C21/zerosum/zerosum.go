// Package zerosum has the programs of Chapter 2 of C21: the value and optimal strategies of a matrix game by an
// exact rational simplex method, the lower envelope of a game with two rows, grid games on the square, the
// Shapley operator of a discounted stochastic game with value iteration, and fictitious play.
package zerosum

import "math/big"

// R returns the rational number p/q.
func R(p, q int64) *big.Rat { return big.NewRat(p, q) }

// Ints converts a matrix of integers to rationals.
func Ints(A [][]int64) [][]*big.Rat {
	M := make([][]*big.Rat, len(A))
	for i, row := range A {
		M[i] = make([]*big.Rat, len(row))
		for j, a := range row {
			M[i][j] = big.NewRat(a, 1)
		}
	}
	return M
}

// RowPayoffs returns xᵀA, the payoffs of the mixed strategy x of player 1 against each column.
func RowPayoffs(A [][]*big.Rat, x []*big.Rat) []*big.Rat {
	out := make([]*big.Rat, len(A[0]))
	for j := range out {
		out[j] = new(big.Rat)
		for i := range A {
			out[j].Add(out[j], new(big.Rat).Mul(x[i], A[i][j]))
		}
	}
	return out
}

// ColPayoffs returns Ay, the payoffs of each row against the mixed strategy y of player 2.
func ColPayoffs(A [][]*big.Rat, y []*big.Rat) []*big.Rat {
	out := make([]*big.Rat, len(A))
	for i := range A {
		out[i] = new(big.Rat)
		for j := range y {
			out[i].Add(out[i], new(big.Rat).Mul(A[i][j], y[j]))
		}
	}
	return out
}

// Solve returns the value v of the mixed game of A, in which the row player maximizes, an optimal strategy x of
// the row player and an optimal strategy y of the column player. With k such that every entry of A + k is at
// least 1, it solves "maximize Σz subject to (A + k)z ≤ 1, z ≥ 0" by the simplex method with Bland's rule. The
// optimum is 1/(v + k); y is z scaled to sum 1, and x comes from the reduced costs of the slack columns.
func Solve(A [][]*big.Rat) (v *big.Rat, x, y []*big.Rat) {
	m, n := len(A), len(A[0])
	one := big.NewRat(1, 1)
	k := new(big.Rat)
	for _, row := range A {
		for _, a := range row {
			if d := new(big.Rat).Sub(one, a); d.Cmp(k) > 0 {
				k = d
			}
		}
	}
	T := make([][]*big.Rat, m+1) // the rows [A + k | I | 1], and last the row of reduced costs
	for i := 0; i <= m; i++ {
		T[i] = make([]*big.Rat, n+m+1)
		for j := range T[i] {
			T[i][j] = new(big.Rat)
		}
	}
	basis := make([]int, m)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			T[i][j].Add(A[i][j], k)
		}
		T[i][n+i].SetInt64(1)
		T[i][n+m].SetInt64(1)
		basis[i] = n + i
	}
	for j := 0; j < n; j++ {
		T[m][j].SetInt64(-1)
	}
	for {
		s := -1 // Bland's rule: the first column with a negative reduced cost enters
		for j := 0; j < n+m && s < 0; j++ {
			if T[m][j].Sign() < 0 {
				s = j
			}
		}
		if s < 0 {
			break
		}
		r := -1 // the ratio test, with ties to the smallest basic index; A + k ≥ 1 keeps the program bounded
		var best *big.Rat
		for i := 0; i < m; i++ {
			if T[i][s].Sign() > 0 {
				q := new(big.Rat).Quo(T[i][n+m], T[i][s])
				if r < 0 || q.Cmp(best) < 0 || (q.Cmp(best) == 0 && basis[i] < basis[r]) {
					r, best = i, q
				}
			}
		}
		piv := new(big.Rat).Set(T[r][s])
		for j := range T[r] {
			T[r][j].Quo(T[r][j], piv)
		}
		for i := 0; i <= m; i++ {
			if i != r && T[i][s].Sign() != 0 {
				f := new(big.Rat).Set(T[i][s])
				for j := range T[i] {
					T[i][j].Sub(T[i][j], new(big.Rat).Mul(f, T[r][j]))
				}
			}
		}
		basis[r] = s
	}
	total := T[m][n+m]
	x = make([]*big.Rat, m)
	for i := range x {
		x[i] = new(big.Rat).Quo(T[m][n+i], total)
	}
	y = make([]*big.Rat, n)
	for j := range y {
		y[j] = new(big.Rat)
	}
	for i, b := range basis {
		if b < n {
			y[b].Quo(T[i][n+m], total)
		}
	}
	v = new(big.Rat).Sub(new(big.Rat).Inv(total), k)
	return v, x, y
}

// Val returns the value of the mixed game of A.
func Val(A [][]*big.Rat) *big.Rat {
	v, _, _ := Solve(A)
	return v
}

// Envelope solves a game with two rows by its lower envelope. For x = (t, 1 - t) the column j gives the line
// t A[0][j] + (1 - t) A[1][j], and g(t) is the smallest of these lines. The maximum of the concave function g on
// [0, 1] is at 0, at 1 or where two lines cross, so Envelope tries these points and returns the best t and g(t).
func Envelope(A [][]*big.Rat) (t, v *big.Rat) {
	n := len(A[0])
	g := func(t *big.Rat) *big.Rat {
		s := new(big.Rat).Sub(big.NewRat(1, 1), t)
		var low *big.Rat
		for j := 0; j < n; j++ {
			l := new(big.Rat).Add(new(big.Rat).Mul(t, A[0][j]), new(big.Rat).Mul(s, A[1][j]))
			if low == nil || l.Cmp(low) < 0 {
				low = l
			}
		}
		return low
	}
	cands := []*big.Rat{new(big.Rat), big.NewRat(1, 1)}
	for j := 0; j < n; j++ {
		for l := j + 1; l < n; l++ {
			// t (a0j - a1j) + a1j = t (a0l - a1l) + a1l
			sj := new(big.Rat).Sub(A[0][j], A[1][j])
			sl := new(big.Rat).Sub(A[0][l], A[1][l])
			d := new(big.Rat).Sub(sj, sl)
			if d.Sign() == 0 {
				continue
			}
			c := new(big.Rat).Quo(new(big.Rat).Sub(A[1][l], A[1][j]), d)
			if c.Sign() >= 0 && c.Cmp(big.NewRat(1, 1)) <= 0 {
				cands = append(cands, c)
			}
		}
	}
	for _, c := range cands {
		if gc := g(c); v == nil || gc.Cmp(v) > 0 {
			t, v = c, gc
		}
	}
	return t, v
}

// Grid returns the grid game A_k of a game on the square: the (k + 1) × (k + 1) matrix of the values u(i/k, j/k).
func Grid(u func(x, y *big.Rat) *big.Rat, k int) [][]*big.Rat {
	A := make([][]*big.Rat, k+1)
	for i := range A {
		A[i] = make([]*big.Rat, k+1)
		for j := range A[i] {
			A[i][j] = u(big.NewRat(int64(i), int64(k)), big.NewRat(int64(j), int64(k)))
		}
	}
	return A
}

// State is a state of a stochastic game: the payoff matrix r(s, i, j) and, for each pair (i, j), the law of
// the next state.
type State struct {
	Payoff [][]*big.Rat
	Next   [][][]*big.Rat
}

// Stochastic is a discounted zero-sum stochastic game with finitely many states and the discount factor Delta.
type Stochastic struct {
	States []State
	Delta  *big.Rat
}

// Stage returns the matrix game M_s(w) = r(s, i, j) + δ Σ p(s' | s, i, j) w(s').
func (g Stochastic) Stage(s int, w []*big.Rat) [][]*big.Rat {
	st := g.States[s]
	M := make([][]*big.Rat, len(st.Payoff))
	for i := range M {
		M[i] = make([]*big.Rat, len(st.Payoff[i]))
		for j := range M[i] {
			e := new(big.Rat)
			for t, p := range st.Next[i][j] {
				e.Add(e, new(big.Rat).Mul(p, w[t]))
			}
			M[i][j] = e.Add(st.Payoff[i][j], e.Mul(e, g.Delta))
		}
	}
	return M
}

// Shapley returns Ψw, the vector of the values of the matrix games M_s(w).
func (g Stochastic) Shapley(w []*big.Rat) []*big.Rat {
	out := make([]*big.Rat, len(g.States))
	for s := range out {
		out[s] = Val(g.Stage(s, w))
	}
	return out
}

// ValueIteration applies the Shapley operator k times to w0.
func (g Stochastic) ValueIteration(w0 []*big.Rat, k int) []*big.Rat {
	w := w0
	for ; k > 0; k-- {
		w = g.Shapley(w)
	}
	return w
}

// Quitting returns the quitting game of Section 2.7 with the discount factor delta. The states are 0 (play),
// 1 (win) and 2 (lose). In play, row 0 is Quit, row 1 is Stay, column 0 is Left and column 1 is Right.
func Quitting(delta *big.Rat) Stochastic {
	z, o := new(big.Rat), big.NewRat(1, 1)
	to := func(s int) []*big.Rat {
		p := []*big.Rat{new(big.Rat), new(big.Rat), new(big.Rat)}
		p[s] = big.NewRat(1, 1)
		return p
	}
	play := State{
		Payoff: [][]*big.Rat{{o, z}, {z, o}},
		Next:   [][][]*big.Rat{{to(1), to(2)}, {to(0), to(0)}},
	}
	win := State{Payoff: [][]*big.Rat{{o}}, Next: [][][]*big.Rat{{to(1)}}}
	lose := State{Payoff: [][]*big.Rat{{z}}, Next: [][][]*big.Rat{{to(2)}}}
	return Stochastic{States: []State{play, win, lose}, Delta: delta}
}

// FictitiousPlay runs fictitious play on the integer matrix A for steps steps, from row 0 and column 0, with
// ties broken to the smallest index. It returns the gaps f_A(t) = max_i (A y(t))_i - min_j (x(t)ᵀ A)_j for
// t = 1, ..., steps, and the final empirical mixtures as counts of rows and of columns.
func FictitiousPlay(A [][]int64, steps int) (gaps []*big.Rat, rows, cols []int64) {
	m, n := len(A), len(A[0])
	rowSum := make([]int64, m) // rowSum[i] = t (A y(t))_i
	colSum := make([]int64, n) // colSum[j] = t (x(t)ᵀ A)_j
	rows, cols = make([]int64, m), make([]int64, n)
	i, j := 0, 0
	gaps = make([]*big.Rat, steps)
	for t := 1; t <= steps; t++ {
		rows[i]++
		cols[j]++
		for a := 0; a < m; a++ {
			rowSum[a] += A[a][j]
		}
		for b := 0; b < n; b++ {
			colSum[b] += A[i][b]
		}
		hi, lo := 0, 0
		for a := 1; a < m; a++ {
			if rowSum[a] > rowSum[hi] {
				hi = a
			}
		}
		for b := 1; b < n; b++ {
			if colSum[b] < colSum[lo] {
				lo = b
			}
		}
		gaps[t-1] = big.NewRat(rowSum[hi]-colSum[lo], int64(t))
		i, j = hi, lo
	}
	return gaps, rows, cols
}

// Blotto returns the Colonel Blotto game on two fields in which colonel A has a units and colonel B has b
// units. The rows are the splits (a, 0), (a - 1, 1), ..., (0, a) of A, the columns the splits of B in the same
// order, and the entry is the number of fields that A wins minus the number that he loses.
func Blotto(a, b int64) [][]int64 {
	sign := func(d int64) int64 {
		switch {
		case d > 0:
			return 1
		case d < 0:
			return -1
		}
		return 0
	}
	A := make([][]int64, a+1)
	for i := int64(0); i <= a; i++ {
		A[i] = make([]int64, b+1)
		for j := int64(0); j <= b; j++ {
			A[i][j] = sign(a-i-(b-j)) + sign(i-j)
		}
	}
	return A
}
