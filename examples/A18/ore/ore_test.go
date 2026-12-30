package ore

import (
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A18/weyl"
)

func x() weyl.Elem { return weyl.X(1, 0, 1) }
func d() weyl.Elem { return weyl.D(1, 0, 1) }
func c(k int64) weyl.Elem { return weyl.Const(1, 0, k) }

func TestWeylRelations(t *testing.T) {
	if !weyl.Equal(weyl.Bracket(d(), x()), c(1)) {
		t.Fatal("d x - x d is not 1")
	}
	// (x d - 1) x = x^2 d: a common left multiple of x and d
	lhs := weyl.Mul(weyl.Sub(weyl.Mul(x(), d()), c(1)), x())
	rhs := weyl.Mul(weyl.Mul(x(), x()), d())
	if !weyl.Equal(lhs, rhs) {
		t.Fatalf("(x d - 1) x = %v, x^2 d = %v", lhs, rhs)
	}
	// d x^{-1} = x^{-2} (x d - 1) comes from x^2 d = (x d - 1) x
}

func TestKernelDims(t *testing.T) {
	want := []int{0, 0, 2, 5}
	for m, w := range want {
		if got := KernelDim(x(), d(), m); got != w {
			t.Errorf("m = %d: kernel dimension %d, want %d", m, got, w)
		}
	}
	for m := 0; m <= 5; m++ {
		t.Logf("m = %d: dim B_m = %d, kernel %d", m, len(Bernstein(m)), KernelDim(x(), d(), m))
	}
	if len(Bernstein(2)) != 6 || len(Bernstein(3)) != 10 || len(Bernstein(6)) != 28 || len(Bernstein(9)) != 55 {
		t.Error("wrong dimension of B_m")
	}
}

func TestCommonMultipleXD(t *testing.T) {
	p, q, m := CommonLeftMultiple(x(), d(), 4)
	if m != 2 || p.IsZero() || q.IsZero() || !weyl.Equal(weyl.Mul(p, x()), weyl.Mul(q, d())) {
		t.Fatalf("m = %d, p = %v, q = %v", m, p, q)
	}
	// the kernel at m = 2 is spanned by (x d - 1, x^2) and (d^2, x d + 2)
	p2 := weyl.Mul(weyl.Mul(d(), d()), x())
	q2 := weyl.Mul(weyl.Add(weyl.Mul(x(), d()), c(2)), d())
	if !weyl.Equal(p2, q2) {
		t.Fatal("d^2 x != (x d + 2) d")
	}
	t.Logf("p = %v, q = %v, p x = %v", p, q, weyl.Mul(p, x()))
}

func randElem(r *rand.Rand, deg int) weyl.Elem {
	e := weyl.Zero(1, 0)
	for e.IsZero() {
		for _, u := range Bernstein(deg) {
			if k := r.IntN(5) - 2; k != 0 && r.IntN(2) == 0 {
				e = weyl.Add(e, weyl.Scale(big.NewRat(int64(k), 1), mono(u)))
			}
		}
	}
	return e
}

func TestHundredMultiples(t *testing.T) {
	r := rand.New(rand.NewPCG(2, 18))
	ms := map[int]int{}
	for i := 0; i < 100; i++ {
		a, b := randElem(r, 3), randElem(r, 3)
		p, q, m := CommonLeftMultiple(a, b, 6)
		if m < 0 || p.IsZero() || q.IsZero() {
			t.Fatalf("no common multiple for a = %v, b = %v", a, b)
		}
		if !weyl.Equal(weyl.Mul(p, a), weyl.Mul(q, b)) {
			t.Fatalf("p a != q b for a = %v, b = %v", a, b)
		}
		ms[m]++
	}
	t.Logf("least m: %v", ms)
}

func randRF(r *rand.Rand) RF {
	num := make(Poly, 3)
	den := make(Poly, 2)
	for i := range num {
		num[i] = big.NewRat(int64(r.IntN(7)-3), 1)
	}
	for i := range den {
		den[i] = big.NewRat(int64(r.IntN(5)-2), 1)
	}
	den = append(den, big.NewRat(1, 1))
	return norm(trim(num), den)
}

func randSkew(r *rand.Rand, deg int) Skew {
	f := make(Skew, deg+1)
	for i := range f {
		f[i] = randRF(r)
	}
	if f[deg].IsZero() {
		f[deg] = S(1, 0)
	}
	return f
}

func TestSkewRelationAndAssociativity(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 2))
	for i := 0; i < 5; i++ {
		a := randRF(r)
		if !SEqual(SMul(T(), Skew{a}), SMul(Skew{Sigma(a)}, T())) {
			t.Fatal("t a != sigma(a) t")
		}
		f, g, h := randSkew(r, 2), randSkew(r, 1), randSkew(r, 1)
		if !SEqual(SMul(SMul(f, g), h), SMul(f, SMul(g, h))) {
			t.Fatal("product not associative")
		}
		if SMul(f, g).Deg() != f.Deg()+g.Deg() {
			t.Fatal("degree of a product")
		}
	}
}

func TestDivide(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 9))
	for i := 0; i < 8; i++ {
		f, g := randSkew(r, 3), randSkew(r, 1+r.IntN(2))
		q, rem := Divide(f, g)
		if rem.Deg() >= g.Deg() || !SEqual(SAdd(SMul(q, g), rem), f) {
			t.Fatal("f != q g + r")
		}
	}
	// the example of the text: f = t^2, g = s t + 1
	f := Skew{S(0, 0), S(0, 0), S(1, 0)}
	g := Skew{S(1, 0), S(1, 1)}
	q, rem := Divide(f, g)
	wantQ := Skew{Mul(S(-1, 0), Inv(S(1, 3))), Inv(S(1, 2))}
	if !SEqual(q, wantQ) || !SEqual(rem, Skew{Inv(S(1, 3))}) {
		t.Fatalf("t^2 = (%v) (s t + 1) + %v", q, rem)
	}
}

func TestOneSided(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 5))
	for i := 0; i < 20; i++ {
		f := randSkew(r, 2)
		tf := SMul(T(), f)
		stf := SMul(ST(), f)
		for j := range tf {
			if !InImage(tf[j]) {
				t.Fatal("a coefficient of t f is not in Q(s^2)")
			}
			if !InImage(Mul(stf[j], Inv(S(1, 1)))) && !stf[j].IsZero() {
				t.Fatal("a coefficient of s t f is not in s Q(s^2)")
			}
			if !stf[j].IsZero() && InImage(stf[j]) {
				t.Fatal("a nonzero coefficient of s t f lies in Q(s^2)")
			}
		}
	}
}

func TestWordsIndependent(t *testing.T) {
	for n := 0; n <= 6; n++ {
		seen := map[int]bool{}
		for code := 0; code < 1<<n; code++ {
			w := make([]bool, n)
			for i := range w {
				w[i] = code>>i&1 == 1
			}
			f := Word(w)
			e := Exponent(w)
			want := make(Skew, n+1)
			for i := range want {
				want[i] = S(0, 0)
			}
			want[n] = S(1, e)
			if !SEqual(f, want) {
				t.Fatalf("word %v is not s^%d t^%d", w, e, n)
			}
			if seen[e] {
				t.Fatalf("two words of length %d give s^%d", n, e)
			}
			seen[e] = true
		}
		if len(seen) != 1<<n {
			t.Fatalf("length %d: %d monomials", n, len(seen))
		}
	}
}
