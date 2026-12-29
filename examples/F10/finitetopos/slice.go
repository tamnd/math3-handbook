package finitetopos

// An object of the slice Set/B, for B = {0, ..., nb-1}, is a function
// p: X -> B, given by its list of values. Its fiber over b is p^{-1}(b).

// Fibers returns the sizes of the fibers of p over 0, ..., nb-1.
func Fibers(nb int, p []int) []int {
	out := make([]int, nb)
	for _, b := range p {
		out[b]++
	}
	return out
}

func pow(a, n int) int {
	out := 1
	for i := 0; i < n; i++ {
		out *= a
	}
	return out
}

// region slice
// SlicePower returns the fiber sizes of the power object of p in Set/B:
// the fiber over b is the set of subsets of the fiber of p over b.
func SlicePower(nb int, p []int) []int {
	out := Fibers(nb, p)
	for b, n := range out {
		out[b] = pow(2, n)
	}
	return out
}

// SliceExp returns the fiber sizes of the exponential q^p in Set/B: the
// fiber over b is the set of functions from the fiber of p to that of q.
func SliceExp(nb int, p, q []int) []int {
	fp, fq := Fibers(nb, p), Fibers(nb, q)
	out := make([]int, nb)
	for b := range out {
		out[b] = pow(fq[b], fp[b])
	}
	return out
}

// endregion slice

// SumAndProduct returns the sizes of Σ p and Π p, the sum and the product
// of the fibers of p. These are the two adjoints of the pullback functor
// along B -> 1, applied to p.
func SumAndProduct(nb int, p []int) (sum, prod int) {
	prod = 1
	for _, n := range Fibers(nb, p) {
		sum += n
		prod *= n
	}
	return sum, prod
}

// MapsOver counts the functions h from the domain of p to that of q with
// q h = p, by a search over all functions.
func MapsOver(p, q []int) int {
	count := 0
	h := make([]int, len(p))
	var try func(i int)
	try = func(i int) {
		if i == len(p) {
			count++
			return
		}
		for y := range q {
			if q[y] == p[i] {
				h[i] = y
				try(i + 1)
			}
		}
	}
	try(0)
	return count
}

// Constant returns the projection B × S -> B, for |B| = nb and |S| = ns,
// as the pullback of S -> 1 along B -> 1. The pair (b, s) is b·ns + s.
func Constant(nb, ns int) []int {
	out := make([]int, nb*ns)
	for i := range out {
		out[i] = i / ns
	}
	return out
}
