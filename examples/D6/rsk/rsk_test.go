package rsk

import (
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"slices"
	"testing"
)

// permutations calls f on each permutation of 1, ..., n in lexicographic
// order. f must not keep the slice.
func permutations(n int, f func(w []int)) {
	w := make([]int, n)
	used := make([]bool, n+1)
	var rec func(pos int)
	rec = func(pos int) {
		if pos == n {
			f(w)
			return
		}
		for v := 1; v <= n; v++ {
			if !used[v] {
				used[v] = true
				w[pos] = v
				rec(pos + 1)
				used[v] = false
			}
		}
	}
	rec(0)
}

// words calls f on each word of length n in the letters 1, ..., m.
func words(n, m int, f func(w []int)) {
	w := make([]int, n)
	var rec func(pos int)
	rec = func(pos int) {
		if pos == n {
			f(w)
			return
		}
		for v := 1; v <= m; v++ {
			w[pos] = v
			rec(pos + 1)
		}
	}
	rec(0)
}

// tableaux returns the semistandard tableaux of shape lam with entries at
// most m, filled row by row.
func tableaux(lam Partition, m int) []Tableau {
	var out []Tableau
	t := make(Tableau, len(lam))
	for i := range t {
		t[i] = make([]int, lam[i])
	}
	var rec func(i, j int)
	rec = func(i, j int) {
		if i == len(lam) {
			out = append(out, t.Copy())
			return
		}
		if j == lam[i] {
			rec(i+1, 0)
			return
		}
		lo := 1
		if j > 0 {
			lo = t[i][j-1]
		}
		if i > 0 {
			lo = max(lo, t[i-1][j]+1)
		}
		for v := lo; v <= m; v++ {
			t[i][j] = v
			rec(i, j+1)
		}
	}
	rec(0, 0)
	return out
}

// standardTableaux returns the standard tableaux of shape lam.
func standardTableaux(lam Partition) []Tableau {
	var out []Tableau
	for _, t := range tableaux(lam, lam.Size()) {
		if t.IsStandard() {
			out = append(out, t)
		}
	}
	return out
}

func longestDecreasing(w []int) int {
	v := make([]int, len(w))
	for i, x := range w {
		v[i] = -x
	}
	// strictly decreasing in w is strictly increasing in v
	h := make([]int, len(v))
	best := 0
	for t := range v {
		h[t] = 1
		for s := range t {
			if v[s] < v[t] {
				h[t] = max(h[t], h[s]+1)
			}
		}
		best = max(best, h[t])
	}
	return best
}

func key(ts ...Tableau) string { return fmt.Sprint(ts) }

func trim(w []int) []int {
	for len(w) > 0 && w[len(w)-1] == 0 {
		w = w[:len(w)-1]
	}
	return w
}

func sumParts(p Partition, k int) int {
	s := 0
	for i := 0; i < k && i < len(p); i++ {
		s += p[i]
	}
	return s
}

func oddColumns(p Partition) int {
	n := 0
	for _, c := range p.Conjugate() {
		n += c % 2
	}
	return n
}

// TestOpeningGame checks the card game of Section 6.1.
func TestOpeningGame(t *testing.T) {
	p, q := RS([]int{3, 1, 4, 1, 5, 9, 2, 6})
	if !p.Equal(Tableau{{1, 1, 2, 6}, {3, 4, 5, 9}}) || !q.Equal(Tableau{{1, 3, 5, 6}, {2, 4, 7, 8}}) {
		t.Fatalf("P = %v, Q = %v", p, q)
	}
	if LongestIncreasing([]int{3, 1, 4, 1, 5, 9, 2, 6}) != 4 {
		t.Fatal("longest weakly increasing subsequence")
	}
	// the first row of P(231) is 1 3, which is not a subsequence of 2 3 1
	p, _ = RS([]int{2, 3, 1})
	if !p.Equal(Tableau{{1, 3}, {2}}) {
		t.Fatalf("P(231) = %v", p)
	}
}

