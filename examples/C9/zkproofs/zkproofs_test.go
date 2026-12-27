package zkproofs

import (
	"reflect"
	"testing"
)

// The path 0-1-2-3 and a relabeled copy of it.
var (
	path4  = NewGraph(4, [][2]int{{0, 1}, {1, 2}, {2, 3}})
	sigma4 = Perm{2, 0, 3, 1}
)

func TestGroup(t *testing.T) {
	if Exp(G, Q) != 1 || Exp(G, 1) == 1 || (P-1)/2 != Q {
		t.Fatal("4 should have prime order 1019 modulo 2039")
	}
	if Exp(G, 123) != 572 || Exp(G, 456) != 1777 || Exp(572, 456) != 348 {
		t.Fatal("numbers of Chapter 6 changed")
	}
}

func TestIsomorphismRounds(t *testing.T) {
	g1 := sigma4.Apply(path4)
	r := NewRand(1)
	for _, v := range []Verifier{
		func(Graph) int { return 0 },
		func(Graph) int { return 1 },
		func(h Graph) int { return int(h.E % 2) },
	} {
		for i := 0; i < 100; i++ {
			if _, ok := Round(path4, g1, sigma4, v, r); !ok {
				t.Fatal("honest round rejected")
			}
		}
	}
}

// The real and the simulated laws are equal, by exact counting, for every
// verifier that picks its challenge from H: here the honest verifier is
// replaced by all 2^12 rules on the 12 copies of the path.
func TestSimulatorLawExact(t *testing.T) {
	g1 := sigma4.Apply(path4)
	copies := Copies(path4)
	if len(copies) != 12 {
		t.Fatalf("path on 4 vertices has %d copies, want 12", len(copies))
	}
	index := map[Graph]int{}
	for i, h := range copies {
		index[h] = i
	}
	for rule := 0; rule < 1<<12; rule++ {
		v := func(h Graph) int { return rule >> index[h] & 1 }
		real, sim := RealLaw(path4, g1, sigma4, v), SimLaw(path4, g1, v)
		// Each law has 24 equally likely outcomes: the 24 values of pi for
		// the real one, the 24 kept tries for the simulated one.
		n := 0
		for _, c := range sim {
			n += c
		}
		if n != 24 || !reflect.DeepEqual(real, sim) {
			t.Fatalf("laws differ for rule %d", rule)
		}
	}
}

func TestSimulatorTries(t *testing.T) {
	g1 := sigma4.Apply(path4)
	r := NewRand(2)
	v := func(h Graph) int { return int(h.E>>1) & 1 }
	total := 0
	for i := 0; i < 10000; i++ {
		_, k := Simulate(path4, g1, v, r)
		total += k
	}
	if avg := float64(total) / 10000; avg < 1.9 || avg > 2.1 {
		t.Fatalf("average tries %v, want about 2", avg)
	}
}

func TestNonIsomorphism(t *testing.T) {
	star := NewGraph(4, [][2]int{{0, 1}, {0, 2}, {0, 3}})
	r := NewRand(3)
	for i := 0; i < 200; i++ {
		if !NonIsoRound(path4, star, r) {
			t.Fatal("honest prover lost")
		}
	}
}

func TestPetersenColoring(t *testing.T) {
	names, edges := Petersen()
	if len(names) != 10 || len(edges) != 15 {
		t.Fatal("Petersen graph has 10 vertices and 15 edges")
	}
	col := ThreeColor(10, edges)
	if col == nil {
		t.Fatal("no 3-coloring found")
	}
	h := Exp(G, 700)
	r := NewRand(4)
	for i := 0; i < 300; i++ {
		ask := func([]Box) int { return r.IntN(len(edges)) }
		if !ColorRound(h, edges, col, ask, r) {
			t.Fatal("honest round rejected")
		}
	}
	// A wrong coloring is caught on some edge.
	bad := append([]int64(nil), col...)
	bad[0] = bad[edges[0][1]]
	caught := false
	for e := range edges {
		if !ColorRound(h, edges, bad, func([]Box) int { return e }, r) {
			caught = true
		}
	}
	if !caught {
		t.Fatal("wrong coloring passed on every edge")
	}
}

