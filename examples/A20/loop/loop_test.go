package loop

import (
	"math/big"
	"math/rand"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A20/cartan"
)

func q(p, r int64) *big.Rat { return big.NewRat(p, r) }

// randomElem returns a random element with integer entries in degrees -2, ..., 2 of the matrix algebra spanned by
// basis, with a K part and, when withD, a d part.
func randomElem(al *Algebra, rng *rand.Rand, basis []Mat, withD bool) Elem {
	e := al.Central(q(int64(rng.Intn(7)-3), 1))
	if withD {
		e = al.Add(e, al.Degree(q(int64(rng.Intn(7)-3), 1)))
	}
	for n := -2; n <= 2; n++ {
		x := Zero(al.N)
		for _, b := range basis {
			x = x.Add(b.Scale(q(int64(rng.Intn(7)-3), 1)))
		}
		e = al.Add(e, al.Loop(n, x))
	}
	return e
}

func sl3Basis() []Mat {
	var b []Mat
	for i := 1; i <= 3; i++ {
		for j := 1; j <= 3; j++ {
			if i != j {
				b = append(b, Unit(3, i, j))
			}
		}
	}
	return append(b, Diag(1, -1, 0), Diag(0, 1, -1))
}

// The bracket with K and d satisfies the Jacobi identity, and the form is invariant, on random elements.
func TestJacobiAndForm(t *testing.T) {
	al := &Algebra{N: 3, Psi: q(1, 1)}
	rng := rand.New(rand.NewSource(5))
	for range 20 {
		a, b, c := randomElem(al, rng, sl3Basis(), true), randomElem(al, rng, sl3Basis(), true), randomElem(al, rng, sl3Basis(), true)
		j := al.Add(al.Bracket(a, al.Bracket(b, c)), al.Add(al.Bracket(b, al.Bracket(c, a)), al.Bracket(c, al.Bracket(a, b))))
		if !j.IsZero() {
			t.Fatal("Jacobi identity fails")
		}
		if al.Form(al.Bracket(a, b), c).Cmp(al.Form(a, al.Bracket(b, c))) != 0 {
			t.Fatal("the form is not invariant")
		}
	}
}

type untwistedCase struct {
	name    string
	finite  cartan.Matrix
	psi     *big.Rat
	gens    func() (es, fs []Mat, e0, f0 Mat)
	n       int
	comarks []int
}

var untwistedCases = []untwistedCase{
	{"A_1", cartan.A(1), q(1, 1), func() ([]Mat, []Mat, Mat, Mat) { return SL(2) }, 2, []int{1, 1}},
	{"A_2", cartan.A(2), q(1, 1), func() ([]Mat, []Mat, Mat, Mat) { return SL(3) }, 3, []int{1, 1, 1}},
	{"C_2", cartan.C(2), q(1, 1), SP4, 4, []int{1, 1, 1}},
	{"G_2", cartan.G2(), q(1, 2), G2, 7, []int{1, 1, 2}},
}

// The relations of g(A) hold for the untwisted generators, and A is the matrix X^(1) of eq:gcmx-extend. Also
// h_0 = K - theta^vee, [d, e_j] = delta_j0 e_j, K = sum_i a_i^vee h_i, and dim h = l + 2 with independent roots.
func TestUntwisted(t *testing.T) {
	for _, c := range untwistedCases {
		al := &Algebra{N: c.n, Psi: c.psi}
		es, fs, e0, f0 := c.gens()
		if new(big.Rat).Mul(c.psi, e0.Mul(f0).Trace()).Cmp(q(1, 1)) != 0 {
			t.Fatalf("%s: (E_0 | F_0) is not 1", c.name)
		}
		g := al.Untwisted(es, fs, e0, f0)
		a, err := al.CartanMatrix(g)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if want := cartan.Untwisted(c.finite); !reflect.DeepEqual(cartan.Matrix(a), want) {
			t.Fatalf("%s: matrix %v, want %v", c.name, a, want)
		}
		if err := al.CheckRelations(g, a); err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		// h_0 = K - theta^vee with theta^vee = -[E_0, F_0].
		if !al.Equal(g.H[0], al.Add(al.Central(q(1, 1)), al.Loop(0, e0.Br(f0)))) {
			t.Fatalf("%s: h_0 is not K - theta^vee", c.name)
		}
		d := al.Degree(q(1, 1))
		for j := range g.E {
			want := q(0, 1)
			if j == 0 {
				want = q(1, 1)
			}
			if !al.Equal(al.Bracket(d, g.E[j]), al.Scale(want, g.E[j])) {
				t.Fatalf("%s: [d, e_%d] is wrong", c.name, j)
			}
		}
		_, comarks := cartan.Marks(cartan.Matrix(a))
		if !reflect.DeepEqual(comarks, c.comarks) {
			t.Fatalf("%s: comarks %v", c.name, comarks)
		}
		k := al.Central(q(0, 1))
		for i, h := range g.H {
			k = al.Add(k, al.Scale(q(int64(comarks[i]), 1), h))
		}
		if !al.Equal(k, al.Central(q(1, 1))) {
			t.Fatalf("%s: sum of a_i^vee h_i is not K", c.name)
		}
		// dim h = l + 2: the coroots and d are independent; the roots are independent.
		var rows [][]*big.Rat
		for _, h := range append(append([]Elem{}, g.H...), d) {
			v := []*big.Rat{h.K, h.D}
			if m, ok := h.C[0]; ok {
				for i := range m {
					v = append(v, m[i]...)
				}
			} else {
				for range c.n * c.n {
					v = append(v, q(0, 1))
				}
			}
			rows = append(rows, v)
		}
		if Rank(rows) != len(a)+1 {
			t.Fatalf("%s: coroots and d are dependent", c.name)
		}
		var roots [][]*big.Rat
		for j := range a {
			r := []*big.Rat{}
			for i := range a {
				r = append(r, q(int64(a[i][j]), 1))
			}
			if j == 0 {
				r = append(r, q(1, 1))
			} else {
				r = append(r, q(0, 1))
			}
			roots = append(roots, r)
		}
		if Rank(roots) != len(a) {
			t.Fatalf("%s: roots are dependent", c.name)
		}
	}
}

