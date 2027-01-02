package repeated

import (
	"errors"
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C21/extensive"
	"github.com/tamnd/math3-handbook/examples/C21/zerosum"
)

// Incomplete is a repeated zero-sum game with incomplete information on one side and two states: G[k] is the
// payoff matrix of player 1 in the state k + 1, and the prior gives the state 1 the probability p.
type Incomplete struct {
	G [2][][]*big.Rat
}

// Hide, Reveal and RevealPart are the three examples of the chapter.
func Hide() Incomplete {
	return Incomplete{[2][][]*big.Rat{zerosum.Ints([][]int64{{1, 0}, {0, 0}}), zerosum.Ints([][]int64{{0, 0}, {0, 1}})}}
}

// Reveal is the example in which player 1 reveals the state at no cost.
func Reveal() Incomplete {
	return Incomplete{[2][][]*big.Rat{zerosum.Ints([][]int64{{-1, 0}, {0, 0}}), zerosum.Ints([][]int64{{0, 0}, {0, -1}})}}
}

// RevealPart is the example in which player 1 reveals the state in part.
func RevealPart() Incomplete {
	return Incomplete{[2][][]*big.Rat{
		zerosum.Ints([][]int64{{4, 0, 2}, {4, 0, -2}}),
		zerosum.Ints([][]int64{{0, 4, -2}, {0, 4, 2}}),
	}}
}

// RootN is the example of the exercise on the order 1/√n.
func RootN() Incomplete {
	return Incomplete{[2][][]*big.Rat{zerosum.Ints([][]int64{{3, -1}, {-3, 1}}), zerosum.Ints([][]int64{{2, -2}, {-2, 2}})}}
}

// Average returns the average game D(p) = p G^1 + (1 - p) G^2.
func (g Incomplete) Average(p *big.Rat) [][]*big.Rat {
	q := new(big.Rat).Sub(R(1, 1), p)
	D := make([][]*big.Rat, len(g.G[0]))
	for i, row := range g.G[0] {
		D[i] = make([]*big.Rat, len(row))
		for j := range row {
			D[i][j] = new(big.Rat).Add(new(big.Rat).Mul(p, g.G[0][i][j]), new(big.Rat).Mul(q, g.G[1][i][j]))
		}
	}
	return D
}

// U returns u(p), the value of D(p).
func (g Incomplete) U(p *big.Rat) *big.Rat { return zerosum.Val(g.Average(p)) }

// Cav returns the smallest concave function on the points ps (in increasing order) that lies above the values
// us. If the kinks of cav u lie among the points, the result is cav u at these points.
func Cav(ps, us []*big.Rat) []*big.Rat {
	n := len(ps)
	out := make([]*big.Rat, n)
	for m := 0; m < n; m++ {
		best := new(big.Rat).Set(us[m])
		for a := 0; a <= m; a++ {
			for b := m; b < n; b++ {
				if a == b {
					continue
				}
				// the chord from a to b at ps[m]
				t := new(big.Rat).Quo(new(big.Rat).Sub(ps[m], ps[a]), new(big.Rat).Sub(ps[b], ps[a]))
				y := new(big.Rat).Add(us[a], new(big.Rat).Mul(t, new(big.Rat).Sub(us[b], us[a])))
				if y.Cmp(best) > 0 {
					best = y
				}
			}
		}
		out[m] = best
	}
	return out
}

// Tree builds Γ_n(p) as an extensive game. Player 1 moves at the information set (k, history) and player 2 at the
// information set (history); player 2 does not see the current row. The leaves carry the average payment.
func (g Incomplete) Tree(n int, p *big.Rat) *extensive.Node {
	I, J := len(g.G[0]), len(g.G[0][0])
	info1 := map[string]int{}
	info2 := map[string]int{}
	id := func(m map[string]int, key string) int {
		if v, ok := m[key]; ok {
			return v
		}
		m[key] = len(m)
		return m[key]
	}
	nr := big.NewRat(int64(n), 1)
	var stage func(k int, hist string, sum *big.Rat, t int) *extensive.Node
	stage = func(k int, hist string, sum *big.Rat, t int) *extensive.Node {
		if t == n {
			x := new(big.Rat).Quo(sum, nr)
			return extensive.Leaf(x, new(big.Rat).Neg(x))
		}
		rows := make([]*extensive.Node, I)
		for i := 0; i < I; i++ {
			cols := make([]*extensive.Node, J)
			for j := 0; j < J; j++ {
				h := hist + string(rune('a'+i)) + string(rune('A'+j))
				cols[j] = stage(k, h, new(big.Rat).Add(sum, g.G[k][i][j]), t+1)
			}
			cols0 := extensive.Move(2, id(info2, hist), cols...)
			rows[i] = cols0
		}
		return extensive.Move(1, id(info1, string(rune('0'+k))+hist), rows...)
	}
	q := new(big.Rat).Sub(R(1, 1), p)
	return extensive.Chance([]*big.Rat{p, q}, stage(0, "", new(big.Rat), 0), stage(1, "", new(big.Rat), 0))
}

