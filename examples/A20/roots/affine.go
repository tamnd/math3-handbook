package roots

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A20/cartan"
)

// This file serves A20, Chapter 4, "Real and imaginary roots and the Weyl group".

// Affine holds an untwisted affine matrix with the indices 0, ..., l, its marks and comarks, and the normalized
// form on h*. A vector of h* has the coordinates (c_0, ..., c_l, c_Lambda) on alpha_0, ..., alpha_l, Lambda_0.
type Affine struct {
	A              cartan.Matrix
	Marks, Comarks []int
	gram           [][]*big.Rat
}

// Vec is a vector of h* in the basis alpha_0, ..., alpha_l, Lambda_0.
type Vec []*big.Rat

// NewAffine builds the normalized form: (alpha_i | alpha_j) = a_i^vee a_ij / a_i, (alpha_i | Lambda_0) =
// delta_i0 / a_0 and (Lambda_0 | Lambda_0) = 0. The matrix must have a_0 = a_0^vee = 1.
func NewAffine(a cartan.Matrix) *Affine {
	marks, comarks := cartan.Marks(a)
	n := len(a)
	g := make([][]*big.Rat, n+1)
	for i := range g {
		g[i] = make([]*big.Rat, n+1)
		for j := range g[i] {
			g[i][j] = new(big.Rat)
		}
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			g[i][j].SetFrac64(int64(comarks[i]*a[i][j]), int64(marks[i]))
		}
	}
	g[0][n].SetFrac64(1, int64(marks[0]))
	g[n][0].SetFrac64(1, int64(marks[0]))
	return &Affine{A: a, Marks: marks, Comarks: comarks, gram: g}
}

// FromRoot embeds a root as a vector of h*.
func (af *Affine) FromRoot(v Root) Vec {
	out := make(Vec, len(af.A)+1)
	for i := range out {
		out[i] = new(big.Rat)
		if i < len(v) {
			out[i].SetInt64(int64(v[i]))
		}
	}
	return out
}

// Form returns (x | y).
func (af *Affine) Form(x, y Vec) *big.Rat {
	s, t := new(big.Rat), new(big.Rat)
	for i := range x {
		for j := range y {
			t.Mul(x[i], af.gram[i][j])
			t.Mul(t, y[j])
			s.Add(s, t)
		}
	}
	return s
}

// Delta returns the null root, with the marks as coefficients.
func (af *Affine) Delta() Vec { return af.FromRoot(Root(af.Marks)) }

// Theta returns delta - alpha_0, the highest root of the finite part.
func (af *Affine) Theta() Root {
	t := append(Root(nil), af.Marks...)
	t[0]--
	return t
}

// pairCoroot returns <x, alpha_i^vee>: a_ij on alpha_j and delta_i0 on Lambda_0.
func (af *Affine) pairCoroot(x Vec, i int) *big.Rat {
	s, t := new(big.Rat), new(big.Rat)
	n := len(af.A)
	for j := 0; j < n; j++ {
		t.SetInt64(int64(af.A[i][j]))
		t.Mul(t, x[j])
		s.Add(s, t)
	}
	if i == 0 {
		s.Add(s, x[n])
	}
	return s
}

// ReflectVec returns r_i(x) = x - <x, alpha_i^vee> alpha_i on h*.
func (af *Affine) ReflectVec(i int, x Vec) Vec {
	out := clone(x)
	out[i].Sub(out[i], af.pairCoroot(x, i))
	return out
}

// ApplyWord applies r_{w[0]} r_{w[1]} ... r_{w[k-1]} to x, the last letter first.
func (af *Affine) ApplyWord(word []int, x Vec) Vec {
	for k := len(word) - 1; k >= 0; k-- {
		x = af.ReflectVec(word[k], x)
	}
	return x
}

// ThetaReflection returns a word in r_1, ..., r_l for r_theta. It lowers theta to a simple root alpha_j by the r_i
// with i >= 1, so theta = u(alpha_j) and r_theta = u r_j u^{-1}.
func (af *Affine) ThetaReflection() []int {
	v := af.Theta()
	var u []int
	for Height(v) > 1 {
		for i := 1; i < len(af.A); i++ {
			if Pair(af.A, v, i) > 0 {
				v = Reflect(af.A, i, v)
				u = append([]int{i}, u...)
				break
			}
		}
	}
	j := 0
	for k, x := range v {
		if x == 1 {
			j = k
		}
	}
	word := append([]int(nil), u...)
	word = append(word, j)
	for k := len(u) - 1; k >= 0; k-- {
		word = append(word, u[k])
	}
	return word
}

// region translation
// Translate returns t_beta(x) = x + <x, K> beta - ((x | beta) + (beta | beta) <x, K> / 2) delta, for beta in the
// span of alpha_1, ..., alpha_l. Here <x, K> = (x | delta).
func (af *Affine) Translate(beta, x Vec) Vec {
	k := af.Form(x, af.Delta())
	c := new(big.Rat).Mul(af.Form(beta, beta), k)
	c.Quo(c, big.NewRat(2, 1))
	c.Add(c, af.Form(x, beta))
	out := clone(x)
	d := af.Delta()
	t := new(big.Rat)
	for i := range out {
		t.Mul(k, beta[i])
		out[i].Add(out[i], t)
		t.Mul(c, d[i])
		out[i].Sub(out[i], t)
	}
	return out
}

// endregion translation

func clone(x Vec) Vec {
	out := make(Vec, len(x))
	for i := range x {
		out[i] = new(big.Rat).Set(x[i])
	}
	return out
}

// Equal reports whether two vectors agree.
func Equal(x, y Vec) bool {
	for i := range x {
		if x[i].Cmp(y[i]) != 0 {
			return false
		}
	}
	return true
}
