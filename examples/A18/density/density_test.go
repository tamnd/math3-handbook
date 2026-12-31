package density

import (
	"math/big"
	"math/rand/v2"
	"strings"
	"testing"
)

func randRat(r *rand.Rand) *big.Rat {
	return big.NewRat(r.Int64N(21)-10, r.Int64N(5)+1)
}

func randPoly(r *rand.Rand, deg int) Poly {
	f := make(Poly, deg+1)
	for i := range f {
		f[i] = randRat(r)
	}
	return trim(f)
}

// TestPrescribeRandom checks 100 random value lists over Q: the element Prescribe(g) sends x^j to g_j.
func TestPrescribeRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 2026))
	for trial := 0; trial < 100; trial++ {
		m := r.IntN(5)
		g := make([]Poly, m+1)
		for j := range g {
			g[j] = randPoly(r, r.IntN(5))
		}
		a := Prescribe(g)
		if a.Order() > m {
			t.Fatalf("trial %d: order %d > %d", trial, a.Order(), m)
		}
		for j := range g {
			if got := a.Apply(XPow(j)); !Equal(got, g[j]) {
				t.Fatalf("trial %d: a(x^%d) = %v, want %v", trial, j, got, g[j])
			}
		}
	}
}

// TestLeastOrderIsUnique: an element b of order at most m is determined by b(1), ..., b(x^m), so Prescribe gives b back.
func TestLeastOrderIsUnique(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 2026))
	for trial := 0; trial < 100; trial++ {
		m := r.IntN(5)
		b := make(Op, m+1)
		for i := range b {
			b[i] = randPoly(r, r.IntN(4))
		}
		g := make([]Poly, m+1)
		for j := range g {
			g[j] = b.Apply(XPow(j))
		}
		a := Prescribe(g)
		for i := range b {
			if !Equal(a[i], b[i]) {
				t.Fatalf("trial %d: coefficient %d is %v, want %v", trial, i, a[i], b[i])
			}
		}
	}
}

func opString(a Op) string {
	var parts []string
	for i, p := range a {
		parts = append(parts, "("+p.String()+")d^"+string(rune('0'+i)))
	}
	return strings.Join(parts, " + ")
}

func wantOp(t *testing.T, name string, a Op, want Op) {
	t.Helper()
	for i := range max(len(a), len(want)) {
		var x, y Poly
		if i < len(a) {
			x = a[i]
		}
		if i < len(want) {
			y = want[i]
		}
		if !Equal(x, y) {
			t.Fatalf("%s: got %s, want %s", name, opString(a), opString(want))
		}
	}
}

// TestWorkedExample is the example of Section 5.1: 1 -> x, x -> 1, x^2 -> 0 gives x + (1 - x^2) d + (x^3/2 - x) d^2.
func TestWorkedExample(t *testing.T) {
	a := Prescribe([]Poly{P(0, 1), P(1), P()})
	want := Op{P(0, 1), P(1, 0, -1), Add(Mono(big.NewRat(1, 2), 3), P(0, -1))}
	wantOp(t, "worked example", a, want)
	t.Logf("worked example: %s", opString(a))
	// the first order case a = g_0 + (g_1 - x g_0) d
	b := Prescribe([]Poly{P(3, 1), P(0, 0, 2)})
	wantOp(t, "order one", b, Op{P(3, 1), Add(P(0, 0, 2), Scale(big.NewRat(-1, 1), Mul(P(0, 1), P(3, 1))))})
}

// TestComputeExercise checks the three lists of the computing exercise.
func TestComputeExercise(t *testing.T) {
	var g1 []Poly
	for j := 0; j <= 4; j++ {
		g1 = append(g1, Add(XPow(j), Mono(big.NewRat(int64(j), 1), max(j-1, 0))))
	}
	wantOp(t, "list 1", Prescribe(g1), Op{P(1), P(1)})

	g2 := []Poly{P(), P(), P(2), P(0, 6), P(0, 0, 12)}
	wantOp(t, "list 2", Prescribe(g2), Op{P(), P(), P(1)})

	g3 := []Poly{P(1), P(0, 1), P(0, 0, 1), P(0, 0, 0, 1), P(1, 0, 0, 0, 1)}
	wantOp(t, "list 3", Prescribe(g3), Op{P(1), P(), P(), P(), Mono(big.NewRat(1, 24), 0)})
}