// TestPermutations checks, for all permutations of n ≤ 7 letters: the pair
// is a pair of standard tableaux of one shape, the inverse map returns the
// word, Schensted's theorem, the descents, the symmetry and the growth
// diagram.
func TestPermutations(t *testing.T) {
	for n := 0; n <= 7; n++ {
		seen := map[string]bool{}
		permutations(n, func(w []int) {
			p, q := RS(w)
			if !p.IsStandard() || !q.IsStandard() || !p.Shape().Equal(q.Shape()) {
				t.Fatalf("%v: P = %v, Q = %v", w, p, q)
			}
			seen[key(p, q)] = true
			back, err := InverseRS(p, q)
			if err != nil || !slices.Equal(back, w) {
				t.Fatalf("%v: inverse gives %v, %v", w, back, err)
			}
			if n > 0 && (len(p[0]) != LongestIncreasing(w) || len(p) != longestDecreasing(w)) {
				t.Fatalf("%v: Schensted fails for %v", w, p)
			}
			if !slices.Equal(WordDescents(w), q.Descents()) {
				t.Fatalf("%v: Des w = %v, Des Q = %v", w, WordDescents(w), q.Descents())
			}
			inv := Inverse(w)
			if !slices.Equal(WordDescents(inv), p.Descents()) {
				t.Fatalf("%v: Des w^-1 and Des P differ", w)
			}
			pi, qi := RS(inv)
			if !pi.Equal(q) || !qi.Equal(p) {
				t.Fatalf("%v: RS(w^-1) = (%v, %v)", w, pi, qi)
			}
			gi, gr := GrowthByInsertion(w), GrowthByRules(w)
			for i := range gi {
				for j := range gi[i] {
					if !gi[i][j].Equal(gr[i][j]) {
						t.Fatalf("%v: growth differs at (%d, %d)", w, i, j)
					}
				}
			}
			bottom, right := gr[n], make([]Partition, n+1)
			for i := range right {
				right[i] = gr[i][n]
			}
			if !ChainTableau(bottom).Equal(p) || !ChainTableau(right).Equal(q) {
				t.Fatalf("%v: the edges do not give P and Q", w)
			}
			back, err = WordFromGrowth(bottom, right)
			if err != nil || !slices.Equal(back, w) {
				t.Fatalf("%v: WordFromGrowth gives %v, %v", w, back, err)
			}
		})
		if len(seen) != int(new(big.Int).MulRange(1, int64(n)).Int64()) {
			t.Fatalf("n = %d: %d pairs", n, len(seen))
		}
		sum := 0
		for _, lam := range Partitions(n) {
			f := NumSYT(lam).Int64()
			if f != int64(len(standardTableaux(lam))) {
				t.Fatalf("hook formula fails for %v", lam)
			}
			sum += int(f * f)
		}
		if sum != len(seen) {
			t.Fatalf("n = %d: sum of (f^λ)^2 is %d", n, sum)
		}
	}
}

// TestRSKBijection checks, for all pairs of semistandard tableaux of one
// shape with n ≤ 5 cells and entries at most 3, that the inverse map gives
// the two-line array of a matrix and that RSK maps that matrix back to the
// pair. With the test on matrices below, this is the bijection of the RSK
// theorem in these cases.
func TestRSKBijection(t *testing.T) {
	const m = 3
	for _, dual := range []bool{false, true} {
		for n := 0; n <= 5; n++ {
			for _, lam := range Partitions(n) {
				qs := tableaux(lam, m)
				ps := qs
				if dual {
					ps = nil
					for _, u := range tableaux(lam.Conjugate(), m) {
						ps = append(ps, u.Transpose())
					}
				}
				for _, p := range ps {
					for _, q := range qs {
						top, bottom, err := InverseArrayRSK(p, q, dual)
						if err != nil {
							t.Fatalf("inverse of %v, %v: %v", p, q, err)
						}
						a := MatrixOf(top, bottom, m, m)
						t2, b2 := a.Array()
						if !slices.Equal(t2, top) || !slices.Equal(b2, bottom) {
							t.Fatalf("%v, %v: the array is not sorted", p, q)
						}
						var p2, q2 Tableau
						if dual {
							for _, row := range a {
								for _, v := range row {
									if v > 1 {
										t.Fatalf("%v, %v: not a 0-1 matrix", p, q)
									}
								}
							}
							p2, q2 = DualRSK(a)
						} else {
							p2, q2 = RSK(a)
						}
						if !p2.Equal(p) || !q2.Equal(q) {
							t.Fatalf("%v, %v: round trip gives %v, %v", p, q, p2, q2)
						}
					}
				}
			}
		}
	}
}

