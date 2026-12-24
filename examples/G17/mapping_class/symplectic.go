package mapping_class

// region symplectic

// Dot returns the algebraic intersection number in the basis a_1, b_1, ..., a_g, b_g.
func Dot(x, y []int) int {
	s := 0
	for i := 0; i < len(x); i += 2 {
		s += x[i+1]*y[i] - x[i]*y[i+1]
	}
	return s
}

// Twist returns the matrix of the twist about a curve of the class c.
func Twist(c []int) [][]int {
	m := make([][]int, len(c))
	for i := range m {
		m[i] = make([]int, len(c))
	}
	for j := range c {
		e := make([]int, len(c))
		e[j] = 1
		k := Dot(e, c)
		for i := range c {
			m[i][j] = e[i] + k*c[i]
		}
	}
	return m
}

// endregion

// Humphries returns the classes of the 2g+1 curves b_1, b_2, a_1, ..., a_g, c_1, ..., c_(g-1).
func Humphries(g int) [][]int {
	at := func(plus, minus int) []int {
		v := make([]int, 2*g)
		v[plus] = 1
		if minus >= 0 {
			v[minus] = -1
		}
		return v
	}
	out := [][]int{at(1, -1), at(3, -1)}
	for i := range g {
		out = append(out, at(2*i, -1))
	}
	for i := range g - 1 {
		out = append(out, at(2*i+1, 2*i+3))
	}
	return out
}

// Mul returns the product of matrices.
func Mul(ms ...[][]int) [][]int {
	p := ms[0]
	for _, m := range ms[1:] {
		q := make([][]int, len(p))
		for i := range q {
			q[i] = make([]int, len(m[0]))
			for j := range q[i] {
				for k := range m {
					q[i][j] += p[i][k] * m[k][j]
				}
			}
		}
		p = q
	}
	return p
}
