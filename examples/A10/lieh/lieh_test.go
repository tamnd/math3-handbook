package lieh

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

var (
	heisenberg = NewLie(3, Bracket{0, 1, []int64{0, 0, 1}})
	affine     = NewLie(2, Bracket{0, 1, []int64{0, 1}})
	// e, h, f with [e, f] = h, [h, e] = 2e and [h, f] = -2f
	sl2 = NewLie(3, Bracket{0, 1, []int64{-2, 0, 0}}, Bracket{0, 2, []int64{0, 1, 0}},
		Bracket{1, 2, []int64{0, 0, -2}})
	filiform = NewLie(4, Bracket{0, 1, []int64{0, 0, 1, 0}}, Bracket{0, 2, []int64{0, 0, 0, 1}})
	heisLine = NewLie(4, Bracket{0, 1, []int64{0, 0, 1, 0}})
	primes   = []int64{0, 2, 3, 5, 7}
)

func betti(t *testing.T, name string, c chcx.Complex, top int, p int64, want ...int) {
	t.Helper()
	if err := c.Check(); err != nil {
		t.Fatalf("%s: %v", name, err)
	}
	b, err := Betti(c, top, p)
	if err != nil {
		t.Fatal(err)
	}
	if fmt.Sprint(b) != fmt.Sprint(want) {
		t.Errorf("%s, p = %d: %v, want %v", name, p, b, want)
	}
}

func TestLie(t *testing.T) {
	for _, g := range []Lie{heisenberg, affine, sl2, filiform, heisLine} {
		if !g.Jacobi() {
			t.Error("not a Lie algebra")
		}
		if err := Cochains(g, g.Adjoint(), g.N).Check(); err != nil {
			t.Error(err)
		}
	}
	for _, p := range primes {
		triv := func(g Lie) chcx.Complex { return Cochains(g, g.Trivial(), 1) }
		betti(t, "heisenberg", triv(heisenberg), 3, p, 1, 2, 2, 1)
		betti(t, "affine", triv(affine), 2, p, 1, 1, 0)
		betti(t, "abelian", triv(NewLie(4)), 4, p, 1, 4, 6, 4, 1)
		betti(t, "filiform", triv(filiform), 4, p, 1, 2, 2, 2, 1)
		betti(t, "heisenberg and a line", triv(heisLine), 4, p, 1, 3, 4, 3, 1)
		if p == 2 {
			betti(t, "sl2", triv(sl2), 3, p, 1, 2, 2, 1)
		} else {
			betti(t, "sl2", triv(sl2), 3, p, 1, 0, 0, 1)
		}
	}
}

// TestAffine has the module of dimension 1 on which x acts by the number w.
func TestAffine(t *testing.T) {
	for w := int64(-3); w <= 3; w++ {
		c := Cochains(affine, []Matrix{{{w}}, {{0}}}, 1)
		switch w {
		case 0:
			betti(t, "affine 0", c, 2, 0, 1, 1, 0)
		case 1:
			betti(t, "affine 1", c, 2, 0, 0, 1, 1)
		default:
			betti(t, "affine", c, 2, 0, 0, 0, 0)
		}
	}
}

// simple returns the matrices of e, h, f on the polynomials of degree m.
func simple(m int) []Matrix {
	e, h, f := chcx.Zero(m+1, m+1), chcx.Zero(m+1, m+1), chcx.Zero(m+1, m+1)
	for i := 0; i <= m; i++ { // the monomial x^(m-i) y^i
		h[i][i] = int64(m - 2*i)
		if i > 0 {
			e[i-1][i] = int64(i)
		}
		if i < m {
			f[i+1][i] = int64(m - i)
		}
	}
	return []Matrix{e, h, f}
}

func TestWhitehead(t *testing.T) {
	for m := 1; m <= 6; m++ {
		rho := simple(m)
		betti(t, "V(m)", Cochains(sl2, rho, m+1), 3, 0, 0, 0, 0, 0)
		// 2c = 2ef + 2fe + h^2 is the scalar m(m+2)
		n := m + 1
		ef, fe, hh := chcx.Mul(rho[0], rho[2], n), chcx.Mul(rho[2], rho[0], n), chcx.Mul(rho[1], rho[1], n)
		for i := range n {
			for j := range n {
				want := int64(0)
				if i == j {
					want = int64(m * (m + 2))
				}
				if 2*ef[i][j]+2*fe[i][j]+hh[i][j] != want {
					t.Errorf("Casimir element on V(%d)", m)
				}
			}
		}
	}
	// in characteristic p the module of dimension p-1 has classes in degree 1
	for _, p := range []int64{3, 5, 7} {
		b, _ := Betti(Cochains(sl2, simple(int(p-2)), int(p-1)), 3, p)
		if b[1] == 0 {
			t.Errorf("p = %d: %v", p, b)
		}
	}
}

// dual returns k[x]/(x^2 - a - bx).
func dual(a, b int64) Algebra {
	return NewAlgebra(2, func(i, j int) []int64 {
		if i+j == 2 {
			return []int64{a, b}
		}
		v := make([]int64, 2)
		v[i+j] = 1
		return v
	})
}

// units returns the algebra with the basis E_ij for the listed pairs.
func units(pairs ...[2]int) Algebra {
	return NewAlgebra(len(pairs), func(i, j int) []int64 {
		v := make([]int64, len(pairs))
		if pairs[i][1] == pairs[j][0] {
			for k, q := range pairs {
				if q == [2]int{pairs[i][0], pairs[j][1]} {
					v[k] = 1
				}
			}
		}
		return v
	})
}

func TestHochschild(t *testing.T) {
	matrices := units([2]int{0, 0}, [2]int{0, 1}, [2]int{1, 0}, [2]int{1, 1})
	triangular := units([2]int{0, 0}, [2]int{0, 1}, [2]int{1, 1})
	product := units([2]int{0, 0}, [2]int{1, 1})
	for _, a := range []Algebra{matrices, triangular, product, dual(0, 0), dual(1, 0)} {
		if !a.Associative() {
			t.Error("not associative")
		}
	}
	for _, p := range primes {
		betti(t, "k x k", Hochschild(product, 3), 3, p, 2, 0, 0, 0)
		betti(t, "triangular", Hochschild(triangular, 2), 2, p, 1, 0, 0)
		if p == 2 {
			betti(t, "k[x]/(x^2)", Hochschild(dual(0, 0), 4), 4, p, 2, 2, 2, 2, 2)
		} else {
			betti(t, "k[x]/(x^2)", Hochschild(dual(0, 0), 4), 4, p, 2, 1, 1, 1, 1)
			betti(t, "k[x]/(x^2 - 1)", Hochschild(dual(1, 0), 3), 3, p, 2, 0, 0, 0)
			if p > 0 {
				betti(t, "M_2", Hochschild(matrices, 2), 2, p, 1, 0, 0)
			}
		}
	}
	betti(t, "M_2", Hochschild(matrices, 3), 3, 2, 1, 0, 0, 0)
	betti(t, "k[x]/(x^2 - x)", Hochschild(dual(0, 1), 3), 3, 2, 2, 0, 0, 0)
}