// TestRSKMatrices checks RSK and dual RSK on random matrices: the tableaux
// have the right kind, one shape and the right weights, the inverse gives the
// matrix back, and the transpose swaps P and Q. It also checks that a
// symmetric matrix gives P = Q, with as many odd columns as its trace.
func TestRSKMatrices(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	for trial := range 3000 {
		rows, cols := 1+rng.Intn(4), 1+rng.Intn(4)
		dual := trial%2 == 1
		a := make(Matrix, rows)
		for i := range a {
			a[i] = make([]int, cols)
			for j := range a[i] {
				if dual {
					a[i][j] = rng.Intn(2)
				} else {
					a[i][j] = rng.Intn(4)
				}
			}
		}
		var p, q Tableau
		if dual {
			p, q = DualRSK(a)
		} else {
			p, q = RSK(a)
		}
		okP := p.IsSemistandard()
		if dual {
			okP = p.IsDualSemistandard()
		}
		if !okP || !q.IsSemistandard() || !p.Shape().Equal(q.Shape()) {
			t.Fatalf("%v: P = %v, Q = %v", a, p, q)
		}
		rowSums, colSums := make([]int, rows), make([]int, cols)
		for i := range a {
			for j := range a[i] {
				rowSums[i] += a[i][j]
				colSums[j] += a[i][j]
			}
		}
		if !slices.Equal(trim(p.Weight()), trim(colSums)) || !slices.Equal(trim(q.Weight()), trim(rowSums)) {
			t.Fatalf("%v: weights %v, %v", a, p.Weight(), q.Weight())
		}
		top, bottom, err := InverseArrayRSK(p, q, dual)
		if err != nil {
			t.Fatal(err)
		}
		b := MatrixOf(top, bottom, rows, cols)
		if fmt.Sprint(b) != fmt.Sprint(a) {
			t.Fatalf("%v: inverse gives %v", a, b)
		}
		if !dual {
			pt, qt := RSK(a.Transpose())
			if !pt.Equal(q) || !qt.Equal(p) {
				t.Fatalf("%v: transpose gives %v, %v", a, pt, qt)
			}
			// the symmetric matrix a + a^T on a square
			s := make(Matrix, rows)
			trace := 0
			for i := range s {
				s[i] = make([]int, rows)
				for j := range s[i] {
					if i < len(a) && j < len(a[i]) {
						s[i][j] += a[i][j]
					}
					if j < len(a) && i < len(a[j]) {
						s[i][j] += a[j][i]
					}
				}
				trace += s[i][i]
			}
			ps, qs := RSK(s)
			if !ps.Equal(qs) || oddColumns(ps.Shape()) != trace {
				t.Fatalf("%v: P = %v, Q = %v, trace %d", s, ps, qs, trace)
			}
		}
	}
}

