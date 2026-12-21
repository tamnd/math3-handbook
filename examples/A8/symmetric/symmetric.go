// Package symmetric lists the partitions of n and the classes of S_n, computes the characters of the Young
// permutation modules by counting fixed tabloids, and finds the irreducible characters of S_n by the Gram-Schmidt
// process in the order of the partitions.
package symmetric

import "math/big"

// This file serves A8, Chapter 8, "Representations of the symmetric group".

// Partition is a partition of n, with its parts in decreasing order.
type Partition []int

// Class is a conjugacy class of S_n: its cycle type, the order z of the centralizer of an element, and its size
// n!/z.
type Class struct {
	Type Partition
	Z    *big.Int
	Size *big.Int
}

// Partitions returns the partitions of n in decreasing lexicographic order, from (n) to (1, ..., 1).
func Partitions(n int) []Partition {
	var out []Partition
	var rec func(rest, largest int, cur Partition)
	rec = func(rest, largest int, cur Partition) {
		if rest == 0 {
			out = append(out, append(Partition(nil), cur...))
			return
		}
		for k := min(rest, largest); k >= 1; k-- {
			rec(rest-k, k, append(cur, k))
		}
	}
	rec(n, n, nil)
	return out
}

// Centralizer returns z = 1^{m_1} m_1! 2^{m_2} m_2! ..., where m_k is the number of parts of rho equal to k.
func Centralizer(rho Partition) *big.Int {
	z := big.NewInt(1)
	for i := 0; i < len(rho); {
		j := i
		for j < len(rho) && rho[j] == rho[i] {
			j++
		}
		for t := 1; t <= j-i; t++ {
			z.Mul(z, big.NewInt(int64(rho[i]*t)))
		}
		i = j
	}
	return z
}

// Classes returns the conjugacy classes of S_n, one for each partition, in the order of Partitions(n).
func Classes(n int) []Class {
	// region classes
	fact := new(big.Int).MulRange(1, int64(n))
	var out []Class
	for _, rho := range Partitions(n) {
		z := Centralizer(rho)
		out = append(out, Class{rho, z, new(big.Int).Quo(fact, z)})
	}
	// endregion
	return out
}

// Conjugate returns the conjugate partition, whose parts are the lengths of the columns of the diagram.
func Conjugate(lam Partition) Partition {
	var out Partition
	for j := 0; len(lam) > 0 && j < lam[0]; j++ {
		c := 0
		for _, l := range lam {
			if l > j {
				c++
			}
		}
		out = append(out, c)
	}
	return out
}

// Dominates reports whether mu dominates lam: each partial sum of mu is at least the partial sum of lam.
func Dominates(mu, lam Partition) bool {
	a, b := 0, 0
	for i := 0; i < max(len(mu), len(lam)); i++ {
		if i < len(mu) {
			a += mu[i]
		}
		if i < len(lam) {
			b += lam[i]
		}
		if a < b {
			return false
		}
	}
	return true
}

// Sign returns the sign of a permutation of cycle type rho.
func Sign(rho Partition) int64 {
	s := int64(1)
	for _, r := range rho {
		if r%2 == 0 {
			s = -s
		}
	}
	return s
}

// Xi returns the value of the character of M^mu at a permutation of cycle type rho, the number of tabloids that the
// permutation fixes. A tabloid is fixed exactly when each cycle lies in one row, so Xi counts the ways to put the
// cycles into the rows, with row r receiving cycles of total length mu_r.
func Xi(mu, rho Partition) int64 {
	// region young-character
	room := append([]int(nil), mu...)
	var count func(i int) int64
	count = func(i int) int64 {
		if i == len(rho) {
			return 1
		}
		var s int64
		for r := range room {
			if room[r] >= rho[i] {
				room[r] -= rho[i]
				s += count(i + 1)
				room[r] += rho[i]
			}
		}
		return s
	}
	return count(0)
	// endregion
}

// Inner returns the inner product of two real class functions of S_n, given by their values on the classes cl: the
// sum of phi(C) psi(C) / z_C over the classes.
func Inner(cl []Class, phi, psi []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for c := range cl {
		t := new(big.Rat).Mul(phi[c], psi[c])
		s.Add(s, t.Quo(t, new(big.Rat).SetInt(cl[c].Z)))
	}
	return s
}

// YoungChar returns the values of the character of M^mu on the classes cl.
func YoungChar(cl []Class, mu Partition) []*big.Rat {
	v := make([]*big.Rat, len(cl))
	for c := range cl {
		v[c] = new(big.Rat).SetInt64(Xi(mu, cl[c].Type))
	}
	return v
}

// Table returns the partitions of n and the irreducible characters chi^lambda of S_n, one row for each partition,
// with the columns in the order of Classes(n). Each row is the character of M^lambda minus its projection onto the
// rows before it.
func Table(n int) ([]Partition, [][]*big.Rat) {
	cl := Classes(n)
	parts := Partitions(n)
	// region gram-schmidt
	var chi [][]*big.Rat
	for _, lam := range parts {
		v := YoungChar(cl, lam)
		for _, w := range chi {
			a := Inner(cl, v, w)
			for c := range v {
				v[c].Sub(v[c], new(big.Rat).Mul(a, w[c]))
			}
		}
		chi = append(chi, v)
	}
	// endregion
	return parts, chi
}
