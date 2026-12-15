package involution

import (
	"fmt"
	"math/big"
	"sort"
	"testing"
)

var catalan = []int{1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796}

// The toggle of the element n on the subsets of {1, ..., n} with at most m
// elements has the m-subsets without n as its fixed points, so the
// alternating sum is (-1)^m C(n-1, m) (prop:invol-alternating-binomial).
func TestAlternatingBinomial(t *testing.T) {
	for n := 1; n <= 10; n++ {
		for m := 0; m <= n; m++ {
			var set []uint
			for s := uint(0); s < 1<<n; s++ {
				if popcount(s) <= m {
					set = append(set, s)
				}
			}
			sign := func(s uint) int { return 1 - 2*(popcount(s)%2) }
			top := uint(1) << (n - 1)
			f := func(s uint) uint {
				if s&top == 0 && popcount(s) == m {
					return s // adding n would make the set too large
				}
				return s ^ top
			}
			sum, fixed, err := Check(set, sign, f)
			if err != nil {
				t.Fatal(err)
			}
			want := binom(n-1, m)
			if m%2 == 1 {
				want = -want
			}
			if sum != want || len(fixed) != binom(n-1, m) {
				t.Fatalf("n=%d m=%d: sum %d, %d fixed points, want %d", n, m, sum, len(fixed), want)
			}
		}
	}
}

// The derangement involution of prop:invol-derangement-involution: pairs
// (w, T) with T a set of fixed points of w, with the toggle of the least
// fixed point of w. Its fixed points are the derangements.
func TestDerangementInvolution(t *testing.T) {
	want := []int{1, 0, 1, 2, 9, 44, 265, 1854}
	for n := 0; n <= 7; n++ {
		type pair struct {
			w string
			t uint
		}
		var set []pair
		for _, w := range perms(n) {
			var fix uint
			for i := 0; i < n; i++ {
				if int(w[i]) == i {
					fix |= 1 << i
				}
			}
			for t := fix; ; t = (t - 1) & fix { // all subsets of fix
				set = append(set, pair{w, t})
				if t == 0 {
					break
				}
			}
		}
		sign := func(p pair) int { return 1 - 2*(popcount(p.t)%2) }
		f := func(p pair) pair {
			for i := 0; i < n; i++ {
				if int(p.w[i]) == i {
					return pair{p.w, p.t ^ 1<<i}
				}
			}
			return p
		}
		sum, fixed, err := Check(set, sign, f)
		if err != nil {
			t.Fatal(err)
		}
		if sum != want[n] || len(fixed) != want[n] {
			t.Fatalf("n=%d: sum %d, %d fixed, want %d", n, sum, len(fixed), want[n])
		}
	}
}

// The swap involution on tournaments: it is a sign-reversing involution that
// keeps the scores, its fixed points are the transitive tournaments, and the
// signed sum of the monomials is the product of (x_j - x_i) over i < j.
func TestTournaments(t *testing.T) {
	for n := 1; n <= 6; n++ {
		all := Tournaments(n)
		byKey := map[string]Tournament{}
		var keys []string
		for _, x := range all {
			byKey[x.Key()] = x
			keys = append(keys, x.Key())
		}
		sign := func(k string) int { return byKey[k].Sign() }
		f := func(k string) string {
			y := Swap(byKey[k])
			if fmt.Sprint(y.Scores()) != fmt.Sprint(byKey[k].Scores()) {
				t.Fatalf("the swap changes the scores of %s", k)
			}
			return y.Key()
		}
		_, fixed, err := Check(keys, sign, f)
		if err != nil {
			t.Fatal(err)
		}
		fact := 1
		for i := 2; i <= n; i++ {
			fact *= i
		}
		if len(fixed) != fact {
			t.Fatalf("n=%d: %d fixed points, want %d", n, len(fixed), fact)
		}
		for _, k := range fixed {
			if !byKey[k].Transitive() {
				t.Fatalf("n=%d: the fixed point %s is not transitive", n, k)
			}
		}
		// The signed sum of monomials, against the expanded product.
		sum := map[string]int{}
		for _, x := range all {
			sum[key(x.Scores())] += x.Sign()
		}
		prod := map[string]int{key(make([]int, n)): 1}
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				prod = mulFactor(prod, i, j)
			}
		}
		for k, v := range sum {
			if v != prod[k] {
				t.Fatalf("n=%d: coefficient of %v is %d, want %d", n, []byte(k), v, prod[k])
			}
		}
		for k, v := range prod {
			if v != sum[k] {
				t.Fatalf("n=%d: coefficient of %v is %d in the product only", n, []byte(k), v)
			}
		}
	}
}

