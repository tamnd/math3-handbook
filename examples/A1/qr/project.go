package qr

// Project returns the projection of b on the column space of a. The columns
// of a must be independent. It makes them orthonormal by modified
// Gram-Schmidt and adds up the parts (q_i . b) q_i.
func Project(a Matrix, b []float64) ([]float64, error) {
	q, _, err := Modified(a)
	if err != nil {
		return nil, err
	}
	// region project
	p := make([]float64, len(b))
	for i := range q[0] {
		qi := Column(q, i)
		c := Dot(qi, b) // the coordinate of the projection along q_i
		for k := range p {
			p[k] += c * qi[k]
		}
	}
	return p, nil
	// endregion
}
