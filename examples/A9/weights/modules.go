package weights

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/weyl"
)

// A weight is given here by its values p[j] on the coroots of the simple roots, so the fundamental weights are the unit
// vectors. The simple root i is the row c[i] of the Cartan matrix.

// Orbit returns the orbit of the weight p under the Weyl group, with the dominant weight first.
func Orbit(c algebras.Cartan, p []int) [][]int {
	// region orbit
	for i := 0; i < len(p); {
		if p[i] < 0 { // go up, and start again
			p, i = weyl.Reflect(c, p, i), 0
		} else {
			i++
		}
	}
	orbit, found := [][]int{p}, map[string]bool{fmt.Sprint(p): true}
	for n := 0; n < len(orbit); n++ {
		for i, a := range orbit[n] {
			q := weyl.Reflect(c, orbit[n], i)
			if a > 0 && !found[fmt.Sprint(q)] { // a new point below
				found[fmt.Sprint(q)] = true
				orbit = append(orbit, q)
			}
		}
	}
	return orbit
	// endregion
}

// Dominant returns the dominant weights below the dominant weight p, with p first.
func Dominant(c algebras.Cartan, p []int) [][]int {
	// region dominant
	var dominant [][]int
	list, found := [][]int{p}, map[string]bool{fmt.Sprint(p): true}
	for n := 0; n < len(list); n++ {
		isDominant := true
		for j, a := range list[n] {
			isDominant = isDominant && a >= 0
			q := minus(list[n], c[j])
			if a > 0 && !found[fmt.Sprint(q)] {
				found[fmt.Sprint(q)] = true
				list = append(list, q)
			}
		}
		if isDominant {
			dominant = append(dominant, list[n])
		}
	}
	return dominant
	// endregion
}

func minus(p, q []int) []int {
	d := make([]int, len(p))
	for i := range p {
		d[i] = p[i] - q[i]
	}
	return d
}

// space is one weight space of L(lambda), with a basis u_0, u_1, ... For a simple root j, up[j] has the coordinates of
// e_j u_a in row a, and down[j] those of f_j u_a. The spaces above and below are found by their weights.
type space struct {
	weight   []int
	dim      int
	up, down [][][]*big.Rat
}

// Multiplicities returns the dimensions of the weight spaces of the irreducible module L(lambda) for a dominant weight
// lambda. The keys are the weights, printed with fmt.Sprint. It uses the rule
//
//	e_j f_i u = f_i e_j u + delta_ij <weight of u, alpha_i> u
//
// and the fact that a vector of weight other than lambda which all e_j kill is 0. So a vector is known by its images
// under the e_j, and the dimension of a weight space is a rank.
func Multiplicities(c algebras.Cartan, lambda []int) map[string]int {
	l := len(lambda)
	spaces := map[string]*space{fmt.Sprint(lambda): {weight: lambda, dim: 1, up: make([][][]*big.Rat, l), down: make([][][]*big.Rat, l)}}
	dims := map[string]int{fmt.Sprint(lambda): 1}
	raise := func(p []int, j int) *space { // the space of weight p + alpha_j
		q := make([]int, l)
		for k := range q {
			q[k] = p[k] + c[j][k]
		}
		return spaces[fmt.Sprint(q)]
	}
	for level := []*space{spaces[fmt.Sprint(lambda)]}; len(level) > 0; {
		var next []*space
		seen := map[string]bool{}
		for _, s := range level {
			for i := range lambda {
				nu := minus(s.weight, c[i])
				if seen[fmt.Sprint(nu)] {
					continue
				}
				seen[fmt.Sprint(nu)] = true
				if t := lower(c, nu, raise); t.dim > 0 {
					spaces[fmt.Sprint(nu)], dims[fmt.Sprint(nu)] = t, t.dim
					next = append(next, t)
				}
			}
		}
		level = next
	}
	return dims
}

// lower builds the weight space of weight nu from the spaces above it, and sets their maps down.
func lower(c algebras.Cartan, nu []int, raise func([]int, int) *space) *space {
	l := len(nu)
	above, start, width := make([]*space, l), make([]int, l), 0
	for j := range nu {
		above[j], start[j] = raise(nu, j), width
		if above[j] != nil {
			width += above[j].dim
		}
	}
	var rows [][]*big.Rat // the images of the vectors f_i u under all e_j
	for i, a := range above {
		for k := 0; a != nil && k < a.dim; k++ {
			row := make([]*big.Rat, width)
			for n := range row {
				row[n] = new(big.Rat)
			}
			row[start[i]+k].SetInt64(int64(a.weight[i]))
			for j, b := range above {
				top := raise(a.weight, j)
				if b == nil || top == nil {
					continue
				}
				for m, x := range a.up[j][k] { // e_j u_k = sum of x times basis vector m of top
					for n, y := range top.down[i][m] {
						row[start[j]+n].Add(row[start[j]+n], new(big.Rat).Mul(x, y))
					}
				}
			}
			rows = append(rows, row)
		}
	}
	basis, pivots := reduce(rows)
	t := &space{weight: nu, dim: len(basis), up: make([][][]*big.Rat, l), down: make([][][]*big.Rat, l)}
	r := 0
	for i, a := range above {
		if a == nil {
			continue
		}
		for _, b := range basis {
			t.up[i] = append(t.up[i], b[start[i]:start[i]+a.dim])
		}
		for k := 0; k < a.dim; k++ { // the entries at the pivots are the coordinates
			var x []*big.Rat
			for _, n := range pivots {
				x = append(x, rows[r][n])
			}
			a.down[i] = append(a.down[i], x)
			r++
		}
	}
	return t
}

// reduce returns the nonzero rows of the reduced echelon form of the rows, and the columns of the pivots.
func reduce(rows [][]*big.Rat) (basis [][]*big.Rat, pivots []int) {
	m := make([][]*big.Rat, len(rows))
	for i, row := range rows {
		for _, x := range row {
			m[i] = append(m[i], new(big.Rat).Set(x))
		}
	}
	for n := 0; len(m) > 0 && n < len(m[0]); n++ {
		r := len(pivots)
		p := r
		for p < len(m) && m[p][n].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inverse := new(big.Rat).Inv(m[r][n])
		for _, x := range m[r] {
			x.Mul(x, inverse)
		}
		for i := range m {
			if f := new(big.Rat).Set(m[i][n]); i != r && f.Sign() != 0 {
				for k, x := range m[i] {
					x.Sub(x, new(big.Rat).Mul(f, m[r][k]))
				}
			}
		}
		pivots = append(pivots, n)
	}
	return m[:len(pivots)], pivots
}

// Dimension returns the dimension of L(lambda): the sum over the dominant weights mu below lambda of the multiplicity of
// mu times the size of its orbit.
func Dimension(c algebras.Cartan, lambda []int) int {
	dims, sum := Multiplicities(c, lambda), 0
	for _, mu := range Dominant(c, lambda) {
		sum += dims[fmt.Sprint(mu)] * len(Orbit(c, mu))
	}
	return sum
}
