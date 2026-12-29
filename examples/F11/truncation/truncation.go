// Package truncation has the program of F11 Chapter 7. It computes the classes of a relation on a finite set, the
// table of the connectivity of joins of spheres, the first homology of finite models of these joins, and the images of
// maps between finite sets. A finite model shows examples. It proves no theorem of type theory.
package truncation

// region quotient
// Quotient returns the classes of the equivalence relation that r generates
// on the points 0 to n-1. Each class is sorted, and the classes are sorted
// by their least element.
func Quotient(n int, r func(a, b int) bool) [][]int {
	parent := make([]int, n)
	for i := range parent {
		parent[i] = i
	}
	find := func(a int) int {
		for parent[a] != a {
			a = parent[a]
		}
		return a
	}
	for a := range n {
		for b := range n {
			if !r(a, b) {
				continue
			}
			pa, pb := find(a), find(b)
			if pa < pb {
				parent[pb] = pa
			} else if pb < pa {
				parent[pa] = pb
			}
		}
	}
	index := map[int]int{}
	var classes [][]int
	for a := range n {
		root := find(a)
		k, ok := index[root]
		if !ok {
			k = len(classes)
			index[root] = k
			classes = append(classes, nil)
		}
		classes[k] = append(classes[k], a)
	}
	return classes
}

// endregion

// region join
// SphereConnectivity returns n-1, the connectivity of the sphere S^n by
// cor:trnc-spheres.
func SphereConnectivity(n int) int { return n - 1 }

// JoinBound returns n+m+2, the connectivity of a join of an n-connected
// and an m-connected type by thm:trnc-join-connectivity.
func JoinBound(n, m int) int { return n + m + 2 }

// JoinTable returns the connectivity of S^m * S^n from the join theorem,
// for 0 <= m, n < size. It also reports whether each entry equals the
// connectivity of S^(m+n+1).
func JoinTable(size int) ([][]int, bool) {
	t := make([][]int, size)
	agree := true
	for m := range size {
		t[m] = make([]int, size)
		for n := range size {
			t[m][n] = JoinBound(SphereConnectivity(m), SphereConnectivity(n))
			if t[m][n] != SphereConnectivity(m+n+1) {
				agree = false
			}
		}
	}
	return t, agree
}

// endregion

// region images
// Image returns the sorted list of the values of the map f from the points
// 0 to len(f)-1 to the points 0 to k-1.
func Image(f []int, k int) []int {
	in := make([]bool, k)
	for _, b := range f {
		in[b] = true
	}
	var im []int
	for b, ok := range in {
		if ok {
			im = append(im, b)
		}
	}
	return im
}

// ImageCounts returns a list c with c[s] the number of maps from n points
// to k points whose image has s points.
func ImageCounts(n, k int) []int {
	counts := make([]int, k+1)
	if k == 0 {
		if n == 0 {
			counts[0] = 1
		}
		return counts
	}
	f := make([]int, n)
	for {
		counts[len(Image(f, k))]++
		i := 0
		for i < n && f[i] == k-1 {
			f[i] = 0
			i++
		}
		if i == n {
			return counts
		}
		f[i]++
	}
}

// LeastSubset reports whether the image of f is the least subset of the
// points 0 to k-1 through which f factors. A subset is a bit mask, and f
// factors through it if the mask contains every value of f.
func LeastSubset(f []int, k int) bool {
	im := 0
	for _, b := range Image(f, k) {
		im |= 1 << b
	}
	for s := 0; s < 1<<k; s++ {
		factors := true
		for _, b := range f {
			if s&(1<<b) == 0 {
				factors = false
			}
		}
		if s == im && !factors {
			return false
		}
		if factors && im&^s != 0 {
			return false
		}
	}
	return true
}

// endregion
