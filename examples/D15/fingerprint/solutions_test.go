package fingerprint

import (
	"fmt"
	"math/big"
	"testing"
)

// TestFreivaldsExample checks the worked example of Section 4.2: C differs from AB in the entry (2, 3) only, and
// the test rejects exactly the four vectors r with r_3 = 1.
func TestFreivaldsExample(t *testing.T) {
	a := Mat{{1, 2, 0}, {0, 1, 3}, {2, 0, 1}}
	b := Mat{{1, 0, 2}, {3, 1, 0}, {0, 2, 1}}
	ab := MatMul(a, b)
	if fmt.Sprint(ab) != "[[7 2 2] [3 7 3] [2 2 5]]" {
		t.Fatalf("AB = %v", ab)
	}
	c := MatMul(a, b)
	c[1][2] = 4
	want := []string{
		"[0 0 0] [0 0 0] [0 0 0]", "[2 0 1] [2 3 5] [2 4 5]", "[0 1 2] [2 7 2] [2 7 2]", "[2 1 3] [4 10 7] [4 11 7]",
		"[1 3 0] [7 3 2] [7 3 2]", "[3 3 1] [9 6 7] [9 7 7]", "[1 4 2] [9 10 4] [9 10 4]", "[3 4 3] [11 13 9] [11 14 9]",
	}
	for k := 0; k < 8; k++ {
		r := []int64{int64(k >> 2 & 1), int64(k >> 1 & 1), int64(k & 1)}
		got := fmt.Sprint(MatVec(b, r), MatVec(a, MatVec(b, r)), MatVec(c, r))
		if got != want[k] {
			t.Fatalf("r = %v: %s", r, got)
		}
		if Freivalds(a, b, c, r) != (r[2] == 0) {
			t.Fatalf("r = %v: wrong answer", r)
		}
	}
	if s := FreivaldsAcceptShare(a, b, c); s.Cmp(big.NewRat(1, 2)) != 0 {
		t.Fatalf("share %v", s)
	}
}

// TestFreivaldsTwoByTwo checks the first exercise.
func TestFreivaldsTwoByTwo(t *testing.T) {
	a := Mat{{1, 2}, {3, 4}}
	b := Mat{{0, 1}, {1, 1}}
	c := Mat{{2, 3}, {4, 6}}
	if fmt.Sprint(MatMul(a, b)) != "[[2 3] [4 7]]" {
		t.Fatal("AB")
	}
	want := []string{"[0 0] [0 0]", "[3 7] [3 6]", "[2 4] [2 4]", "[5 11] [5 10]"}
	for k := 0; k < 4; k++ {
		r := []int64{int64(k >> 1 & 1), int64(k & 1)}
		if got := fmt.Sprint(MatVec(a, MatVec(b, r)), MatVec(c, r)); got != want[k] {
			t.Fatalf("r = %v: %s", r, got)
		}
	}
}

// TestFingerprints checks the fingerprints of Section 4.3 and of the exercise.
func TestFingerprints(t *testing.T) {
	s, u := "10110010", "10100011"
	var fs, fu []int64
	for x := int64(0); x < 11; x++ {
		fs = append(fs, Fingerprint(s, x, 11))
		fu = append(fu, Fingerprint(u, x, 11))
	}
	if fmt.Sprint(fs) != "[0 4 2 6 2 7 0 4 2 8 9]" || fmt.Sprint(fu) != "[1 4 9 3 0 10 3 2 10 4 9]" {
		t.Fatalf("%v %v", fs, fu)
	}
	if fmt.Sprint(Agreements(s, u, 11)) != "[1 10]" {
		t.Fatal("agreements")
	}
	if Fingerprint("10110", 3, 7) != 2 {
		t.Fatal("10110 at 3 mod 7")
	}
	// The bits of the protocol for n = 10^6: p <= 2n^2 = 2 * 10^12 fits in 41 bits.
	if new(big.Int).SetInt64(2_000_000_000_000).BitLen() != 41 {
		t.Fatal("41 bits")
	}
}

// TestCircuit checks the circuit of size 6 of Section 4.4 at x = 3, y = 5 modulo 11, and the false identity.
func TestCircuit(t *testing.T) {
	c := []Gate{{Op: 'x', Var: 0}, {Op: 'x', Var: 1}, {Op: '+', L: 0, R: 1}, {Op: '-', L: 0, R: 1},
		{Op: '*', L: 2, R: 3}, {Op: '*', L: 4, R: 4}}
	if fmt.Sprint(EvalMod(c, []int64{3, 5}, 11)) != "[3 5 8 9 6 3]" || fmt.Sprint(Degrees(c)) != "[1 1 1 1 2 4]" {
		t.Fatal("circuit")
	}
	zeros := 0
	for x := 0; x < 11; x++ {
		for y := 0; y < 11; y++ {
			if ((x+y)*(x+y)-x*x-y*y)%11 == 0 {
				zeros++
			}
		}
	}
	if zeros != 21 {
		t.Fatalf("zeros %d", zeros)
	}
}

