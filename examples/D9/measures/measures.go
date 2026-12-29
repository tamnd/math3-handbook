// Package measures has the programs of D9 Chapter 3. For a Boolean function given by its table of values it computes
// the sensitivity s(f), the block sensitivity bs(f), the certificate complexities C(f), C^0(f) and C^1(f), the depth
// D(f) of the best decision tree and the Fourier degree deg f. It also builds the signed matrix A_n of the cube and
// searches the sets of 2^{n-1} + 1 vertices of the cube for the smallest largest degree.
package measures

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1, as in Chapter 1: bit j of the number is 1 when x_{j+1} = -1.
// A set of coordinates is also a number. So x ^ b is the point x with the bits of the block b flipped. A table v has
// the 2^n values of f, each 1 or -1, in the order of the points. The value -1 is "true", the bit 1.

// SensitivityAt returns s(f, x), the number of bits i with f(x) != f(x with bit i flipped).
func SensitivityAt(n int, v []int64, x int) int {
	c := 0
	for i := 0; i < n; i++ {
		if v[x^(1<<i)] != v[x] {
			c++
		}
	}
	return c
}

// Sensitivity returns s(f), the largest s(f, x).
func Sensitivity(n int, v []int64) int {
	best := 0
	for x := range v {
		best = max(best, SensitivityAt(n, v, x))
	}
	return best
}

// SensitiveSum returns the sum of s(f, x) over all points. Divided by 2^n it is the mean number of sensitive bits.
func SensitiveSum(n int, v []int64) int {
	t := 0
	for x := range v {
		t += SensitivityAt(n, v, x)
	}
	return t
}

// Blocks returns the sensitive blocks b of f at x that have no sensitive block b minus {i}. Each minimal sensitive
// block is in the list, so a largest family of disjoint blocks from the list has bs(f, x) members.
func Blocks(n int, v []int64, x int) []int {
	var out []int
	for b := 1; b < len(v); b++ {
		if v[x^b] == v[x] {
			continue
		}
		ok := true
		for r := b; r != 0 && ok; r &= r - 1 {
			if c := b &^ (r & -r); c != 0 && v[x^c] != v[x] {
				ok = false
			}
		}
		if ok {
			out = append(out, b)
		}
	}
	return out
}

// BlockSensitivityAt returns bs(f, x), the largest number of disjoint sensitive blocks at x.
func BlockSensitivityAt(n int, v []int64, x int) int {
	blocks := Blocks(n, v, x)
	memo := map[int]int{}
	var pack func(avail int) int // the largest number of disjoint blocks inside the set avail
	pack = func(avail int) int {
		if avail == 0 {
			return 0
		}
		if r, ok := memo[avail]; ok {
			return r
		}
		low := avail & -avail
		best := pack(avail &^ low) // no block uses the lowest bit of avail
		for _, b := range blocks {
			if b&low != 0 && b&^avail == 0 {
				best = max(best, 1+pack(avail&^b))
			}
		}
		memo[avail] = best
		return best
	}
	return pack(len(v) - 1)
}

// BlockSensitivity returns bs(f), the largest bs(f, x).
func BlockSensitivity(n int, v []int64) int {
	best := 0
	for x := range v {
		best = max(best, BlockSensitivityAt(n, v, x))
	}
	return best
}

// fixes reports whether the set s of coordinates, with the values of x, fixes f: f(y) = f(x) for each y that agrees
// with x on s.
func fixes(v []int64, x, s int) bool {
	free := (len(v) - 1) &^ s
	for t := free; ; t = (t - 1) & free {
		if v[x^t] != v[x] {
			return false
		}
		if t == 0 {
			return true
		}
	}
}

// CertificateAt returns C(f, x), the size of a smallest set of coordinates that fixes f at x.
func CertificateAt(n int, v []int64, x int) int {
	for k := 0; k <= n; k++ {
		for s := range v {
			if bits.OnesCount(uint(s)) == k && fixes(v, x, s) {
				return k
			}
		}
	}
	return n
}

// Certificates returns C^0(f), C^1(f) and C(f). C^0 is the largest C(f, x) with f(x) = 1 (false, the bit 0) and C^1
// the largest with f(x) = -1 (true, the bit 1). A largest value over no points is 0.
func Certificates(n int, v []int64) (c0, c1, c int) {
	for x := range v {
		k := CertificateAt(n, v, x)
		if v[x] == 1 {
			c0 = max(c0, k)
		} else {
			c1 = max(c1, k)
		}
	}
	return c0, c1, max(c0, c1)
}

// Depth returns D(f), the depth of a best decision tree. A restriction fixes the coordinates of the set fixed to the
// bits of z; the depth of a restriction is 0 when f is constant on it, and else 1 plus the best over the next bit i
// of the larger depth of its two children.
func Depth(n int, v []int64) int {
	// region depth
	memo := map[[2]int]int{}
	var depth func(fixed, z int) int
	depth = func(fixed, z int) int {
		if fixes(v, z, fixed) {
			return 0
		}
		key := [2]int{fixed, z}
		if d, ok := memo[key]; ok {
			return d
		}
		best := n
		for i := 0; i < n; i++ {
			if fixed&(1<<i) == 0 {
				a := depth(fixed|1<<i, z)      // the child with x_{i+1} = 1
				b := depth(fixed|1<<i, z|1<<i) // the child with x_{i+1} = -1
				best = min(best, 1+max(a, b))
			}
		}
		memo[key] = best
		return best
	}
	return depth(0, 0)
	// endregion
}

