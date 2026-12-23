// Package sunflowers has the programs of D7 Chapter 7. It finds sunflowers in large families, searches for the largest
// families without a sunflower, compares two bounds with exact integers, and computes closures under unions and
// entropies.
package sunflowers

import (
	"math"
	"math/big"
	"math/bits"
	"slices"
)

// Set is a set of points 0, ..., 31. Bit i is set when the point i belongs to the set.
type Set = uint32

// Of returns the set with the given points. The points are 1, 2, ... as in the text, and the point p is bit p-1.
func Of(points ...int) Set {
	var s Set
	for _, p := range points {
		s |= 1 << (p - 1)
	}
	return s
}

// Subsets returns all subsets of {1, ..., n} with w points, in increasing order as numbers.
func Subsets(n, w int) []Set {
	var fam []Set
	for s := Set(0); s < 1<<n; s++ {
		if bits.OnesCount32(s) == w {
			fam = append(fam, s)
		}
	}
	return fam
}

// Find looks for a sunflower with r >= 2 petals in a family of distinct sets of the same size w. It returns nil when it
// finds none. It always finds one when the family has more than w! (r-1)^w members.
func Find(fam []Set, r int) []Set {
	// region find
	kernel := Set(0)
	for len(fam) > 0 {
		var flower []Set // pairwise disjoint members, none can be added
		var union Set
		for _, a := range fam {
			if a&union == 0 {
				flower, union = append(flower, a), union|a
			}
		}
		if len(flower) >= r {
			for i := range flower {
				flower[i] |= kernel
			}
			return flower[:r]
		}
		if union == 0 { // the family is {empty set}
			return nil
		}
		x, best := Set(0), 0
		for u := union; u != 0; u &= u - 1 { // the most popular point of the union
			p, count := u&-u, 0
			for _, a := range fam {
				if a&p != 0 {
					count++
				}
			}
			if count > best {
				x, best = p, count
			}
		}
		var link []Set
		for _, a := range fam {
			if a&x != 0 {
				link = append(link, a&^x)
			}
		}
		fam, kernel = link, kernel|x
	}
	// endregion
	return nil
}

// IsSunflower tells whether the sets are distinct and all pairwise intersections are equal.
func IsSunflower(sets []Set) bool {
	for i, a := range sets {
		for _, b := range sets[:i] {
			if a == b || a&b != sets[0]&sets[1] {
				return false
			}
		}
	}
	return true
}

// Has tells whether the family holds a sunflower with r >= 2 petals. It tries all of them.
func Has(fam []Set, r int) bool {
	for i, a := range fam {
		if closes(fam[:i], a, r) {
			return true
		}
	}
	return false
}

// closes tells whether a and r-1 members of fam form a sunflower.
func closes(fam []Set, a Set, r int) bool {
	if r < 2 {
		return true
	}
	for i, b := range fam {
		if extend(fam[:i], a&b, (a|b)&^(a&b), r-2) {
			return true
		}
	}
	return false
}

// extend tells whether fam has need members that contain the kernel, miss the petals and are disjoint outside it.
func extend(fam []Set, kernel, petals Set, need int) bool {
	if need == 0 {
		return true
	}
	for i, c := range fam {
		if c&kernel == kernel && c&petals == 0 && extend(fam[:i], kernel, petals|c&^kernel, need-1) {
			return true
		}
	}
	return false
}

// Largest returns a largest subfamily of pool without a sunflower with r petals, and the number of all largest ones.
func Largest(pool []Set, r int) (best []Set, count int) {
	// region largest
	var fam []Set
	var try func(rest []Set)
	try = func(rest []Set) {
		if len(fam)+len(rest) < len(best) {
			return // not even all other sets would reach the record
		}
		if len(rest) == 0 {
			if len(fam) > len(best) {
				best, count = slices.Clone(fam), 0
			}
			count++
			return
		}
		if !closes(fam, rest[0], r) {
			fam = append(fam, rest[0])
			try(rest[1:])
			fam = fam[:len(fam)-1]
		}
		try(rest[1:])
	}
	try(pool)
	// endregion
	return best, count
}

