package identities

import (
	"math/big"
	"math/rand/v2"
	"strings"
	"testing"
)

func randMat(r *rand.Rand, n int) Mat {
	m := Zero(n)
	for i := range m.A {
		m.A[i] = r.Int64N(11) - 5
	}
	return m
}

func eq(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// TestWagner checks the identity of Section 8.1 on 1000 random pairs: c = [a, b] has trace 0 and c^2 = -det(c) I,
// so [c^2, z] = 0 for every z. For 3 x 3 matrices the same polynomial is not an identity, and the test finds a
// triple where it is not zero.
func TestWagner(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 2026))
	for trial := 0; trial < 1000; trial++ {
		a, b, z := randMat(r, 2), randMat(r, 2), randMat(r, 2)
		c := Commutator(a, b)
		det := c.At(1, 1)*c.At(2, 2) - c.At(1, 2)*c.At(2, 1)
		if c.Trace() != 0 || !c.Mul(c).Equal(Identity(2).Scale(-det)) {
			t.Fatalf("trial %d: c = %v, c^2 = %v", trial, c, c.Mul(c))
		}
		if !Commutator(c.Mul(c), z).IsZero() {
			t.Fatalf("trial %d: [c^2, z] != 0", trial)
		}
	}
	found := false
	for trial := 0; trial < 100 && !found; trial++ {
		a, b, z := randMat(r, 3), randMat(r, 3), randMat(r, 3)
		c := Commutator(a, b)
		found = !Commutator(c.Mul(c), z).IsZero()
	}
	if !found {
		t.Fatal("[[a, b]^2, z] vanished on 100 random triples of 3 x 3 matrices")
	}
}

// TestOpeningExample checks the matrices of the opening: a = [[1,2],[3,4]], b = [[0,1],[1,0]] give
// c = [[-1,-3],[3,1]] and c^2 = -8 I.
func TestOpeningExample(t *testing.T) {
	a := FromRows([][]int64{{1, 2}, {3, 4}})
	b := FromRows([][]int64{{0, 1}, {1, 0}})
	c := Commutator(a, b)
	if !c.Equal(FromRows([][]int64{{-1, -3}, {3, 1}})) {
		t.Fatalf("c = %v", c)
	}
	if !c.Mul(c).Equal(Identity(2).Scale(-8)) {
		t.Fatalf("c^2 = %v", c.Mul(c))
	}
}

// TestFourOrders checks the worked example: at e_11, e_12, e_21, e_22 exactly four orders of the product are not
// zero, with the signs -, +, +, -, and s_4 is zero there. The same four products with all signs + give 2I, so the
// signs matter (a negative control).
func TestFourOrders(t *testing.T) {
	xs := Units(2) // e_11, e_12, e_21, e_22
	orders, signs := NonzeroOrders(2, xs)
	want := [][]int{{0, 1, 3, 2}, {1, 3, 2, 0}, {2, 0, 1, 3}, {3, 2, 0, 1}}
	wantSigns := []int64{-1, 1, 1, -1}
	wantVal := []Mat{Unit(2, 1, 1), Unit(2, 1, 1), Unit(2, 2, 2), Unit(2, 2, 2)}
	if len(orders) != 4 {
		t.Fatalf("orders %v", orders)
	}
	for k := range want {
		if !eq(orders[k], want[k]) || signs[k] != wantSigns[k] || !Product(2, xs, orders[k]).Equal(wantVal[k]) {
			t.Fatalf("order %d: got %v sign %d", k, orders[k], signs[k])
		}
	}
	if !Standard(2, xs).IsZero() {
		t.Fatal("s_4 at the units is not zero")
	}
	plus := Eval(2, xs, func([]int) int64 { return 1 })
	if !plus.Equal(Identity(2).Scale(2)) {
		t.Fatalf("the sum with all signs + is %v, want 2I", plus)
	}
}

// tuples calls f on every m-tuple of elements of us, with repetitions.
func tuples(us []Mat, m int, f func([]Mat) bool) bool {
	xs := make([]Mat, m)
	var rec func(k int) bool
	rec = func(k int) bool {
		if k == m {
			return f(xs)
		}
		for _, u := range us {
			xs[k] = u
			if !rec(k + 1) {
				return false
			}
		}
		return true
	}
	return rec(0)
}

