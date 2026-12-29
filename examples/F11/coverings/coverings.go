// Package coverings has the program of F11 Chapter 9. It lists the coverings with a finite fiber of the circle and
// of the figure eight as tuples of permutations, sorts them into classes under conjugation, finds the tuples that
// act transitively, and counts the subgroups of finite index of a free group by the tuples with a chosen sheet. It
// also evaluates the Hopf map of the 3-sphere onto the 2-sphere, and computes the linking number of two of its
// fibers with the double integral of Gauss. A finite model shows examples. It proves no theorem of type theory.
package coverings

import (
	"math"
	"math/cmplx"
	"slices"
)

// region perms
// Perm is a permutation of the points 0 to n-1, given by its list of values.
type Perm []int

// Perms returns the n! permutations of the points 0 to n-1, in lexicographic order.
func Perms(n int) []Perm {
	var out []Perm
	p := make(Perm, n)
	for i := range p {
		p[i] = i
	}
	for {
		out = append(out, slices.Clone(p))
		i := n - 2
		for i >= 0 && p[i] > p[i+1] {
			i--
		}
		if i < 0 {
			return out
		}
		j := n - 1
		for p[j] < p[i] {
			j--
		}
		p[i], p[j] = p[j], p[i]
		slices.Reverse(p[i+1:])
	}
}

// Conj returns the permutation c s c^-1, which sends c(x) to c(s(x)).
func Conj(c, s Perm) Perm {
	out := make(Perm, len(s))
	for x := range s {
		out[c[x]] = c[s[x]]
	}
	return out
}

// Tuples returns all k-tuples of permutations of n points: the actions of the free group on k letters on n points.
func Tuples(n, k int) [][]Perm {
	ps := Perms(n)
	out := [][]Perm{{}}
	for range k {
		var next [][]Perm
		for _, t := range out {
			for _, p := range ps {
				next = append(next, append(slices.Clone(t), p))
			}
		}
		out = next
	}
	return out
}

// endregion

// Transitive reports whether the group that the permutations of t generate moves the point 0 to every point. For
// k = 0 or n = 0 it reports whether n <= 1.
func Transitive(t []Perm, n int) bool {
	if n == 0 {
		return true
	}
	seen := make([]bool, n)
	seen[0] = true
	queue := []int{0}
	count := 1
	for len(queue) > 0 {
		x := queue[0]
		queue = queue[1:]
		for _, p := range t {
			if y := p[x]; !seen[y] {
				seen[y] = true
				count++
				queue = append(queue, y)
			}
		}
	}
	return count == n
}

// key returns a string that names a tuple of permutations.
func key(t []Perm) string {
	b := make([]byte, 0, 16)
	for _, p := range t {
		for _, x := range p {
			b = append(b, byte('0'+x))
		}
		b = append(b, '|')
	}
	return string(b)
}

// region classes
// Orbits returns the number of orbits of the tuples ts under the conjugation of all entries by one permutation of
// the group conj. With conj the full symmetric group these are the classes of coverings without a chosen sheet;
// with the permutations that fix 0 they are the classes of coverings with the sheet 0 chosen.
func Orbits(ts [][]Perm, conj []Perm) int {
	seen := map[string]bool{}
	orbits := 0
	for _, t := range ts {
		if seen[key(t)] {
			continue
		}
		orbits++
		for _, c := range conj {
			u := make([]Perm, len(t))
			for i, p := range t {
				u[i] = Conj(c, p)
			}
			seen[key(u)] = true
		}
	}
	return orbits
}

// endregion

// FixingZero returns the permutations of n points that fix the point 0.
func FixingZero(n int) []Perm {
	var out []Perm
	for _, p := range Perms(n) {
		if n == 0 || p[0] == 0 {
			out = append(out, p)
		}
	}
	return out
}

// Census returns, for the free group on k letters acting on n points: the number of tuples, the number of classes
// under conjugation, the number of transitive tuples, the number of classes of transitive tuples, and the number of
// classes of transitive tuples under the permutations that fix 0, which is the number of subgroups of index n.
func Census(n, k int) (tuples, classes, transitive, transitiveClasses, subgroups int) {
	all := Tuples(n, k)
	var tr [][]Perm
	for _, t := range all {
		if Transitive(t, n) {
			tr = append(tr, t)
		}
	}
	sym := Perms(n)
	return len(all), Orbits(all, sym), len(tr), Orbits(tr, sym), Orbits(tr, FixingZero(n))
}