// Bracket holds exact bounds Lo ≤ v_n(p) ≤ Hi: Lo is what the computed strategy of player 1 guarantees against
// every strategy of player 2, and Hi is what the computed strategy of player 2 concedes at most.
type Bracket struct {
	Lo, Hi *big.Rat
	Beh1   [][]*big.Rat
}

// Value computes v_n(p) for 0 < p < 1 by the linear program of the sequence form in floating point, and brackets
// it exactly with extensive.BestResponse.
func (g Incomplete) Value(n int, p *big.Rat) (Bracket, error) {
	root := g.Tree(n, p)
	gm, err := extensive.NewGame(root)
	if err != nil {
		return Bracket{}, err
	}
	sf, err := gm.NewSequenceForm()
	if err != nil {
		return Bracket{}, err
	}
	S1, S2 := sf.Seq[1], sf.Seq[2]
	E := constraints(S1, gm.Moves[1])
	F := constraints(S2, gm.Moves[2])
	n1, n2, r1, r2 := S1.N, S2.N, len(E), len(F)
	// (P) maximize q_0 subject to Fᵀq - Aᵀx ≤ 0 (n2 rows), Ex ≤ e (r1 rows), x, q ≥ 0.
	// Columns: x (n1), then q (r2).
	m, nv := n2+r1, n1+r2
	M := make([][]float64, m)
	b := make([]float64, m)
	for j := 0; j < n2; j++ {
		M[j] = make([]float64, nv)
		for i := 0; i < n1; i++ {
			a, _ := sf.A[i][j].Float64()
			M[j][i] = -a
		}
		for k := 0; k < r2; k++ {
			M[j][n1+k] = F[k][j]
		}
	}
	for k := 0; k < r1; k++ {
		M[n2+k] = make([]float64, nv)
		copy(M[n2+k], E[k])
	}
	b[n2] = 1
	c := make([]float64, nv)
	c[n1] = 1
	x, y, err := simplex(M, b, c)
	if err != nil {
		return Bracket{}, err
	}
	// Player 1: complete the relaxed plan by putting the missing mass on the first move, then take behavior.
	X := make([]float64, n1)
	copy(X, x[:n1])
	X[0] = 1
	for _, I := range S1.Order {
		sum := 0.0
		for a := 0; a < gm.Moves[1][I]; a++ {
			sum += X[S1.Off[I]+a]
		}
		X[S1.Off[I]] += X[S1.Par[I]] - sum
	}
	// Player 2: the dual values of the first block form a relaxed plan Fy ≥ f; scale it down to a plan.
	Y := make([]float64, n2)
	copy(Y, y[:n2])
	Y[0] = 1
	for _, J := range S2.Order {
		sum := 0.0
		for a := 0; a < gm.Moves[2][J]; a++ {
			sum += Y[S2.Off[J]+a]
		}
		for a := 0; a < gm.Moves[2][J]; a++ {
			if sum > 0 {
				Y[S2.Off[J]+a] = Y[S2.Off[J]+a] * Y[S2.Par[J]] / sum
			}
		}
	}
	beh1 := behavior(X, S1, gm.Moves[1])
	beh2 := behavior(Y, S2, gm.Moves[2])
	return Bracket{
		Lo:   extensive.BestResponse(root, 2, beh1),
		Hi:   extensive.BestResponse(root, 1, beh2),
		Beh1: beh1,
	}, nil
}

// constraints returns the plan constraints of a player in floating point, as in the package extensive.
func constraints(s extensive.Sequences, moves []int) [][]float64 {
	E := make([][]float64, 1+len(moves))
	for r := range E {
		E[r] = make([]float64, s.N)
	}
	E[0][0] = 1
	for I, m := range moves {
		if s.Par[I] < 0 {
			continue
		}
		E[1+I][s.Par[I]] = -1
		for a := 0; a < m; a++ {
			E[1+I][s.Off[I]+a] = 1
		}
	}
	return E
}

