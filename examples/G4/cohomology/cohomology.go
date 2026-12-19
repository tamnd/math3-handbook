// Package cohomology computes two invariants of G4, Chapter 10. The first is the list of Betti numbers of a finite
// simplicial complex, over the rationals and over the field with two elements, from the ranks of its boundary
// matrices (alg:drc-betti). The second is the degree of a smooth map of the sphere S^2 to itself, as the sum of the
// signs of the Jacobian determinants at the preimages of a regular value (alg:drc-degree).
package cohomology

import (
	"fmt"
	"math"
	"math/big"
	"math/cmplx"
	"sort"
)

// Simplex is a simplex of a complex, given by its vertices in increasing order.
type Simplex []int

// Complex is a finite simplicial complex. Faces[k] lists its k-simplices, each sorted, without repeats.
type Complex struct {
	Faces [][]Simplex
}

func key(s Simplex) string { return fmt.Sprint([]int(s)) }

// FromTop builds the complex of all the faces of the given simplices.
func FromTop(top [][]int) Complex {
	seen := map[string]bool{}
	var faces [][]Simplex
	for _, t := range top {
		s := append([]int(nil), t...)
		sort.Ints(s)
		for mask := 1; mask < 1<<len(s); mask++ {
			var f Simplex
			for i, v := range s {
				if mask&(1<<i) != 0 {
					f = append(f, v)
				}
			}
			if seen[key(f)] {
				continue
			}
			seen[key(f)] = true
			for len(faces) < len(f) {
				faces = append(faces, nil)
			}
			faces[len(f)-1] = append(faces[len(f)-1], f)
		}
	}
	for _, fs := range faces {
		sort.Slice(fs, func(i, j int) bool { return key(fs[i]) < key(fs[j]) })
	}
	return Complex{faces}
}

// region betti
// Boundary is the matrix of the boundary map from the k-chains to the (k-1)-chains, for k >= 1. The column of the
// k-simplex [v0, ..., vk] has the entry (-1)^i in the row of the face without vi, and 0 elsewhere.
func (c Complex) Boundary(k int) [][]int {
	row := map[string]int{}
	for i, f := range c.Faces[k-1] {
		row[key(f)] = i
	}
	m := make([][]int, len(c.Faces[k-1]))
	for i := range m {
		m[i] = make([]int, len(c.Faces[k]))
	}
	for j, s := range c.Faces[k] {
		for i := range s {
			face := append(append(Simplex(nil), s[:i]...), s[i+1:]...)
			m[row[key(face)]][j] = 1 - 2*(i%2)
		}
	}
	return m
}

// Betti returns b_0, ..., b_d over the field of the rank function: b_k = n_k - r_k - r_(k+1), where n_k is the
// number of k-simplices, r_k is the rank of the boundary matrix of degree k, and r_0 = r_(d+1) = 0.
func (c Complex) Betti(rank func([][]int) int) []int {
	d := len(c.Faces) - 1
	r := make([]int, d+2)
	for k := 1; k <= d; k++ {
		r[k] = rank(c.Boundary(k))
	}
	b := make([]int, d+1)
	for k := 0; k <= d; k++ {
		b[k] = len(c.Faces[k]) - r[k] - r[k+1]
	}
	return b
}

// endregion

// RankQ is the rank of an integer matrix over the rationals, by Gaussian elimination in exact arithmetic.
func RankQ(m [][]int) int {
	a := make([][]*big.Rat, len(m))
	for i, row := range m {
		a[i] = make([]*big.Rat, len(row))
		for j, x := range row {
			a[i][j] = big.NewRat(int64(x), 1)
		}
	}
	return eliminate(len(a), func(i, j int) bool { return a[i][j].Sign() != 0 }, func(i, j int) { a[i], a[j] = a[j], a[i] },
		func(i, p, j int) {
			f := new(big.Rat).Quo(a[i][j], a[p][j])
			for l := j; l < len(a[i]); l++ {
				a[i][l].Sub(a[i][l], new(big.Rat).Mul(f, a[p][l]))
			}
		}, cols(m))
}

