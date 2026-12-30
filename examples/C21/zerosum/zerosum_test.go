package zerosum

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// checkOptimal checks that x and y are mixed strategies with xᵀA ≥ v and Ay ≤ v, which proves that v is the
// value and that x and y are optimal.
func checkOptimal(t *testing.T, A [][]*big.Rat, v *big.Rat, x, y []*big.Rat) {
	t.Helper()
	for _, s := range [][]*big.Rat{x, y} {
		sum := new(big.Rat)
		for _, p := range s {
			if p.Sign() < 0 {
				t.Fatalf("negative probability %v", p)
			}
			sum.Add(sum, p)
		}
		if sum.Cmp(big.NewRat(1, 1)) != 0 {
			t.Fatalf("probabilities sum to %v", sum)
		}
	}
	for j, c := range RowPayoffs(A, x) {
		if c.Cmp(v) < 0 {
			t.Fatalf("x gets %v < %v against column %d", c, v, j)
		}
	}
	for i, r := range ColPayoffs(A, y) {
		if r.Cmp(v) > 0 {
			t.Fatalf("row %d gets %v > %v against y", i, r, v)
		}
	}
}

func solveCheck(t *testing.T, A [][]*big.Rat, want *big.Rat) ([]*big.Rat, []*big.Rat) {
	t.Helper()
	v, x, y := Solve(A)
	if v.Cmp(want) != 0 {
		t.Fatalf("value %v, want %v", v, want)
	}
	checkOptimal(t, A, v, x, y)
	return x, y
}

func TestHideAndSeek(t *testing.T) {
	A := [][]*big.Rat{{R(1, 1), R(0, 1), R(0, 1)}, {R(0, 1), R(1, 2), R(0, 1)}, {R(0, 1), R(0, 1), R(1, 3)}}
	x, y := solveCheck(t, A, R(1, 6))
	for i, w := range []*big.Rat{R(1, 6), R(1, 3), R(1, 2)} {
		if x[i].Cmp(w) != 0 || y[i].Cmp(w) != 0 {
			t.Fatalf("box %d: x %v, y %v, want %v", i+1, x[i], y[i], w)
		}
	}
}

func TestMorra(t *testing.T) {
	A := Ints([][]int64{{0, 2, -3, 0}, {-2, 0, 0, 3}, {3, 0, 0, -4}, {0, -3, 4, 0}})
	x, _ := solveCheck(t, A, R(0, 1))
	// Every optimal x is (0, p, 1 - p, 0) with 4/7 ≤ p ≤ 3/5.
	if x[0].Sign() != 0 || x[3].Sign() != 0 || x[1].Cmp(R(4, 7)) < 0 || x[1].Cmp(R(3, 5)) > 0 {
		t.Fatalf("x = %v", x)
	}
}

func TestTwoByFour(t *testing.T) {
	A := Ints([][]int64{{0, 3, 2, 5}, {4, 1, 3, 0}})
	x, y := solveCheck(t, A, R(2, 1))
	if x[0].Cmp(R(1, 2)) != 0 || y[0].Cmp(R(1, 3)) != 0 || y[1].Cmp(R(2, 3)) != 0 {
		t.Fatalf("x = %v, y = %v", x, y)
	}
	tt, v := Envelope(A)
	if tt.Cmp(R(1, 2)) != 0 || v.Cmp(R(2, 1)) != 0 {
		t.Fatalf("envelope top (%v, %v)", tt, v)
	}
}

func TestEnvelopeAgrees(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for trial := 0; trial < 200; trial++ {
		n := 1 + rng.Intn(5)
		M := make([][]int64, 2)
		for i := range M {
			M[i] = make([]int64, n)
			for j := range M[i] {
				M[i][j] = int64(rng.Intn(11) - 5)
			}
		}
		A := Ints(M)
		_, v := Envelope(A)
		if w := Val(A); v.Cmp(w) != 0 {
			t.Fatalf("%v: envelope %v, simplex %v", M, v, w)
		}
	}
}

func TestBlotto(t *testing.T) {
	want := map[[2]int64][][]int64{
		{3, 2}: {{1, 0, 0}, {1, 1, 0}, {0, 1, 1}, {0, 0, 1}},
		{4, 3}: {{1, 0, 0, 0}, {1, 1, 0, 0}, {0, 1, 1, 0}, {0, 0, 1, 1}, {0, 0, 0, 1}},
	}
	for ab, W := range want {
		B := Blotto(ab[0], ab[1])
		for i := range W {
			for j := range W[i] {
				if B[i][j] != W[i][j] {
					t.Fatalf("Blotto%v = %v, want %v", ab, B, W)
				}
			}
		}
		solveCheck(t, Ints(B), R(1, 2))
	}
}

func TestSquareDistanceGrid(t *testing.T) {
	u := func(x, y *big.Rat) *big.Rat {
		d := new(big.Rat).Sub(x, y)
		return d.Mul(d, d)
	}
	for k := 2; k <= 12; k += 2 {
		solveCheck(t, Grid(u, k), R(1, 4))
	}
	// For odd k the point 1/2 is not on the grid, and the value is above 1/4.
	for k := 1; k <= 11; k += 2 {
		if v := Val(Grid(u, k)); v.Cmp(R(1, 4)) <= 0 {
			t.Fatalf("k = %d: value %v", k, v)
		}
	}
}

func randInts(rng *rand.Rand, m, n int) [][]int64 {
	M := make([][]int64, m)
	for i := range M {
		M[i] = make([]int64, n)
		for j := range M[i] {
			M[i][j] = int64(rng.Intn(21) - 10)
		}
	}
	return M
}

