package lagrange

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/pruefer"
	"github.com/tamnd/math3-handbook/examples/D2/involution"
	"github.com/tamnd/math3-handbook/examples/D2/series"
	"github.com/tamnd/math3-handbook/examples/D2/symbolic"
)

const N = 16

func same(a, b series.Series) bool {
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}

func phis() map[string]series.Series {
	return map[string]series.Series{
		"exp":      series.Exp(series.X(N)),
		"1/(1-w)":  series.Inv(series.FromInts(N, 1, -1)),
		"(1+w)^3":  series.FromInts(N, 1, 3, 3, 1),
		"1+w^2":    series.FromInts(N, 1, 0, 1),
		"1+w+w^2":  series.FromInts(N, 1, 1, 1),
		"2-w+5w^3": series.FromInts(N, 2, -1, 0, 5),
	}
}

// The formula agrees with the iteration T <- x phi(T), and T = x phi(T) holds.
func TestFormulaAgainstIteration(t *testing.T) {
	for name, phi := range phis() {
		f := Coeffs(phi, N)
		it := Iterate(phi, N, N)
		if !same(f, it[N]) {
			t.Errorf("%s: formula %v, iteration %v", name, f, it[N])
		}
		rhs := series.Compose(phi, f)
		for i := 1; i < N; i++ {
			if f[i].Cmp(rhs[i-1]) != 0 {
				t.Errorf("%s: T = x phi(T) fails at x^%d", name, i)
			}
		}
		for j := 1; j < N; j++ { // T_j agrees with T below x^(j+1)
			for i := 0; i <= j; i++ {
				if it[j][i].Cmp(f[i]) != 0 {
					t.Errorf("%s: T_%d differs from T at x^%d", name, j, i)
				}
			}
		}
	}
}

// The powers formula agrees with the products of T.
func TestPowers(t *testing.T) {
	for name, phi := range phis() {
		T := Coeffs(phi, N)
		p := series.One(N)
		for k := 1; k <= 5; k++ {
			p = series.Mul(p, T)
			if !same(Powers(phi, k, N), p) {
				t.Errorf("%s: T^%d", name, k)
			}
		}
	}
}

func fact(n int) *big.Int { return new(big.Int).MulRange(1, int64(n)) }

func pow(a, b int) *big.Int { return new(big.Int).Exp(big.NewInt(int64(a)), big.NewInt(int64(b)), nil) }

// Rooted labelled trees, forests, Cayley, mappings, Catalan and Fuss-Catalan.
func TestCounts(t *testing.T) {
	ph := phis()
	T := Coeffs(ph["exp"], N)
	M := series.Inv(series.Sub(series.One(N), T))
	for n := 1; n < N; n++ {
		got := new(big.Rat).Mul(T[n], new(big.Rat).SetInt(fact(n)))
		if got.Cmp(new(big.Rat).SetInt(pow(n, n-1))) != 0 {
			t.Errorf("rooted labelled trees, n = %d: %v", n, got)
		}
		got = new(big.Rat).Mul(M[n], new(big.Rat).SetInt(fact(n)))
		if got.Cmp(new(big.Rat).SetInt(pow(n, n))) != 0 {
			t.Errorf("mappings, n = %d: %v", n, got)
		}
	}
	for k := 1; k <= 5; k++ { // n! [x^n] T^k/k! = C(n, k) k n^(n-k-1)
		Tk := Powers(ph["exp"], k, N)
		for n := k + 1; n < N; n++ {
			got := new(big.Rat).Mul(Tk[n], new(big.Rat).SetFrac(fact(n), fact(k)))
			want := new(big.Int).Binomial(int64(n), int64(k))
			want.Mul(want, big.NewInt(int64(k)))
			want.Mul(want, pow(n, n-k-1))
			if got.Cmp(new(big.Rat).SetInt(want)) != 0 {
				t.Errorf("forests, n = %d, k = %d: %v", n, k, got)
			}
		}
	}
	C := Coeffs(ph["1/(1-w)"], N)
	F := Coeffs(ph["(1+w)^3"], N)
	for n := 1; n < N; n++ {
		c := new(big.Int).Binomial(int64(2*n-2), int64(n-1))
		c.Quo(c, big.NewInt(int64(n)))
		if C[n].Cmp(new(big.Rat).SetInt(c)) != 0 {
			t.Errorf("Catalan, n = %d: %v", n, C[n])
		}
		f := new(big.Int).Binomial(int64(3*n), int64(n))
		f.Quo(f, big.NewInt(int64(2*n+1)))
		if F[n].Cmp(new(big.Rat).SetInt(f)) != 0 {
			t.Errorf("Fuss-Catalan, n = %d: %v", n, F[n])
		}
	}
}

