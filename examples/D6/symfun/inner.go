package symfun

import "math/big"

// Inner returns the Hall inner product of f and g, as in D6, Chapter 3. In
// the power-sum basis the product of p_λ and p_μ is z_λ if λ = μ and 0 if not.
func Inner(f, g Func) *big.Rat {
	// region inner
	s := new(big.Rat)
	for k, a := range f.t {
		b, ok := g.t[k]
		if !ok {
			continue
		}
		c := new(big.Rat).Mul(a.coeff, b.coeff)
		c.Mul(c, new(big.Rat).SetInt(Z(a.part)))
		s.Add(s, c)
	}
	// endregion
	return s
}

// Skew returns f^⊥ g, the adjoint of the product with f applied to g. On
// power sums p_μ^⊥ p_λ = (z_λ / z_ν) p_ν if λ is the union of μ and ν, and
// p_μ^⊥ p_λ = 0 if the parts of μ are not among the parts of λ.
func Skew(f, g Func) Func {
	var out Func
	for _, a := range f.t {
		for _, b := range g.t {
			nu, ok := remove(b.part, a.part)
			if !ok {
				continue
			}
			c := new(big.Rat).Mul(a.coeff, b.coeff)
			c.Mul(c, new(big.Rat).SetFrac(Z(b.part), Z(nu)))
			out.add(nu, c)
		}
	}
	return out
}

// remove returns the parts of l that remain when each part of m is taken
// out once, and false if some part of m is not available.
func remove(l, m Partition) (Partition, bool) {
	count := map[int]int{}
	for _, a := range l {
		count[a]++
	}
	for _, a := range m {
		if count[a] == 0 {
			return nil, false
		}
		count[a]--
	}
	out := Partition{}
	for _, a := range l {
		if count[a] > 0 {
			out = append(out, a)
			count[a]--
		}
	}
	return out, true
}

// Tables returns the number of matrices with entries in ℕ, row sums r and
// column sums c. With zeroOne it counts the matrices with entries 0 and 1.
func Tables(r, c Partition, zeroOne bool) *big.Int {
	n := new(big.Int)
	room := append(Partition{}, c...)
	var row func(i, j, rest int)
	row = func(i, j, rest int) {
		if i == len(r) {
			for _, x := range room {
				if x != 0 {
					return
				}
			}
			n.Add(n, big.NewInt(1))
			return
		}
		if j == len(room) {
			if rest == 0 && i+1 < len(r) {
				row(i+1, 0, r[i+1])
			} else if rest == 0 {
				row(i+1, 0, 0)
			}
			return
		}
		top := min(rest, room[j])
		if zeroOne {
			top = min(top, 1)
		}
		for a := 0; a <= top; a++ {
			room[j] -= a
			row(i, j+1, rest-a)
			room[j] += a
		}
	}
	if len(r) == 0 {
		if c.Size() == 0 {
			return big.NewInt(1)
		}
		return n
	}
	row(0, 0, r[0])
	return n
}