// TestBumping checks the row bumping lemma and its dual form for all
// semistandard tableaux with at most 5 cells and entries at most 4, and all
// letters x, y at most 5. It also checks that a reverse bump undoes an
// insertion.
func TestBumping(t *testing.T) {
	for n := 0; n <= 5; n++ {
		for _, lam := range Partitions(n) {
			for _, dual := range []bool{false, true} {
				var ts []Tableau
				if dual {
					for _, u := range tableaux(lam.Conjugate(), 4) {
						ts = append(ts, u.Transpose())
					}
				} else {
					ts = tableaux(lam, 4)
				}
				for _, t0 := range ts {
					for x := 1; x <= 5; x++ {
						t1, r1, c1 := insert(t0, x, dual)
						ok := t1.IsSemistandard()
						if dual {
							ok = t1.IsDualSemistandard()
						}
						if !ok {
							t.Fatalf("dual %v: %v <- %d = %v", dual, t0, x, t1)
						}
						back, z, err := reverseBump(t1, r1, dual)
						if err != nil || z != x || !back.Equal(t0) {
							t.Fatalf("%v <- %d: reverse bump gives %v, %d, %v", t0, x, back, z, err)
						}
						for y := 1; y <= 5; y++ {
							_, r2, c2 := insert(t1, y, dual)
							first := x <= y // part (a) of the lemma
							if dual {
								first = x < y
							}
							if first && !(c2 > c1 && r2 <= r1) {
								t.Fatalf("dual %v: %v, x = %d, y = %d", dual, t0, x, y)
							}
							if !first && !(r2 > r1 && c2 <= c1) {
								t.Fatalf("dual %v: %v, x = %d, y = %d", dual, t0, x, y)
							}
						}
					}
				}
			}
		}
	}
}

// TestGreene checks the flow against the search over all labelings for all
// words of length n ≤ 6 in the letters 1, 2, 3 and k = 1, 2, 3, and checks
// Greene's theorem for these words and for all permutations of 7 letters.
func TestGreene(t *testing.T) {
	check := func(w []int, brute bool) {
		p, _ := RS(w)
		lam := p.Shape()
		conj := lam.Conjugate()
		for k := 1; k <= 3; k++ {
			a, d := GreeneIncreasing(w, k), GreeneDecreasing(w, k)
			if a != sumParts(lam, k) || d != sumParts(conj, k) {
				t.Fatalf("%v, k = %d: a = %d, d = %d, shape %v", w, k, a, d, lam)
			}
			if brute {
				ab := greeneBrute(len(w), func(p, q int) bool { return w[p] <= w[q] }, k)
				db := greeneBrute(len(w), func(p, q int) bool { return w[p] > w[q] }, k)
				if ab != a || db != d {
					t.Fatalf("%v, k = %d: flow %d, %d, search %d, %d", w, k, a, d, ab, db)
				}
			}
		}
	}
	for n := 0; n <= 6; n++ {
		words(n, 3, func(w []int) { check(w, true) })
	}
	permutations(7, func(w []int) { check(w, false) })
}

// TestGreeneExample checks the word 2 4 7 9 5 1 3 6 8 of Section 6.7.
func TestGreeneExample(t *testing.T) {
	w := []int{2, 4, 7, 9, 5, 1, 3, 6, 8}
	p, q := RS(w)
	if !p.Shape().Equal(Partition{5, 3, 1}) {
		t.Fatalf("shape %v", p.Shape())
	}
	want := []int{5, 8, 9}
	for k := 1; k <= 3; k++ {
		if GreeneIncreasing(w, k) != want[k-1] {
			t.Fatalf("a_%d = %d", k, GreeneIncreasing(w, k))
		}
	}
	wantD := []int{3, 5, 7, 8, 9}
	for k := 1; k <= 5; k++ {
		if GreeneDecreasing(w, k) != wantD[k-1] {
			t.Fatalf("d_%d = %d", k, GreeneDecreasing(w, k))
		}
	}
	t.Logf("P = %v, Q = %v", p, q)
	// no longest increasing subsequence is part of a best pair
	if coverable(w) {
		t.Fatal("a best pair holds a longest increasing subsequence")
	}
}

