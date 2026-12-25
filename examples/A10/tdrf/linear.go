package tdrf

// echelon is a list of rows. Each row has the entry 1 at its first place
// that is not 0, and the later rows have 0 there.
type echelon []Vector

// lead returns the first place of v that is not 0, or -1.
func lead(v Vector) int {
	for i, c := range v {
		if c != 0 {
			return i
		}
	}
	return -1
}

// add reduces v with the rows. It appends the rest and returns true if the
// rest is not 0.
func (e *echelon) add(v Vector, p int64) bool {
	v = append(Vector(nil), v...)
	for _, row := range *e {
		if c := v[lead(row)]; c != 0 {
			for i := range v {
				v[i] = (v[i] + (p-c)*row[i]) % p
			}
		}
	}
	k := lead(v)
	if k < 0 {
		return false
	}
	c := inverse(v[k], p)
	for i := range v {
		v[i] = v[i] * c % p
	}
	*e = append(*e, v)
	return true
}

// inverse returns a^(p-2), the inverse of a modulo the prime p.
func inverse(a, p int64) int64 {
	r := int64(1)
	for n := p - 2; n > 0; n /= 2 {
		if n%2 == 1 {
			r = r * a % p
		}
		a = a * a % p
	}
	return r
}

// relations returns a basis of the vectors c for which the sum of the
// multiples c[s]*vectors[s] is 0.
func relations(vectors []Vector, p int64) []Vector {
	var e echelon
	var rel []Vector
	n := len(vectors)
	for s, v := range vectors {
		// The row (v, unit vector s) records the combination.
		row := append(append(Vector(nil), v...), make(Vector, n)...)
		row[len(v)+s] = 1
		e.add(row, p)
	}
	for _, row := range e {
		if k := len(row) - n; lead(row) >= k {
			rel = append(rel, row[k:])
		}
	}
	return rel
}
