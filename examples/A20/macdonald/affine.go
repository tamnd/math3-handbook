package macdonald

import (
	"fmt"
	"sort"
)

// MaxRank is the largest rank for the identity in Z[P][[q]].
const MaxRank = 4

// Weight is a weight λ = Σ λ_i ω_i of the finite type, by its coordinates λ_i = ⟨λ, α_i^∨⟩.
type Weight [MaxRank]int

// Poly is a Laurent polynomial Σ c_λ e^λ in Z[P].
type Poly map[Weight]int64

func (p Poly) addAt(w Weight, x int64) {
	if x == 0 {
		return
	}
	if v := add(p[w], x); v == 0 {
		delete(p, w)
	} else {
		p[w] = v
	}
}

// Equal reports whether p and r are equal.
func (p Poly) Equal(r Poly) bool {
	if len(p) != len(r) {
		return false
	}
	for w, x := range p {
		if r[w] != x {
			return false
		}
	}
	return true
}

// AtOne returns the sum of the coefficients, the value at e^λ = 1.
func (p Poly) AtOne() int64 {
	var s int64
	for _, x := range p {
		s = add(s, x)
	}
	return s
}

// String lists the terms in a fixed order.
func (p Poly) String() string {
	var ws []Weight
	for w := range p {
		ws = append(ws, w)
	}
	sort.Slice(ws, func(i, j int) bool { return fmt.Sprint(ws[i]) < fmt.Sprint(ws[j]) })
	s := ""
	for _, w := range ws {
		s += fmt.Sprintf("%+d e%v ", p[w], w)
	}
	return s
}

// weight returns the coordinates of the root-lattice vector Σ β_j α_j: λ_i = Σ_j a_ij β_j.
func (f *Finite) weight(beta []int) Weight {
	var w Weight
	for i := range f.A {
		for j := range f.A {
			w[i] += f.A[i][j] * beta[j]
		}
	}
	return w
}

// element is an element of the finite Weyl group, as a word: w = r_Letter Parent.
type element struct {
	parent, letter, length int
}

// weyl returns the finite Weyl group, by a search from ρ̇, which has a trivial stabilizer.
func (f *Finite) weyl() []element {
	l := len(f.A)
	var rho Weight
	for i := range l {
		rho[i] = 1
	}
	seen := map[Weight]bool{rho: true}
	ws := []element{{parent: -1}}
	imgs := []Weight{rho}
	for k := 0; k < len(ws); k++ {
		for i := range l {
			v := f.reflect(i, imgs[k])
			if !seen[v] {
				seen[v] = true
				ws = append(ws, element{parent: k, letter: i, length: ws[k].length + 1})
				imgs = append(imgs, v)
			}
		}
	}
	return ws
}

// reflect returns r_i λ = λ - λ_i α_i; the coordinates of α_i are the column i of A.
func (f *Finite) reflect(i int, v Weight) Weight {
	c := v[i]
	for k := range f.A {
		v[k] -= c * f.A[k][i]
	}
	return v
}

func (f *Finite) apply(ws []element, k int, v Weight) Weight {
	var word []int // the letters of w, from the left
	for ; ws[k].parent >= 0; k = ws[k].parent {
		word = append(word, ws[k].letter)
	}
	for i := len(word) - 1; i >= 0; i-- {
		v = f.reflect(word[i], v)
	}
	return v
}

// region chi
// Chi returns χ̇(λ) = A_{λ+ρ̇} / A_{ρ̇} for any weight λ, as a Laurent polynomial. It forms e^{-ρ̇} A_{λ+ρ̇} and divides
// it by 1 - e^{-α} for each α > 0, one root at a time. Each quotient is exact, since the factors are prime in Z[P].
func (f *Finite) Chi(lambda Weight) Poly {
	ws := f.weyl()
	var mu Weight
	for i := range f.A {
		mu[i] = lambda[i] + 1
	}
	p := Poly{}
	for k, e := range ws {
		v := f.apply(ws, k, mu)
		for i := range f.A {
			v[i]--
		}
		x := int64(1)
		if e.length%2 == 1 {
			x = -1
		}
		p.addAt(v, x)
	}
	for _, r := range f.Pos {
		p = divide(p, f.weight(r))
	}
	return p
}

// endregion

// divide returns g = p / (1 - e^{-α}), so that g(μ) = Σ_{k>=0} p(μ + kα). It panics if the quotient is not a
// Laurent polynomial.
func divide(p Poly, alpha Weight) Poly {
	piv := 0
	for alpha[piv] == 0 {
		piv++
	}
	// Each line μ + Zα has a unique point whose coordinate piv lies in [0, |α_piv|).
	type pt struct {
		t int
		x int64
	}
	lines := map[Weight][]pt{}
	for w, x := range p {
		t := floorDiv(w[piv], alpha[piv])
		var base Weight
		for i := range base {
			base[i] = w[i] - t*alpha[i]
		}
		lines[base] = append(lines[base], pt{t, x})
	}
	g := Poly{}
	for base, ps := range lines {
		sort.Slice(ps, func(i, j int) bool { return ps[i].t > ps[j].t })
		var run int64
		for k, q := range ps {
			run = add(run, q.x)
			next := ps[len(ps)-1].t - 1
			if k+1 < len(ps) {
				next = ps[k+1].t
			}
			for t := q.t; t > next; t-- {
				var w Weight
				for i := range w {
					w[i] = base[i] + t*alpha[i]
				}
				g.addAt(w, run)
			}
		}
		if run != 0 {
			panic("macdonald: the division by 1 - e^{-α} is not exact")
		}
	}
	return g
}

func floorDiv(a, b int) int {
	q := a / b
	if (a%b != 0) && ((a < 0) != (b < 0)) {
		q--
	}
	return q
}

// region affine
// AffineSide returns Π_{n=1}^{N} (1 - q^n)^ℓ Π_{α ∈ Φ} (1 - q^n e^α), the left side of the Macdonald identity,
// up to q^N, as one Laurent polynomial for each power of q.
func (f *Finite) AffineSide(n int) []Poly {
	s := make([]Poly, n+1)
	for k := range s {
		s[k] = Poly{}
	}
	s[0][Weight{}] = 1
	mulBy := func(e int, mu Weight) { // multiply by 1 - q^e e^μ
		for k := n; k >= e; k-- {
			for w, x := range s[k-e] {
				var v Weight
				for i := range v {
					v[i] = w[i] + mu[i]
				}
				s[k].addAt(v, -x)
			}
		}
	}
	for m := 1; m <= n; m++ {
		for range f.A {
			mulBy(m, Weight{})
		}
		for _, r := range f.Pos {
			a := f.weight(r)
			var neg Weight
			for i := range a {
				neg[i] = -a[i]
			}
			mulBy(m, a)
			mulBy(m, neg)
		}
	}
	return s
}

// SumSide returns Σ_β q^{n(β)} χ̇(h^∨β) up to q^N, the right side of the Macdonald identity.
func (f *Finite) SumSide(n int) []Poly {
	s := make([]Poly, n+1)
	for k := range s {
		s[k] = Poly{}
	}
	for _, t := range f.Terms(n) {
		b := make([]int, len(t.Beta))
		for i, x := range t.Beta {
			b[i] = int(f.HDual) * x
		}
		for w, x := range f.Chi(f.weight(b)) {
			s[t.N].addAt(w, x)
		}
	}
	return s
}

// endregion