// coverable reports whether some increasing subsequence of length a_1(w),
// with a longest increasing subsequence of the other letters, gives a_2(w).
func coverable(w []int) bool {
	n := len(w)
	a1, a2 := GreeneIncreasing(w, 1), GreeneIncreasing(w, 2)
	for s := 0; s < 1<<n; s++ {
		var in, out []int
		for i := range n {
			if s>>i&1 == 1 {
				in = append(in, w[i])
			} else {
				out = append(out, w[i])
			}
		}
		if len(in) == a1 && slices.IsSorted(in) && a1+LongestIncreasing(out) == a2 {
			return true
		}
	}
	return false
}

// TestGreenePairs checks that for n ≤ 5 each permutation has two disjoint
// increasing subsequences of total length a_2 of which one has length a_1,
// and that for n = 6 only 2 3 6 1 4 5 and 4 1 2 5 6 3 have none.
func TestGreenePairs(t *testing.T) {
	var found [][]int
	for n := 1; n <= 6; n++ {
		permutations(n, func(w []int) {
			if !coverable(w) {
				found = append(found, append([]int(nil), w...))
			}
		})
	}
	if fmt.Sprint(found) != "[[2 3 6 1 4 5] [4 1 2 5 6 3]]" {
		t.Fatalf("found %v", found)
	}
}

// TestKnuth checks, for all words of length n ≤ 6 in the letters 1, 2, 3 and
// all permutations of n ≤ 6 letters: the Knuth class of w, found by
// elementary moves, is the set of words with the insertion tableau P(w); it
// holds the reading word of P(w); it has f^λ elements; and a_k and d_k are
// the same on the class. It also checks P(w(T)) = T.
func TestKnuth(t *testing.T) {
	done := map[string]bool{} // the words of the classes found so far
	check := func(w []int) {
		if done[fmt.Sprint(w)] {
			return
		}
		p, _ := RS(w)
		start := append([]int(nil), w...)
		class := map[string]bool{fmt.Sprint(start): true}
		queue := [][]int{start}
		for len(queue) > 0 {
			v := queue[0]
			queue = queue[1:]
			for _, u := range KnuthNeighbors(v) {
				if !class[fmt.Sprint(u)] {
					class[fmt.Sprint(u)] = true
					queue = append(queue, u)
				}
				pu, _ := RS(u)
				if !pu.Equal(p) {
					t.Fatalf("%v ~ %v but P differs", v, u)
				}
				for k := 1; k <= 3; k++ {
					if GreeneIncreasing(u, k) != GreeneIncreasing(v, k) || GreeneDecreasing(u, k) != GreeneDecreasing(v, k) {
						t.Fatalf("%v ~ %v: Greene numbers differ", v, u)
					}
				}
			}
		}
		rw := p.ReadingWord()
		pr, _ := RS(rw)
		if !class[fmt.Sprint(rw)] || !pr.Equal(p) {
			t.Fatalf("%v: reading word %v", w, rw)
		}
		if int64(len(class)) != NumSYT(p.Shape()).Int64() {
			t.Fatalf("%v: class has %d words", w, len(class))
		}
		for u := range class {
			done[u] = true
		}
	}
	for n := 0; n <= 6; n++ {
		words(n, 3, check)
		permutations(n, check)
	}
}

// TestStandardize checks, for 2000 random words, that the standardized word
// makes its insertions in the same cells, and that its insertion tableau has
// the same cells for each letter. It also checks that the bottom line of the
// array of the transpose standardizes to the inverse permutation.
func TestStandardize(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for range 2000 {
		n := rng.Intn(10)
		w := make([]int, n)
		for i := range w {
			w[i] = 1 + rng.Intn(4)
		}
		s := Standardize(w)
		p, q := RS(w)
		ps, qs := RS(s)
		if !q.Equal(qs) {
			t.Fatalf("%v: Q(w) = %v, Q(std w) = %v", w, q, qs)
		}
		// replace each letter of P(std w) by the letter of w that it numbers
		letter := make([]int, n+1)
		for i, v := range s {
			letter[v] = w[i]
		}
		d := ps.Copy()
		for _, row := range d {
			for j := range row {
				row[j] = letter[row[j]]
			}
		}
		if !d.Equal(p) {
			t.Fatalf("%v: P(w) = %v, destandardized P = %v", w, p, d)
		}
		a := make(Matrix, 3)
		for i := range a {
			a[i] = make([]int, 3)
			for j := range a[i] {
				a[i][j] = rng.Intn(3)
			}
		}
		_, bottom := a.Array()
		_, bt := a.Transpose().Array()
		if !slices.Equal(Standardize(bt), Inverse(Standardize(bottom))) {
			t.Fatalf("%v: standardization of the transpose", a)
		}
	}
}

