package goldie

// The subgroups of Z/n are the subgroups dZ/n for the divisors d of n; the subgroup dZ/n has n/d elements.
// In this file a subgroup is given by its divisor d, and d = n is the subgroup 0.

// Divisors lists the positive divisors of n in increasing order.
func Divisors(n int) []int {
	var out []int
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			out = append(out, d)
		}
	}
	return out
}

// PrimeFactors lists the distinct primes that divide n.
func PrimeFactors(n int) []int {
	var out []int
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			out = append(out, p)
			for n%p == 0 {
				n /= p
			}
		}
	}
	if n > 1 {
		out = append(out, n)
	}
	return out
}

func gcdInt(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// UDim is the uniform dimension of Z/n, the number of distinct primes that divide n.
func UDim(n int) int { return len(PrimeFactors(n)) }

// UDimSum is the uniform dimension of Z/n_1 + ... + Z/n_k, by the additivity of the uniform dimension.
func UDimSum(ns ...int) int {
	s := 0
	for _, n := range ns {
		s += UDim(n)
	}
	return s
}

// Meet is the divisor of the intersection of the subgroups d and e of Z/n, which is lcm(d, e).
func Meet(n, d, e int) int { return d / gcdInt(d, e) * e }

// Independent reports whether the subgroups ds of Z/n, all nonzero, have a direct sum: the order of their sum,
// n / gcd(ds), is the product of their orders.
func Independent(n int, ds []int) bool {
	g, prod := n, 1
	for _, d := range ds {
		if d == n {
			return false
		}
		g = gcdInt(g, d)
		prod *= n / d
		if prod > n {
			return false
		}
	}
	return n/g == prod
}

// Essential reports whether the subgroup d of Z/n is essential: it contains the subgroup of order p for each
// prime p that divides n.
func Essential(n, d int) bool {
	for _, p := range PrimeFactors(n) {
		if (n/p)%d != 0 {
			return false
		}
	}
	return true
}

// Uniform reports whether the subgroup d of Z/n is uniform, that is, nonzero of prime power order.
func Uniform(n, d int) bool { return d != n && len(PrimeFactors(n/d)) == 1 }

// MaxIndependent is the largest number of nonzero subgroups of Z/n with a direct sum, by a search over all
// families of distinct nonzero subgroups.
func MaxIndependent(n int) int {
	var ds []int
	for _, d := range Divisors(n) {
		if d != n {
			ds = append(ds, d)
		}
	}
	best := 0
	var rec func(i int, cur []int)
	rec = func(i int, cur []int) {
		if len(cur) > best {
			best = len(cur)
		}
		for j := i; j < len(ds); j++ {
			next := append(cur, ds[j])
			if Independent(n, next) {
				rec(j+1, next)
			}
		}
	}
	rec(0, nil)
	return best
}

// PrimaryParts returns the uniform subgroups of Z/n of the primary decomposition: for each prime power p^k that
// divides n exactly, the subgroup of order p^k. Their sum is Z/n.
func PrimaryParts(n int) []int {
	var out []int
	for _, p := range PrimeFactors(n) {
		q := 1
		for n%(q*p) == 0 {
			q *= p
		}
		out = append(out, n/q)
	}
	return out
}

// sumDivisor is the divisor of the sum of the subgroups ds of Z/n.
func sumDivisor(n int, ds []int) int {
	g := n
	for _, d := range ds {
		g = gcdInt(g, d)
	}
	return g
}

// Trade runs the trades of the proof of the uniform dimension theorem. Given the uniform subgroups us with an
// essential direct sum and nonzero subgroups vs with a direct sum, it replaces each vs[k] in turn by some us[i]
// that meets the sum of the other members in 0. It returns the indices i in the order of the trades, or ok =
// false if some trade finds no index.
func Trade(n int, us, vs []int) (idx []int, ok bool) {
	fam := append([]int(nil), vs...)
	for k := range fam {
		others := make([]int, 0, len(fam)-1)
		others = append(others, fam[:k]...)
		others = append(others, fam[k+1:]...)
		w := sumDivisor(n, others)
		found := -1
		for i, u := range us {
			if Meet(n, w, u) == n {
				found = i
				break
			}
		}
		if found < 0 {
			return idx, false
		}
		fam[k] = us[found]
		idx = append(idx, found)
	}
	return idx, true
}

// Sing returns the left singular ideal of Z/n: the residues a whose annihilator is essential.
func Sing(n int) []int {
	var out []int
	for a := 0; a < n; a++ {
		ann := n / gcdInt(a, n) // the annihilator of a is the subgroup of the divisor n / gcd(a, n)
		if Essential(n, ann) {
			out = append(out, a)
		}
	}
	return out
}
