// Package degrees computes two integers of G10 Chapter 1 by counting. Degree
// finds the degree of a simplicial map of spheres from the signed preimages of
// one top simplex (prop:hhgp-simplicial-degree). The file link.go finds the
// linking number of two closed polygons in space by the Gauss integral and by
// signed crossings, and builds the fibres of the maps (z, w) -> [z^a : w^b].
package degrees

import (
	"errors"
	"fmt"
	"sort"
)

// A Complex is a finite ordered simplicial complex of dimension n, given by
// its top simplices. Each facet lists n+1 distinct vertex numbers in
// increasing order, and the vertex order is the order of the numbers.
type Complex [][]int

// ErrNotSphere reports a complex that fails a test that each triangulated
// sphere passes: each face of a facet lies in exactly two facets, the facets
// are joined through faces, and the orientations of neighbours agree.
var ErrNotSphere = errors.New("degrees: the complex fails a test of a triangulated sphere")

func key(v []int) string { return fmt.Sprint(v) }

// face returns the facet s without its vertex number i.
func face(s []int, i int) []int {
	f := make([]int, 0, len(s)-1)
	f = append(f, s[:i]...)
	return append(f, s[i+1:]...)
}

// Orientation returns signs e[k] = +1 or -1 such that the sum of e[k] times
// the facet k is a simplicial cycle. Facet 0 gets +1. If the face d_i of s is
// the face d_j of t, then the coefficient e_s (-1)^i + e_t (-1)^j of the face
// in the boundary must be 0.
func Orientation(K Complex) ([]int, error) {
	// region orientation
	type side struct{ facet, index int }
	faces := map[string][]side{}
	for k, s := range K {
		for i := range s {
			f := key(face(s, i))
			faces[f] = append(faces[f], side{k, i})
		}
	}
	for _, sides := range faces {
		if len(sides) != 2 {
			return nil, ErrNotSphere
		}
	}
	e := make([]int, len(K))
	e[0] = 1
	queue := []int{0}
	for len(queue) > 0 {
		k := queue[0]
		queue = queue[1:]
		for i := range K[k] {
			sides := faces[key(face(K[k], i))]
			other := sides[0]
			if other.facet == k && other.index == i {
				other = sides[1]
			}
			// e_k (-1)^i + e_t (-1)^j = 0 gives e_t = -e_k (-1)^(i+j).
			want := -e[k]
			if (i+other.index)%2 == 1 {
				want = e[k]
			}
			switch e[other.facet] {
			case 0:
				e[other.facet] = want
				queue = append(queue, other.facet)
			case want:
			default:
				return nil, ErrNotSphere
			}
		}
	}
	for _, x := range e {
		if x == 0 {
			return nil, ErrNotSphere
		}
	}
	return e, nil
	// endregion
}

// sortSign sorts a copy of w and returns it with the sign of the sorting
// permutation, the parity of the number of inversions. The sign is 0 if two
// entries are equal.
func sortSign(w []int) ([]int, int) {
	sign := 1
	for i := range w {
		for j := i + 1; j < len(w); j++ {
			switch {
			case w[i] == w[j]:
				return nil, 0
			case w[i] > w[j]:
				sign = -sign
			}
		}
	}
	u := append([]int(nil), w...)
	sort.Ints(u)
	return u, sign
}

// Degree returns the degree of the simplicial map f from K to L, which sends
// the vertex v to f[v], counted at the facet tau of L. Both complexes carry
// the orientations of Orientation. A facet s of K with f(s) = L[tau] adds e_s
// times the sign of the permutation of its vertices, and the sum is multiplied
// by e_tau.
func Degree(K, L Complex, f []int, tau int) (int, error) {
	eK, err := Orientation(K)
	if err != nil {
		return 0, err
	}
	eL, err := Orientation(L)
	if err != nil {
		return 0, err
	}
	return degreeAt(K, L, f, tau, eK, eL)
}

func degreeAt(K, L Complex, f []int, tau int, eK, eL []int) (int, error) {
	// region degree
	target := key(L[tau])
	sum := 0
	for k, s := range K {
		w := make([]int, len(s))
		for i, v := range s {
			w[i] = f[v]
		}
		u, sign := sortSign(w)
		if sign != 0 && key(u) == target {
			sum += eK[k] * sign
		}
	}
	return eL[tau] * sum, nil
	// endregion
}

// Degrees returns the count of Degree at each facet of L. By the proposition
// all the entries are equal.
func Degrees(K, L Complex, f []int) ([]int, error) {
	eK, err := Orientation(K)
	if err != nil {
		return nil, err
	}
	eL, err := Orientation(L)
	if err != nil {
		return nil, err
	}
	d := make([]int, len(L))
	for tau := range L {
		d[tau], _ = degreeAt(K, L, f, tau, eK, eL)
	}
	return d, nil
}

// Polygon returns the circle as the m-gon with the edges {i, i+1 mod m}.
func Polygon(m int) Complex {
	K := make(Complex, m)
	for i := range K {
		a, b := i, (i+1)%m
		if a > b {
			a, b = b, a
		}
		K[i] = []int{a, b}
	}
	return K
}

// CrossPolytope returns the boundary of the cross-polytope in R^(n+1), a
// sphere S^n. The vertex 2i is +e_i and the vertex 2i+1 is -e_i, and a facet
// takes one of the two vertices for each i.
func CrossPolytope(n int) Complex {
	var K Complex
	for mask := 0; mask < 1<<(n+1); mask++ {
		s := make([]int, n+1)
		for i := range s {
			s[i] = 2*i + (mask>>i)&1
		}
		K = append(K, s)
	}
	return K
}

// Suspend returns the suspension of K, with the two new vertices nv and
// nv+1, where nv is larger than each vertex of K.
func Suspend(K Complex, nv int) Complex {
	var S Complex
	for _, top := range []int{nv, nv + 1} {
		for _, s := range K {
			S = append(S, append(append([]int(nil), s...), top))
		}
	}
	return S
}

// Relabel returns K with the vertex v renamed p[v], with each facet sorted
// again.
func Relabel(K Complex, p []int) Complex {
	R := make(Complex, len(K))
	for k, s := range K {
		w := make([]int, len(s))
		for i, v := range s {
			w[i] = p[v]
		}
		sort.Ints(w)
		R[k] = w
	}
	return R
}
