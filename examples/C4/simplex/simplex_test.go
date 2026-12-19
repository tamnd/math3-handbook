package simplex

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func rats(t *testing.T, got []*big.Rat, want ...*big.Rat) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("got %v, want %v", got, want)
	}
	for i := range got {
		if got[i].Cmp(want[i]) != 0 {
			t.Fatalf("entry %d: got %v, want %v", i, got[i].RatString(), want[i].RatString())
		}
	}
}

// diet is the diet problem of Chapter 1 in standard form: minimize 3x₁ + 2x₂ subject to 2x₁ + x₂ − s₁ = 4,
// x₁ + x₂ − s₂ = 3, x₁ + 3x₂ − s₃ = 6, with all five variables ≥ 0.
func diet() ([][]*big.Rat, []*big.Rat, []*big.Rat) {
	return Ints([][]int64{{2, 1, -1, 0, 0}, {1, 1, 0, -1, 0}, {1, 3, 0, 0, -1}}), Vec([]int64{4, 3, 6}),
		Vec([]int64{3, 2, 0, 0, 0})
}

// From the vertex (6, 0), with the basis {x₁, s₁, s₂}, Dantzig's rule takes two pivots, through (3/2, 3/2) at the
// cost 15/2, to the optimal diet (1, 2) at the cost 7. The prices of the three nutrients are (1, 1, 0).
func TestDietTableau(t *testing.T) {
	A, b, c := diet()
	tab, err := NewTableau(A, b, c, []int{0, 2, 3})
	if err != nil {
		t.Fatal(err)
	}
	rats(t, []*big.Rat{tab.Value()}, Rat(18, 1))
	values := []*big.Rat{}
	for {
		s := tab.Entering(Dantzig)
		if s < 0 {
			break
		}
		tab.Pivot(tab.Leaving(s), s)
		values = append(values, tab.Value())
	}
	rats(t, values, Rat(15, 2), Rat(7, 1))
	rats(t, tab.Point(), Rat(1, 1), Rat(2, 1), Rat(0, 1), Rat(0, 1), Rat(1, 1))
	y, err := Prices(A, c, tab.Basis)
	if err != nil {
		t.Fatal(err)
	}
	rats(t, y, Rat(1, 1), Rat(1, 1), Rat(0, 1))
	rats(t, tab.R[2:4], Rat(1, 1), Rat(1, 1)) // the reduced costs of s₁ and s₂ are the prices
}

// The two-phase method finds a first vertex of the diet region, (3/2, 3/2), after three pivots of phase one
// through the infeasible points (0, 2) and (6/5, 8/5), and phase two needs one pivot.
func TestDietTwoPhase(t *testing.T) {
	A, b, c := diet()
	st, tab, p1, _ := TwoPhase(A, b, c, Dantzig, 100)
	if st != Optimal || p1 != 3 || tab.Pivots != 1 {
		t.Fatalf("status %v, phase one %d pivots, phase two %d", st, p1, tab.Pivots)
	}
	rats(t, tab.Point()[:2], Rat(1, 1), Rat(2, 1))
	rats(t, []*big.Rat{tab.Value()}, Rat(7, 1))
}

// With the budget 3x₁ + 2x₂ ≤ 6 the diet problem has no feasible point. Phase one ends with a positive value, and
// its prices give a certificate y of Farkas's lemma: Aᵀy ≥ 0 and ⟨b, y⟩ < 0.
func TestBudgetInfeasible(t *testing.T) {
	A := Ints([][]int64{{2, 1, -1, 0, 0, 0}, {1, 1, 0, -1, 0, 0}, {1, 3, 0, 0, -1, 0}, {3, 2, 0, 0, 0, 1}})
	b := Vec([]int64{4, 3, 6, 6})
	c := Vec([]int64{3, 2, 0, 0, 0, 0})
	st, _, _, y := TwoPhase(A, b, c, Bland, 100)
	if st != Infeasible {
		t.Fatalf("status %v", st)
	}
	for j := range c {
		s := new(big.Rat)
		for i := range A {
			s.Add(s, new(big.Rat).Mul(A[i][j], y[i]))
		}
		if s.Sign() < 0 {
			t.Errorf("(Aᵀy)_%d = %v < 0", j, s.RatString())
		}
	}
	by := new(big.Rat)
	for i := range b {
		by.Add(by, new(big.Rat).Mul(b[i], y[i]))
	}
	if by.Sign() >= 0 {
		t.Errorf("<b, y> = %v", by.RatString())
	}
}