// TestAmitsurLevitzkiUnits checks s_4 on all 256 four-tuples of units of M_2, s_6 on all 84 sets of six different
// units of M_3, and s_2 on M_1. Because s_m is multilinear and alternating, these cases give the theorem for these
// sizes over Z. It also checks that s_4 is not zero at some four-tuple of units of M_3 (so s_(2n) for n = 2 is not an
// identity of M_3).
func TestAmitsurLevitzkiUnits(t *testing.T) {
	if !tuples(Units(2), 4, func(xs []Mat) bool { return Standard(2, xs).IsZero() }) {
		t.Fatal("s_4 is not zero on some units of M_2")
	}
	if !tuples(Units(1), 2, func(xs []Mat) bool { return Standard(1, xs).IsZero() }) {
		t.Fatal("s_2 is not zero on M_1")
	}
	us := Units(3)
	count := 0
	var rec func(start int, xs []Mat)
	rec = func(start int, xs []Mat) {
		if len(xs) == 6 {
			count++
			if !Standard(3, xs).IsZero() {
				t.Fatalf("s_6 is not zero at %v", xs)
			}
			return
		}
		for i := start; i < len(us); i++ {
			rec(i+1, append(xs, us[i]))
		}
	}
	rec(0, nil)
	if count != 84 {
		t.Fatalf("%d sets of six units, want 84", count)
	}
	if tuples(us, 4, func(xs []Mat) bool { return Standard(3, xs).IsZero() }) {
		t.Fatal("s_4 vanished on all units of M_3")
	}
}

// TestAmitsurLevitzkiRandom checks s_4 on 200 random 4-tuples of 2 x 2 integer matrices.
func TestAmitsurLevitzkiRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 2026))
	for trial := 0; trial < 200; trial++ {
		xs := []Mat{randMat(r, 2), randMat(r, 2), randMat(r, 2), randMat(r, 2)}
		if !Standard(2, xs).IsZero() {
			t.Fatalf("trial %d: s_4 = %v", trial, Standard(2, xs))
		}
	}
}

// TestStaircase checks, for n = 1, ..., 4, that the product of the staircase units is nonzero only in the identity
// order, and that s_(2n-1) at the staircase is e_1n. For n = 2 this gives s_3(e_11, e_12, e_22) = e_12. It also
// checks that every shorter prefix y_1, ..., y_m has only the identity order, with product e_(1, s_m).
func TestStaircase(t *testing.T) {
	for n := 1; n <= 4; n++ {
		ys := Staircase(n)
		if len(ys) != 2*n-1 {
			t.Fatalf("n = %d: %d units", n, len(ys))
		}
		for m := 1; m <= len(ys); m++ {
			orders, _ := NonzeroOrders(n, ys[:m])
			if len(orders) != 1 || !eq(orders[0], Perms(m)[0]) {
				t.Fatalf("n = %d, m = %d: nonzero orders %v", n, m, orders)
			}
			if !Product(n, ys[:m], orders[0]).Equal(Unit(n, 1, m/2+1)) {
				t.Fatalf("n = %d, m = %d: product %v", n, m, Product(n, ys[:m], orders[0]))
			}
		}
		if !Standard(n, ys).Equal(Unit(n, 1, n)) {
			t.Fatalf("n = %d: s_(2n-1) = %v", n, Standard(n, ys))
		}
	}
	// a negative control: with e_21 in place of e_12 exactly one order survives, the reversed one, e_22 e_21 e_11 = e_21
	bad := []Mat{Unit(2, 1, 1), Unit(2, 2, 1), Unit(2, 2, 2)}
	if orders, _ := NonzeroOrders(2, bad); len(orders) == 1 && eq(orders[0], []int{0, 1, 2}) {
		t.Fatal("the control e_11, e_21, e_22 was not told apart")
	}
}

func ratVec(v []*big.Rat) []int64 {
	out := make([]int64, len(v))
	for i, c := range v {
		if !c.IsInt() {
			return nil
		}
		out[i] = c.Num().Int64()
	}
	return out
}

// TestMultilinearM2 computes the multilinear identities of M_2(Q): none of degree 1, 2 or 3, and in degree 4 a space
// of dimension 1. The test checks that this space is spanned by s_4, so the coefficient vector is +-(sign of tau).
func TestMultilinearM2(t *testing.T) {
	for m := 1; m <= 3; m++ {
		if b := MultilinearIdentities(2, m); len(b) != 0 {
			t.Fatalf("degree %d: dimension %d, want 0", m, len(b))
		}
	}
	b := MultilinearIdentities(2, 4)
	if len(b) != 1 {
		t.Fatalf("degree 4: dimension %d, want 1", len(b))
	}
	v := ratVec(b[0])
	if v == nil {
		t.Fatalf("basis vector %v is not integral", b[0])
	}
	perms := Perms(4)
	f := v[0] // the coefficient of the identity order
	for k, tau := range perms {
		if v[k] != f*Sign(tau) {
			t.Fatalf("coefficient of %v is %d, want %d", tau, v[k], f*Sign(tau))
		}
	}
}