// involutions calls f on each involution of 1, ..., n.
func involutions(n int, f func(w []int)) {
	w := make([]int, n+1)
	var rec func()
	rec = func() {
		i := 1
		for i <= n && w[i] != 0 {
			i++
		}
		if i > n {
			f(w[1:])
			return
		}
		w[i] = i
		rec()
		for j := i + 1; j <= n; j++ {
			if w[j] == 0 {
				w[i], w[j] = j, i
				rec()
				w[j] = 0
			}
		}
		w[i] = 0
	}
	rec()
}

// TestInvolutions checks, for n ≤ 9, that an involution has P = Q, that its
// fixed points are the odd columns of the shape, and that the involutions are
// as many as the standard tableaux.
func TestInvolutions(t *testing.T) {
	for n := 0; n <= 9; n++ {
		count := 0
		involutions(n, func(w []int) {
			count++
			p, q := RS(w)
			fixed := 0
			for i, v := range w {
				if v == i+1 {
					fixed++
				}
			}
			if !p.Equal(q) || oddColumns(p.Shape()) != fixed {
				t.Fatalf("%v: P = %v, Q = %v", w, p, q)
			}
		})
		syt := int64(0)
		for _, lam := range Partitions(n) {
			syt += NumSYT(lam).Int64()
		}
		if int64(count) != syt {
			t.Fatalf("n = %d: %d involutions, %d tableaux", n, count, syt)
		}
	}
}

// TestGessel checks u_k(n) from the determinant against the sum over shapes
// and against a count of permutations, for k ≤ 4 and n ≤ 8; u_2(n) against
// the Catalan numbers for n ≤ 15; and u_3(n) against the sum over shapes for
// n ≤ 15.
func TestGessel(t *testing.T) {
	count := make([][]int64, 5)
	for k := range count {
		count[k] = make([]int64, 9)
	}
	for n := 0; n <= 8; n++ {
		permutations(n, func(w []int) {
			l := LongestIncreasing(w)
			for k := 1; k <= 4; k++ {
				if l <= k {
					count[k][n]++
				}
			}
		})
	}
	for k := 1; k <= 4; k++ {
		det := UByDeterminant(k, 8)
		for n := 0; n <= 8; n++ {
			if det[n].Int64() != count[k][n] || UByShapes(k, n).Int64() != count[k][n] {
				t.Fatalf("k = %d, n = %d: %v, %v, %d", k, n, det[n], UByShapes(k, n), count[k][n])
			}
		}
	}
	u2 := UByDeterminant(2, 15)
	for n := 0; n <= 15; n++ {
		c := new(big.Int).Binomial(int64(2*n), int64(n))
		c.Quo(c, big.NewInt(int64(n+1)))
		if u2[n].Cmp(c) != 0 {
			t.Fatalf("u_2(%d) = %v", n, u2[n])
		}
	}
	u3 := UByDeterminant(3, 15)
	for n := 0; n <= 15; n++ {
		if u3[n].Cmp(UByShapes(3, n)) != 0 {
			t.Fatalf("u_3(%d) = %v", n, u3[n])
		}
	}
	t.Logf("u_3 = %v", u3)
}