// Degree returns deg f, the largest |S| with hat f(S) != 0, and 0 for the zero function.
func Degree(v []int64) int {
	w := append([]int64(nil), v...)
	walsh.Transform(w)
	d := 0
	for s, a := range w {
		if a != 0 {
			d = max(d, bits.OnesCount(uint(s)))
		}
	}
	return d
}

// Relevant returns the number of coordinates i on which f depends.
func Relevant(n int, v []int64) int {
	c := 0
	for i := 0; i < n; i++ {
		for x := range v {
			if v[x] != v[x^(1<<i)] {
				c++
				break
			}
		}
	}
	return c
}

// Measures are the numbers of the chapter for one function.
type Measures struct {
	S, BS, C0, C1, C, D, Deg int
}

// All returns all the measures of the function with the table v.
func All(n int, v []int64) Measures {
	c0, c1, c := Certificates(n, v)
	return Measures{Sensitivity(n, v), BlockSensitivity(n, v), c0, c1, c, Depth(n, v), Degree(v)}
}

func sign(b bool) int64 {
	if b {
		return -1
	}
	return 1
}

// Or returns OR_n: it is 1 (false) only at the point where all bits are 1.
func Or(n int) func(x int) int64 {
	return func(x int) int64 { return sign(x != 0) }
}

// Selector returns the function on 3 bits where x_1 selects x_2 (when x_1 = 1) or x_3 (when x_1 = -1).
func Selector(x int) int64 {
	if x&1 == 0 {
		return sign(x&2 != 0)
	}
	return sign(x&4 != 0)
}

// Equal returns the function that is -1 (true) when all n bits are equal.
func Equal(n int) func(x int) int64 {
	return func(x int) int64 { return sign(x == 0 || x == 1<<n-1) }
}

// AndOfOrs returns the AND of k ORs on consecutive blocks with the sizes m[0], ..., m[k-1].
func AndOfOrs(m []int) func(x int) int64 {
	return func(x int) int64 {
		at := 0
		for _, size := range m {
			if (x>>at)&(1<<size-1) == 0 {
				return 1
			}
			at += size
		}
		return -1
	}
}

// Rubinstein returns the function of Rubinstein on 4k^2 bits. The bits form 2k groups of 2k consecutive bits, and
// each group has k pairs. The value is -1 (true) when some group has its bits -1 exactly on one of its pairs.
func Rubinstein(k int) func(x int) int64 {
	g := 2 * k
	return func(x int) int64 {
		for j := 0; j < g; j++ {
			y := (x >> (j * g)) & (1<<g - 1)
			for p := 0; p < k; p++ {
				if y == 3<<(2*p) {
					return -1
				}
			}
		}
		return 1
	}
}

// Symmetric returns the function with the value F[k] at the points with k bits -1.
func Symmetric(F []int64) func(x int) int64 {
	return func(x int) int64 { return F[bits.OnesCount(uint(x))] }
}

// Sign returns the sign of the edge of Q_n from u to u with bit i flipped in the matrix A_n: -1 to the power of the
// number of bits of u above bit i.
func Sign(u, i int) int {
	if bits.OnesCount(uint(u>>(i+1)))%2 == 1 {
		return -1
	}
	return 1
}

// Signed returns the matrix A_n by its recursion: A_1 has the rows (0, 1) and (1, 0), and A_n has the blocks
// A_{n-1}, I in the first row and I, -A_{n-1} in the second.
func Signed(n int) [][]int {
	a := [][]int{{0, 1}, {1, 0}}
	for m := 2; m <= n; m++ {
		h := len(a)
		b := make([][]int, 2*h)
		for r := range b {
			b[r] = make([]int, 2*h)
		}
		for r := 0; r < h; r++ {
			for c := 0; c < h; c++ {
				b[r][c], b[r+h][c+h] = a[r][c], -a[r][c]
			}
			b[r][r+h], b[r+h][r] = 1, 1
		}
		a = b
	}
	return a
}

// MaxDegree returns the largest degree in the subgraph of Q_n induced by the set h of vertices.
func MaxDegree(n int, h []bool) int {
	best := 0
	for u, in := range h {
		if !in {
			continue
		}
		d := 0
		for i := 0; i < n; i++ {
			if h[u^(1<<i)] {
				d++
			}
		}
		best = max(best, d)
	}
	return best
}

// SmallestMaxDegree returns the smallest largest degree over all sets of 2^{n-1} + 1 vertices of Q_n, by a full
// search with the first vertex in the set (the cube looks the same from each vertex). Use it for n <= 4.
func SmallestMaxDegree(n int) int {
	N := 1 << n
	h := make([]bool, N)
	h[0] = true
	best := n
	var grow func(next, left int)
	grow = func(next, left int) {
		if left == 0 {
			best = min(best, MaxDegree(n, h))
			return
		}
		for u := next; u <= N-left; u++ {
			h[u] = true
			grow(u+1, left-1)
			h[u] = false
		}
	}
	grow(1, N/2)
	return best
}

// GotsmanLinial returns the set H = {x : f(x) chi_[n](x) = c} of the lemma of Gotsman and Linial, with c the sign of
// hat f([n]), and the size of H. When deg f = n the set has more than 2^{n-1} vertices, and the degree of x in H is
// s(f, x).
func GotsmanLinial(n int, v []int64) ([]bool, int) {
	var top int64 // 2^n hat f([n])
	for x, a := range v {
		top += a * walsh.Chi(len(v)-1, x)
	}
	c := int64(1)
	if top < 0 {
		c = -1
	}
	h := make([]bool, len(v))
	size := 0
	for x, a := range v {
		if a*walsh.Chi(len(v)-1, x) == c {
			h[x] = true
			size++
		}
	}
	return h, size
}
