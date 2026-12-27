package transfer

import (
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func parse(n int, s ...string) []perm.Perm {
	out := make([]perm.Perm, len(s))
	for i, x := range s {
		out[i] = perm.MustParse(x, n)
	}
	return out
}

// elements lists the group that gens generate.
func elements(n int, gens []perm.Perm) []perm.Perm {
	all := []perm.Perm{perm.Identity(n)}
	seen := map[string]bool{all[0].Key(): true}
	for k := 0; k < len(all); k++ {
		for _, s := range gens {
			if x := perm.Mul(s, all[k]); !seen[x.Key()] {
				seen[x.Key()] = true
				all = append(all, x)
			}
		}
	}
	return all
}

// linear returns the permutations of the nonzero vectors of F_p^2 that the
// matrices (a, b; c, d) give.
func linear(p int, m ...[4]int) (int, []perm.Perm) {
	var gens []perm.Perm
	for _, x := range m {
		s := make(perm.Perm, p*p-1)
		for i := range s {
			u, v := (i+1)/p, (i+1)%p
			s[i] = (x[0]*u+x[1]*v)%p*p + (x[2]*u+x[3]*v)%p - 1
		}
		gens = append(gens, s)
	}
	return p*p - 1, gens
}

type pair struct {
	name  string
	order int
	n     int
	g, h  []perm.Perm
}

func pairs() []pair {
	out := []pair{
		{"S_3 to order 2", 6, 3, parse(3, "(1 2)", "(1 2 3)"), parse(3, "(1 2)")},
		{"S_3 to A_3", 6, 3, parse(3, "(1 2)", "(1 2 3)"), parse(3, "(1 2 3)")},
		{"S_4 to D_4", 24, 4, parse(4, "(1 2)", "(1 2 3 4)"), parse(4, "(1 2 3 4)", "(1 3)")},
		{"S_4 to S_3", 24, 4, parse(4, "(1 2)", "(1 2 3 4)"), parse(4, "(1 2)", "(1 2 3)")},
		{"A_5 to V_4", 60, 5, parse(5, "(1 2 3)", "(3 4 5)"), parse(5, "(1 2)(3 4)", "(1 3)(2 4)")},
		{"A_5 to D_5", 60, 5, parse(5, "(1 2 3)", "(3 4 5)"), parse(5, "(1 2 3 4 5)", "(2 5)(3 4)")},
		{"S_5 to S_4", 120, 5, parse(5, "(1 2)", "(1 2 3 4 5)"), parse(5, "(1 2)", "(1 2 3 4)")},
		{"order 21 to order 3", 21, 7, parse(7, "(1 2 3 4 5 6 7)", "(2 3 5)(4 7 6)"), parse(7, "(2 3 5)(4 7 6)")},
		{"GL_3(2) to order 21", 168, 7, parse(7, "(1 2 3 4 5 6 7)", "(2 3)(4 7)"), nil},
		{"Z/12 to order 4", 12, 12, parse(12, "(1 2 3 4 5 6 7 8 9 10 11 12)"), parse(12, "(1 4 7 10)(2 5 8 11)(3 6 9 12)")},
	}
	out[8].h = Sylow(7, out[8].g, 2, rand.New(rand.NewPCG(1, 2)))
	out[8].name = "GL_3(2) to D_4"
	n, g := linear(5, [4]int{1, 1, 0, 1}, [4]int{1, 0, 1, 1})
	_, z := linear(5, [4]int{4, 0, 0, 4})
	out = append(out, pair{"SL_2(5) to its center", 120, n, g, z})
	n, g = linear(3, [4]int{1, 1, 0, 1}, [4]int{1, 0, 1, 1})
	_, q := linear(3, [4]int{0, 1, 2, 0}, [4]int{1, 1, 1, 2})
	return append(out, pair{"SL_2(3) to Q_8", 24, n, g, q})
}

func TestTransferIsAHomomorphism(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for _, x := range pairs() {
		tr := New(x.n, x.g, x.h)
		all := elements(x.n, x.g)
		if len(all) != x.order || len(tr.T)*len(elements(x.n, x.h)) != x.order {
			t.Fatalf("%s: order %d, index %d", x.name, len(all), len(tr.T))
		}
		// other representatives in another order
		other := &Transfer{H: tr.H, D: tr.D}
		for _, i := range r.Perm(len(tr.T)) {
			other.T = append(other.T, perm.Mul(tr.T[i], tr.H.Random(r)))
		}
		value := make([]perm.Perm, len(all))
		index := map[string]int{}
		for i, g := range all {
			value[i], index[g.Key()] = tr.Value(g), i
			if !tr.H.Contains(value[i]) || !tr.Same(value[i], tr.ByCycles(g)) || !tr.Same(value[i], other.Value(g)) {
				t.Fatalf("%s: the values at %v differ", x.name, g)
			}
		}
		for i, g := range all {
			for j, h := range all {
				if !tr.Same(perm.Mul(value[i], value[j]), value[index[perm.Mul(g, h).Key()]]) {
					t.Fatalf("%s: not a homomorphism at %v, %v", x.name, g, h)
				}
			}
		}
	}
}

func TestSmallTransfers(t *testing.T) {
	p := pairs()
	// S_3 to <(1 2)>: the value is the identity on A_3 and (1 2) elsewhere.
	tr := New(3, p[0].g, p[0].h)
	for _, g := range elements(3, p[0].g) {
		if want := g.Sign() < 0; perm.Equal(tr.Value(g), perm.Identity(3)) == want {
			t.Errorf("S_3: value at %v", g)
		}
	}
	if New(3, p[1].g, p[1].h).Image(p[1].g) != 1 {
		t.Error("the transfer from S_3 to A_3 is trivial")
	}
	// S_4 to D_4: the image has order 2 and the kernel is A_4.
	tr = New(4, p[2].g, p[2].h)
	for _, g := range elements(4, p[2].g) {
		if tr.D.Contains(tr.Value(g)) != (g.Sign() > 0) {
			t.Errorf("S_4: value at %v", g)
		}
	}
	// The cycles of (1 2 3 4) on the three cosets have the lengths 1 and 2.
	var c []int
	for _, x := range tr.Cycles(perm.MustParse("(1 2 3 4)", 4)) {
		c = append(c, x.Length)
	}
	slices.Sort(c)
	if !slices.Equal(c, []int{1, 2}) {
		t.Error("cycles of a 4-cycle:", c)
	}
}

func TestCentralTransferIsAPower(t *testing.T) {
	n, g := linear(5, [4]int{2, 0, 0, 1}, [4]int{1, 1, 0, 1}, [4]int{1, 0, 1, 1}) // GL_2(5)
	_, z := linear(5, [4]int{2, 0, 0, 2})
	tr := New(n, g, z)
	if len(tr.T) != 120 {
		t.Fatal("index", len(tr.T))
	}
	for _, x := range elements(n, g) {
		if !perm.Equal(tr.Value(x), x.Pow(120)) {
			t.Fatal("not the power 120 at", x)
		}
	}
}

func TestAbelianQuotient(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	_, gl := linear(5, [4]int{2, 0, 0, 1}, [4]int{1, 1, 0, 1}, [4]int{1, 0, 1, 1})
	pgl := permgroup.PGL2(11)
	for _, x := range []struct {
		name    string
		n       int
		g       []perm.Perm
		p, want int
	}{
		{"S_4", 4, parse(4, "(1 2)", "(1 2 3 4)"), 2, 2},
		{"S_4", 4, parse(4, "(1 2)", "(1 2 3 4)"), 3, 1},
		{"A_4", 4, parse(4, "(1 2 3)", "(2 3 4)"), 3, 3},
		{"S_6", 6, parse(6, "(1 2)", "(1 2 3 4 5 6)"), 2, 2},
		{"GL_2(5)", 24, gl, 2, 4},
		{"GL_2(5)", 24, gl, 3, 1},
		{"PGL_2(11)", 12, pgl, 2, 2},
		{"S_3 x S_3 x S_3", 9, parse(9, "(1 2)", "(1 2 3)", "(4 5)", "(4 5 6)", "(7 8)", "(7 8 9)"), 2, 8},
		{"M_11", 11, parse(11, "(1 2 3 4 5 6 7 8 9 10 11)", "(3 7 11 8)(4 10 5 6)"), 2, 1},
	} {
		if got := AbelianQuotient(x.n, x.g, x.p, r); got != x.want {
			t.Errorf("%s, p = %d: %d, want %d", x.name, x.p, got, x.want)
		}
	}
}

func TestSieve(t *testing.T) {
	count := map[Rule]int{}
	var left []int
	for n := 2; n <= 1000; n++ {
		r := Sieve(n)
		count[r]++
		if r == Open {
			left = append(left, n)
		}
	}
	want := []int{60, 120, 168, 180, 264, 336, 360, 420, 480, 504, 528, 560, 612, 660, 672, 720, 756, 760, 792, 840, 960}
	if !slices.Equal(left, want) {
		t.Error("left:", left)
	}
	for r, k := range map[Rule]int{PrimePower: 193, SylowThree: 714, Index: 33, Burnside: 33, TwoPrimes: 5, Open: 21} {
		if count[r] != k {
			t.Errorf("rule %d removes %d numbers, want %d", r, count[r], k)
		}
	}
	if Sieve(1092) != Open {
		t.Error("1092 must stay")
	}
	// the 19 orders below 168 that the first two tests leave
	var rows []int
	for n := 2; n < 168; n++ {
		if r := Sieve(n); r != PrimePower && r != SylowThree {
			rows = append(rows, n)
		}
	}
	if len(rows) != 19 {
		t.Error(rows)
	}
}

func TestHolder(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 1, 6: 2, 15: 1, 21: 2, 30: 4, 42: 6, 66: 4, 210: 12, 330: 12, 390: 12, 546: 24, 858: 12, 930: 18} {
		if got := Holder(n); got != want {
			t.Errorf("Holder(%d) = %d, want %d", n, got, want)
		}
	}
}