// beale is the example of Beale in the form of Bertsimas and Tsitsiklis.
func beale() ([][]*big.Rat, []*big.Rat, []*big.Rat) {
	A := [][]*big.Rat{
		{Rat(1, 1), Rat(0, 1), Rat(0, 1), Rat(1, 4), Rat(-8, 1), Rat(-1, 1), Rat(9, 1)},
		{Rat(0, 1), Rat(1, 1), Rat(0, 1), Rat(1, 2), Rat(-12, 1), Rat(-1, 2), Rat(3, 1)},
		{Rat(0, 1), Rat(0, 1), Rat(1, 1), Rat(0, 1), Rat(0, 1), Rat(1, 1), Rat(0, 1)},
	}
	return A, Vec([]int64{0, 0, 1}), []*big.Rat{Rat(0, 1), Rat(0, 1), Rat(0, 1), Rat(-3, 4), Rat(20, 1),
		Rat(-1, 2), Rat(6, 1)}
}

// Under Dantzig's rule the basis of Beale's example comes back to {x₁, x₂, x₃} after six degenerate pivots. Under
// Bland's rule the method ends after six pivots at x = (3/4, 0, 0, 1, 0, 1, 0) with the value −5/4.
func TestBeale(t *testing.T) {
	A, b, c := beale()
	tab, _ := NewTableau(A, b, c, []int{0, 1, 2})
	for k := 0; k < 6; k++ {
		s := tab.Entering(Dantzig)
		tab.Pivot(tab.Leaving(s), s)
		if tab.Value().Sign() != 0 {
			t.Fatalf("pivot %d moved the point", k+1)
		}
	}
	if tab.Basis[0] != 0 || tab.Basis[1] != 1 || tab.Basis[2] != 2 {
		t.Fatalf("basis after six pivots %v", tab.Basis)
	}
	tab, _ = NewTableau(A, b, c, []int{0, 1, 2})
	if st := tab.Solve(Bland, 100); st != Optimal || tab.Pivots != 6 {
		t.Fatalf("Bland: status %v after %d pivots", st, tab.Pivots)
	}
	rats(t, tab.Point(), Rat(3, 4), Rat(0, 1), Rat(0, 1), Rat(1, 1), Rat(0, 1), Rat(1, 1), Rat(0, 1))
	rats(t, []*big.Rat{tab.Value()}, Rat(-5, 4))
}

// On the problem of Klee and Minty with n variables, Dantzig's rule takes 2ⁿ − 1 pivots from the origin. Bland's
// rule takes 5, 9, 15, 25, 41, 67, 109 and 177 pivots for n = 3, …, 10.
func TestKleeMinty(t *testing.T) {
	bland := []int{5, 9, 15, 25, 41, 67, 109, 177}
	for n := 3; n <= 10; n++ {
		A, b, c := KleeMinty(n)
		basis := make([]int, n)
		for i := range basis {
			basis[i] = n + i
		}
		tab, _ := NewTableau(A, b, c, basis)
		if st := tab.Solve(Dantzig, 1<<12); st != Optimal || tab.Pivots != 1<<n-1 {
			t.Errorf("n = %d: Dantzig took %d pivots", n, tab.Pivots)
		}
		want := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(100), big.NewInt(int64(n-1)), nil))
		if tab.Value().Cmp(want.Neg(want)) != 0 {
			t.Errorf("n = %d: value %v", n, tab.Value().RatString())
		}
		tab, _ = NewTableau(A, b, c, basis)
		if tab.Solve(Bland, 1<<12); tab.Pivots != bland[n-3] {
			t.Errorf("n = %d: Bland took %d pivots", n, tab.Pivots)
		}
	}
}

// Rock-paper-scissors has the value 0, and each player plays each strategy with probability 1/3. The game with the
// rows (3, −1, 2) and (−2, 2, 0) has the value 1/2, with y = (1/2, 1/2) and x = (3/8, 5/8, 0).
func TestGames(t *testing.T) {
	v, y, x := Game([][]int64{{0, -1, 1}, {1, 0, -1}, {-1, 1, 0}})
	third := Rat(1, 3)
	rats(t, []*big.Rat{v}, Rat(0, 1))
	rats(t, y, third, third, third)
	rats(t, x, third, third, third)
	v, y, x = Game([][]int64{{3, -1, 2}, {-2, 2, 0}})
	rats(t, []*big.Rat{v}, Rat(1, 2))
	rats(t, y, Rat(1, 2), Rat(1, 2))
	rats(t, x, Rat(3, 8), Rat(5, 8), Rat(0, 1))
}