func checkField(t *testing.T, F Ring) {
	t.Helper()
	n := F.Size()
	for a := 0; a < n; a++ {
		if a != 0 {
			inv := false
			for b := 0; b < n; b++ {
				if F.Mul(a, b) == F.One() {
					inv = true
				}
			}
			if !inv {
				t.Fatalf("%s: %d has no inverse", F.Name(), a)
			}
		}
		for b := 0; b < n; b++ {
			if F.Mul(a, b) != F.Mul(b, a) {
				t.Fatalf("%s: not commutative", F.Name())
			}
			for c := 0; c < n; c++ {
				if F.Mul(F.Mul(a, b), c) != F.Mul(a, F.Mul(b, c)) {
					t.Fatalf("%s: not associative at %d %d %d", F.Name(), a, b, c)
				}
				if F.Mul(a, F.Add(b, c)) != F.Add(F.Mul(a, b), F.Mul(a, c)) {
					t.Fatalf("%s: not distributive", F.Name())
				}
			}
		}
	}
}

// TestFields checks that GF(q) is a field for each q in the list.
func TestFields(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 11, 13, 16} {
		checkField(t, GF(q))
	}
}

// TestRingAxioms checks associativity and distributivity of the blocks that are not fields.
func TestRingAxioms(t *testing.T) {
	for _, R := range []Ring{Zmod(4), Zmod(8), Zmod(9), Zmod(16), Truncated(2), Truncated(3), Truncated(4), M2F2(), T2F2()} {
		n := R.Size()
		for a := 0; a < n; a++ {
			if R.Mul(a, R.One()) != a || R.Mul(R.One(), a) != a {
				t.Fatalf("%s: 1 is not a unit element", R.Name())
			}
			for b := 0; b < n; b++ {
				for c := 0; c < n; c++ {
					if R.Mul(R.Mul(a, b), c) != R.Mul(a, R.Mul(b, c)) {
						t.Fatalf("%s: not associative", R.Name())
					}
					if R.Mul(a, R.Add(b, c)) != R.Add(R.Mul(a, b), R.Mul(a, c)) ||
						R.Mul(R.Add(b, c), a) != R.Add(R.Mul(b, a), R.Mul(c, a)) {
						t.Fatalf("%s: not distributive", R.Name())
					}
				}
			}
		}
	}
}

// TestSmallRings: in the products of blocks with at most 16 elements, every ring with x^n(x) = x for all x commutes.
// The potent ones are the products of fields, and the two rings that do not commute are not potent.
func TestSmallRings(t *testing.T) {
	rings := SmallRings()
	potent := 0
	for _, R := range rings {
		ok, _ := Potent(R)
		if ok {
			potent++
			if !Commutative(R) {
				t.Fatalf("%s is potent and does not commute", R.Name())
			}
		}
	}
	t.Logf("%d rings, %d potent", len(rings), potent)
	for _, R := range []Ring{M2F2(), T2F2()} {
		ok, x := Potent(R)
		if ok || Commutative(R) {
			t.Fatalf("%s: unexpected", R.Name())
		}
		t.Logf("%s: element %d has no power equal to itself", R.Name(), x)
	}
	// the potent rings are exactly the products of fields: build the products again with their factors
	fieldProducts := 0
	b := Blocks()
	var rec func(start, size int, cur []int)
	rec = func(start, size int, cur []int) {
		if len(cur) > 0 {
			allFields := true
			var rs []Ring
			for _, i := range cur {
				rs = append(rs, b[i])
				if i >= 10 {
					allFields = false
				}
			}
			ok, _ := Potent(Prod(rs...))
			if ok != allFields {
				t.Fatalf("%s: potent %v, product of fields %v", Prod(rs...).Name(), ok, allFields)
			}
			if allFields {
				fieldProducts++
			}
		}
		for i := start; i < len(b); i++ {
			if size*b[i].Size() <= 16 {
				rec(i, size*b[i].Size(), append(append([]int{}, cur...), i))
			}
		}
	}
	rec(0, 1, nil)
	if fieldProducts != potent || potent != 24 {
		t.Fatalf("%d products of fields, %d potent rings", fieldProducts, potent)
	}
	// Z/6 = F_2 x F_3 has x^3 = x for all x
	Z6 := Zmod(6)
	for x := 0; x < 6; x++ {
		if Z6.Mul(Z6.Mul(x, x), x) != x {
			t.Fatalf("Z/6: %d^3 != %d", x, x)
		}
	}
}