// TestMajor checks, for n ≤ 7, that the major index of w is the major index
// of Q(w) and that the sum of q^maj(w) is [n]_q!.
func TestMajor(t *testing.T) {
	maj := func(d []int) int {
		s := 0
		for _, v := range d {
			s += v
		}
		return s
	}
	for n := 0; n <= 7; n++ {
		dist := make([]int64, n*(n-1)/2+1)
		permutations(n, func(w []int) {
			_, q := RS(w)
			m := maj(WordDescents(w))
			if m != maj(q.Descents()) {
				t.Fatalf("%v: maj differs", w)
			}
			dist[m]++
		})
		f := []int64{1}
		for i := 1; i <= n; i++ { // multiply by 1 + q + ... + q^(i-1)
			g := make([]int64, len(f)+i-1)
			for a, c := range f {
				for b := range i {
					g[a+b] += c
				}
			}
			f = g
		}
		if !slices.Equal(f, dist) {
			t.Fatalf("n = %d: %v, %v", n, dist, f)
		}
	}
}

// TestDescentPairs checks, for n ≤ 6 and all sets D, E, that the number of
// permutations w with Des w = D and Des w^-1 = E is the sum over λ of the
// number of standard tableaux of shape λ with descent set D times the number
// with descent set E.
func TestDescentPairs(t *testing.T) {
	for n := 0; n <= 6; n++ {
		count := map[string]int{}
		permutations(n, func(w []int) {
			count[fmt.Sprint(WordDescents(w), WordDescents(Inverse(w)))]++
		})
		inner := map[string]int{}
		for _, lam := range Partitions(n) {
			byDes := map[string]int{}
			var sets [][]int
			for _, u := range standardTableaux(lam) {
				k := fmt.Sprint(u.Descents())
				if byDes[k] == 0 {
					sets = append(sets, u.Descents())
				}
				byDes[k]++
			}
			for _, d := range sets {
				for _, e := range sets {
					inner[fmt.Sprint(d, e)] += byDes[fmt.Sprint(d)] * byDes[fmt.Sprint(e)]
				}
			}
		}
		if fmt.Sprint(count) != fmt.Sprint(inner) {
			t.Fatalf("n = %d: %v, %v", n, count, inner)
		}
	}
}

// TestMeanLongest checks that the exact mean of L_n is at least √n for
// n ≤ 30, that it agrees with a count of permutations for n ≤ 8, and that
// P(L_n ≥ k) ≤ C(n, k)/k! ≤ n^k/(k!)^2 for n ≤ 20.
func TestMeanLongest(t *testing.T) {
	for n := 1; n <= 30; n++ {
		m, _ := MeanLongest(n).Float64()
		if m < math.Sqrt(float64(n)) {
			t.Fatalf("n = %d: mean %v", n, m)
		}
	}
	for n := 1; n <= 8; n++ {
		s := int64(0)
		permutations(n, func(w []int) { s += int64(LongestIncreasing(w)) })
		fact := new(big.Int).MulRange(1, int64(n))
		if new(big.Rat).SetFrac(big.NewInt(s), fact).Cmp(MeanLongest(n)) != 0 {
			t.Fatalf("n = %d: mean differs", n)
		}
	}
	for n := 1; n <= 20; n++ {
		fact := new(big.Int).MulRange(1, int64(n))
		for k := 1; k <= n; k++ {
			tail := new(big.Int)
			for _, lam := range Partitions(n) {
				if lam[0] >= k {
					f := NumSYT(lam)
					tail.Add(tail, f.Mul(f, f))
				}
			}
			prob := new(big.Rat).SetFrac(tail, fact)
			kf := new(big.Int).MulRange(1, int64(k))
			mean := new(big.Rat).SetFrac(new(big.Int).Binomial(int64(n), int64(k)), kf)
			nk := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(k)), nil)
			bound := new(big.Rat).SetFrac(nk, new(big.Int).Mul(kf, kf))
			if prob.Cmp(mean) > 0 || mean.Cmp(bound) > 0 {
				t.Fatalf("n = %d, k = %d", n, k)
			}
		}
	}
}