// Two plants with the supplies 30 and 40 serve three markets with the demands 20, 25 and 25, at the unit costs
// (4, 6, 9) and (5, 3, 7). The least cost is 350, with the shipments 20, 10 from the first plant to markets 1, 3
// and 25, 15 from the second to markets 2, 3. One of the five equations is redundant, and phase one deletes it.
func TestTransport(t *testing.T) {
	A := Ints([][]int64{
		{1, 1, 1, 0, 0, 0}, {0, 0, 0, 1, 1, 1}, // the supplies
		{1, 0, 0, 1, 0, 0}, {0, 1, 0, 0, 1, 0}, {0, 0, 1, 0, 0, 1}, // the demands
	})
	b := Vec([]int64{30, 40, 20, 25, 25})
	c := Vec([]int64{4, 6, 9, 5, 3, 7})
	st, tab, _, _ := TwoPhase(A, b, c, Dantzig, 100)
	if st != Optimal || len(tab.Basis) != 4 {
		t.Fatalf("status %v, basis %v", st, tab.Basis)
	}
	rats(t, tab.Point(), Rat(20, 1), Rat(0, 1), Rat(10, 1), Rat(0, 1), Rat(25, 1), Rat(15, 1))
	rats(t, []*big.Rat{tab.Value()}, Rat(350, 1))
}

// randomLP returns "minimize −⟨c, x⟩ subject to Ax + s = b, x, s ≥ 0" with m rows, entries of A in 1..9, b in
// 10..99 and c in 1..9, and its slack basis.
func randomLP(rng *rand.Rand, m int) (A [][]int64, b, c []int64, basis []int) {
	A = make([][]int64, m)
	b = make([]int64, m)
	c = make([]int64, 2*m)
	for i := range A {
		A[i] = make([]int64, 2*m)
		for j := 0; j < m; j++ {
			A[i][j] = 1 + rng.Int64N(9)
		}
		A[i][m+i] = 1
		b[i] = 10 + rng.Int64N(90)
		c[i] = -1 - rng.Int64N(9)
		basis = append(basis, m+i)
	}
	return A, b, c, basis
}

// On 100 random problems the optimal x and the prices y satisfy the duality theorem exactly: x and y are feasible,
// ⟨c, x⟩ = ⟨b, y⟩, and complementary slackness holds. The revised simplex method in floating point agrees with the
// tableau to 10⁻⁹.
func TestDualityAndRevised(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	for trial := 0; trial < 100; trial++ {
		m := 2 + trial%7
		Ai, bi, ci, basis := randomLP(rng, m)
		A, b, c := Ints(Ai), Vec(bi), Vec(ci)
		tab, _ := NewTableau(A, b, c, basis)
		if st := tab.Solve(Bland, 1000); st != Optimal {
			t.Fatalf("trial %d: status %v", trial, st)
		}
		x := tab.Point()
		y, _ := Prices(A, c, tab.Basis)
		by := new(big.Rat)
		for i := range b {
			by.Add(by, new(big.Rat).Mul(b[i], y[i]))
		}
		if by.Cmp(tab.Value()) != 0 {
			t.Fatalf("trial %d: <b, y> = %v, <c, x> = %v", trial, by.RatString(), tab.Value().RatString())
		}
		for j := range c {
			slack := new(big.Rat).Set(c[j]) // c_j − (Aᵀy)_j
			for i := range A {
				slack.Sub(slack, new(big.Rat).Mul(A[i][j], y[i]))
			}
			if slack.Sign() < 0 || (slack.Sign() > 0 && x[j].Sign() > 0) {
				t.Fatalf("trial %d: column %d breaks dual feasibility or complementary slackness", trial, j)
			}
		}
		Af := make([][]float64, m)
		for i := range Af {
			Af[i] = make([]float64, 2*m)
			for j := range Af[i] {
				Af[i][j] = float64(Ai[i][j])
			}
		}
		bf, cf := make([]float64, m), make([]float64, 2*m)
		for i := range bf {
			bf[i] = float64(bi[i])
		}
		for j := range cf {
			cf[j] = float64(ci[j])
		}
		xf, _, st, _, err := Revised(Af, bf, cf, basis, Dantzig, 1e-11, 1000)
		if err != nil || st != Optimal {
			t.Fatalf("trial %d: revised status %v, %v", trial, st, err)
		}
		val := 0.0
		for j := range cf {
			val += cf[j] * xf[j]
		}
		want, _ := tab.Value().Float64()
		if math.Abs(val-want) > 1e-9*math.Max(1, math.Abs(want)) {
			t.Fatalf("trial %d: revised value %v, tableau %v", trial, val, want)
		}
	}
}

// Bland's rule in exact arithmetic on 20 random problems with 20 rows and 40 columns: the method ends on each, with
// far fewer pivots than the C(40, 20) ≈ 1.4 · 10¹¹ bases.
func TestRandomPivots(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	most := 0
	for trial := 0; trial < 20; trial++ {
		Ai, bi, ci, basis := randomLP(rng, 20)
		tab, _ := NewTableau(Ints(Ai), Vec(bi), Vec(ci), basis)
		if st := tab.Solve(Bland, 10000); st != Optimal {
			t.Fatalf("trial %d: status %v", trial, st)
		}
		most = max(most, tab.Pivots)
	}
	if most != 26 {
		t.Errorf("most pivots %d, want 26", most)
	}
	t.Logf("most pivots on 20 x 40: %d", most)
}