// The matrices of C_2^(1) and G_2^(1) in Chapter 5, written out.
func TestAffineMatricesWritten(t *testing.T) {
	c := cartan.Matrix{{2, -1, 0}, {-2, 2, -2}, {0, -1, 2}}
	g := cartan.Matrix{{2, 0, -1}, {0, 2, -3}, {-1, -1, 2}}
	if !reflect.DeepEqual(cartan.Untwisted(cartan.C(2)), c) || !reflect.DeepEqual(cartan.Untwisted(cartan.G2()), g) {
		t.Fatal("the written matrices differ")
	}
	if m, cm := cartan.Marks(g); !reflect.DeepEqual(m, []int{1, 3, 2}) || !reflect.DeepEqual(cm, []int{1, 1, 2}) {
		t.Fatal("marks of G_2^(1)")
	}
	if m, cm := cartan.Marks(c); !reflect.DeepEqual(m, []int{1, 2, 1}) || !reflect.DeepEqual(cm, []int{1, 1, 1}) {
		t.Fatal("marks of C_2^(1)")
	}
}

// The worked examples of ŝl_2: [e_2, f_-2] = h + 2K, K = h_0 + h_1, and the cocycle of (t^2 + t^-1)e and (t - t^-2)f.
func TestSL2Examples(t *testing.T) {
	al := &Algebra{N: 2, Psi: q(1, 1)}
	b := SL2Basis()
	e, h, f := b[0], b[1], b[2]
	if !al.Equal(al.Bracket(al.Loop(2, e), al.Loop(-2, f)), al.Add(al.Loop(0, h), al.Central(q(2, 1)))) {
		t.Fatal("[e_2, f_-2]")
	}
	if !al.Equal(al.Bracket(al.Loop(1, f), al.Loop(-1, e)), al.Add(al.Loop(0, h.Scale(q(-1, 1))), al.Central(q(1, 1)))) {
		t.Fatal("[t f, t^-1 e]")
	}
	es, fs, e0, f0 := SL(2)
	g := al.Untwisted(es, fs, e0, f0)
	if !al.Equal(al.Add(g.H[0], g.H[1]), al.Central(q(1, 1))) {
		t.Fatal("K = h_0 + h_1")
	}
	a := al.Add(al.Loop(2, e), al.Loop(-1, e))
	c := al.Add(al.Loop(1, f), al.Loop(-2, f.Scale(q(-1, 1))))
	if br := al.Bracket(a, c); br.K.Cmp(q(-3, 1)) != 0 {
		t.Fatalf("psi = %v, want -3", br.K)
	}
}

