package maxcut

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
)

func report(name string, n int, edges []Edge) {
	rng := rand.New(rand.NewPCG(11, 1))
	v, vals := Vectors(n, Dimension(n), edges, 1e-13, rng)
	y, b := Certificate(n, edges, v, 10000)
	f, _ := b.Float64()
	opt := -1
	if n <= 16 {
		opt = Largest(n, edges)
	}
	cuts, _ := GoemansWilliamson(edges, v, 1000, rng)
	hist := map[int]int{}
	sum := 0
	for _, c := range cuts {
		hist[c]++
		sum += c
	}
	fmt.Println(name, "r", Dimension(n), "rounds", len(vals)-1, "value", vals[len(vals)-1], "bound", b, f, "opt", opt, "expected", Expected(edges, v), "mean", float64(sum)/1000, "hist", hist, "y", y)
}

func TestExplore(t *testing.T) {
	fmt.Println(Constant())
	a, al := Constant()
	fmt.Println(a*180/math.Pi, al, math.Cos(a))
	report("C5", 5, Cycle(5))
	report("K3", 3, Cycle(3))
	report("P", 10, Petersen())
	report("Clebsch", 16, Clebsch())
	report("roads", 8, bruteforce.Roads())
	towns := bruteforce.Complete(bruteforce.Distances(8, bruteforce.Roads()))
	report("towns", 8, towns)
	rng := rand.New(rand.NewPCG(11, 1))
	v, vals := Vectors(8, 4, towns, 1e-13, rng)
	for _, w := range v {
		fmt.Println(w)
	}
	fmt.Println(vals[:12])
	for _, n := range []int{20, 50, 100} {
		report(fmt.Sprint("cubic", n), min(n, 1000), Cubic(n, rng))
	}
}