// TestMultilinearSmall checks the edge cases: M_1 = Q has the multilinear identities of degree 2 spanned by
// x_1 x_2 - x_2 x_1, and none of degree 1.
func TestMultilinearSmall(t *testing.T) {
	if b := MultilinearIdentities(1, 1); len(b) != 0 {
		t.Fatalf("degree 1 on M_1: dimension %d", len(b))
	}
	b := MultilinearIdentities(1, 2)
	if len(b) != 1 {
		t.Fatalf("degree 2 on M_1: dimension %d, want 1", len(b))
	}
	v := ratVec(b[0])
	if v == nil || v[0] != -v[1] || v[0] == 0 {
		t.Fatalf("degree 2 on M_1: %v", b[0])
	}
}

// TestZeroAlgebra: on M_0, the zero algebra, every polynomial vanishes, even s_1.
func TestZeroAlgebra(t *testing.T) {
	if !Standard(0, []Mat{Zero(0)}).IsZero() || !Identity(0).IsZero() {
		t.Fatal("M_0 is not the zero algebra")
	}
}

// TestWeyl checks the elements u_i = p_i(E) x of A_1(Q), with p_i(d+1-i) = 1 and p_i(t) = 0 for the other t in
// {1, ..., d}, for d = 1, ..., 5: on 1 only the identity order of u_1 ... u_d is not zero, and it gives x^d. With the
// wrong points p_i(i) = 1 (a negative control) the one order that survives is the reversed one.
func TestWeyl(t *testing.T) {
	for d := 1; d <= 5; d++ {
		orders, coefs := WeylSurvivors(d, func(i int) int { return d + 1 - i })
		if len(orders) != 1 || !eq(orders[0], Perms(d)[0]) || coefs[0].Cmp(big.NewRat(1, 1)) != 0 {
			t.Fatalf("d = %d: survivors %v, coefficients %v", d, orders, coefs)
		}
		orders, _ = WeylSurvivors(d, func(i int) int { return i })
		rev := make([]int, d)
		for i := range rev {
			rev[i] = d - 1 - i
		}
		if len(orders) != 1 || !eq(orders[0], rev) {
			t.Fatalf("d = %d, control: survivors %v", d, orders)
		}
	}
}

// TestWeylRelation checks that the matrices of x and d/dx satisfy d x - x d = 1 on the polynomials of degree less
// than the cut.
func TestWeylRelation(t *testing.T) {
	deg := 6
	x, dd := mulX(deg), diff(deg)
	a, b := dd.mul(x), x.mul(dd)
	for i := 0; i < deg; i++ { // columns 0, ..., deg-1: the cut at x^deg does not matter
		for j := 0; j <= deg; j++ {
			want := int64(0)
			if i == j {
				want = 1
			}
			got := new(big.Rat).Sub(a[j][i], b[j][i])
			if got.Cmp(big.NewRat(want, 1)) != 0 {
				t.Fatalf("entry (%d, %d) is %v", j, i, got)
			}
		}
	}
}

// TestDivisibleExample checks the word cbbaab = cb.ba.ab of Section 8.6: it is 3-divisible, and exactly five other
// orders exist, all smaller. The controls ab.ab and ab.ba are not 2-divisible.
func TestDivisibleExample(t *testing.T) {
	blocks := []string{"cb", "ba", "ab"}
	if !Divisible(blocks) {
		t.Fatal("cb.ba.ab is not 3-divisible")
	}
	others := map[string]bool{}
	for _, tau := range Perms(3)[1:] {
		var s strings.Builder
		for _, i := range tau {
			s.WriteString(blocks[i])
		}
		others[s.String()] = true
	}
	if len(others) != 5 {
		t.Fatalf("%d other orders", len(others))
	}
	if Divisible([]string{"ab", "ab"}) || Divisible([]string{"ab", "ba"}) || Divisible([]string{"b", ""}) {
		t.Fatal("a control was called divisible")
	}
	if !DegLexLess("cc", "aaa") || DegLexLess("ba", "ab") {
		t.Fatal("DegLexLess")
	}
}

// TestChainRandom checks the step of the proof of Shirshov's theorem on 1000 random words of length 40 over a, b, c:
// whenever d distinct factors of length d-1 occur in decreasing order without overlap, the blocks are d-divisible
// and their product is a factor of the word. The test also checks that the case occurs often, so it is not empty.
func TestChainRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 2026))
	found := map[int]int{}
	for trial := 0; trial < 1000; trial++ {
		b := make([]byte, 40)
		for i := range b {
			b[i] = "abc"[r.IntN(3)]
		}
		w := string(b)
		for d := 2; d <= 4; d++ {
			blocks, start, ok := Chain(w, d)
			if !ok {
				continue
			}
			found[d]++
			joined := strings.Join(blocks, "")
			if !strings.HasPrefix(w[start:], joined) {
				t.Fatalf("%s, d = %d: %v is not a factor at %d", w, d, blocks, start)
			}
			if !Divisible(blocks) {
				t.Fatalf("%s, d = %d: %v is not d-divisible", w, d, blocks)
			}
		}
	}
	for d := 2; d <= 4; d++ {
		if found[d] < 100 {
			t.Fatalf("d = %d: only %d words had a chain", d, found[d])
		}
	}
}

