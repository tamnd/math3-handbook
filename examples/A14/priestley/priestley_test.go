package priestley

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A14/lattices"
)

// The dual of a chain with n elements is a chain with n - 1 points (exr:prd-chain).
func TestChains(t *testing.T) {
	for n := 2; n <= 6; n++ {
		pf, x := Dual(Chain(n))
		if len(pf) != n-1 || !Isomorphic(x, Order(Chain(n-1))) {
			t.Errorf("chain %d: %d prime filters", n, len(pf))
		}
	}
}

// The two prime filters agree with the join-irreducible elements, with the order reversed.
func TestDualIsJoinSpace(t *testing.T) {
	for n := 2; n <= 7; n++ {
		for _, l := range DistributiveLattices(n) {
			_, x := Dual(l)
			_, j := JoinSpace(l)
			if !Isomorphic(x, j) {
				t.Errorf("n = %d: X(L) and J(L) reversed differ", n)
			}
		}
	}
}

// The exercise exr:prd-compute: the 15 distributive lattices with 8 elements, their posets of join-irreducible
// elements, and the up-set lattices that give them back. The table counts the lattices by the size of J(L).
func TestEightElements(t *testing.T) {
	ls := DistributiveLattices(8)
	if len(ls) != 15 {
		t.Fatalf("%d distributive lattices with 8 elements", len(ls))
	}
	bySize := map[int]int{}
	for _, l := range ls {
		js, j := JoinSpace(l)
		bySize[len(js)]++
		if !Isomorphic(Order(UpSetLattice(j)), Order(l)) {
			t.Errorf("the up-sets of J(L) reversed do not give L back")
		}
	}
	want := map[int]int{3: 1, 4: 2, 5: 6, 6: 5, 7: 1}
	for s, c := range want {
		if bySize[s] != c {
			t.Errorf("%d lattices with |J(L)| = %d, want %d", bySize[s], s, c)
		}
	}
	t.Logf("lattices by |J(L)|: %v", bySize)
}

// The dual of the free bounded distributive lattice on n generators is the cube 2^n (prop:prd-free), for n = 2, 3.
func TestFree(t *testing.T) {
	for n, size := range map[int]int{2: 6, 3: 20} {
		l, _ := Free(n)
		if l.N != size {
			t.Errorf("n = %d: %d elements", n, l.N)
		}
		pf, x := Dual(l)
		if len(pf) != 1<<n || !Isomorphic(x, Cube(n)) {
			t.Errorf("n = %d: the dual is not 2^n", n)
		}
		if !Isomorphic(Order(UpSetLattice(Cube(n))), Order(l)) {
			t.Errorf("n = %d: the up-sets of 2^n do not give the lattice back", n)
		}
	}
}

// All bounded homomorphisms between distributive lattices with at most 5 elements: injective ones have surjective
// duals, and surjective ones have duals that are order embeddings (thm:prd-maps).
func TestMaps(t *testing.T) {
	var all []*lattices.Table
	for n := 2; n <= 5; n++ {
		all = append(all, DistributiveLattices(n)...)
	}
	homs := 0
	for _, l := range all {
		pl, xl := Dual(l)
		for _, m := range all {
			pm, xm := Dual(m)
			h := make([]int, l.N)
			var rec func(i int)
			rec = func(i int) {
				if i < l.N {
					for v := range m.N {
						h[i] = v
						rec(i + 1)
					}
					return
				}
				if !IsBoundedHom(l, m, h) {
					return
				}
				homs++
				d := DualMap(pl, pm, h)
				inj, onto := true, true
				hit := map[int]bool{}
				for a := range l.N {
					hit[h[a]] = true
					for b := range a {
						if h[a] == h[b] {
							inj = false
						}
					}
				}
				onto = len(hit) == m.N
				dHit := map[int]bool{}
				embed := true
				for i, x := range d {
					if x < 0 {
						t.Fatal("the inverse image of a prime filter is not prime")
					}
					dHit[x] = true
					for k, y := range d {
						if xm.Leq[i][k] != xl.Leq[x][y] {
							embed = false
						}
					}
					// d keeps the order
					for k, y := range d {
						if xm.Leq[i][k] && !xl.Leq[x][y] {
							t.Fatal("the dual map does not keep the order")
						}
					}
				}
				if inj != (len(dHit) == len(pl)) {
					t.Errorf("injective %v, dual onto %v", inj, len(dHit) == len(pl))
				}
				if onto != embed {
					t.Errorf("onto %v, dual an order embedding %v", onto, embed)
				}
			}
			rec(0)
		}
	}
	if homs != 373 {
		t.Errorf("found %d bounded homomorphisms, want 373", homs)
	}
}
