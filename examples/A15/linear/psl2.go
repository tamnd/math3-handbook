package linear

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// Group is a group of fractional linear maps x -> (ax + b)/(cx + d) of the
// projective line over a field, possibly with a power of the Frobenius map
// before them. All its elements are listed, the identity first.
type Group struct {
	F     *Field
	Elems []perm.Perm
	at    map[string]int
}

// Semilinear returns the permutation x -> (ay + b)/(cy + d) of the points
// 0, 1, ..., q-1, infinity = q, where y is x after k Frobenius maps.
func (f *Field) Semilinear(a, b, c, d, k int) perm.Perm {
	g := f.OnPoints(Mat{{a, b}, {c, d}})[0]
	h := make(perm.Perm, f.Q+1)
	for x := range h {
		y := x
		for range k {
			if y < f.Q {
				y = f.Frobenius(y)
			}
		}
		h[x] = g[y]
	}
	return h
}

// Generate lists the group that gens generate.
func (f *Field) Generate(gens ...perm.Perm) *Group {
	id := perm.Identity(f.Q + 1)
	g := &Group{f, []perm.Perm{id}, map[string]int{id.Key(): 0}}
	for k := 0; k < len(g.Elems); k++ {
		for _, s := range gens {
			x := perm.Mul(s, g.Elems[k])
			if _, ok := g.at[x.Key()]; !ok {
				g.at[x.Key()] = len(g.Elems)
				g.Elems = append(g.Elems, x)
			}
		}
	}
	return g
}

// PSL2 lists the elements of PSL_2(q) as permutations of q+1 points.
func (f *Field) PSL2() *Group { return f.Generate(f.OnPoints(f.SL(2)...)...) }

// Fixed counts the fixed points of x.
func Fixed(x perm.Perm) (n int) {
	for i, y := range x {
		if i == y {
			n++
		}
	}
	return n
}

// Classes returns the conjugacy classes, as lists of numbers of elements.
func (g *Group) Classes() (cs [][]int) {
	seen := make([]bool, len(g.Elems))
	for i, x := range g.Elems {
		if seen[i] {
			continue
		}
		var c []int
		for _, s := range g.Elems {
			if j := g.at[perm.Mul(perm.Mul(s, x), s.Inv()).Key()]; !seen[j] {
				seen[j] = true
				c = append(c, j)
			}
		}
		cs = append(cs, c)
	}
	return cs
}

// Generating counts the pairs (x, y) of elements that generate the group. For
// one x of each class it tries one y of each orbit of the centralizer of x.
func (g *Group) Generating() (pairs int) {
	order := big.NewInt(int64(len(g.Elems)))
	for _, c := range g.Classes() {
		x := g.Elems[c[0]]
		var central []perm.Perm
		for _, s := range g.Elems {
			if perm.Equal(perm.Mul(s, x), perm.Mul(x, s)) {
				central = append(central, s)
			}
		}
		seen := make([]bool, len(g.Elems))
		for i, y := range g.Elems {
			if seen[i] {
				continue
			}
			size := 0
			for _, s := range central {
				if j := g.at[perm.Mul(perm.Mul(s, y), s.Inv()).Key()]; !seen[j] {
					seen[j] = true
					size++
				}
			}
			if permgroup.New(g.F.Q+1, []perm.Perm{x, y}).Order().Cmp(order) == 0 {
				pairs += len(c) * size
			}
		}
	}
	return pairs
}
