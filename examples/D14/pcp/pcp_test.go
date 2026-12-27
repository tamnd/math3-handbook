package pcp

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

func TestOneBadClause(t *testing.T) {
	if p := 1 - math.Pow(1-1e-6, 10); math.Abs(p-0.00000999995500012) > 1e-15 {
		t.Errorf("ten draws see the bad clause with probability %.14f", p)
	}
	// the least number of draws with 1 - (1 - e)^k >= 1/2, and for one in a thousand
	for _, c := range []struct {
		part float64
		want int
	}{{1e-6, 693147}, {1e-3, 693}, {1e-2, 69}} {
		if k := int(math.Ceil(math.Log(0.5) / math.Log1p(-c.part))); k != c.want {
			t.Errorf("part %g needs %d draws, want %d", c.part, k, c.want)
		}
	}
	rounds := 0
	for m := 1; m < 1000; m *= 2 {
		rounds++
	}
	if rounds != 10 {
		t.Errorf("from 10^-6 to 10^-3 in %d rounds, want 10", rounds)
	}
}

func TestSmallCycles(t *testing.T) {
	for n := 1; n <= 9; n++ {
		if least, _ := Cycle(n, 2, 0).Unsat(); least != n%2 {
			t.Errorf("cycle %d with two colours violates %d edges, want %d", n, least, n%2)
		}
		want := 0
		if n == 1 {
			want = 1
		}
		if least, _ := Cycle(n, 3, 0).Unsat(); least != want {
			t.Errorf("cycle %d with three colours violates %d edges, want %d", n, least, want)
		}
	}
}

func TestClauseGraph(t *testing.T) {
	good := []Clause3{{1, 2, 3}, {-1, -2, 4}, {1, -3, -4}}
	g := ClauseGraph(4, good)
	if least, _ := g.Unsat(); least != 0 || len(g.Edges) != 9 || g.N != 7 {
		t.Errorf("least %d, %d edges, %d vertices, want 0, 9, 7", least, len(g.Edges), g.N)
	}
	var all []Clause3 // the eight clauses on three variables: each assignment violates exactly one
	for s := range 8 {
		c := Clause3{1, 2, 3}
		for h := range c {
			if s>>h&1 == 1 {
				c[h] = -c[h]
			}
		}
		all = append(all, c)
	}
	if least, _ := ClauseGraph(3, all).Unsat(); least != 1 {
		t.Errorf("eight clauses: %d violated edges, want 1", least)
	}
}

func TestPowerOfCycle(t *testing.T) {
	want := [][]int{{1, 2, 0, 12}, {1, 2, 8, 30}}
	edges := [][]int{{5, 10, 20, 40}, {10, 15, 45, 135}}
	letters := []int{2, 8, 32, 32}
	for loops := range 2 {
		for k := range 4 {
			g := Cycle(5, 2, loops)
			if k > 0 {
				g = g.Power(k)
			}
			if g.K != letters[k] || len(g.Edges) != edges[loops][k] {
				t.Errorf("loops %d, t = %d: %d letters and %d edges", loops, k, g.K, len(g.Edges))
			}
			if least, _ := g.Unsat(); least != want[loops][k] {
				t.Errorf("loops %d, t = %d: %d violated walks, want %d", loops, k, least, want[loops][k])
			}
		}
	}
}

func TestSatisfiablePowers(t *testing.T) {
	for k := 1; k <= 3; k++ {
		if least, _ := Cycle(4, 2, 1).Power(k).Unsat(); least != 0 {
			t.Errorf("the even cycle has a power with %d violated walks", least)
		}
	}
}

func bit(x, i int) int { return x >> i & 1 }

func majority(x int) int { return (bit(x, 0) + bit(x, 1) + bit(x, 2)) / 2 }

func bent(x int) int { return bit(x, 0)*bit(x, 1) + bit(x, 2)*bit(x, 3) }

func TestLinearityExamples(t *testing.T) {
	for _, c := range []struct {
		name                       string
		f                          []uint8
		rejections, distance, plus int
	}{
		{"majority of three", Table(3, majority), 24, 2, 3},
		{"x1x2 + x3x4", Table(4, bent), 120, 6, 10},
	} {
		if r, d := Rejections(c.f), Distance(c.f); r != c.rejections || d != c.distance {
			t.Errorf("%s: %d pairs rejected and distance %d, want %d and %d", c.name, r, d, c.rejections, c.distance)
		}
		plus := 0
		for _, s := range Coefficients(c.f) {
			if s > 0 {
				plus++
			}
		}
		if plus != c.plus {
			t.Errorf("%s: %d positive coefficients, want %d", c.name, plus, c.plus)
		}
	}
	if got := Coefficients(Table(3, majority)); !slices.Equal(got, []int{0, 4, 4, 0, 4, 0, 0, -4}) {
		t.Errorf("sums of the majority: %v", got)
	}
}