// TestEdmonds checks the terms of det E(G) for K_{3,3} minus the edge u1v1 and for C_6.
func TestEdmonds(t *testing.T) {
	adj := [][]bool{{false, true, true}, {true, true, true}, {true, true, true}}
	ps, sg := EdmondsTerms(adj)
	if fmt.Sprint(ps, sg) != "[[1 0 2] [1 2 0] [2 0 1] [2 1 0]] [-1 1 1 -1]" {
		t.Fatalf("%v %v", ps, sg)
	}
	c6 := [][]bool{{true, false, true}, {true, true, false}, {false, true, true}}
	ps, sg = EdmondsTerms(c6)
	if fmt.Sprint(ps, sg) != "[[0 1 2] [2 0 1]] [1 1]" {
		t.Fatalf("%v %v", ps, sg)
	}
}

// TestMVVExamples checks the weights of K_{3,3} of Sections 4.6 and 4.7 and of the exercise.
func TestMVVExamples(t *testing.T) {
	full := [][]bool{{true, true, true}, {true, true, true}, {true, true, true}}
	cases := []struct {
		w      [][]int
		sums   string
		det    string
		minors string
		W      int
	}{
		{[][]int{{3, 7, 12}, {5, 1, 9}, {11, 4, 6}}, "[10 16 18 27 21 24]", "119211008",
			"[-8064 -1046528 -3584 -57344 -8388096 -262016 57344 -126976 -4080]", 10},
		{[][]int{{1, 2, 3}, {3, 1, 2}, {2, 3, 1}}, "[3 6 6 6 9 6]", "392", "[-28 0 56 -56 -28 0 0 -56 -28]", 3},
	}
	for _, cs := range cases {
		ps, _ := Perms(3)
		var sums []int
		for _, p := range ps {
			sums = append(sums, cs.w[0][p[0]]+cs.w[1][p[1]]+cs.w[2][p[2]])
		}
		b := MVVMatrix(full, cs.w)
		var minors []string
		for i := 0; i < 3; i++ {
			for j := 0; j < 3; j++ {
				minors = append(minors, Minor(b, i, j).String())
			}
		}
		got := fmt.Sprint(sums) + DetBig(b).String() + fmt.Sprint(minors)
		if got != cs.sums+cs.det+cs.minors {
			t.Fatalf("%v: %s", cs.w, got)
		}
		W, sigma, ok := MVV(full, cs.w)
		if !ok || W != cs.W || fmt.Sprint(sigma) != "[0 1 2]" {
			t.Fatalf("%v: MVV %d %v", cs.w, W, sigma)
		}
	}
}

// TestComputeExercise checks the exact counts of the Compute exercise, by brute force for N = 9.
func TestComputeExercise(t *testing.T) {
	want := map[int]uint64{9: 327958452, 18: 182708082828, 36: 97493075131752}
	if UniqueMinK33Brute(9) != want[9] {
		t.Fatal("brute force N = 9")
	}
	for _, N := range []int{2, 3, 4} {
		if UniqueMinK33Brute(N) != UniqueMinK33(N) {
			t.Fatalf("N = %d", N)
		}
	}
	for _, N := range []int{9, 18, 36} {
		if got := UniqueMinK33(N); got != want[N] {
			t.Fatalf("N = %d: %d", N, got)
		}
	}
}

// TestSingletonTie checks the exact chance of a tie for the one-element sets and its two bounds.
func TestSingletonTie(t *testing.T) {
	want := map[int]string{10: "0.425695", 20: "0.231294", 1000: "0.004993"}
	for N, s := range want {
		if got := SingletonTie(10, N).FloatString(6); got != s {
			t.Fatalf("N = %d: %s", N, got)
		}
	}
	for m := 2; m < 16; m++ {
		for N := m; N < 120; N++ {
			tie := SingletonTie(m, N)
			lo := big.NewRat(int64(3*m), int64(8*N))
			hi := big.NewRat(int64(m), int64(2*N))
			if tie.Cmp(lo) < 0 || tie.Cmp(hi) > 0 {
				t.Fatalf("m = %d, N = %d: %v", m, N, tie)
			}
		}
	}
}