// The parts of sigma on sl_3 and the twisted algebra A_2^(2).
func TestA22(t *testing.T) {
	g0, g1 := A22Parts()
	for _, x := range sl3Basis() {
		if !Sigma(Sigma(x)).Equal(x) {
			t.Fatal("sigma has not order 2")
		}
		for _, y := range sl3Basis() {
			if !Sigma(x.Br(y)).Equal(Sigma(x).Br(Sigma(y))) {
				t.Fatal("sigma is not an automorphism")
			}
		}
	}
	for _, x := range g0 {
		if !Sigma(x).Equal(x) {
			t.Fatal("g_0")
		}
	}
	for k, x := range g1 {
		if !Sigma(x).Equal(x.Scale(q(-1, 1))) {
			t.Fatal("g_1")
		}
		if !g0[0].Br(x).Equal(x.Scale(q(int64(2-k), 1))) {
			t.Fatalf("weight of the g_1 basis vector %d", k)
		}
	}
	flat := func(ms []Mat) [][]*big.Rat {
		var rows [][]*big.Rat
		for _, m := range ms {
			var v []*big.Rat
			for i := range m {
				v = append(v, m[i]...)
			}
			rows = append(rows, v)
		}
		return rows
	}
	if Rank(flat(append(append([]Mat{}, g0...), g1...))) != 8 {
		t.Fatal("g_0 + g_1 is not sl_3")
	}
	h, x, y := g0[0], g0[1], g0[2]
	if !x.Br(y).Equal(h) || !h.Br(x).Equal(x) || !h.Br(y).Equal(y.Scale(q(-1, 1))) {
		t.Fatal("brackets of g_0")
	}
	if !Unit(3, 1, 3).Br(Unit(3, 3, 1)).Equal(h) {
		t.Fatal("[E_13, E_31] = H")
	}
	al, g := A22()
	a, err := al.CartanMatrix(g)
	if err != nil {
		t.Fatal(err)
	}
	if !reflect.DeepEqual(cartan.Matrix(a), cartan.TwistedAEven(1)) {
		t.Fatalf("matrix %v", a)
	}
	if err := al.CheckRelations(g, a); err != nil {
		t.Fatal(err)
	}
	if !al.Equal(g.H[0], al.Loop(0, h.Scale(q(2, 1)))) {
		t.Fatal("h_0 = 2H")
	}
	if !al.Equal(g.H[1], al.Add(al.Loop(0, h.Scale(q(-1, 1))), al.Central(q(1, 2)))) {
		t.Fatal("h_1 = -H + K/2")
	}
	if !al.Equal(al.Add(g.H[0], al.Scale(q(2, 1), g.H[1])), al.Central(q(1, 1))) {
		t.Fatal("h_0 + 2h_1 = K")
	}
	d := al.Degree(q(1, 1))
	if !al.Bracket(d, g.E[0]).IsZero() || !al.Equal(al.Bracket(d, g.E[1]), g.E[1]) {
		t.Fatal("d")
	}
	gram := [][]int64{{4, -2}, {-2, 1}}
	for i := range 2 {
		for j := range 2 {
			if al.Form(g.H[i], g.H[j]).Cmp(q(gram[i][j], 1)) != 0 {
				t.Fatal("Gram matrix of the coroots")
			}
		}
	}
	// With the cocycle not halved, sum a_i^vee h_i is 2K.
	al1 := &Algebra{N: 3, Psi: q(1, 1)}
	h1 := al1.Bracket(al1.Loop(1, Unit(3, 3, 1)), al1.Loop(-1, Unit(3, 1, 3)))
	if !al1.Equal(al1.Add(al1.Loop(0, h.Scale(q(2, 1))), al1.Scale(q(2, 1), h1)), al1.Central(q(2, 1))) {
		t.Fatal("unscaled cocycle")
	}
	// Roots: the weight (a, n) of t^n v, v of H-weight a, is a alpha_0 + n delta; all multiplicities are 1.
	mult := map[[2]int]int{}
	for n := -3; n <= 3; n++ {
		ws := []int{0, 1, -1}
		if n%2 != 0 {
			ws = []int{2, 1, 0, -1, -2}
		}
		for _, w := range ws {
			mult[[2]int{w, n}]++
		}
	}
	for k, m := range mult {
		if k != [2]int{0, 0} && m != 1 {
			t.Fatalf("multiplicity of %v is %d", k, m)
		}
		if k[0] == 2 || k[0] == -2 {
			if k[1]%2 == 0 {
				t.Fatal("2 alpha_0 + n delta with n even")
			}
		}
	}
}

// The cocycles of total degree s in the window |degree| <= 4 for sl_2: H has dimension 1 for s = 0, else 0.
func TestWindowH2(t *testing.T) {
	for s := -4; s <= 4; s++ {
		z, b, h := WindowH2(4, s)
		want := 0
		if s == 0 {
			want = 1
		}
		if h != want {
			t.Errorf("s = %d: dim Z = %d, dim B = %d, dim H = %d", s, z, b, h)
		}
		t.Logf("s = %d: dim Z = %d, dim B = %d", s, z, b)
	}
}

func binom(n, k int) int {
	r := 1
	for i := 1; i <= k; i++ {
		r = r * (n - k + i) / i
	}
	return r
}

