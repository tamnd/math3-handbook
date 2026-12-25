package random

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func rng() *rand.Rand { return rand.New(rand.NewPCG(5, 14)) }

// The product of ex:bppr-freivalds. The matrix d has 5 in the place of the entry 4 of c.
var (
	a = Matrix{{1, 2, 0}, {0, 1, 3}, {2, 0, 1}}
	b = Matrix{{1, 0, 2}, {3, 1, 0}, {0, 4, 1}}
	c = Matrix{{7, 2, 2}, {3, 13, 3}, {2, 4, 5}}
	d = Matrix{{7, 2, 2}, {3, 13, 3}, {2, 5, 5}}
)

func TestFreivalds(t *testing.T) {
	good, found := 0, 0
	for i := range int64(8) {
		r := []int64{i & 1, i >> 1 & 1, i >> 2 & 1}
		if Agree(a, b, c, r) {
			good++
		}
		if !Agree(a, b, d, r) {
			found++
		}
	}
	if good != 8 || found != 4 {
		t.Fatal(good, found)
	}
	if !Freivalds(a, b, c, 30, rng()) || Freivalds(a, b, d, 30, rng()) {
		t.Fatal("wrong answer")
	}
}

func near(t *testing.T, x, y, eps float64) {
	t.Helper()
	if math.Abs(x-y) > eps {
		t.Fatalf("%v is not %v", x, y)
	}
}

func TestVote(t *testing.T) {
	third := big.NewRat(1, 3)
	e, _ := VoteError(101, third).Float64()
	near(t, e, 0.000272, 5e-7)
	near(t, VoteBound(101, 1.0/3), 0.00366, 5e-6)
	three, _ := VoteError(3, third).Float64()
	near(t, three, 7.0/27, 1e-12)
	// The least odd number of runs for the error 10^-9 is 305, and the bound asks for 374.
	limit := big.NewRat(1, 1e9)
	if VoteError(303, third).Cmp(limit) < 0 || VoteError(305, third).Cmp(limit) > 0 {
		t.Fatal("305 is wrong")
	}
	if VoteBound(373, 1.0/3) < 1e-9 || VoteBound(374, 1.0/3) > 1e-9 {
		t.Fatal("374 is wrong")
	}
}

func TestIdentity(t *testing.T) {
	// 2 squared a hundred times.
	tower := Circuit{{Op: '1'}, {'+', 0, 0}}
	for i := range 100 {
		tower = append(tower, Gate{'*', i + 1, i + 1})
	}
	if v := tower.Value(nil, big.NewInt(101)); v.Int64() != 81 {
		t.Fatal(v)
	}
	if tower.IsZero(0, rng()) {
		t.Fatal("the tower is not zero")
	}
	// (x+y)(x-y) - (xx-yy), and the same with yy in the place of the last gate.
	zero := Circuit{{'x', 0, 0}, {'x', 1, 0}, {'+', 0, 1}, {'-', 0, 1}, {'*', 2, 3},
		{'*', 0, 0}, {'*', 1, 1}, {'-', 5, 6}, {'-', 4, 7}}
	if !zero.IsZero(2, rng()) {
		t.Fatal("zero is zero")
	}
	other := append(Circuit{}, zero[:8]...)
	if append(other, Gate{'+', 4, 7}).IsZero(2, rng()) {
		t.Fatal("not zero")
	}
}

func TestEigenvalue(t *testing.T) {
	for _, z := range []struct {
		n    int
		want float64
	}{{5, 5.325}, {10, 5.894}, {20, 6.145}, {40, 6.356}} {
		x := OtherEigenvalue(z.n, 4000, rng())
		near(t, x, z.want, 0.0006)
		if x >= 5*math.Sqrt2 {
			t.Fatal(z.n, x)
		}
	}
}