// Labelled trees with given degrees: the multinomial against all Prüfer codes.
func TestLabelledDegrees(t *testing.T) {
	for n := 2; n <= 7; n++ {
		count := map[string]int64{}
		code := make([]int, n-2)
		total := 0
		var run func(i int)
		run = func(i int) {
			if i == n-2 {
				deg := make([]int, n)
				for _, e := range pruefer.Decode(code) {
					deg[e[0]]++
					deg[e[1]]++
				}
				count[fmt.Sprint(deg)]++
				total++
				return
			}
			for v := 0; v < n; v++ {
				code[i] = v
				run(i + 1)
			}
		}
		run(0)
		if total != int(pow(n, n-2).Int64()) {
			t.Errorf("n = %d: %d codes", n, total)
		}
		seen := 0
		var all func(d []int)
		all = func(d []int) { // all degree sequences with entries 1..n-1
			if len(d) == n {
				want := LabelledDegrees(d).Int64()
				if count[fmt.Sprint(d)] != want {
					t.Errorf("degrees %v: %d trees, formula %d", d, count[fmt.Sprint(d)], want)
				}
				seen += int(want)
				return
			}
			for x := 1; x < n; x++ {
				all(append(d, x))
			}
		}
		all(nil)
		if seen != total {
			t.Errorf("n = %d: the formula sums to %d", n, seen)
		}
	}
}

// Plane trees with given outdegrees: (1/n) times the multinomial.
func TestPlaneTreesDegrees(t *testing.T) {
	for n := 1; n <= 10; n++ {
		count := map[string]int64{}
		for _, p := range involution.DyckPaths(n - 1) {
			tr := involution.DyckToTree(p)
			w := Lukasiewicz(tr)
			if len(w) != n || !IsTreeWord(w) {
				t.Fatalf("word %v of %s", w, p)
			}
			if involution.TreeToDyck(Tree(w)) != p {
				t.Fatalf("Tree does not invert Lukasiewicz on %s", p)
			}
			m := make([]int, n) // m[i] = the number of nodes with i children
			for _, d := range w {
				m[d]++
			}
			count[fmt.Sprint(m)]++
		}
		for key, got := range count {
			m := splitInts(key) // key is "[m0 m1 ...]"
			want := fact(n)
			for _, x := range m {
				want.Quo(want, fact(x))
			}
			want.Quo(want, big.NewInt(int64(n)))
			if want.Int64() != got {
				t.Errorf("n = %d, degrees %v: %d trees, formula %v", n, m, got, want)
			}
		}
	}
}

func splitInts(key string) []int {
	var out []int
	x, in := 0, false
	for _, ch := range key {
		if ch >= '0' && ch <= '9' {
			x, in = 10*x+int(ch-'0'), true
		} else if in {
			out = append(out, x)
			x, in = 0, false
		}
	}
	return out
}

// Exactly one rotation of a word with the sum n - 1 is a tree word.
func TestOneRotation(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for trial := 0; trial < 2000; trial++ {
		n := 1 + r.IntN(12)
		d := make([]int, n)
		for range n - 1 {
			d[r.IntN(n)]++
		}
		good := 0
		for s := range n {
			if IsTreeWord(append(append([]int{}, d[s:]...), d[:s]...)) {
				good++
			}
		}
		if good != 1 {
			t.Fatalf("%v has %d tree rotations", d, good)
		}
	}
}

// Random plane trees: uniform for n = 5, and the leaves follow the Narayana numbers for n = 8.
func TestRandomPlaneTree(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	const S = 200000
	freq := map[string]int{}
	for range S {
		w := RandomPlaneTree(5, r)
		if !IsTreeWord(w) {
			t.Fatalf("not a tree word: %v", w)
		}
		freq[fmt.Sprint(w)]++
	}
	if len(freq) != 14 {
		t.Errorf("%d trees with 5 nodes, want 14", len(freq))
	}
	for w, f := range freq {
		if math.Abs(float64(f)/S-1.0/14) > 0.004 {
			t.Errorf("tree %s has the frequency %.4f", w, float64(f)/S)
		}
	}
	const n = 8
	leaves := make([]int, n+1)
	for range S {
		leaves[Leaves(RandomPlaneTree(n, r))]++
	}
	cat := 429.0 // C_7
	for k := 1; k < n; k++ {
		p := float64(symbolic.Narayana(n-1, k).Int64()) / cat
		got := float64(leaves[k]) / S
		if math.Abs(got-p) > 0.005 {
			t.Errorf("%d leaves: frequency %.4f, Narayana %.4f", k, got, p)
		}
	}
}
