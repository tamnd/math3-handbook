package unionfind

import "math"

// Ack returns min(A_k(j), limit) for Ackermann's function A_0(j) = j + 1 and A_k(j) = A_(k-1) applied j + 1
// times to j.
func Ack(k, j, limit int) int {
	switch {
	case j >= limit:
		return limit
	case k == 0:
		return min(j+1, limit)
	case k == 1: // A_1(j) = 2j + 1
		return min(2*j+1, limit)
	case k == 2: // A_2(j) = 2^(j+1) (j + 1) - 1
		if j >= 56 || (j+1)<<(j+1) > limit {
			return limit
		}
		return min((j+1)<<(j+1)-1, limit)
	}
	x := j
	for i := 0; i <= j; i++ {
		x = Ack(k-1, x, limit)
		if x >= limit {
			return limit
		}
	}
	return x
}

// Alpha returns the inverse Ackermann function, the least k with A_k(1) >= n.
func Alpha(n int) int {
	k := 0
	for Ack(k, 1, n) < n {
		k++
	}
	return k
}

// LogStar returns log* n, the least i such that applying log2 i times to n gives at most 1.
func LogStar(n int) int {
	i := 0
	for x := float64(n); x > 1; i++ {
		x = math.Log2(x)
	}
	return i
}

// Level and Iter return level(x) and iter(x) of a node x that is not a root and has rank at least 1.
func (f *Forest) Level(x int) int {
	r, pr := f.rank[x], f.rank[f.parent[x]]
	k := 0
	for Ack(k+1, r, pr+1) <= pr {
		k++
	}
	return k
}

func (f *Forest) Iter(x int) int {
	r, pr, k := f.rank[x], f.rank[f.parent[x]], f.Level(x)
	i, y := 0, r
	for {
		y = Ack(k, y, pr+1)
		if y > pr {
			return i
		}
		i++
	}
}

// Potential returns the potential of the forest for the bound O(m alpha(n)), with a = alpha(n):
// a * rank(x) for a root or a node of rank 0, and (a - level(x)) * rank(x) - iter(x) for the other nodes.
func (f *Forest) Potential(a int) int {
	phi := 0
	for x, p := range f.parent {
		if p == x || f.rank[x] == 0 {
			phi += a * f.rank[x]
		} else {
			phi += (a-f.Level(x))*f.rank[x] - f.Iter(x)
		}
	}
	return phi
}
