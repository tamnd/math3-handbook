package pgroup

import "fmt"

// Metacyclic returns the group <r, s> of order p^n in which r has order
// p^(n-1), s r s^-1 = r^u and s^p = r^c. The numbers must fit together. The
// generators are s, r, r^p, r^(p^2), ...
func Metacyclic(name string, p, n, u, c int) *Group {
	g := New(name, p, n)
	q := 1
	for range n - 1 {
		q *= p
	}
	digits := func(k int) (w []int) { // r^k as a word
		k = (k%q + q) % q
		for i := 1; k > 0; i, k = i+1, k/p {
			for range k % p {
				w = append(w, i)
			}
		}
		return w
	}
	inv := 1
	for inv*u%q != 1%q {
		inv++
	}
	g.Power[0] = digits(c)
	k := 1
	for j := 1; j < n; j++ {
		g.Power[j] = digits(k * p)
		g.Tail[j][0] = digits(k * (inv - 1)) // r^k s = s r^(k/u)
		k *= p
	}
	return g
}

// Dihedral returns the dihedral group of order 2^n.
func Dihedral(n int) *Group {
	q := 1 << (n - 1)
	return Metacyclic(fmt.Sprintf("D_%d", q), 2, n, q-1, 0)
}

// Semidihedral returns the semidihedral group of order 2^n, n >= 4.
func Semidihedral(n int) *Group {
	return Metacyclic(fmt.Sprintf("SD_%d", 1<<n), 2, n, 1<<(n-2)-1, 0)
}

// Quaternion returns the generalized quaternion group of order 2^n, n >= 3.
func Quaternion(n int) *Group {
	return Metacyclic(fmt.Sprintf("Q_%d", 1<<n), 2, n, 1<<(n-1)-1, 1<<(n-2))
}

// Modular returns the group M of order p^n with s r s^-1 = r^(1 + p^(n-2)).
func Modular(p, n int) *Group {
	k, q := 1, p*p
	for range n - 2 {
		k, q = k*p, q*p
	}
	return Metacyclic(fmt.Sprintf("M_%d", q), p, n, 1+k, 0)
}

// Cyclic returns the cyclic group of order p^n.
func Cyclic(p, n int) *Group {
	g := New(fmt.Sprintf("Z/%d^%d", p, n), p, n)
	for i := range n - 1 {
		g.Power[i] = []int{i + 1}
	}
	return g
}

// Product returns the direct product of two groups for the same prime.
func Product(a, b *Group) *Group {
	g := New(a.Name+" x "+b.Name, a.P, a.N+b.N)
	copy(g.Power, a.Power)
	copy(g.Tail, a.Tail)
	shift := func(w []int) []int {
		v := make([]int, len(w))
		for i, x := range w {
			v[i] = x + a.N
		}
		return v
	}
	for j := range b.N {
		g.Power[a.N+j] = shift(b.Power[j])
		for i := range j {
			g.Tail[a.N+j][a.N+i] = shift(b.Tail[j][i])
		}
	}
	return g
}

// Extraspecial returns an extraspecial group of order p^(1+2n) with the
// generators x_1, y_1, ..., x_n, y_n, z. The words power say which of the
// first 2n generators have z as their p-th power.
func Extraspecial(name string, p, n int, power ...int) *Group {
	g := New(name, p, 2*n+1)
	for i := range n {
		// y x = x y [y^-1, x^-1], and this commutator is [y, x] = z^-1.
		for range p - 1 {
			g.Tail[2*i+1][2*i] = append(g.Tail[2*i+1][2*i], 2*n)
		}
	}
	for _, i := range power {
		g.Power[i] = []int{2 * n}
	}
	return g
}

// OrderSixteen returns the 14 groups of order 16.
func OrderSixteen() []*Group {
	c := func(n int) *Group { return Cyclic(2, n) }
	pauli := New("D_4 o Z/4", 2, 4) // x, y, w, z with [x, y] = w^2 = z
	pauli.Tail[1][0], pauli.Power[2] = []int{3}, []int{3}
	four := New("Z/4 : Z/4", 2, 4) // s, r, s^2, r^2 with s r s^-1 = r^-1
	four.Power[0], four.Power[1], four.Tail[1][0] = []int{2}, []int{3}, []int{3}
	klein := New("(Z/2)^2 : Z/4", 2, 4) // s, a, s^2, [a, s]
	klein.Power[0], klein.Tail[1][0] = []int{2}, []int{3}
	return []*Group{
		c(4), Product(c(3), c(1)), Product(c(2), c(2)),
		Product(c(2), Product(c(1), c(1))), New("(Z/2)^4", 2, 4),
		Product(Dihedral(3), c(1)), Product(Quaternion(3), c(1)), pauli,
		four, Modular(2, 4), klein,
		Dihedral(4), Semidihedral(4), Quaternion(4),
	}
}
