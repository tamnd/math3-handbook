// Package dbcx computes the spectral sequences of a double complex over a
// field with p elements, as in Chapter 9 of A10 Homological Algebra. The
// pages of a filtered complex come from the ranks of blocks of its
// differential, and a staircase finds one differential d_r on one element.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package dbcx

import "github.com/tamnd/math3-handbook/examples/A10/chcx"

// Filtered is a complex over the field with Prime elements. Each basis
// element has a layer: Layer[n][i] belongs to the element i of degree n. The
// subcomplex F^p has the basis elements of the layers p, p+1, ...
type Filtered struct {
	Prime int64
	C     chcx.Complex
	Layer map[int][]int
}

// First returns the total complex of c with the filtration by columns.
func First(c chcx.Double, prime int64) Filtered {
	return filtered(c, prime, func(p, q int) int { return p })
}

// Second returns the total complex of c with the filtration by rows.
func Second(c chcx.Double, prime int64) Filtered {
	return filtered(c, prime, func(p, q int) int { return q })
}

func filtered(c chcx.Double, prime int64, layer func(p, q int) int) Filtered {
	f := Filtered{Prime: prime, C: chcx.Total(c), Layer: map[int][]int{}}
	lo, hi := columns(c)
	for n := f.C.Low; n <= f.C.High(); n++ {
		for p := lo; p <= hi; p++ {
			for i := 0; i < c.Dims[[2]int{p, n - p}]; i++ {
				f.Layer[n] = append(f.Layer[n], layer(p, n-p))
			}
		}
	}
	return f
}

// columns returns the first and the last column of c that is not 0.
func columns(c chcx.Double) (lo, hi int) {
	first := true
	for k, d := range c.Dims {
		if d == 0 {
			continue
		}
		if first || k[0] < lo {
			lo = k[0]
		}
		if first || k[0] > hi {
			hi = k[0]
		}
		first = false
	}
	return lo, hi
}

// z returns the dimension of the space of the x in F^p C^n with dx in
// F^{p+r} C.
func (f Filtered) z(r, p, n int) int {
	d := f.C.D(n)
	dim := 0
	var cols []int
	for j, l := range f.Layer[n] {
		if l >= p {
			dim++
			cols = append(cols, j)
		}
	}
	var block chcx.Matrix
	for i, l := range f.Layer[n+1] {
		if l >= p+r {
			continue
		}
		row := make([]int64, len(cols))
		for k, j := range cols {
			row[k] = d[i][j]
		}
		block = append(block, row)
	}
	return dim - chcx.RankMod(block, f.Prime)
}

// Page returns the dimension of E_r at the layer p and the total degree n,
// for r >= 1.
//
// region page
func (f Filtered) Page(r, p, n int) int {
	return f.z(r, p, n) - f.z(r-1, p+1, n) - f.z(r-1, p-r+1, n-1) + f.z(r, p-r+1, n-1)
}

// endregion

// Limit returns the sum of the dimensions of the limit page in the total
// degree n.
func (f Filtered) Limit(n int) int {
	lo, hi := f.layers()
	sum := 0
	for p := lo; p <= hi; p++ {
		sum += f.Page(hi-lo+1, p, n)
	}
	return sum
}

// layers returns the first and the last layer.
func (f Filtered) layers() (lo, hi int) {
	first := true
	for _, ls := range f.Layer {
		for _, l := range ls {
			if first || l < lo {
				lo = l
			}
			if first || l > hi {
				hi = l
			}
			first = false
		}
	}
	return lo, hi
}

// Cohomology returns the dimension of H^n from the ranks of the differential.
func (f Filtered) Cohomology(n int) int {
	return f.C.Dim(n) - chcx.RankMod(f.C.D(n), f.Prime) - chcx.RankMod(f.C.D(n-1), f.Prime)
}
