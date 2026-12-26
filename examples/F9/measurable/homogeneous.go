// Package measurable belongs to Chapter 10 of F9. It finds homogeneous sets for colorings of the pairs and of the
// triples of a finite set, by the steps of the proof of Rowbottom's theorem.
package measurable

// A Coloring gives a color in {0, ..., r-1} to each increasing list of k numbers.
type Coloring func(x []int) int

// free is the mark of a point that has no color, because too few points come after it.
const free = -1

// Homogeneous takes a coloring f of the k-element subsets of points with the colors 0 to r-1. The list points is
// increasing. The result is an increasing list, and all its k-element subsets have the same color.
func Homogeneous(k, r int, points []int, f Coloring) []int {
	if k == 1 {
		colors := make([]int, len(points))
		for i, a := range points {
			colors[i] = f([]int{a})
		}
		return largestClass(r, points, colors)
	}
	// region steps
	var taken, colors []int
	for rest := points; len(rest) > 0; {
		a := rest[0]
		slice := func(x []int) int { return f(append([]int{a}, x...)) }
		rest = Homogeneous(k-1, r, rest[1:], slice) // the set H_a
		c := free
		if len(rest) >= k-1 {
			c = slice(rest[:k-1])
		}
		taken, colors = append(taken, a), append(colors, c)
	}
	return largestClass(r, taken, colors)
	// endregion
}

// largestClass gives the points of the most common color, together with all free points. If two colors are equally
// common, then it takes the smaller one.
func largestClass(r int, points, colors []int) []int {
	count := make([]int, r)
	for _, c := range colors {
		if c != free {
			count[c]++
		}
	}
	best := 0
	for c := range count {
		if count[c] > count[best] {
			best = c
		}
	}
	var class []int
	for i, a := range points {
		if colors[i] == best || colors[i] == free {
			class = append(class, a)
		}
	}
	return class
}

// Bound is the number of points that the text proves for k = 1, 2, 3, for each coloring of m points with r colors.
func Bound(k, r, m int) int {
	if k == 1 {
		return ceil(m, r)
	}
	t := Steps(k, r, m)
	if t < k-1 {
		return t
	}
	return k - 1 + ceil(t-(k-1), r)
}

// Steps is the least number of points that the loop of Homogeneous takes from m points.
func Steps(k, r, m int) int {
	// region bound
	t := 0
	for ; m > 0; t++ {
		m = Bound(k-1, r, m-1)
	}
	return t
	// endregion
}

func ceil(a, b int) int { return (a + b - 1) / b }

// Largest gives a largest homogeneous set for a coloring of the pairs of points with r colors, by a full search.
func Largest(r int, points []int, f Coloring) []int {
	var best []int
	for c := 0; c < r; c++ {
		var grow func(set, rest []int)
		grow = func(set, rest []int) {
			if len(set) > len(best) {
				best = append([]int(nil), set...)
			}
			for i, a := range rest {
				if len(set)+len(rest)-i <= len(best) {
					return
				}
				var next []int
				for _, b := range rest[i+1:] {
					if f([]int{a, b}) == c {
						next = append(next, b)
					}
				}
				grow(append(set, a), next)
			}
		}
		grow(nil, points)
	}
	return best
}

// Random is a coloring with r colors that looks random. The color of a set depends only on the seed and on the set,
// by the mixing steps of the generator splitmix64.
func Random(seed uint64, r int) Coloring {
	return func(x []int) int {
		h := mix(seed)
		for _, a := range x {
			h = mix(h ^ uint64(a))
		}
		return int(h % uint64(r))
	}
}

func mix(z uint64) uint64 {
	z += 0x9e3779b97f4a7c15
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Points is the list 0, 1, ..., n-1.
func Points(n int) []int {
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	return p
}
