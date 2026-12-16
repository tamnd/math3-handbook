package transfer

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D2/poly"
)

func ints(a []*big.Int) []int64 {
	out := make([]int64, len(a))
	for i, x := range a {
		out[i] = x.Int64()
	}
	return out
}

func eq(a []*big.Int, b []int64) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i].Cmp(big.NewInt(b[i])) != 0 {
			return false
		}
	}
	return true
}

// thm:tfm-walk-gf and prop:tfm-cramer-entries: the series P/Q gives the walks
// for random matrices, and det(I - xA) has the right first and last terms.
func TestWalkGF(t *testing.T) {
	if got := DetIMinusXA(Matrix{{1, 1}, {1, 0}}); !poly.Equal(got, poly.New(1, -1, -1)) {
		t.Fatalf("det(I - xA) = %v for the Fibonacci matrix", got)
	}
	r := rand.New(rand.NewPCG(1, 2))
	for trial := 0; trial < 30; trial++ {
		m := 1 + r.IntN(5)
		A := make(Matrix, m)
		for i := range A {
			A[i] = make([]int64, m)
			for j := range A[i] {
				A[i][j] = int64(r.IntN(4)) - 1
			}
		}
		Q := DetIMinusXA(A)
		var tr int64
		for i := range m {
			tr += A[i][i]
		}
		if Q.Coeff(1).Int64() != -tr {
			t.Fatalf("the coefficient of x in det(I - xA) is not -tr A")
		}
		i, j := r.IntN(m), r.IntN(m)
		P, Q := WalkGF(A, i, j)
		if P.Deg() >= m {
			t.Fatalf("deg P = %d for m = %d", P.Deg(), m)
		}
		s := Series(P, Q, 25)
		for n := range 26 {
			if s[n].Cmp(Power(A, n)[i][j]) != 0 {
				t.Fatalf("walks of length %d: %v by the series, %v by the power", n, s[n], Power(A, n)[i][j])
			}
		}
	}
}

// thm:tfm-cycle-trace: the proper colourings of a cycle with q colours are
// tr(A^n) for A = J - I, that is (q-1)^n + (q-1)(-1)^n, and the series of
// the traces is -x Q'(x)/Q(x).
func TestCycleColourings(t *testing.T) {
	for q := 2; q <= 5; q++ {
		A := make(Matrix, q)
		for i := range A {
			A[i] = make([]int64, q)
			for j := range A[i] {
				if i != j {
					A[i][j] = 1
				}
			}
		}
		Q := DetIMinusXA(A)
		// -x Q'(x)
		d := make([]int64, Q.Deg()+1)
		for k := 1; k <= Q.Deg(); k++ {
			d[k] = -int64(k) * Q.Coeff(k).Int64()
		}
		s := Series(poly.New(d...), Q, 12)
		for n := 1; n <= 12; n++ {
			P := Power(A, n)
			tr := new(big.Int)
			for i := range q {
				tr.Add(tr, P[i][i])
			}
			want := int64(math.Pow(float64(q-1), float64(n))) + int64(q-1)*int64(1-2*(n%2))
			if tr.Int64() != want || s[n].Int64() != want {
				t.Fatalf("q = %d, n = %d: trace %v, series %v, want %d", q, n, tr, s[n], want)
			}
		}
	}
}