// Product returns all unions of a member of f and a member of g, where the points of g are first moved up by shift.
func Product(f, g []Set, shift int) []Set {
	var out []Set
	for _, a := range f {
		for _, b := range g {
			out = append(out, a|b<<shift)
		}
	}
	return out
}

// Crossings compares w! (r-1)^w with (32 r (L+1))^w, L = floor(log2 w), for w = 1, ..., limit. It returns all w at which
// the answer to "is the second number smaller?" changes.
func Crossings(r, limit int) []int {
	var out []int
	old := big.NewInt(1)
	smaller := false
	for w := 1; w <= limit; w++ {
		old.Mul(old, big.NewInt(int64(w*(r-1))))
		kappa := big.NewInt(int64(32 * r * bits.Len(uint(w)))) // bits.Len(w) = L + 1
		now := kappa.Exp(kappa, big.NewInt(int64(w)), nil).Cmp(old) < 0
		if now != smaller {
			out = append(out, w)
		}
		smaller = now
	}
	return out
}

// Closure returns all unions of one or more of the given sets.
func Closure(gen []Set) []Set {
	// region closure
	in := map[Set]bool{}
	var fam []Set
	for _, g := range gen {
		if in[g] {
			continue
		}
		for _, a := range append(slices.Clone(fam), 0) { // 0 gives g itself
			if u := a | g; !in[u] {
				in[u] = true
				fam = append(fam, u)
			}
		}
	}
	// endregion
	return fam
}

// Top returns the largest number of members that share one point.
func Top(fam []Set) int {
	best := 0
	for p := 0; p < 32; p++ {
		c := 0
		for _, a := range fam {
			c += int(a >> p & 1)
		}
		best = max(best, c)
	}
	return best
}

// UnionClosed tells whether the union of every two members is a member.
func UnionClosed(fam []Set) bool {
	in := map[Set]bool{}
	for _, a := range fam {
		in[a] = true
	}
	for i, a := range fam {
		for _, b := range fam[:i] {
			if !in[a|b] {
				return false
			}
		}
	}
	return true
}

// H is the binary entropy function with logarithms to the base 2.
func H(x float64) float64 {
	if x <= 0 || x >= 1 {
		return 0
	}
	return -x*math.Log2(x) - (1-x)*math.Log2(1-x)
}

// Entropy returns the entropy of a random variable that takes its values with the given weights. The weights are
// divided by their sum.
func Entropy(weights []float64) float64 {
	sum, h := 0.0, 0.0
	for _, p := range weights {
		sum += p
	}
	for _, p := range weights {
		if p > 0 {
			h -= p / sum * math.Log2(p/sum)
		}
	}
	return h
}

// UnionEntropy returns the entropy of the union of two independent random members of the family.
func UnionEntropy(fam []Set) float64 {
	count := map[Set]float64{}
	for _, a := range fam {
		for _, b := range fam {
			count[a|b]++
		}
	}
	keys := make([]Set, 0, len(count))
	for s := range count {
		keys = append(keys, s)
	}
	slices.Sort(keys) // a fixed order of the sum
	weights := make([]float64, len(keys))
	for i, s := range keys {
		weights[i] = count[s]
	}
	return Entropy(weights)
}

// Rand is a small random number generator (splitmix64). The programs for the figures use the same one.
type Rand uint64

// Float returns the next random number in [0, 1).
func (r *Rand) Float() float64 {
	*r += 0x9e3779b97f4a7c15
	z := uint64(*r)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	return float64((z^z>>31)>>11) / (1 << 53)
}

// RandomClosed returns the closure of m random subsets of {1, ..., n}. Each point lies in each set with probability p.
func (r *Rand) RandomClosed(n, m int, p float64) []Set {
	gen := make([]Set, m)
	for i := range gen {
		for x := 0; x < n; x++ {
			if r.Float() < p {
				gen[i] |= 1 << x
			}
		}
	}
	return Closure(gen)
}