func TestRounds(t *testing.T) {
	if Rounds(15, 40) != 402 || !Below(15, 402, 40) || Below(15, 401, 40) {
		t.Fatal("402 rounds for 15 edges and 2^-40")
	}
	if Rounds(15, 20) != 201 {
		t.Fatal("201 rounds for 15 edges and 2^-20")
	}
}

func TestSchnorrExtract(t *testing.T) {
	x, k := int64(123), int64(77)
	y, a := Exp(G, x), Exp(G, k)
	z1, z2 := SchnorrAnswer(x, k, 5), SchnorrAnswer(x, k, 9)
	if a != 360 || z1 != 692 || z2 != 165 {
		t.Fatalf("numbers of Chapter 8 changed: %d %d %d", a, z1, z2)
	}
	if !SchnorrCheck(y, a, 5, z1) || !SchnorrCheck(y, a, 9, z2) || Extract(5, z1, 9, z2) != x {
		t.Fatal("extraction failed")
	}
}

func TestVote(t *testing.T) {
	h := Exp(G, 456)
	r := NewRand(5)
	for v := int64(0); v <= 1; v++ {
		for i := 0; i < 50; i++ {
			if !CheckVote(h, CastVote(h, v, 1+r.Int64N(Q-1), r)) {
				t.Fatal("honest vote rejected")
			}
		}
	}
	// Each change of one number of the proof by a nonzero amount is caught.
	for i := 0; i < 1000; i++ {
		b := CastVote(h, int64(i%2), 1+r.Int64N(Q-1), r)
		f := []*int64{&b.A1, &b.A2, &b.B1, &b.B2, &b.E0, &b.E1, &b.Z0, &b.Z1}
		j := r.IntN(len(f))
		if j < 4 {
			*f[j] = Mul(*f[j], Exp(G, 1+r.Int64N(Q-1)))
		} else {
			*f[j] = Mod(*f[j]+1+r.Int64N(Q-1), Q)
		}
		if CheckVote(h, b) {
			t.Fatalf("changed proof %d accepted", i)
		}
	}
}

// With the weak hash of the first message only, a false statement
// log_g A = log_h B gets an accepted proof; with the statement in the hash
// the same numbers are rejected.
func TestWeakFiatShamir(t *testing.T) {
	g, h := G, Exp(G, 700)
	k1, k2, z := int64(10), int64(20), int64(30)
	a1, a2 := Exp(g, k1), Exp(h, k2)
	e := Hash(a1, a2)
	ei := Inv(e, Q)
	A := Exp(Mul(Exp(g, z), Inv(a1, P)), ei)
	B := Exp(Mul(Exp(h, z), Inv(a2, P)), ei)
	if Log(A) == Mod(Log(B)*Inv(700, Q), Q) {
		t.Fatal("statement should be false")
	}
	if !EqCheck(g, h, A, B, a1, a2, e, z) {
		t.Fatal("weak proof should pass")
	}
	if EqCheck(g, h, A, B, a1, a2, Hash(g, h, A, B, a1, a2), z) {
		t.Fatal("strong hash should reject")
	}
}

func TestInnerProduct(t *testing.T) {
	g, h, u := Generators()
	a := []int64{1, 2, 3, 4, 5, 6, 7, 8}
	b := []int64{8, 7, 6, 5, 4, 3, 2, 1}
	if Inner(a, b) != 120 {
		t.Fatal("inner product is 120")
	}
	p := IPACommit(g, h, u, a, b)
	pf := IPAProve(g, h, u, p, a, b)
	if len(pf.L)+len(pf.R) != 6 {
		t.Fatal("length 8 should send 6 group elements")
	}
	if !IPAVerify(g, h, u, p, pf) {
		t.Fatal("honest proof rejected")
	}
	b[0] = 9 // P for a wrong vector does not verify with this proof
	if IPAVerify(g, h, u, IPACommit(g, h, u, a, b), pf) {
		t.Fatal("proof accepted for another P")
	}
	pf.A = Mod(pf.A+1, Q)
	if IPAVerify(g, h, u, p, pf) {
		t.Fatal("changed proof accepted")
	}
}
