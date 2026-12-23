package su2

// FormParts returns the numbers m of the irreducible parts V_m of the
// homogeneous polynomials of degree d on R^3, each as often as it occurs.
func FormParts(d int) []int {
	// n[k] is the number of monomials of the weight 2k.
	n := make([]int, d+2)
	for i := 0; i <= d; i++ {
		for j := 0; i+j <= d; j++ {
			if i >= j {
				n[i-j]++
			}
		}
	}
	var parts []int
	for k := 0; k <= d; k++ {
		for range n[k] - n[k+1] {
			parts = append(parts, 2*k)
		}
	}
	return parts
}
