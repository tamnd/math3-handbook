package grassmannian

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func TestJoinAndLine(t *testing.T) {
	const p = 101
	q := Join(Vec{1, 0, 2, 3}, Vec{0, 1, 4, 5}, p)
	want := Plucker{1, 4, 5, p - 2, p - 3, p - 2}
	if q != want {
		t.Fatalf("Join = %v, want %v", q, want)
	}
	if Q(q, p) != 0 {
		t.Error("the Plücker relation fails")
	}
	u, v, ok := Line(q, p)
	if !ok || u != (Vec{0, 1, 4, 5}) || v != (Vec{p - 1, 0, p - 2, p - 3}) {
		t.Errorf("Line = %v, %v, %v", u, v, ok)
	}
	if _, _, ok := Line(Plucker{1, 0, 0, 0, 0, 1}, p); ok {
		t.Error("a line for a point outside the Klein quadric")
	}
	if _, _, ok := Line(Plucker{}, p); ok {
		t.Error("a line for the vector 0")
	}
}

// All points of P^5 over F_p on the quadric Q = 0 are lines, and Line and Join
// are inverse to each other.
func TestNumberOfLines(t *testing.T) {
	for p, want := range map[int]int{2: 35, 3: 130, 5: 806} {
		lines := Lines(p)
		if len(lines) != want || want != (p*p+1)*(p*p+p+1) {
			t.Errorf("p = %d: %d lines, want %d", p, len(lines), want)
		}
		for _, q := range lines {
			u, v, ok := Line(q, p)
			if !ok || Normalize(Join(u, v, p), p) != q {
				t.Fatalf("p = %d: the line %v does not come back", p, q)
			}
		}
		zeros := 0
		total := p * p * p * p * p * p
		for n := 1; n < total; n++ {
			var q Plucker
			for i, m := 0, n; i < 6; i, m = i+1, m/p {
				q[i] = m % p
			}
			if Q(q, p) == 0 {
				zeros++
			}
		}
		if zeros != want*(p-1) {
			t.Errorf("p = %d: %d zeros of Q", p, zeros)
		}
	}
}

func TestGoldenRatio(t *testing.T) {
	for p, want := range map[int]int{2: 0, 3: 0, 5: 1, 11: 2} {
		lines, infinite := Transversals(Model(1, 1, 1, 0, p), p)
		if infinite || len(lines) != want {
			t.Errorf("p = %d: %v, %v, want %d lines", p, lines, infinite, want)
		}
	}
	// Over F_11 the eigenvalues are 8 and 4. The line T_a for a = (l, 1) goes
	// through [l : 1 : 0 : 0] and [0 : 0 : l : 1].
	lines, _ := Transversals(Model(1, 1, 1, 0, 11), 11)
	for _, l := range []int{8, 4} {
		q := Normalize(Join(Vec{l, 1, 0, 0}, Vec{0, 0, l, 1}, 11), 11)
		if !slices.Contains(lines, q) {
			t.Errorf("the line for the eigenvalue %d is missing", l)
		}
	}
	// Over the real numbers: the point [l*l : l : l : 1] of T_a is on u = Av.
	phi := (1 + math.Sqrt(5)) / 2
	for _, l := range []float64{phi, 1 - phi} {
		if math.Abs(l*l-(l+1)) > 1e-12 {
			t.Errorf("%v is not an eigenvalue", l)
		}
	}
}

// Transversals agrees with a search in the list of all lines.
func TestTransversalsBySearch(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 10))
	for _, p := range []int{2, 3, 5} {
		all := Lines(p)
		for range 2000 {
			var ls [4]Plucker
			for i := range ls {
				ls[i] = all[rng.IntN(len(all))]
			}
			var want []Plucker
			for _, q := range all {
				if B(ls[0], q, p) == 0 && B(ls[1], q, p) == 0 && B(ls[2], q, p) == 0 && B(ls[3], q, p) == 0 {
					want = append(want, q)
				}
			}
			got, infinite := Transversals(ls, p)
			if infinite {
				continue
			}
			if len(got) != len(want) {
				t.Fatalf("p = %d, %v: %v, want %v", p, ls, got, want)
			}
			for _, q := range got {
				if !slices.Contains(want, q) {
					t.Fatalf("p = %d, %v: the line %v is wrong", p, ls, q)
				}
			}
		}
	}
}

func TestShares(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7, 11} {
		got := AllModels(p)
		want := Tally{
			None:     p * p * (p - 1) * (p - 1) / 2,
			One:      p * (p*p - 1),
			Two:      p * p * (p*p - 1) / 2,
			Infinite: p,
		}
		if got != want {
			t.Errorf("p = %d: %+v, want %+v", p, got, want)
		}
	}
	for _, p := range []int{2, 3, 11, 101} {
		t.Logf("p = %d: %+v", p, Random(100000, p, rand.New(rand.NewPCG(10, uint64(p)))))
	}
}
