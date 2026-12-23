package places

import (
	"math/big"
	"math/rand"
	"reflect"
	"testing"
)

// holds checks |x - A|_P <= P^-K for all conditions and |x - a| <= eps.
func holds(conds []Cond, a, eps, x *big.Rat) bool {
	for _, c := range conds {
		d := new(big.Rat).Sub(x, c.A)
		if d.Sign() != 0 && OrderRat(d, c.P) < c.K {
			return false
		}
	}
	d := new(big.Rat).Sub(x, a)
	return d.Abs(d).Cmp(eps) <= 0
}

func TestText(t *testing.T) {
	conds := []Cond{{2, big.NewRat(1, 1), 3}, {3, big.NewRat(2, 1), 2}}
	half, eps := big.NewRat(1, 2), big.NewRat(1, 100)
	if !holds(conds, half, eps, big.NewRat(2657, 5329)) {
		t.Error("2657/5329 is not good")
	}
	x := Approximate(conds, half, eps)
	if x.Cmp(big.NewRat(1793, 3601)) != 0 || !holds(conds, half, eps, x) {
		t.Errorf("x = %v", x)
	}
}

func TestByHand(t *testing.T) {
	conds := []Cond{{2, big.NewRat(3, 1), 2}, {5, big.NewRat(1, 1), 1}}
	x := big.NewRat(97, 67)
	if !holds(conds, big.NewRat(141421, 100000), big.NewRat(49, 1000), x) {
		t.Error("97/67 is not good")
	}
}

func TestFivePlaces(t *testing.T) {
	conds := []Cond{{2, big.NewRat(1, 1), 10}, {3, big.NewRat(1, 3), 5}, {5, big.NewRat(2, 1), 4}, {7, big.NewRat(0, 1), 3}}
	a, eps := big.NewRat(141421356, 100000000), big.NewRat(1, 1000000)
	x := Approximate(conds, a, eps)
	if !holds(conds, a, eps, x) {
		t.Errorf("x = %v", x)
	}
	if want, _ := new(big.Rat).SetString("113158624684208131/80015200030080003"); x.Cmp(want) != 0 {
		t.Errorf("x = %v, want %v", x, want)
	}
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	primes := []int64{2, 3, 5, 7, 11, 13, 17, 101}
	for i := 0; i < 500; i++ {
		var conds []Cond
		for _, j := range rng.Perm(len(primes))[:rng.Intn(6)] {
			conds = append(conds, Cond{primes[j], big.NewRat(rng.Int63n(2001)-1000, rng.Int63n(1000)+1), rng.Intn(5) + 1})
		}
		a := big.NewRat(rng.Int63n(2001)-1000, rng.Int63n(1000)+1)
		eps := big.NewRat(rng.Int63n(9)+1, rng.Int63n(1000000)+1)
		if x := Approximate(conds, a, eps); !holds(conds, a, eps, x) {
			t.Fatalf("%v, a = %v, eps = %v: x = %v", conds, a, eps, x)
		}
	}
}

func random(rng *rand.Rand, p int) Poly {
	for {
		g := make(Poly, rng.Intn(9)+1)
		for i := range g {
			g[i] = rng.Intn(p)
		}
		if g = trim(g); len(g) > 0 {
			return g
		}
	}
}

func TestSum(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for i := 0; i < 200; i++ {
		p := []int{2, 3, 5, 7}[i%4]
		g, h, sum := random(rng, p), random(rng, p), 0
		for _, b := range Orders(g, h, p) {
			sum += b.Deg * b.Ord
		}
		if sum != 0 {
			t.Fatalf("p = %d, g = %v, h = %v: sum %d", p, g, h, sum)
		}
		f := Poly{1}
		for _, b := range Factor(g, p) {
			for j := 0; j < b.Ord; j++ {
				f = Mul(f, b.P, p)
			}
		}
		if f = Mul(f, Poly{g[len(g)-1]}, p); !reflect.DeepEqual(f, g) {
			t.Fatalf("p = %d: the factors of %v give %v", p, g, f)
		}
	}
}

func TestOrders(t *testing.T) {
	inf := func(n int) Place { return Place{nil, 1, n} }
	for _, c := range []struct {
		g, h Poly
		p    int
		want []Place
	}{
		{Poly{0, 1, 0, 0, 1}, Poly{1, 1, 0, 1}, 2,
			[]Place{{Poly{0, 1}, 1, 1}, {Poly{1, 1}, 1, 1}, {Poly{1, 1, 1}, 2, 1}, {Poly{1, 1, 0, 1}, 3, -1}, inf(-1)}},
		{Poly{1, 0, 0, 1}, Poly{0, 1, 1}, 2, []Place{{Poly{1, 1, 1}, 2, 1}, {Poly{0, 1}, 1, -1}, inf(-1)}},
		{Poly{1, 0, 0, 1}, Poly{0, 1, 1}, 3, []Place{{Poly{1, 1}, 1, 2}, {Poly{0, 1}, 1, -1}, inf(-1)}},
		{Poly{1, 0, 1}, Poly{1, 0, 1, 1}, 2, []Place{{Poly{1, 1}, 1, 2}, {Poly{1, 0, 1, 1}, 3, -1}, inf(1)}},
		{Poly{2, 0, 1}, Poly{0, 0, 0, 1}, 3, []Place{{Poly{1, 1}, 1, 1}, {Poly{2, 1}, 1, 1}, {Poly{0, 1}, 1, -3}, inf(1)}},
	} {
		if got := Orders(c.g, c.h, c.p); !reflect.DeepEqual(got, c.want) {
			t.Errorf("Orders(%v, %v, %d) = %v", c.g, c.h, c.p, got)
		}
	}
}

// TestCount counts the places of small degree: 3, 1, 2 over F_2 and 4, 3 over
// F_3, with the place at infinity.
func TestCount(t *testing.T) {
	count := func(p, d int) int {
		n := 0
		for k := 0; monic(d, k, p) != nil; k++ {
			if f := Factor(monic(d, k, p), p); len(f) == 1 && f[0].Ord == 1 {
				n++
			}
		}
		return n
	}
	got := []int{count(2, 1) + 1, count(2, 2), count(2, 3), count(3, 1) + 1, count(3, 2)}
	if want := []int{3, 1, 2, 4, 3}; !reflect.DeepEqual(got, want) {
		t.Errorf("counts %v", got)
	}
}