// All functions of up to four bits: the number of rejected pairs follows from the cubes of the sums, the
// part of the rejected pairs is at least the distance d and at least 3d - 6d^2, and its mean over all
// functions is 1/2.
func TestLinearityAllFunctions(t *testing.T) {
	for n := 1; n <= 4; n++ {
		size, total, linear := 1<<n, 0, 0
		for word := range 1 << size {
			f := Table(n, func(x int) int { return word >> x })
			r, d, cubes := Rejections(f), Distance(f), 0
			for _, s := range Coefficients(f) {
				cubes += s * s * s
			}
			// 1 - 2r/size^2 = cubes/size^3
			if size*size*size-2*r*size != cubes {
				t.Fatalf("n = %d, word %d: %d pairs, cubes %d", n, word, r, cubes)
			}
			if r < d*size || r < 3*d*size-6*d*d {
				t.Fatalf("n = %d, word %d: %d pairs, distance %d", n, word, r, d)
			}
			total += r
			if r == 0 {
				linear++
			}
		}
		// each pair is rejected by exactly one half of all functions
		if linear != size || 2*total != size*size<<size {
			t.Errorf("n = %d: %d linear functions, %d rejections in total", n, linear, total)
		}
	}
}

// The numbers of the table in the solution of the exercise on random functions.
func TestRandomFunctions(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 2026))
	want := map[int][2]float64{4: {0.4875, 0.2750}, 6: {0.5097, 0.3578}, 8: {0.5029, 0.4117}, 10: {0.5002, 0.4504}}
	for n := 4; n <= 10; n += 2 {
		size := 1 << n
		const runs = 20
		var part, dist float64
		for range runs {
			f := RandomTable(n, rng)
			r, d := float64(Rejections(f))/float64(size*size), float64(Distance(f))/float64(size)
			if r < d {
				t.Errorf("n = %d: rejection %f below the distance %f", n, r, d)
			}
			part, dist = part+r/runs, dist+d/runs
		}
		if math.Abs(part-want[n][0]) > 5e-5 || math.Abs(dist-want[n][1]) > 5e-5 {
			t.Errorf("n = %d: mean rejection %.4f, mean distance %.4f", n, part, dist)
		}
	}
}

func TestQuadraticSystems(t *testing.T) {
	line := Equation{0b1001, 1} // z1 + z2 = 1
	solvable := System{2, []Equation{line, {0b0010, 0}}}
	unsolvable := System{2, []Equation{line, {0b0010, 1}}}
	for _, c := range []struct {
		name string
		sys  System
		p    Proof
		want int
	}{
		{"solvable, z = (1, 0)", solvable, Honest(2, 1), 0},
		{"unsolvable, z = (1, 1)", unsolvable, Honest(2, 3), 8192},
		{"unsolvable, forged matrix", unsolvable, LinearProof(2, 1, 0b0011), 4096},
	} {
		if r, all := c.sys.Count(c.p); r != c.want || all != 16384 {
			t.Errorf("%s: %d of %d runs reject, want %d of 16384", c.name, r, all, c.want)
		}
	}
	least := 16384
	for u := range uint32(4) {
		for w := range uint32(16) {
			r, _ := unsolvable.Count(LinearProof(2, u, w))
			least = min(least, r)
		}
	}
	if least != 4096 {
		t.Errorf("the best pair of linear tables is rejected by %d runs, want 4096", least)
	}
}

// For a matrix M the number y.Mz is 1 for the part (1 - 2^-rank)/2 of all pairs (y, z).
func TestTensorRank(t *testing.T) {
	const s = 3
	for m := range uint32(1) << (s * s) {
		bad := 0
		for y := range uint32(1) << s {
			for z := range uint32(1) << s {
				bad += int(parity(m & Outer(s, y, z)))
			}
		}
		rank := 0
		rows := []uint32{m & 7, m >> 3 & 7, m >> 6 & 7}
		for i := range rows {
			if rows[i] == 0 {
				continue
			}
			rank++
			low := rows[i] & -rows[i]
			for j := i + 1; j < len(rows); j++ {
				if rows[j]&low != 0 {
					rows[j] ^= rows[i]
				}
			}
		}
		if want := (64 - 64>>rank) / 2; bad != want {
			t.Fatalf("matrix %b of rank %d: %d places, want %d", m, rank, bad, want)
		}
	}
}

func parity(x uint32) uint32 {
	x ^= x >> 8
	x ^= x >> 4
	x ^= x >> 2
	return (x ^ x>>1) & 1
}

// The constants of one round, as in the last proof of the chapter.
func TestRoundConstants(t *testing.T) {
	d, p, s := 130.0, 0.5, 1024.0
	lambda := 122 + 5*math.Sqrt2
	log10kappa := (-math.Log(2*s) - (4+math.Sqrt(2*s))/p) / math.Ln10
	log10beta := 4*log10kappa - math.Log10(4*(1+d/(d-lambda)))
	log10t := 2 * (math.Log10(2*1600*4200) - log10beta)
	t.Logf("log10 kappa %.4f, beta %.4f, t %.4f", log10kappa, log10beta, log10t)
	for _, c := range []struct{ got, want float64 }{{log10kappa, -46.093}, {log10beta, -187.125}, {log10t, 388.507}} {
		if math.Abs(c.got-c.want) > 0.001 {
			t.Errorf("got %.4f, want %.3f", c.got, c.want)
		}
	}
	if digits := int(log10t) + 1; digits != 389 {
		t.Errorf("t has %d digits, want 389", digits)
	}
	if r := math.Pow(0.95, 14); r >= 0.5 || math.Pow(0.95, 13) <= 0.5 {
		t.Errorf("14 runs have the error %f", r)
	}
	if new(big.Int).Exp(big.NewInt(2), big.NewInt(10), nil).Cmp(big.NewInt(1000)) <= 0 {
		t.Error("ten doublings are too few")
	}
}
