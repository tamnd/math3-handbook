package structured

// region entropy
// Entropy returns sum_i v_i w_i H(u_i) with u_i = n_i / (c w_i), the general relative
// entropy of n against c w with the weights v_i w_i.
func Entropy(h func(float64) float64, n, v, w []float64, c float64) float64 {
	s := 0.0
	for i := range n {
		s += v[i] * w[i] * h(n[i]/(c*w[i]))
	}
	return s
}

// endregion
