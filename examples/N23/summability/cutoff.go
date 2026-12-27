package summability

// SmoothSum returns the sum of a(n) eta(n/N) over 1 <= n <= last.
func SmoothSum(a, eta func(x float64) float64, N float64, last int) float64 {
	sum, lost := 0.0, 0.0 // the summation of Kahan
	for n := 1; n <= last; n++ {
		x := float64(n)
		y := a(x)*eta(x/N) - lost
		t := sum + y
		lost = (t - sum) - y
		sum = t
	}
	return sum
}