// mulFactor multiplies a polynomial, stored as a map from the exponents
// (one byte for each variable) to the coefficient, by x_j - x_i.
func mulFactor(p map[string]int, i, j int) map[string]int {
	out := map[string]int{}
	for k, c := range p {
		e := []byte(k)
		e[j]++
		out[string(e)] += c
		e[j]--
		e[i]++
		out[string(e)] -= c
	}
	for k, c := range out {
		if c == 0 {
			delete(out, k)
		}
	}
	return out
}

func key(scores []int) string {
	b := make([]byte, len(scores))
	for i, v := range scores {
		b[i] = byte(v)
	}
	return string(b)
}

// The cycle lemma: exactly k good shifts, and the count of the ballot
// theorem and the third proof of the Catalan formula.
func TestCycleLemma(t *testing.T) {
	for a := 1; a <= 9; a++ {
		for b := 0; b < a; b++ {
			good := 0
			for _, w := range words(a, b) {
				g := GoodShifts(w)
				if len(g) != a-b {
					t.Fatalf("%v: %d good shifts, want %d", w, len(g), a-b)
				}
				if len(g) > 0 && g[0] == 0 {
					good++
				}
			}
			// cor:invol-ballot: (a - b)/(a + b) C(a + b, a)
			if good*(a+b) != (a-b)*binom(a+b, a) {
				t.Fatalf("a=%d b=%d: %d good words", a, b, good)
			}
		}
	}
	for n := 0; n <= 9; n++ {
		if binom(2*n+1, n)%(2*n+1) != 0 || binom(2*n+1, n)/(2*n+1) != catalan[n] {
			t.Fatalf("the third proof fails at n=%d", n)
		}
	}
	// Steps other than +1 and -1: the steps 1, 1, -2, 1, 0, -3, 1, 1, 1 sum to 1.
	if g := GoodShifts([]int{1, 1, -2, 1, 0, -3, 1, 1, 1}); len(g) != 1 || g[0] != 6 {
		t.Fatalf("good shifts %v, want [6]", g)
	}
}

func TestCatalanBijections(t *testing.T) {
	for n := 0; n <= 10; n++ {
		paths := DyckPaths(n)
		if len(paths) != catalan[n] {
			t.Fatalf("n=%d: %d Dyck paths", n, len(paths))
		}
		nc := map[string]bool{}
		for _, w := range paths {
			tr := DyckToTree(w)
			if tr.Edges() != n || TreeToDyck(tr) != w {
				t.Fatalf("the tree of %s does not give it back", w)
			}
			b := DyckToNC(w)
			if len(b) != n || !Noncrossing(b) || NCToDyck(b) != w {
				t.Fatalf("the partition %v of %s does not give it back", b, w)
			}
			nc[fmt.Sprint(b)] = true
		}
		if n <= 9 {
			count := 0
			for _, b := range SetPartitions(n) {
				if Noncrossing(b) {
					count++
					if !nc[fmt.Sprint(b)] {
						t.Fatalf("the noncrossing partition %v is missed", b)
					}
				}
			}
			if count != catalan[n] {
				t.Fatalf("n=%d: %d noncrossing partitions", n, count)
			}
		}
	}
}

func popcount(s uint) int {
	c := 0
	for ; s != 0; s &= s - 1 {
		c++
	}
	return c
}

func binom(n, k int) int {
	if k < 0 || k > n {
		return 0
	}
	return int(new(big.Int).Binomial(int64(n), int64(k)).Int64())
}

// perms returns the permutations of 0, ..., n-1 as byte strings.
func perms(n int) []string {
	var out []string
	var rec func(w []byte, used uint)
	rec = func(w []byte, used uint) {
		if len(w) == n {
			out = append(out, string(w))
			return
		}
		for i := 0; i < n; i++ {
			if used&(1<<i) == 0 {
				rec(append(w, byte(i)), used|1<<i)
			}
		}
	}
	rec(nil, 0)
	sort.Strings(out)
	return out
}

// words returns the words with a letters +1 and b letters -1.
func words(a, b int) [][]int {
	var out [][]int
	var rec func(w []int, a, b int)
	rec = func(w []int, a, b int) {
		if a == 0 && b == 0 {
			out = append(out, append([]int(nil), w...))
			return
		}
		if a > 0 {
			rec(append(w, 1), a-1, b)
		}
		if b > 0 {
			rec(append(w, -1), a, b-1)
		}
	}
	rec(nil, a, b)
	return out
}
