package canonical

import (
	"fmt"
	"math/big"
	"math/rand"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

func names(ps []smith.Poly) string {
	var s []string
	for _, p := range ps {
		s = append(s, smith.QX{}.String(p))
	}
	return fmt.Sprint(s)
}

func blockNames(bs []Block) string {
	var s []string
	for _, b := range bs {
		s = append(s, fmt.Sprintf("J%d(%s)", b.Size, b.Lambda.RatString()))
	}
	return fmt.Sprint(s)
}

func TestExamples(t *testing.T) {
	// The matrix of the opening of the chapter: one invariant factor
	// (x - 1)^2 (x - 2), and the Jordan blocks J_2(1) and J_1(2).
	a := FromInts([][]int64{{0, 0, 1}, {-2, 3, 0}, {-2, 2, 1}})
	if got := names(InvariantFactors(a)); got != "[x^3 - 4x^2 + 5x - 2]" {
		t.Errorf("opening: invariant factors %s", got)
	}
	if !Equal(Rational(a), FromInts([][]int64{{0, 0, 2}, {1, 0, -5}, {0, 1, 4}})) {
		t.Errorf("opening: rational form %v", Rational(a))
	}
	if bs, ok := Jordan(a); !ok || blockNames(bs) != "[J2(1) J1(2)]" {
		t.Errorf("opening: Jordan form %s %v", blockNames(bs), ok)
	}
	// diag(1, 1) and a rotation through a right angle: the invariant factors
	// x - 1 and (x - 1)(x^2 + 1), and no Jordan form over Q.
	b := FromInts([][]int64{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 0, -1}, {0, 0, 1, 0}})
	if got := names(InvariantFactors(b)); got != "[x - 1 x^3 - x^2 + x - 1]" {
		t.Errorf("rotation: invariant factors %s", got)
	}
	if bs, ok := Jordan(b); ok || blockNames(bs) != "[J1(1) J1(1)]" {
		t.Errorf("rotation: Jordan form %s %v", blockNames(bs), ok)
	}
	// Two nilpotent matrices with the same characteristic and minimal
	// polynomials, x^4 and x^2, that are not similar.
	n1 := JordanMatrix([]Block{{big.NewRat(0, 1), 2}, {big.NewRat(0, 1), 2}})
	n2 := JordanMatrix([]Block{{big.NewRat(0, 1), 2}, {big.NewRat(0, 1), 1}, {big.NewRat(0, 1), 1}})
	if got := names(InvariantFactors(n1)) + names(InvariantFactors(n2)); got != "[x^2 x^2][x x x^2]" {
		t.Errorf("nilpotent pair: %s", got)
	}
	if Similar(n1, n2) {
		t.Errorf("nilpotent pair: similar")
	}
}

// unimodular returns a random integer matrix s with determinant 1 and its
// inverse, as products of elementary matrices.
func unimodular(rng *rand.Rand, n int) (Matrix, Matrix) {
	s, si := identity(n), identity(n)
	for range 3 * n {
		i, j := rng.Intn(n), rng.Intn(n)
		if i == j {
			continue
		}
		c := int64(rng.Intn(5) - 2)
		e, ei := identity(n), identity(n)
		e[i][j].SetInt64(c)
		ei[i][j].SetInt64(-c)
		s, si = Mul(s, e), Mul(ei, si)
	}
	return s, si
}

func identity(n int) Matrix {
	m := Zero(n)
	for i := range n {
		m[i][i].SetInt64(1)
	}
	return m
}

func TestRandomSimilarity(t *testing.T) {
	rng := rand.New(rand.NewSource(10))
	R := smith.QX{}
	for trial := range 200 {
		n := 2 + trial%4
		a := Zero(n)
		for i := range n {
			for j := range n {
				a[i][j].SetInt64(int64(rng.Intn(7) - 3))
			}
		}
		s, si := unimodular(rng, n)
		b := Mul(Mul(s, a), si)
		if !Equal(Mul(s, si), identity(n)) {
			t.Fatalf("s si is not I")
		}
		fa, fb := InvariantFactors(a), InvariantFactors(b)
		if names(fa) != names(fb) {
			t.Fatalf("similar matrices with invariant factors %s and %s", names(fa), names(fb))
		}
		// chi_A = d_1 d_2 ... d_s, and each d_i divides the next.
		prod := R.One()
		for i, d := range fa {
			prod = R.Mul(prod, d)
			if i > 0 {
				if _, r := R.DivMod(d, fa[i-1]); !R.IsZero(r) {
					t.Fatalf("%s does not divide %s", R.String(fa[i-1]), R.String(d))
				}
			}
		}
		if chi := smith.Det[smith.Poly](R, CharMatrix(a)); !R.Equal(prod, chi) {
			t.Fatalf("d_1...d_s = %s, chi = %s", R.String(prod), R.String(chi))
		}
		r := Rational(a)
		if !Equal(Rational(b), r) || !Equal(Rational(r), r) || !Similar(a, r) {
			t.Fatalf("rational form of %v", a)
		}
	}
}

// multiplicity returns the exponent of x - lambda in p.
func multiplicity(p smith.Poly, lam *big.Rat) int {
	R := smith.QX{}
	lin := trim(smith.Poly{new(big.Rat).Neg(lam), big.NewRat(1, 1)})
	k := 0
	for {
		q, r := R.DivMod(p, lin)
		if !R.IsZero(r) {
			return k
		}
		p, k = q, k+1
	}
}

func TestRandomJordan(t *testing.T) {
	rng := rand.New(rand.NewSource(11))
	for trial := range 300 {
		var want []Block
		n := 0
		for n < 2+trial%5 {
			k := 1 + rng.Intn(3)
			want = append(want, Block{big.NewRat(int64(rng.Intn(5)-2), 1), k})
			n += k
		}
		sort.Slice(want, func(i, j int) bool {
			if c := want[i].Lambda.Cmp(want[j].Lambda); c != 0 {
				return c < 0
			}
			return want[i].Size > want[j].Size
		})
		s, si := unimodular(rng, n)
		a := Mul(Mul(s, JordanMatrix(want)), si)
		got, ok := Jordan(a)
		if !ok || blockNames(got) != blockNames(want) {
			t.Fatalf("Jordan blocks %s, want %s", blockNames(got), blockNames(want))
		}
		// The elementary divisors (x - lambda)^e of the invariant factors
		// are the blocks too.
		var fromDivisors []Block
		ds := InvariantFactors(a)
		for _, lam := range RationalRoots(ds[len(ds)-1]) {
			for i := len(ds) - 1; i >= 0; i-- {
				if e := multiplicity(ds[i], lam); e > 0 {
					fromDivisors = append(fromDivisors, Block{lam, e})
				}
			}
		}
		if blockNames(fromDivisors) != blockNames(want) {
			t.Fatalf("elementary divisors give %s, want %s", blockNames(fromDivisors), blockNames(want))
		}
	}
}
