package puzzle

import "testing"

// permutations calls f on every arrangement of the entries 0 to 8.
func permutations(f func(Position)) {
	var p Position
	for i := range p {
		p[i] = int8(i)
	}
	var rec func(k int)
	rec = func(k int) {
		if k == 9 {
			f(p)
			return
		}
		for i := k; i < 9; i++ {
			p[k], p[i] = p[i], p[k]
			rec(k + 1)
			p[k], p[i] = p[i], p[k]
		}
	}
	rec(0)
}

func TestStateGraph(t *testing.T) {
	dist := BFS(Solved)
	if len(dist) != 181440 {
		t.Fatalf("reached %d positions, want 9!/2 = 181440", len(dist))
	}
	far, most := 0, 0
	for _, d := range dist {
		if d > most {
			most, far = d, 0
		}
		if d == most {
			far++
		}
	}
	if most != 31 || far != 2 {
		t.Fatalf("the farthest positions need %d moves (%d of them), want 31 (2 of them)", most, far)
	}
	all, solvable := 0, 0
	permutations(func(p Position) {
		all++
		_, reached := dist[p]
		if reached != Solvable(p) {
			t.Fatalf("%v: reached %v, parity test %v", p, reached, Solvable(p))
		}
		if reached {
			solvable++
		}
	})
	if all != 362880 || solvable != 181440 {
		t.Fatalf("%d positions, %d solvable", all, solvable)
	}
}

func TestSwap(t *testing.T) {
	// A swap of two tiles, with the blank fixed, changes the parity: the position with 7 and 8 swapped is lost.
	p := Position{1, 2, 3, 4, 5, 6, 8, 7, 0}
	if Inversions(p) != 1 || Solvable(p) {
		t.Fatalf("inversions %d, solvable %v", Inversions(p), Solvable(p))
	}
	q := Position{1, 2, 3, 4, 5, 6, 7, 0, 8}
	if !Solvable(q) || Inversions(q) != 1 {
		t.Fatalf("one move from home must be solvable")
	}
}