// Hall returns s_1, ..., s_m, the numbers of subgroups of index 1 to m of the free group on k letters, by the
// recursion of M. Hall: s_n = n (n!)^(k-1) - sum_{j<n} ((n-j)!)^(k-1) s_j.
func Hall(k, m int) []int {
	fact := make([]int, m+1)
	fact[0] = 1
	for i := 1; i <= m; i++ {
		fact[i] = i * fact[i-1]
	}
	pow := func(x, e int) int {
		r := 1
		for range e {
			r *= x
		}
		return r
	}
	s := make([]int, m+1)
	for n := 1; n <= m; n++ {
		s[n] = n * pow(fact[n], k-1)
		for j := 1; j < n; j++ {
			s[n] -= pow(fact[n-j], k-1) * s[j]
		}
	}
	return s[1:]
}

// region xor
// XorJoin returns the join 2 * 2 with the map to the suspension of 2 from the Hopf construction of (2, xor, 0), as
// a graph. The vertices are inl(u) = u and inr(v) = 2 + v, and the edge glue(a, u) joins inl(u) to inr(xor(a, u)),
// after the shear (a, u) -> (u, xor(a, u)). The suspension has the vertices N = 0 and S = 1 and the edges merid(a).
// The map sends inl(u) to N, inr(v) to S, and the edge glue(a, u) to merid(a).
func XorJoin() (edges [][2]int, overEdge []int) {
	for a := range 2 {
		for u := range 2 {
			edges = append(edges, [2]int{u, 2 + (a ^ u)})
			overEdge = append(overEdge, a)
		}
	}
	return edges, overEdge
}

// endregion

// IsCycle reports whether the graph with v vertices and these edges is one cycle through all vertices.
func IsCycle(v int, edges [][2]int) bool {
	if len(edges) != v {
		return false
	}
	deg := make([]int, v)
	adj := make([][]int, v)
	for _, e := range edges {
		deg[e[0]]++
		deg[e[1]]++
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	for _, d := range deg {
		if d != 2 {
			return false
		}
	}
	seen := make([]bool, v)
	stack := []int{0}
	seen[0] = true
	count := 1
	for len(stack) > 0 {
		x := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, y := range adj[x] {
			if !seen[y] {
				seen[y] = true
				count++
				stack = append(stack, y)
			}
		}
	}
	return count == v
}

// Hopf returns h(z, w) = (2 z conj(w), |z|^2 - |w|^2), a point of C x R.
func Hopf(z, w complex128) (complex128, float64) {
	return 2 * z * cmplx.Conj(w), real(z*cmplx.Conj(z)) - real(w*cmplx.Conj(w))
}

// FibrePoint returns a point (z, w) of the unit 3-sphere with h(z, w) = (c, t), for a point (c, t) of the unit
// 2-sphere with t > -1.
func FibrePoint(c complex128, t float64) (complex128, complex128) {
	z := complex(math.Sqrt((1+t)/2), 0)
	return z, cmplx.Conj(c) / (2 * z)
}

// region hopf
// Fibre returns m points of the fiber of h over (c, t), the points (e^(is) z, e^(is) w) for s = 2 pi j / m, sent to
// R^3 by the stereographic projection from the point (0, i) of the 3-sphere.
func Fibre(c complex128, t float64, m int) [][3]float64 {
	z, w := FibrePoint(c, t)
	out := make([][3]float64, m)
	for j := range m {
		l := cmplx.Exp(complex(0, 2*math.Pi*float64(j)/float64(m)))
		a, b := l*z, l*w
		d := 1 - imag(b)
		out[j] = [3]float64{real(a) / d, imag(a) / d, real(b) / d}
	}
	return out
}

// Linking returns the double sum of Gauss for two closed polygons p and q in R^3, with the midpoints and the edge
// vectors of the polygons. For the fibers in the test the error falls by a factor of about 4 when the number of
// points doubles.
func Linking(p, q [][3]float64) float64 {
	sum := 0.0
	for i := range p {
		a0, a1 := p[i], p[(i+1)%len(p)]
		for j := range q {
			b0, b1 := q[j], q[(j+1)%len(q)]
			var r, da, db [3]float64
			for k := range 3 {
				r[k] = (a0[k]+a1[k])/2 - (b0[k]+b1[k])/2
				da[k] = a1[k] - a0[k]
				db[k] = b1[k] - b0[k]
			}
			cross := [3]float64{da[1]*db[2] - da[2]*db[1], da[2]*db[0] - da[0]*db[2], da[0]*db[1] - da[1]*db[0]}
			n := math.Sqrt(r[0]*r[0] + r[1]*r[1] + r[2]*r[2])
			sum += (r[0]*cross[0] + r[1]*cross[1] + r[2]*cross[2]) / (n * n * n)
		}
	}
	return sum / (4 * math.Pi)
}

// endregion
