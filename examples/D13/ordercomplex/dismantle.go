package ordercomplex

import "math/bits"

// Removable reports whether x has exactly one upper cover or exactly one lower cover in the subposet on the
// elements of the mask live.
func (p *Poset) Removable(x int, live uint64) bool {
	up, down := 0, 0
	for y := range p.N {
		if live>>uint(y)&1 == 0 || y == x {
			continue
		}
		if p.coversIn(x, y, live) {
			up++
		}
		if p.coversIn(y, x, live) {
			down++
		}
	}
	return up == 1 || down == 1
}

func (p *Poset) coversIn(x, y int, live uint64) bool {
	if !p.Less[x][y] {
		return false
	}
	for z := range p.N {
		if live>>uint(z)&1 == 1 && p.Less[x][z] && p.Less[z][y] {
			return false
		}
	}
	return true
}

// Dismantle searches for an order in which the elements can be taken away, one at a time, each removable in the
// poset that is left, until one element is left. It returns the removed elements in order and true, or nil and
// false. The poset must be nonempty.
func (p *Poset) Dismantle() ([]int, bool) {
	all := uint64(1)<<uint(p.N) - 1
	dead := map[uint64]bool{}
	var path []int
	var walk func(live uint64) bool
	walk = func(live uint64) bool {
		if bits.OnesCount64(live) == 1 {
			return true
		}
		if dead[live] {
			return false
		}
		for x := range p.N {
			if live>>uint(x)&1 == 1 && p.Removable(x, live) {
				path = append(path, x)
				if walk(live &^ (1 << uint(x))) {
					return true
				}
				path = path[:len(path)-1]
			}
		}
		dead[live] = true
		return false
	}
	if walk(all) {
		return path, true
	}
	return nil, false
}

// FixedPointFree searches for an order-preserving map f with f(x) != x for all x. It returns the map and true, or
// nil and false.
func (p *Poset) FixedPointFree() ([]int, bool) {
	order := Extension(p)
	f := make([]int, p.N)
	set := make([]bool, p.N)
	leq := func(a, b int) bool { return a == b || p.Less[a][b] }
	var walk func(k int) bool
	walk = func(k int) bool {
		if k == p.N {
			return true
		}
		x := order[k]
		for v := range p.N {
			if v == x {
				continue
			}
			ok := true
			for y := range p.N {
				if set[y] && (p.Less[y][x] && !leq(f[y], v) || p.Less[x][y] && !leq(v, f[y])) {
					ok = false
					break
				}
			}
			if ok {
				f[x], set[x] = v, true
				if walk(k + 1) {
					return true
				}
				set[x] = false
			}
		}
		return false
	}
	if walk(0) {
		return f, true
	}
	return nil, false
}
