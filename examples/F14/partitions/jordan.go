package partitions

// Jordan returns the sizes of the Jordan blocks of J_r⊗J_s over the field with
// p elements, in increasing order. The generator g of the group Z/p acts on
// the space J_r with basis e_1, …, e_r by g e_i = e_i + e_{i-1}.
func Jordan(p, r, s int) []int {
	n := r * s
	// m is the matrix of g⊗g - 1.
	m := make([][]int, n)
	for i := range m {
		m[i] = make([]int, n)
	}
	for i := range r {
		for j := range s {
			for _, d := range [][2]int{{1, 0}, {0, 1}, {1, 1}} {
				if i >= d[0] && j >= d[1] {
					m[(i-d[0])*s+j-d[1]][i*s+j] = 1
				}
			}
		}
	}
	// The number of the blocks of size at least k is rank m^{k-1} - rank m^k.
	ranks, pow := []int{n}, one(n)
	for ranks[len(ranks)-1] > 0 {
		pow = mulMod(p, pow, m)
		ranks = append(ranks, rankMod(p, pow))
	}
	ranks = append(ranks, 0)
	var out []int
	for k := 1; k+1 < len(ranks); k++ {
		for range ranks[k-1] - 2*ranks[k] + ranks[k+1] {
			out = append(out, k)
		}
	}
	return out
}

// Kept returns the blocks of J_r⊗J_s of size less than p: the product of the
// simple objects L_r and L_s in the Verlinde category.
func Kept(p, r, s int) []int {
	var out []int
	for _, k := range Jordan(p, r, s) {
		if k < p {
			out = append(out, k)
		}
	}
	return out
}

func one(n int) [][]int {
	m := make([][]int, n)
	for i := range m {
		m[i] = make([]int, n)
		m[i][i] = 1
	}
	return m
}

func mulMod(p int, a, b [][]int) [][]int {
	out := make([][]int, len(a))
	for i := range a {
		out[i] = make([]int, len(b[0]))
		for k, x := range a[i] {
			for j, y := range b[k] {
				out[i][j] = (out[i][j] + x*y) % p
			}
		}
	}
	return out
}

func rankMod(p int, a [][]int) int {
	m := mulMod(p, a, one(len(a)))
	r := 0
	for c := 0; r < len(m) && c < len(m[0]); c++ {
		q := r
		for q < len(m) && m[q][c] == 0 {
			q++
		}
		if q == len(m) {
			continue
		}
		m[r], m[q] = m[q], m[r]
		inv := 1
		for inv*m[r][c]%p != 1 {
			inv++
		}
		for i := r + 1; i < len(m); i++ {
			f := m[i][c] * inv % p
			for j := c; j < len(m[i]); j++ {
				m[i][j] = ((m[i][j]-f*m[r][j])%p + p) % p
			}
		}
		r++
	}
	return r
}