// prop:tfm-domino-2n, prop:tfm-domino-3n, thm:tfm-kasteleyn and
// alg:tfm-domino: the strips, the 8 by 8 board, and Kasteleyn's product.
func TestDomino(t *testing.T) {
	fib := []int64{1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89}
	for n := range 10 {
		if Domino(2, n).Int64() != fib[n] {
			t.Fatalf("2 by %d: %v", n, Domino(2, n))
		}
	}
	three := []int64{1, 0, 3, 0, 11, 0, 41, 0, 153, 0, 571}
	for n, w := range three {
		if Domino(3, n).Int64() != w {
			t.Fatalf("3 by %d: %v", n, Domino(3, n))
		}
	}
	if got := Domino(8, 8); got.Int64() != 12988816 {
		t.Fatalf("8 by 8: %v", got)
	}
	// The 3 by n counts have the series (1 - x^2)/(1 - 4x^2 + x^4).
	s := Series(poly.New(1, 0, -1), poly.New(1, 0, -4, 0, 1), 10)
	if !eq(s, three) {
		t.Fatalf("3 by n series: %v", ints(s))
	}
	for m := 1; m <= 8; m++ {
		for n := 1; n <= 8; n++ {
			k := 1.0
			for j := 1; 2*j <= m+1; j++ {
				for l := 1; 2*l <= n+1; l++ {
					a := math.Cos(float64(j) * math.Pi / float64(m+1))
					b := math.Cos(float64(l) * math.Pi / float64(n+1))
					k *= 4*a*a + 4*b*b
				}
			}
			if got := float64(Domino(m, n).Int64()); math.Abs(got-k) > 1e-6*math.Max(1, got) {
				t.Fatalf("%d by %d: %v tilings, Kasteleyn's product %v", m, n, got, k)
			}
		}
	}
	// For m = 3 the denominator is (1 - 4x^2 + x^4)(1 - x^2)^2, and the
	// factor (1 - x^2)^2 cancels in the entry (0, 0) down to (1 - x^2).
	T := DominoMatrix(3)
	if !poly.Equal(DetIMinusXA(T), poly.New(1, 0, -6, 0, 10, 0, -6, 0, 1)) {
		t.Fatalf("det(I - xT) for m = 3: %v", DetIMinusXA(T))
	}
	P, Q := WalkGF(T, 0, 0)
	if !poly.Equal(poly.Mul(P, poly.New(1, 0, -4, 0, 1)), poly.Mul(Q, poly.New(1, 0, -1))) {
		t.Fatalf("the entry (0, 0) for m = 3: %v / %v", P, Q)
	}
}

func brute(w, alphabet string, n int) int64 {
	var c int64
	word := make([]byte, n)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			s := string(word)
			for j := 0; j+len(w) <= n; j++ {
				if s[j:j+len(w)] == w {
					return
				}
			}
			c++
			return
		}
		for a := range alphabet {
			word[i] = alphabet[a]
			rec(i + 1)
		}
	}
	rec(0)
	return c
}

// thm:tfm-automaton-rational, alg:tfm-pattern-automaton and
// thm:tfm-pattern-avoid: the automaton, the brute force and the formula of
// Guibas and Odlyzko agree.
func TestAvoid(t *testing.T) {
	cases := []struct{ w, alphabet string }{
		{"11", "01"}, {"111", "01"}, {"0110", "01"}, {"0101", "01"}, {"0000", "01"},
		{"1011", "01"}, {"abab", "abc"}, {"aab", "abc"}, {"11011", "01"},
	}
	for _, tc := range cases {
		a := Avoid(tc.w, tc.alphabet, 14)
		P, Q := AvoidGF(tc.w, int64(len(tc.alphabet)))
		s := Series(P, Q, 14)
		for n := 0; n <= 14; n++ {
			b := brute(tc.w, tc.alphabet, n)
			if a[n].Int64() != b || s[n].Int64() != b {
				t.Fatalf("%s, n = %d: automaton %v, formula %v, brute force %d", tc.w, n, a[n], s[n], b)
			}
		}
	}
	if got := Correlation("0101"); !poly.Equal(got, poly.New(1, 0, 1)) {
		t.Fatalf("c(0101) = %v", got)
	}
	if got := Correlation("0110"); !poly.Equal(got, poly.New(1, 0, 0, 1)) {
		t.Fatalf("c(0110) = %v", got)
	}
	want := map[string]int64{"11": 6, "10": 4, "0110": 18, "0101": 20, "0000": 30, "111": 14, "011": 8}
	for w, x := range want {
		if WaitingTime(w, 2).Int64() != x {
			t.Errorf("waiting time of %s: %v, want %d", w, WaitingTime(w, 2), x)
		}
	}
}

// The waiting time is the sum of the shares of the words that avoid w.
func TestWaitingTimeSum(t *testing.T) {
	for _, w := range []string{"11", "0110", "0101", "111", "1011"} {
		a := Avoid(w, "01", 600)
		s := 0.0
		for n, x := range a {
			f, _ := new(big.Float).SetInt(x).Float64()
			s += f / math.Pow(2, float64(n))
		}
		if math.Abs(s-float64(WaitingTime(w, 2).Int64())) > 1e-6 {
			t.Fatalf("%s: sum %v, waiting time %v", w, s, WaitingTime(w, 2))
		}
	}
}