// RankZ2 is the rank of an integer matrix over the field with two elements, after each entry is reduced mod 2.
func RankZ2(m [][]int) int {
	a := make([][]int, len(m))
	for i, row := range m {
		a[i] = make([]int, len(row))
		for j, x := range row {
			a[i][j] = x & 1
		}
	}
	return eliminate(len(a), func(i, j int) bool { return a[i][j] != 0 }, func(i, j int) { a[i], a[j] = a[j], a[i] },
		func(i, p, j int) {
			for l := j; l < len(a[i]); l++ {
				a[i][l] ^= a[p][l]
			}
		}, cols(m))
}

func cols(m [][]int) int {
	if len(m) == 0 {
		return 0
	}
	return len(m[0])
}

// eliminate runs Gaussian elimination on n rows and the given number of columns, and returns the number of pivots.
// nonzero tests an entry, swap exchanges two rows, and clear(i, p, j) clears the entry (i, j) with the pivot row p.
func eliminate(n int, nonzero func(i, j int) bool, swap func(i, j int), clear func(i, p, j int), ncols int) int {
	rank := 0
	for j := 0; j < ncols && rank < n; j++ {
		p := -1
		for i := rank; i < n; i++ {
			if nonzero(i, j) {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		swap(rank, p)
		for i := rank + 1; i < n; i++ {
			if nonzero(i, j) {
				clear(i, rank, j)
			}
		}
		rank++
	}
	return rank
}

// JacobianDet is the determinant of the real 2 x 2 derivative of F at z, by central differences.
func JacobianDet(F func(complex128) complex128, z complex128) float64 {
	h := 1e-6 * math.Max(1, cmplx.Abs(z))
	fx := (F(z+complex(h, 0)) - F(z-complex(h, 0))) / complex(2*h, 0)
	fy := (F(z+complex(0, h)) - F(z-complex(0, h))) / complex(2*h, 0)
	return real(fx)*imag(fy) - imag(fx)*real(fy)
}

// newton solves F(z) = w from the start z by Newton's method in R^2, and reports whether it converged.
func newton(F func(complex128) complex128, w, z complex128) (complex128, bool) {
	for it := 0; it < 100; it++ {
		e := F(z) - w
		if cmplx.Abs(e) < 1e-13*(1+cmplx.Abs(w)) {
			return z, true
		}
		h := 1e-7 * math.Max(1, cmplx.Abs(z))
		fx := (F(z+complex(h, 0)) - F(z-complex(h, 0))) / complex(2*h, 0)
		fy := (F(z+complex(0, h)) - F(z-complex(0, h))) / complex(2*h, 0)
		det := real(fx)*imag(fy) - imag(fx)*real(fy)
		if det == 0 || math.IsNaN(det) || math.IsInf(det, 0) {
			return z, false
		}
		dx := (imag(fy)*real(e) - real(fy)*imag(e)) / det
		dy := (real(fx)*imag(e) - imag(fx)*real(e)) / det
		z -= complex(dx, dy)
		if cmplx.Abs(z) > 1e6 || cmplx.IsNaN(z) {
			return z, false
		}
	}
	return z, false
}

// region degree
// Degree is the degree of a smooth map of S^2 to itself, given in the stereographic chart from the north pole as a
// map F of the complex plane. The value w must be regular, with no preimage at the pole. Newton's method runs from
// a polar grid of starting points; solutions closer than 1e-7 count once. Each solution adds the sign of det dF.
func Degree(F func(complex128) complex128, w complex128) (int, []complex128) {
	var roots []complex128
	for r := 0.03; r < 40; r *= 1.25 {
		for k := 0; k < 36; k++ {
			start := cmplx.Rect(r, 2*math.Pi*(float64(k)+0.5)/36)
			z, ok := newton(F, w, start)
			if ok && !near(roots, z) {
				roots = append(roots, z)
			}
		}
	}
	deg := 0
	for _, z := range roots {
		if JacobianDet(F, z) > 0 {
			deg++
		} else {
			deg--
		}
	}
	return deg, roots
}

// endregion

func near(roots []complex128, z complex128) bool {
	for _, r := range roots {
		if cmplx.Abs(r-z) < 1e-7*math.Max(1, cmplx.Abs(z)) {
			return true
		}
	}
	return false
}

// Antipodal is the antipodal map p -> -p of S^2 in the stereographic chart from the north pole: z -> -1/conj(z).
func Antipodal(z complex128) complex128 { return -1 / cmplx.Conj(z) }