// TestPeriodic checks the other case of the proof: a word u u u ... with |u| = p has at most p factors of each
// length, so it has no chain for d = p + 1, and its smallest period divides p.
// The Fibonacci word, which is not periodic, has j + 1 factors of length j and chains for d up to 6.
func TestPeriodic(t *testing.T) {
	r := rand.New(rand.NewPCG(13, 2026))
	for trial := 0; trial < 300; trial++ {
		p := 1 + r.IntN(5)
		b := make([]byte, p)
		for i := range b {
			b[i] = "abc"[r.IntN(3)]
		}
		u := string(b)
		w := Periodic(u, 200)
		for j := 0; j <= 10; j++ {
			if c := Complexity(w, j); c > p {
				t.Fatalf("u = %s: %d factors of length %d", u, c, j)
			}
		}
		if _, _, ok := Chain(w, p+1); ok {
			t.Fatalf("u = %s: a chain for d = %d", u, p+1)
		}
		if q := SmallestPeriod(w); p%q != 0 {
			t.Fatalf("u = %s: smallest period %d", u, q)
		}
	}
	f := Fibonacci(3000)
	if !strings.HasPrefix(f, "babbababbabba") {
		t.Fatalf("Fibonacci prefix %s", f[:13])
	}
	for j := 0; j <= 12; j++ {
		if c := Complexity(f, j); c != j+1 {
			t.Fatalf("Fibonacci: %d factors of length %d", c, j)
		}
	}
	for d := 2; d <= 6; d++ {
		if _, _, ok := Chain(f, d); !ok {
			t.Fatalf("Fibonacci: no chain for d = %d", d)
		}
	}
	// a b b b ...: 2 factors of each length >= 1, eventually periodic, but not periodic from the start
	w := "a" + strings.Repeat("b", 50)
	if Complexity(w, 5) != 2 || SmallestPeriod(w) == 1 {
		t.Fatal("the word a b b b ...")
	}
	// one letter: one factor of each length and no chain
	if Complexity(strings.Repeat("a", 30), 4) != 1 {
		t.Fatal("one letter")
	}
	if _, _, ok := Chain(strings.Repeat("a", 30), 2); ok {
		t.Fatal("one letter: a chain")
	}
	if _, _, ok := Chain("abc", 1); ok {
		t.Fatal("d = 1: a chain")
	}
	if blocks, _, ok := Chain("ba", 2); !ok || blocks[0] != "b" || blocks[1] != "a" {
		t.Fatal("ba")
	}
	if _, _, ok := Chain("ab", 2); ok {
		t.Fatal("ab: a chain")
	}
}

// TestFibonacciWindow computes the numbers of the Fibonacci example in the section on Shirshov's theorem. In the
// first 5000 letters every factor of length 6 contains bb, and 6 is the least such length. The proof gives the bound
// 2|f_5| = 16, since bb is a factor of f_4 = babba. In the first 26 letters, bb starts at the letters 3, 8, 11, 16,
// 21 and 24.
func TestFibonacciWindow(t *testing.T) {
	f := Fibonacci(5000)
	if got := f[:26]; got != "babbababbabbababbababbabba" {
		t.Fatalf("prefix %s", got)
	}
	l := Window(f, "bb")
	if l != 6 {
		t.Fatalf("window for bb: %d, want 6", l)
	}
	f4, f5 := Fibonacci(5), Fibonacci(8)
	if f4 != "babba" || !strings.Contains(f4, "bb") || f5 != "babbabab" || l > 2*len(f5) {
		t.Fatal("the bound 2|f_5| = 16")
	}
	var starts []int
	for i := 0; i+2 <= 26; i++ {
		if f[i:i+2] == "bb" {
			starts = append(starts, i+1)
		}
	}
	want := []int{3, 8, 11, 16, 21, 24}
	if len(starts) != len(want) {
		t.Fatalf("starts %v", starts)
	}
	for i := range want {
		if starts[i] != want[i] {
			t.Fatalf("starts %v", starts)
		}
	}
	if Window("aaaa", "b") != -1 {
		t.Fatal("a word without the factor")
	}
}
