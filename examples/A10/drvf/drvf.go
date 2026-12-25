// Package drvf computes derived functors as in Chapter 4 of A10 Homological
// Algebra: the cohomology of a sheaf of finite dimensional vector spaces on a
// finite space, and the images in a tower of free groups.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package drvf

import (
	"errors"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

// Space is a finite space whose points 0, ..., N-1 have different smallest
// open neighborhoods. Less[y][x] says that y < x: the point y lies in the
// smallest open neighborhood of x, and y is not x.
type Space struct {
	N    int
	Less [][]bool
}

// NewSpace returns the space with the given pairs {y, x} with y < x. The
// relation must be transitive and irreflexive.
func NewSpace(n int, pairs ...[2]int) (Space, error) {
	s := Space{N: n, Less: make([][]bool, n)}
	for y := range s.Less {
		s.Less[y] = make([]bool, n)
	}
	for _, p := range pairs {
		s.Less[p[0]][p[1]] = true
	}
	for x := range n {
		if s.Less[x][x] {
			return s, errors.New("a point is less than itself")
		}
		for y := range n {
			for z := range n {
				if s.Less[x][y] && s.Less[y][z] && !s.Less[x][z] {
					return s, errors.New("the relation is not transitive")
				}
			}
		}
	}
	return s, nil
}

// Chains returns the chains x_0 > ... > x_n of the space, listed by n.
func (s Space) Chains() [][][]int {
	var all [][][]int
	var level [][]int
	for x := range s.N {
		level = append(level, []int{x})
	}
	for len(level) > 0 {
		all = append(all, level)
		var next [][]int
		for _, c := range level {
			for y := range s.N {
				if s.Less[y][c[len(c)-1]] {
					next = append(next, append(slices.Clone(c), y))
				}
			}
		}
		level = next
	}
	return all
}

// Sheaf is a sheaf of vector spaces on a finite space. Dim[x] is the
// dimension of the stalk at x, and Res[{x, y}] is the matrix of the
// restriction from the stalk at x to the stalk at y, for y < x.
type Sheaf struct {
	Space
	Dim []int
	Res map[[2]int]chcx.Matrix
}

// Constant returns the constant sheaf with stalks of dimension 1.
func Constant(s Space) Sheaf {
	f := Sheaf{Space: s, Dim: make([]int, s.N), Res: make(map[[2]int]chcx.Matrix)}
	for x := range s.N {
		f.Dim[x] = 1
		for y := range s.N {
			if s.Less[y][x] {
				f.Res[[2]int{x, y}] = chcx.Identity(1)
			}
		}
	}
	return f
}

// Skyscraper returns the skyscraper sheaf at x with a stalk of dimension 1
// at x. The points y with x <= y have this stalk too.
func Skyscraper(s Space, x int) Sheaf {
	f := Sheaf{Space: s, Dim: make([]int, s.N), Res: make(map[[2]int]chcx.Matrix)}
	for y := range s.N {
		if y == x || s.Less[x][y] {
			f.Dim[y] = 1
		}
	}
	for y := range s.N {
		for z := range s.N {
			if s.Less[z][y] {
				m := chcx.Zero(f.Dim[z], f.Dim[y])
				if f.Dim[z] == 1 && f.Dim[y] == 1 {
					m[0][0] = 1
				}
				f.Res[[2]int{y, z}] = m
			}
		}
	}
	return f
}

// offsets returns the place of the first coordinate of each chain, and the
// dimension of the space of cochains.
func (f Sheaf) offsets(chains [][]int) ([]int, int) {
	at, total := make([]int, len(chains)), 0
	for k, c := range chains {
		at[k] = total
		total += f.Dim[c[len(c)-1]]
	}
	return at, total
}

// Differential returns the matrix of d from the cochains on the chains src
// to the cochains on the chains dst, which have one more point.
func (f Sheaf) Differential(src, dst [][]int) chcx.Matrix {
	from, cols := f.offsets(src)
	to, rows := f.offsets(dst)
	d := chcx.Zero(rows, cols)
	// region differential
	for k, c := range dst {
		sign, end := int64(1), len(c)-1
		for j := range c {
			face := slices.Delete(slices.Clone(c), j, j+1)
			block := chcx.Identity(f.Dim[c[end]])
			if j == end { // the last point goes, so restrict to it
				block = f.Res[[2]int{c[end-1], c[end]}]
			}
			l := slices.IndexFunc(src, func(s []int) bool { return slices.Equal(s, face) })
			for r, row := range block {
				for s, v := range row {
					d[to[k]+r][from[l]+s] += sign * v
				}
			}
			sign = -sign
		}
	}
	// endregion
	return d
}

// Cohomology returns the dimensions of the cohomology groups of the sheaf
// over the field with p elements, in the degrees 0, 1, ....
func Cohomology(f Sheaf, p int64) []int {
	chains := f.Chains()
	h := make([]int, len(chains))
	before := 0
	for n, c := range chains {
		_, dim := f.offsets(c)
		rank := 0
		if n+1 < len(chains) {
			rank = chcx.RankMod(f.Differential(c, chains[n+1]), p)
		}
		h[n] = dim - rank - before
		before = rank
	}
	return h
}

// Shrinks returns the places k > n of a tower of free groups at which the
// image of M_k in M_n is smaller than the image of M_{k-1}. The group M_k is
// Z^{ranks[k]}, and maps[k] is the matrix of M_{k+1} -> M_k.
func Shrinks(ranks []int, maps []chcx.Matrix, n int) ([]int, error) {
	var places []int
	d := chcx.Identity(ranks[n])
	rank, order := ranks[n], int64(1)
	for k := n + 1; k < len(ranks); k++ {
		d = chcx.Mul(d, maps[k-1], ranks[k])
		h, err := chcx.Cohomology(chcx.Complex{Dims: []int{ranks[k], ranks[n]}, Diff: []chcx.Matrix{d}})
		if err != nil {
			return nil, err
		}
		r, t := ranks[n]-h[1].Rank, int64(1)
		for _, m := range h[1].Torsion {
			t *= m
		}
		if r != rank || t != order {
			places = append(places, k)
		}
		rank, order = r, t
	}
	return places, nil
}
