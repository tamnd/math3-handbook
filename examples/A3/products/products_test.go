package products

import (
	"math/big"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/cayley"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/A3/schreiersims"
)

// dihedral returns D_n as permutations of the n vertices of a regular
// n-gon, as in the package cayley.
func dihedral(n int) *cayley.Group[perm.Perm] {
	r, s := make(perm.Perm, n), make(perm.Perm, n)
	for i := 0; i < n; i++ {
		r[i] = (i + 1) % n
		s[i] = (n - i) % n
	}
	return cayley.Closure(perm.Identity(n), []perm.Perm{r, s}, perm.Mul, perm.Perm.Key)
}

func TestDihedral(t *testing.T) {
	// prop:sdp-dihedral: Z/n by Z/2 acting by x -> -x is D_n.
	for n := 3; n <= 10; n++ {
		s := &Semidirect{N: Cyclic(n), H: Cyclic(2), Phi: Power(n, 2, n-1)}
		if err := s.Check(); err != nil {
			t.Fatalf("n = %d: %v", n, err)
		}
		g := s.Group()
		if g.Order() != 2*n {
			t.Errorf("n = %d: %d elements", n, g.Order())
		}
		if a, b := g.OrderProfile(), dihedral(n).OrderProfile(); !reflect.DeepEqual(a, b) {
			t.Errorf("n = %d: orders %v, D_n has %v", n, a, b)
		}
		if !Associative(g.Table()) {
			t.Errorf("n = %d: not associative", n)
		}
	}
}

func TestDirect(t *testing.T) {
	// thm:sdp-crt: Z/m x Z/n is cyclic exactly when gcd(m, n) = 1.
	for m := 1; m <= 8; m++ {
		for n := 1; n <= 8; n++ {
			g := Direct(Cyclic(m), Cyclic(n)).Group()
			cyclic := g.OrderProfile()[m*n] > 0
			if cyclic != (gcd(m, n) == 1) {
				t.Errorf("Z/%d x Z/%d: cyclic is %v", m, n, cyclic)
			}
		}
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func TestCheckRejects(t *testing.T) {
	// 2^2 = 4 is not 1 modulo 7, so h -> 2^h is no action of Z/2 on Z/7.
	s := &Semidirect{N: Cyclic(7), H: Cyclic(2), Phi: Power(7, 2, 2)}
	if s.Check() == nil {
		t.Error("Check accepts the action x -> 2x of Z/2")
	}
	s = &Semidirect{N: Cyclic(6), H: Cyclic(2), Phi: Power(6, 2, 2)}
	if s.Check() == nil {
		t.Error("Check accepts x -> 2x on Z/6, which is not a bijection")
	}
}

func TestOrder21(t *testing.T) {
	// Z/7 by Z/3, with 1 acting as x -> 2x: not abelian, of order 21.
	s := &Semidirect{N: Cyclic(7), H: Cyclic(3), Phi: Power(7, 3, 2)}
	if err := s.Check(); err != nil {
		t.Fatal(err)
	}
	g := s.Group()
	want := map[int]int{1: 1, 3: 14, 7: 6}
	if p := g.OrderProfile(); !reflect.DeepEqual(p, want) {
		t.Errorf("orders %v, want %v", p, want)
	}
	if cayley.IsAbelian(g.Table()) {
		t.Error("the group of order 21 is abelian")
	}
	x, y := Pair{1, 1}, Pair{3, 2}
	if s.Mul(x, s.Inv(x)) != (Pair{0, 0}) || s.Mul(s.Inv(y), y) != (Pair{0, 0}) {
		t.Error("Inv is not the inverse")
	}
}

func TestEightByTwo(t *testing.T) {
	// The four products Z/8 by Z/2, with 1 acting as x -> ax for a = 1, 3,
	// 5, 7, are told apart by the center and the elements of order 2.
	want := map[int][2]int{1: {16, 3}, 3: {2, 5}, 5: {4, 3}, 7: {2, 9}}
	for a, w := range want {
		s := &Semidirect{N: Cyclic(8), H: Cyclic(2), Phi: Power(8, 2, a)}
		if err := s.Check(); err != nil {
			t.Fatalf("a = %d: %v", a, err)
		}
		g := s.Group()
		if z, two := Center(g.Table()), g.OrderProfile()[2]; z != w[0] || two != w[1] {
			t.Errorf("a = %d: center %d and %d elements of order 2, want %v", a, z, two, w)
		}
	}
}

func TestTwelve(t *testing.T) {
	// exr:sdp-compute: Z/3 by Z/4, with 1 acting as x -> -x.
	s := &Semidirect{N: Cyclic(3), H: Cyclic(4), Phi: Power(3, 4, 2)}
	if err := s.Check(); err != nil {
		t.Fatal(err)
	}
	want := map[int]int{1: 1, 2: 1, 3: 2, 4: 6, 6: 2}
	if p := s.Group().OrderProfile(); !reflect.DeepEqual(p, want) {
		t.Errorf("orders %v, want %v", p, want)
	}
}

// units returns the residues prime to n and the table of U(n), with 1 at
// index 0.
func units(n int) ([]int, [][]int) {
	us := []int{1}
	for x := 2; x < n; x++ {
		if gcd(x, n) == 1 {
			us = append(us, x)
		}
	}
	at := map[int]int{}
	for i, u := range us {
		at[u] = i
	}
	t := make([][]int, len(us))
	for i, a := range us {
		t[i] = make([]int, len(us))
		for j, b := range us {
			t[i][j] = at[a*b%n]
		}
	}
	return us, t
}

func TestAffine(t *testing.T) {
	// The affine group of Z/p: x -> ax + b is the pair (b, a) of Z/p by U(p).
	for _, p := range []int{3, 5, 7, 11} {
		us, ut := units(p)
		phi := make([][]int, len(us))
		for i, a := range us {
			phi[i] = make([]int, p)
			for x := range phi[i] {
				phi[i][x] = a * x % p
			}
		}
		s := &Semidirect{N: Cyclic(p), H: ut, Phi: phi}
		if err := s.Check(); err != nil {
			t.Fatalf("p = %d: %v", p, err)
		}
		g := s.Group()
		if g.Order() != p*(p-1) || cayley.IsAbelian(g.Table()) || Center(g.Table()) != 1 {
			t.Errorf("p = %d: order %d, center %d", p, g.Order(), Center(g.Table()))
		}
	}
}

func TestHyperoctahedral(t *testing.T) {
	// prop:sdp-hyperoctahedral-order: the signed permutations of n axes,
	// as permutations of the 2n points +e_i (i) and -e_i (i + n).
	for n := 1; n <= 6; n++ {
		var gens []perm.Perm
		for i := 0; i+1 < n; i++ {
			g := perm.Identity(2 * n)
			g[i], g[i+1], g[i+n], g[i+1+n] = i+1, i, i+1+n, i+n
			gens = append(gens, g)
		}
		flip := perm.Identity(2 * n)
		flip[0], flip[n] = n, 0
		gens = append(gens, flip)
		want := big.NewInt(1)
		for k := 1; k <= n; k++ {
			want.Mul(want, big.NewInt(int64(2*k)))
		}
		if got := schreiersims.New(2*n, gens).Order(); got.Cmp(want) != 0 {
			t.Errorf("n = %d: order %v, want %v", n, got, want)
		}
	}
}