// behavior turns a plan in floating point into an exact behavior strategy: the ratios z(I, a)/z(Par[I]) are
// clipped at 0, replaced by nearby fractions with small denominators, and divided by their sum, so that each is exactly a probability vector.
func behavior(z []float64, s extensive.Sequences, moves []int) [][]*big.Rat {
	B := make([][]*big.Rat, len(moves))
	for I, m := range moves {
		B[I] = make([]*big.Rat, m)
		sum := new(big.Rat)
		for a := 0; a < m; a++ {
			B[I][a] = new(big.Rat)
			if s.Par[I] >= 0 && z[s.Par[I]] > 1e-12 {
				r := z[s.Off[I]+a] / z[s.Par[I]]
				if r > 0 {
					B[I][a] = nice(r)
				}
			}
			sum.Add(sum, B[I][a])
		}
		if sum.Sign() == 0 {
			B[I][0].SetInt64(1)
			continue
		}
		for a := 0; a < m; a++ {
			B[I][a].Quo(B[I][a], sum)
		}
	}
	return B
}

// simplex maximizes cᵀz subject to Mz ≤ b and z ≥ 0, with b ≥ 0, so that the slack basis is feasible. It returns
// an optimal z and the dual values of the rows. It pivots on a slightly perturbed b with Dantzig's rule, and
// switches to Bland's rule after a run of degenerate pivots.
func simplex(M [][]float64, b, c []float64) (z, dual []float64, err error) {
	const eps = 1e-10
	m, nv := len(M), len(c)
	N := nv + m
	T := make([][]float64, m+1)
	for r := 0; r < m; r++ {
		T[r] = make([]float64, N+1)
		copy(T[r], M[r])
		T[r][nv+r] = 1
		// A small perturbation of the right-hand side removes the ties of the degenerate vertices, which are
		// many in the sequence form. The answer below is computed again from b itself with the final basis.
		T[r][N] = b[r] + 1e-7*(1+float64((r*7919)%m)/float64(m))
	}
	T[m] = make([]float64, N+1)
	for j := 0; j < nv; j++ {
		T[m][j] = -c[j]
	}
	basis := make([]int, m)
	for r := range basis {
		basis[r] = nv + r
	}
	degenerate := 0
	for iter := 0; ; iter++ {
		if iter > 200000 {
			return nil, nil, errors.New("repeated: too many pivots")
		}
		col := -1
		if degenerate < 50 {
			best := -eps
			for j := 0; j < N; j++ {
				if T[m][j] < best {
					best, col = T[m][j], j
				}
			}
		} else {
			for j := 0; j < N; j++ {
				if T[m][j] < -eps {
					col = j
					break
				}
			}
		}
		if col < 0 {
			break
		}
		row := -1
		ratio := math.Inf(1)
		for r := 0; r < m; r++ {
			if a := T[r][col]; a > eps {
				q := T[r][N] / a
				if q < ratio-eps || (q < ratio+eps && row >= 0 && basis[r] < basis[row]) {
					ratio, row = q, r
				}
			}
		}
		if row < 0 {
			return nil, nil, errors.New("repeated: the program is unbounded")
		}
		if ratio < eps {
			degenerate++
		} else {
			degenerate = 0
		}
		piv := T[row][col]
		pr := T[row]
		for k := range pr {
			pr[k] /= piv
		}
		for r := 0; r <= m; r++ {
			if r == row {
				continue
			}
			f := T[r][col]
			if f == 0 {
				continue
			}
			tr := T[r]
			for k, v := range pr {
				if v != 0 {
					tr[k] -= f * v
				}
			}
		}
		basis[row] = col
	}
	// The slack columns of the final tableau hold the inverse of the basis, so the basic solution for b itself
	// is their product with b. The reduced costs, and so the dual values, do not depend on b.
	z = make([]float64, nv)
	for r, j := range basis {
		if j < nv {
			v := 0.0
			for s, bs := range b {
				if bs != 0 {
					v += T[r][nv+s] * bs
				}
			}
			z[j] = math.Max(v, 0)
		}
	}
	dual = make([]float64, m)
	for r := 0; r < m; r++ {
		dual[r] = T[m][nv+r]
	}
	return z, dual, nil
}

// nice returns a fraction near r with a denominator of at most 10^6, from the continued fraction of r.
func nice(r float64) *big.Rat {
	h0, h1, k0, k1 := int64(0), int64(1), int64(1), int64(0)
	x := r
	for i := 0; i < 40; i++ {
		a := int64(math.Floor(x))
		h2, k2 := a*h1+h0, a*k1+k0
		if k2 > 1000000 {
			break
		}
		h0, h1, k0, k1 = h1, h2, k1, k2
		f := x - float64(a)
		if f < 1e-12 {
			break
		}
		x = 1 / f
	}
	return big.NewRat(h1, k1)
}
