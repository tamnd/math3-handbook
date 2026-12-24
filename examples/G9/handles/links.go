package handles

import (
	"math/big"
	"math/rand"
)

// Count says how many of N linking matrices belong to a boundary with finite
// first homology, and how many to one with the homology of the 3-sphere.
type Count struct {
	N, Finite, Spheres int
}

// add puts one more linking matrix into the count.
func (c *Count) add(q *Matrix) {
	c.N++
	f := Smith(q)
	if f.Rank < q.Rows {
		return
	}
	c.Finite++
	if f.S.A[q.Rows-1][q.Rows-1].Cmp(big.NewInt(1)) == 0 {
		c.Spheres++
	}
}

// RandomLinks counts n random symmetric matrices with c rows and with entries
// from -s to s.
func RandomLinks(rng *rand.Rand, n, c int, s int64) Count {
	var count Count
	for ; n > 0; n-- {
		q := Zero(c, c)
		for i := range q.A {
			for j := 0; j <= i; j++ {
				q.A[i][j].SetInt64(rng.Int63n(2*s+1) - s)
				q.A[j][i].Set(q.A[i][j])
			}
		}
		count.add(q)
	}
	return count
}

// AllLinks counts all symmetric matrices with c rows and with entries from
// -s to s.
func AllLinks(c int, s int64) Count {
	var count Count
	q := Zero(c, c)
	var fill func(i, j int)
	fill = func(i, j int) {
		if i == c {
			count.add(q)
			return
		}
		nexti, nextj := i, j+1
		if j == i {
			nexti, nextj = i+1, 0
		}
		for x := -s; x <= s; x++ {
			q.A[i][j].SetInt64(x)
			q.A[j][i].SetInt64(x)
			fill(nexti, nextj)
		}
	}
	fill(0, 0)
	return count
}
