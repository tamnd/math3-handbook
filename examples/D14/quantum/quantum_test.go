package quantum

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"testing"
)

func near(a, b float64) bool { return math.Abs(a-b) < 1e-9 }

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(8, seed)) }

func TestNorm(t *testing.T) {
	r := rng(1)
	s := Basis(6, 5)
	for i := range 500 {
		q := r.Perm(6)
		switch i % 4 {
		case 0, 1:
			s.Hadamard(q[0])
		case 2:
			s.Toffoli(q[0], q[1], q[2])
		case 3:
			s.Query(3, Hidden(3, uint64(i%8), r))
		}
		if !near(s.Norm(), 1) {
			t.Fatalf("norm %v after gate %d", s.Norm(), i+1)
		}
	}
}

// The circuit of the example with three Hadamard gates and one Toffoli gate.
func TestPaths(t *testing.T) {
	s := Basis(3, 0)
	s.Hadamard(0)
	s.Hadamard(1)
	s.Toffoli(0, 1, 2)
	s.Hadamard(0)
	if !near(s.Probability(0), 0.25) {
		t.Errorf("probability %v", s.Probability(0))
	}
	c := 1 / math.Sqrt(8)
	for x, a := range []float64{2 * c, 0, c, c, 0, 0, c, -c} { // index: third, second, first letter
		if !near(s[x], a) {
			t.Errorf("amplitude of %03b is %v and not %v", x, s[x], a)
		}
	}
}

// One round gives each word y with y.s = 0 with the same probability, and no other word.
func TestRoundLaw(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for s := range uint64(1) << n {
			f := Hidden(n, s, rng(s))
			psi := Basis(2*n, 0)
			for q := range n {
				psi.Hadamard(q)
			}
			psi.Query(n, f)
			for q := range n {
				psi.Hadamard(q)
			}
			law := make([]float64, 1<<n)
			for i, a := range psi {
				law[i&(1<<n-1)] += a * a
			}
			for y, p := range law {
				want := math.Pow(2, -float64(n))
				if s != 0 {
					want *= 2
				}
				if bits.OnesCount64(uint64(y)&s)%2 == 1 {
					want = 0
				}
				if !near(p, want) {
					t.Errorf("n=%d s=%b y=%b: %v and not %v", n, s, y, p, want)
				}
			}
		}
	}
}

func TestSimon(t *testing.T) {
	r := rng(3)
	for s := range uint64(16) {
		got, rank := Simon(4, 24, Hidden(4, s, r), r)
		if got != s || (rank == 4) != (s == 0) {
			t.Errorf("s = %04b, found %04b with rank %d", s, got, rank)
		}
	}
}

func TestBirthday(t *testing.T) {
	if p := Birthday(20, 1024); math.Abs(p-0.393) > 5e-4 {
		t.Errorf("1024 questions: %v", p)
	}
	if Birthday(20, 1205) >= 0.5 || Birthday(20, 1206) <= 0.5 {
		t.Errorf("the median is not 1206: %v %v", Birthday(20, 1205), Birthday(20, 1206))
	}
	if q := 837.0; q*(q-1) < (1<<21-2)/3.0 || (q-1)*(q-2) >= (1<<21-2)/3.0 {
		t.Error("the bound of the theorem for n = 20 is not 837")
	}
}

func TestGrover(t *testing.T) {
	if p := Grover(2, 1, 3); !near(p, 1) {
		t.Errorf("four words: %v", p)
	}
	theta := math.Asin(1.0 / 32)
	for _, steps := range []int{0, 1, 10, 25, 40} {
		want := math.Pow(math.Sin(float64(2*steps+1)*theta), 2)
		if p := Grover(10, steps, 700); !near(p, want) {
			t.Errorf("%d steps: %v and not %v", steps, p, want)
		}
	}
	if p := Grover(10, 25, 700); math.Abs(p-0.99946) > 5e-6 {
		t.Errorf("25 steps: %v", p)
	}
}

func TestForrelation(t *testing.T) {
	r := rng(5)
	and, one := []int{1, 1, 1, -1}, []int{1, 1, 1, 1}
	if !near(Forrelation(2, and, and), 1) || !near(Forrelation(2, and, one), 0.5) {
		t.Error("forrelation for two bits")
	}
	for n := range 6 {
		f, g := make([]int, 1<<n), make([]int, 1<<n)
		for i := range f {
			f[i], g[i] = 1-2*r.IntN(2), 1-2*r.IntN(2)
		}
		phi := Forrelation(n, f, g)
		if math.Abs(phi) > 1+1e-9 || !near(ForrelationTest(n, f, g), (1+phi)/2) {
			t.Errorf("n=%d: value %v, probability %v", n, phi, ForrelationTest(n, f, g))
		}
	}
}

// The network of the exercise on the conjunction: 4(n-2) Toffoli gates, and the work bits hold any word.
func TestBorrowed(t *testing.T) {
	for n := 3; n <= 6; n++ {
		w, y := func(i int) int { return n + i - 1 }, 2*n-2 // x_i is bit i-1, w_i is bit n+i-1
		var gates [][3]int
		down := func(from int) {
			for i := from; i >= 2; i-- {
				gates = append(gates, [3]int{i, w(i - 1), w(i)}) // x_{i+1} has bit i
			}
			gates = append(gates, [3]int{0, 1, w(1)})
			for i := 2; i <= from; i++ {
				gates = append(gates, [3]int{i, w(i - 1), w(i)})
			}
		}
		last := [3]int{n - 1, w(n - 2), y}
		gates = append(gates, last)
		down(n - 2)
		gates = append(gates, last)
		down(n - 2)
		if len(gates) != 4*(n-2) {
			t.Fatalf("n=%d: %d gates", n, len(gates))
		}
		for v := range 1 << (2*n - 1) {
			u := v
			for _, g := range gates {
				u ^= u >> g[0] & (u >> g[1]) & 1 << g[2]
			}
			want := v
			if v&(1<<n-1) == 1<<n-1 {
				want ^= 1 << y
			}
			if u != want {
				t.Fatalf("n=%d: %b goes to %b", n, v, u)
			}
		}
	}
}

func TestRandomCircuit(t *testing.T) {
	var mean, largest float64
	for seed := range uint64(100) {
		s := RandomCircuit(10, 1000, rng(seed))
		if !near(s.Norm(), 1) {
			t.Fatal("norm")
		}
		var four float64
		for _, a := range s {
			four += a * a * a * a
			largest = max(largest, a*a)
		}
		mean += four / 100
	}
	t.Logf("mean of the sum of the squares of the probabilities %.6f, 3/1026 = %.6f, largest %.5f", mean, 3.0/1026, largest)
	one := RandomCircuit(10, 1000, rng(1))
	var four, top float64
	zero := 0
	for _, a := range one {
		four += a * a * a * a
		top = max(top, a*a)
		if a == 0 {
			zero++
		}
	}
	// the numbers of the solution of the exercise on ten qubits
	if math.Abs(four-0.003043) > 5e-7 || math.Abs(top-0.012032) > 5e-7 || zero != 0 {
		t.Fatalf("seed 1: %.6f, largest %.6f, zeros %d", four, top, zero)
	}
}
