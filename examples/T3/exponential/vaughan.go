package exponential

import "github.com/tamnd/math3-handbook/examples/T3/arith"

// tables returns Lambda(n), mu(n) for n <= N, with index n.
func tables(N int) (lambda []float64, mu []int) {
	lambda, mu = make([]float64, 1, N+1), make([]int, 1, N+1)
	arith.Blocks(N, 1<<16, func(b *arith.Block) {
		lambda, mu = append(lambda, b.Lambda...), append(mu, b.Mu...)
	})
	return lambda, mu
}

// region split

// VaughanSplit returns, for n <= N, the four parts of Lambda(n) in Vaughan's
// identity with the lengths U and V: the small part, the two parts of type I
// (with the sign of the second included) and the part of type II.
func VaughanSplit(N, U, V int) (parts [4][]float64) {
	lambda, mu := tables(N)
	for i := range parts {
		parts[i] = make([]float64, N+1)
	}
	copy(parts[0], lambda[:min(U, N)+1])
	inner := make([]float64, N+1) // the sum of Lambda(l) mu(d) with l*d = r
	beta := make([]int, N+1)      // the sum of mu(d) over the d > V that divide m
	for d := 1; d <= N; d++ {
		if mu[d] == 0 {
			continue
		}
		if d > V {
			for m := d; m <= N; m += d {
				beta[m] += mu[d]
			}
			continue
		}
		for m := 1; d*m <= N; m++ {
			parts[1][d*m] += float64(mu[d]) * logs(m)
			if m <= U {
				inner[d*m] += lambda[m] * float64(mu[d])
			}
		}
	}
	for r, c := range inner {
		for n := r; c != 0 && n <= N; n += r {
			parts[2][n] -= c
		}
	}
	for k := U + 1; k <= N; k++ {
		for m := V + 1; lambda[k] != 0 && k*m <= N; m++ {
			parts[3][k*m] += lambda[k] * float64(beta[m])
		}
	}
	return parts
}

// endregion

// SplitSums returns the sums of the four parts times e(n a), for n <= N.
func SplitSums(N, U, V int, a Angle) (sums [4]complex128) {
	for i, part := range VaughanSplit(N, U, V) {
		var s Sum
		for n := 1; n <= N; n++ {
			s.Add(complex(part[n], 0) * (Angle(n) * a).E())
		}
		sums[i] = s.Value()
	}
	return sums
}

// MobiusSplit returns, for n <= N, the parts of mu(n) in the identity with
// the lengths U and V: the small part, the part of type I and that of type II.
func MobiusSplit(N, U, V int) (small, one, two []int) {
	_, mu := tables(N)
	small, one, two = make([]int, N+1), make([]int, N+1), make([]int, N+1)
	c, high := make([]int, N+1), make([]int, N+1)
	for k := 1; k <= N; k++ {
		if k <= U {
			small[k] += mu[k]
		}
		if k <= V {
			small[k] += mu[k]
		}
		for d := 1; d*k <= N; d++ {
			if k <= U && d <= V {
				c[d*k] += mu[d] * mu[k]
			}
			if d > V {
				high[d*k] += mu[d] // the divisor d > V of m = dk
			}
		}
	}
	for r := 1; r <= N; r++ {
		for n := r; n <= N; n += r {
			one[n] -= c[r]
			if m := n / r; r > U && m > V {
				two[n] += mu[r] * high[m]
			}
		}
	}
	return small, one, two
}