func TestRandomGames(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for trial := 0; trial < 200; trial++ {
		m, n := 1+rng.Intn(5), 1+rng.Intn(5)
		A := Ints(randInts(rng, m, n))
		v, x, y := Solve(A)
		checkOptimal(t, A, v, x, y)
	}
}

func TestSkew(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	solveCheck(t, Ints([][]int64{{0, 1, -2}, {-1, 0, 3}, {2, -3, 0}}), R(0, 1))
	for trial := 0; trial < 100; trial++ {
		n := 1 + rng.Intn(6)
		M := randInts(rng, n, n)
		for i := 0; i < n; i++ {
			M[i][i] = 0
			for j := 0; j < i; j++ {
				M[i][j] = -M[j][i]
			}
		}
		solveCheck(t, Ints(M), R(0, 1))
	}
}

// The value is 1-Lipschitz in the largest entry difference: |val(A) - val(B)| ≤ max |a_ij - b_ij|.
func TestLipschitz(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for trial := 0; trial < 200; trial++ {
		m, n := 1+rng.Intn(4), 1+rng.Intn(4)
		P, Q := randInts(rng, m, n), randInts(rng, m, n)
		var d int64
		for i := range P {
			for j := range P[i] {
				if e := P[i][j] - Q[i][j]; e > d {
					d = e
				} else if -e > d {
					d = -e
				}
			}
		}
		diff := new(big.Rat).Sub(Val(Ints(P)), Val(Ints(Q)))
		if diff.Abs(diff).Cmp(big.NewRat(d, 1)) > 0 {
			t.Fatalf("%v, %v: values differ by %v > %d", P, Q, diff, d)
		}
	}
}

func TestQuitting(t *testing.T) {
	for _, delta := range []*big.Rat{R(1, 2), R(2, 3), R(9, 10)} {
		g := Quitting(delta)
		oneMinus := new(big.Rat).Sub(R(1, 1), delta)
		win := new(big.Rat).Inv(oneMinus)
		play := new(big.Rat).Quo(win, R(2, 1))
		w := []*big.Rat{play, win, R(0, 1)}
		for s, z := range g.Shapley(w) {
			if z.Cmp(w[s]) != 0 {
				t.Fatalf("δ = %v: (Ψw)(%d) = %v, want %v", delta, s, z, w[s])
			}
		}
		twoMinus := new(big.Rat).Add(oneMinus, R(1, 1))
		x, y := solveCheck(t, g.Stage(0, w), play)
		if x[0].Cmp(new(big.Rat).Quo(oneMinus, twoMinus)) != 0 || y[0].Cmp(R(1, 2)) != 0 {
			t.Fatalf("δ = %v: x = %v, y = %v", delta, x, y)
		}
	}
	// Value iteration from 0 is within δ^k ‖w*‖ of w* after k steps.
	g := Quitting(R(1, 2))
	w := g.ValueIteration([]*big.Rat{R(0, 1), R(0, 1), R(0, 1)}, 20)
	target := []*big.Rat{R(1, 1), R(2, 1), R(0, 1)}
	bound := new(big.Rat).SetFrac64(2, 1<<20)
	for s := range w {
		d := new(big.Rat).Sub(w[s], target[s])
		if d.Abs(d).Cmp(bound) > 0 {
			t.Fatalf("state %d: %v is far from %v", s, w[s], target[s])
		}
	}
}

func TestFictitiousPlayPennies(t *testing.T) {
	gaps, rows, cols := FictitiousPlay([][]int64{{1, -1}, {-1, 1}}, 200)
	for i, w := range []*big.Rat{R(2, 1), R(1, 1), R(4, 3), R(1, 1)} {
		if gaps[i].Cmp(w) != 0 {
			t.Fatalf("t = %d: gap %v, want %v", i+1, gaps[i], w)
		}
	}
	if gaps[199].Cmp(R(1, 10)) != 0 || rows[0] != 95 || cols[0] != 95 {
		t.Fatalf("t = 200: gap %v, rows %v, cols %v", gaps[199], rows, cols)
	}
}

// TestFictitiousPlayRPS runs fictitious play in rock, paper, scissors for 10^5 steps and fits a line to the log
// of the gap against the log of t, at 60 times spread evenly on the log scale from 10^2 to 10^5.
func TestFictitiousPlayRPS(t *testing.T) {
	const steps = 100000
	gaps, _, _ := FictitiousPlay([][]int64{{0, -1, 1}, {1, 0, -1}, {-1, 1, 0}}, steps)
	var sx, sy, sxx, sxy, k float64
	for e := 0; e < 60; e++ {
		tt := int(math.Round(math.Pow(10, 2+3*float64(e)/59)))
		g, _ := gaps[tt-1].Float64()
		if g <= 0 {
			t.Fatalf("gap %v at t = %d", gaps[tt-1], tt)
		}
		lx, ly := math.Log(float64(tt)), math.Log(g)
		sx, sy, sxx, sxy, k = sx+lx, sy+ly, sxx+lx*lx, sxy+lx*ly, k+1
	}
	slope := (k*sxy - sx*sy) / (k*sxx - sx*sx)
	g, _ := gaps[steps-1].Float64()
	t.Logf("RPS: gap at t = %d is %v = %.5f; fitted slope %.3f", steps, gaps[steps-1], g, slope)
	if slope > -0.45 || slope < -0.55 {
		t.Fatalf("slope %.3f is not near -1/2", slope)
	}
}
