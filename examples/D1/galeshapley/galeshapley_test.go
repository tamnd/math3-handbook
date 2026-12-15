package galeshapley

import (
	"math/rand"
	"testing"
)

func perms(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range perms(n - 1) {
		for i := 0; i <= len(p); i++ {
			q := append(append(append([]int{}, p[:i]...), n-1), p[i:]...)
			out = append(out, q)
		}
	}
	return out
}

func randPrefs(r *rand.Rand, n int) [][]int {
	out := make([][]int, n)
	for i := range out {
		out[i] = r.Perm(n)
	}
	return out
}

func TestStableAndBest(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for k := 0; k < 500; k++ {
		n := 1 + r.Intn(5)
		prop, recv := randPrefs(r, n), randPrefs(r, n)
		m := Match(prop, recv)
		if p, _ := Blocking(prop, recv, m); p >= 0 {
			t.Fatal("not stable")
		}
		// each proposer gets the best partner it has in any stable matching
		for _, s := range perms(n) {
			if p, _ := Blocking(prop, recv, s); p >= 0 {
				continue
			}
			for p := 0; p < n; p++ {
				pos := func(x int) int {
					for i, y := range prop[p] {
						if y == x {
							return i
						}
					}
					return n
				}
				if pos(s[p]) < pos(m[p]) {
					t.Fatal("not best for the proposers")
				}
			}
		}
	}
}