// TestExampleData logs the data of the worked examples and exercises. Run it
// with -v to see them.
func TestExampleData(t *testing.T) {
	for _, w := range [][]int{{3, 1, 4, 1, 5, 9, 2, 6}, {2, 5, 3, 1, 4}, {1, 1, 2, 2, 1}} {
		p, q := Tableau{}, Tableau{}
		for k, x := range w {
			var r int
			p, r, _ = Insert(p, x)
			if r == len(q) {
				q = append(q, nil)
			}
			q[r] = append(q[r], k+1)
			t.Logf("%v: after %d: P = %v, Q = %v", w, x, p, q)
		}
	}
	permutations(3, func(w []int) {
		p, q := RS(w)
		t.Logf("S3: %v -> P = %v, Q = %v", w, p, q)
	})
	for _, a := range []Matrix{{{1, 2}, {1, 0}}, {{1, 0, 1}, {1, 1, 0}, {0, 1, 1}}} {
		top, bottom := a.Array()
		p, q := RSK(a)
		t.Logf("%v: array %v / %v, RSK P = %v, Q = %v", a, top, bottom, p, q)
		p, q = RSK(a.Transpose())
		t.Logf("%v transpose: RSK P = %v, Q = %v", a, p, q)
	}
	a := Matrix{{1, 0, 1}, {1, 1, 0}, {0, 1, 1}}
	top, bottom := a.Array()
	p, q := Tableau{}, Tableau{}
	for k := range bottom {
		var r int
		p, r, _ = DualInsert(p, bottom[k])
		if r == len(q) {
			q = append(q, nil)
		}
		q[r] = append(q[r], top[k])
		t.Logf("dual: insert %d (top %d): P = %v, Q = %v", bottom[k], top[k], p, q)
	}
	g := GrowthByRules([]int{2, 4, 1, 3})
	for i := range g {
		t.Logf("growth 2413 row %d: %v", i, g[i])
	}
	p, q = RS([]int{2, 4, 1, 3})
	t.Logf("2413: P = %v, Q = %v", p, q)
	for n := 1; n <= 12; n++ {
		m, _ := MeanLongest(n).Float64()
		t.Logf("E L_%d = %v = %.6f", n, MeanLongest(n), m)
	}
}

// TestSymmetricTrace checks, for 3000 random symmetric matrices of size at
// most 4 × 4 with entries at most 3, that P = Q and that the number of
// columns of odd length of the shape is the trace.
func TestSymmetricTrace(t *testing.T) {
	rng := rand.New(rand.NewSource(66))
	for range 3000 {
		n := 1 + rng.Intn(4)
		a := make(Matrix, n)
		for i := range a {
			a[i] = make([]int, n)
		}
		trace := 0
		for i := range n {
			for j := i; j < n; j++ {
				v := rng.Intn(4)
				a[i][j], a[j][i] = v, v
			}
			trace += a[i][i]
		}
		p, q := RSK(a)
		if !p.Equal(q) || oddColumns(p.Shape()) != trace {
			t.Fatalf("%v: P = %v, Q = %v", a, p, q)
		}
	}
}

// columnWord reads the columns of t from left to right, each from the
// bottom to the top.
func columnWord(t Tableau) []int {
	var w []int
	for c := range t[0] {
		for r := len(t) - 1; r >= 0; r-- {
			if c < len(t[r]) {
				w = append(w, t[r][c])
			}
		}
	}
	return w
}

// TestColumnWord checks P(col(T)) = T for the insertion tableaux T of 3000
// random words of length at most 12 in the letters 1, ..., 5.
func TestColumnWord(t *testing.T) {
	rng := rand.New(rand.NewSource(67))
	for range 3000 {
		w := make([]int, 1+rng.Intn(12))
		for i := range w {
			w[i] = 1 + rng.Intn(5)
		}
		p, _ := RS(w)
		if q, _ := RS(columnWord(p)); !q.Equal(p) {
			t.Fatalf("%v: P = %v, P(col) = %v", w, p, q)
		}
	}
	if fmt.Sprint(columnWord(Tableau{{1, 2}, {3, 4}})) != "[3 1 4 2]" {
		t.Fatal("col(12|34)")
	}
}