// TestEigenvectors: a = [[0,1],[1,1]] in M_2(F_2) (code 14) generates F = F_2[a] = F_4. The map d(b) = ab - ba is
// left F-linear, its kernel is F, and its only other eigenvalue in F is 1. Every b != 0 with d(b) = b is a unit and
// has b a b^(-1) = a + 1 = a^2.
func TestEigenvectors(t *testing.T) {
	m := mat2{}
	a := 14
	one := m.One()
	a2 := m.Mul(a, a)
	if a2 != m.Add(a, one) {
		t.Fatalf("a^2 = %d, want a + 1 = %d", a2, m.Add(a, one))
	}
	F := []int{0, one, a, a2}
	names := []string{"0", "1", "a", "a^2"}
	for k, lam := range F {
		var space []int
		for b := 0; b < 16; b++ {
			if Delta(a, b) == m.Mul(lam, b) {
				space = append(space, b)
			}
		}
		t.Logf("eigenvalue %s: %v", names[k], space)
		want := map[int]int{0: 4, 1: 4, 2: 1, 3: 1}[k]
		if len(space) != want {
			t.Fatalf("eigenvalue %s: %d elements, want %d", names[k], len(space), want)
		}
		if k == 0 {
			for _, b := range space {
				if !contains(F, b) {
					t.Fatalf("kernel element %d is not in F", b)
				}
			}
		}
		if k == 1 {
			for _, b := range space {
				if b == 0 {
					continue
				}
				inv := -1
				for c := 0; c < 16; c++ {
					if m.Mul(b, c) == one {
						inv = c
					}
				}
				if inv < 0 || m.Mul(m.Mul(b, a), inv) != a2 {
					t.Fatalf("b = %d: b a b^-1 is not a^2", b)
				}
			}
		}
	}
}

func contains(s []int, x int) bool {
	for _, y := range s {
		if y == x {
			return true
		}
	}
	return false
}

// TestResolventRelation: for a with a^3 = 0, u(l) = (1 - l a)^(-1) = 1 + l a + l^2 a^2. The relation
// u(-1) - 3 u(0) + 3 u(1) - u(2) = 0 gives p(t) = sum c_i prod_{j != i} (1 - l_j t) = -6 t^3.
func TestResolventRelation(t *testing.T) {
	ls := []int64{-1, 0, 1, 2}
	cs := []int64{1, -3, 3, -1}
	for k := 0; k <= 2; k++ { // coefficient of a^k in sum c_i u(l_i)
		s := int64(0)
		for i := range ls {
			pw := int64(1)
			for range k {
				pw *= ls[i]
			}
			s += cs[i] * pw
		}
		if s != 0 {
			t.Fatalf("coefficient of a^%d is %d", k, s)
		}
	}
	p := P()
	for i := range ls {
		term := P(cs[i])
		for j := range ls {
			if j != i {
				term = Mul(term, P(1, -ls[j]))
			}
		}
		p = Add(p, term)
	}
	if !Equal(p, P(0, 0, 0, -6)) {
		t.Fatalf("p = %v, want -6x^3", p)
	}
}

// TestFreeWords: the 511 words of length at most 8 give pairwise distinct index polynomials, and each polynomial
// agrees with the action on e_i for len(w) < i <= 30 (words with at most three letters y, so that int64 suffices).
func TestFreeWords(t *testing.T) {
	ws := Words(8)
	if len(ws) != 511 {
		t.Fatalf("%d words", len(ws))
	}
	if !DistinctPolys(ws) {
		t.Fatal("two words have the same index polynomial")
	}
	for _, w := range ws {
		if strings.Count(w, "y") > 3 {
			continue
		}
		f := IndexPoly(w)
		for i := int64(len(w) + 1); i <= 30; i++ {
			if got := Act(w, i); f.Eval(i).Cmp(big.NewInt(got)) != 0 {
				t.Fatalf("word %q at e_%d: %d, polynomial %v", w, i, got, f.Eval(i))
			}
		}
	}
	i := SeparatingIndex(Words(6))
	t.Logf("the words of length at most 6 are separated at e_%d", i)
}

// TestFreeSimple follows the proof that V is simple: x^(n-1) sends v to a_n e_1, and FromE1(m) sends e_1 to e_m.
func TestFreeSimple(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 2026))
	for m := int64(1); m <= 700; m++ {
		w := FromE1(m)
		if Act(w, 1) != m {
			t.Fatalf("FromE1(%d) = %q sends e_1 to e_%d", m, w, Act(w, 1))
		}
	}
	for trial := 0; trial < 50; trial++ {
		v := Vec{}
		n := int64(r.IntN(12) + 1)
		for i := int64(1); i <= n; i++ {
			v[i] = randRat(r)
		}
		for v[n].Sign() == 0 {
			v[n] = randRat(r)
		}
		u := ApplyWord(ToE1(v), v)
		if len(u) != 1 || u[1] == nil || u[1].Cmp(v[n]) != 0 {
			t.Fatalf("trial %d: x^(n-1) v = %v, want %v e_1", trial, u, v[n])
		}
	}
}