// The dominant weights of level k modulo C delta.
func TestCountLevel(t *testing.T) {
	for n := 2; n <= 6; n++ {
		cm := make([]int, n)
		for i := range cm {
			cm[i] = 1
		}
		for k := 0; k <= 5; k++ {
			if CountLevel(cm, k) != binom(k+n-1, n-1) {
				t.Fatalf("sl_%d level %d", n, k)
			}
		}
	}
	if CountLevel([]int{1, 1}, 2) != 3 || CountLevel([]int{1, 1, 1}, 2) != 6 {
		t.Fatal("level 2")
	}
	if CountLevel([]int{1, 1, 2}, 1) != 2 || CountLevel([]int{1, 1, 2}, 2) != 4 {
		t.Fatal("G_2^(1)")
	}
	if got := len(LevelPoints([]int{1, 1, 1}, 3)); got != 10 {
		t.Fatal("level 3 points")
	}
}

// The Witt derivations: D_n is a derivation of L g + CK with D_n(K) = 0, and [D_m, D_n] = (n - m) D_(m+n).
func TestWitt(t *testing.T) {
	al := &Algebra{N: 3, Psi: q(1, 1)}
	rng := rand.New(rand.NewSource(7))
	for range 10 {
		a, b := randomElem(al, rng, sl3Basis(), false), randomElem(al, rng, sl3Basis(), false)
		for n := -2; n <= 2; n++ {
			lhs := al.Witt(n, al.Bracket(a, b))
			rhs := al.Add(al.Bracket(al.Witt(n, a), b), al.Bracket(a, al.Witt(n, b)))
			if !al.Equal(lhs, rhs) {
				t.Fatalf("D_%d is not a derivation", n)
			}
			for m := -2; m <= 2; m++ {
				c := al.Add(al.Witt(m, al.Witt(n, a)), al.Scale(q(-1, 1), al.Witt(n, al.Witt(m, a))))
				if !al.Equal(c, al.Scale(q(int64(n-m), 1), al.Witt(m+n, a))) {
					t.Fatal("[D_m, D_n]")
				}
			}
		}
	}
}

// The inner twist of sl_2: Phi(t^n e) = t^((n+1)/2) e, Phi(t^n f) = t^((n-1)/2) f for odd n, Phi(t^(2k) h) = t^k h is
// a homomorphism of the loops, and psi(Phi a, Phi b) = psi(a, b)/2 + mu([a, b]) with mu(t^j x) = delta_j0 (x | h)/4.
func TestInnerTwist(t *testing.T) {
	al := &Algebra{N: 2, Psi: q(1, 1)}
	b := SL2Basis()
	type gen struct {
		n, i int
	}
	var gens []gen
	for n := -5; n <= 5; n++ {
		if n%2 != 0 {
			gens = append(gens, gen{n, 0}, gen{n, 2})
		} else {
			gens = append(gens, gen{n, 1})
		}
	}
	phi := func(e Elem) Elem { // on the loop part only
		out := al.Central(q(0, 1))
		for n, x := range e.C {
			c := sl2coords(x)
			if n%2 != 0 {
				out = al.Add(out, al.Loop((n+1)/2, b[0].Scale(c[0])))
				out = al.Add(out, al.Loop((n-1)/2, b[2].Scale(c[2])))
				if c[1].Sign() != 0 {
					t.Fatal("h in an odd degree")
				}
			} else {
				out = al.Add(out, al.Loop(n/2, b[1].Scale(c[1])))
				if c[0].Sign() != 0 || c[2].Sign() != 0 {
					t.Fatal("e or f in an even degree")
				}
			}
		}
		return out
	}
	for _, u := range gens {
		for _, v := range gens {
			x, y := al.Loop(u.n, b[u.i]), al.Loop(v.n, b[v.i])
			br := al.Bracket(x, y)
			pb := al.Bracket(phi(x), phi(y))
			loopPart := al.Add(br, al.Central(new(big.Rat).Neg(br.K)))
			if !al.Equal(al.Add(pb, al.Central(new(big.Rat).Neg(pb.K))), phi(loopPart)) {
				t.Fatal("Phi is not a homomorphism")
			}
			mu := new(big.Rat)
			if m, ok := br.C[0]; ok {
				mu.Mul(q(1, 4), m.Mul(b[1]).Trace())
			}
			want := new(big.Rat).Add(new(big.Rat).Mul(q(1, 2), br.K), mu)
			if pb.K.Cmp(want) != 0 {
				t.Fatalf("cocycle for %v, %v: %v, want %v", u, v, pb.K, want)
			}
		}
	}
}

// Evaluation modules: C^2 at the points 2 and 3 gives an irreducible module of dimension 4 (the operators generate
// all 4 x 4 matrices); at one point 2 the operators generate an algebra of dimension 10 = 9 + 1, so C^2 (x) C^2 splits.
func TestEvaluation(t *testing.T) {
	if d := AlgebraDim(EvalPair(q(2, 1), q(3, 1))); d != 16 {
		t.Fatalf("two points: %d", d)
	}
	if d := AlgebraDim(EvalPair(q(2, 1), q(2, 1))); d != 10 {
		t.Fatalf("one point: %d", d)
	}
}