// cor:tfm-penney: Conway's odds against the exact chances, computed by a
// chain on the last three flips.
func TestPenney(t *testing.T) {
	pats := []string{"000", "001", "010", "011", "100", "101", "110", "111"}
	for _, a := range pats {
		for _, b := range pats {
			if a == b {
				continue
			}
			// p[s]: the chance to be in the window s with no pattern yet.
			p := map[string]float64{}
			win := 0.0
			for _, s := range pats {
				switch s {
				case b:
					win += 1.0 / 8
				case a:
				default:
					p[s] += 1.0 / 8
				}
			}
			for range 400 {
				q := map[string]float64{}
				for s, x := range p {
					for _, c := range "01" {
						u := s[1:] + string(c)
						switch u {
						case b:
							win += x / 2
						case a:
						default:
							q[u] += x / 2
						}
					}
				}
				p = q
			}
			num, den := PenneyOdds(a, b)
			if math.Abs(win-float64(num)/float64(num+den)) > 1e-9 {
				t.Fatalf("%s against %s: chance %v, Conway %d:%d", b, a, win, num, den)
			}
		}
	}
	best := map[string]string{"000": "100", "001": "100", "010": "001", "011": "001",
		"100": "110", "101": "110", "110": "011", "111": "011"}
	odds := map[string]int64{"000": 7, "001": 3, "010": 2, "011": 2, "100": 2, "101": 2, "110": 3, "111": 7}
	for a, b := range best {
		num, den := PenneyOdds(a, b)
		if num != odds[a]*den {
			t.Errorf("%s against %s: %d:%d", b, a, num, den)
		}
	}
}

// thm:tfm-quasipolynomial and prop:tfm-coin-problem: the ways to pay n with
// coins 1, 2, 5, and the partitions into at most three parts.
func TestQuasipolynomial(t *testing.T) {
	ways := func(n int, coins []int) int64 {
		c := make([]int64, n+1)
		c[0] = 1
		for _, v := range coins {
			for m := v; m <= n; m++ {
				c[m] += c[m-v]
			}
		}
		return c[n]
	}
	if ways(10, []int{1, 2, 5}) != 10 || ways(20, []int{1, 2, 5}) != 29 || ways(100, []int{1, 5, 10, 25, 50}) != 292 {
		t.Fatal("the coin counts")
	}
	for n := 0; n <= 200; n++ {
		if ways(n, []int{1, 2, 3}) != int64(math.Round(float64((n+3)*(n+3))/12)) {
			t.Fatalf("partitions of %d into at most three parts", n)
		}
		// coins 1, 2, 5: the quasipolynomial of period 10
		want := (float64(n*n) + 8*float64(n)) / 20
		if math.Abs(float64(ways(n, []int{1, 2, 5}))-want) > 2 {
			t.Fatalf("coins 1, 2, 5 at %d: %d", n, ways(n, []int{1, 2, 5}))
		}
	}
	// coins 3 and 5: 7 = 15 - 3 - 5 is the largest amount with no way
	for n := 8; n <= 100; n++ {
		if ways(n, []int{3, 5}) == 0 {
			t.Fatalf("no way to pay %d with 3 and 5", n)
		}
	}
	if ways(7, []int{3, 5}) != 0 {
		t.Fatal("7 with 3 and 5")
	}
}

// The words in which each run has odd length: 2 F_n, by a transfer matrix on
// the states (last letter, parity of the run).
func TestOddRuns(t *testing.T) {
	// states: 0 = (0, odd), 1 = (0, even), 2 = (1, odd), 3 = (1, even)
	A := Matrix{{0, 1, 1, 0}, {1, 0, 0, 0}, {1, 0, 0, 1}, {0, 0, 1, 0}}
	fib := []int64{0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55}
	for n := 1; n <= 10; n++ {
		P := Power(A, n-1)
		var s int64
		for _, i := range []int{0, 2} {
			for _, j := range []int{0, 2} {
				s += P[i][j].Int64()
			}
		}
		if s != 2*fib[n] {
			t.Fatalf("odd runs, n = %d: %d", n, s)
		}
	}
	t.Logf("det(I - xA) = %v", DetIMinusXA(A))
}
