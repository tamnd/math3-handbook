package regions

import (
	"flag"
	"math"
	"runtime"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

var limit = flag.Int("limit", 1000, "TestRealZeros treats the fundamental discriminants up to this size")

// L(σ, χ_D) > 0 on [1/2, 1] for all fundamental discriminants D with |D| <= limit. For |D| <= 10^4 run
//
//	go test ./T3/regions -run RealZeros -timeout 5h -v -args -limit 10000
func TestRealZeros(t *testing.T) {
	type result struct {
		D, values int
		least     float64
		ok        bool
	}
	jobs, out := make(chan int), make(chan result)
	var wg sync.WaitGroup
	for range runtime.GOMAXPROCS(0) {
		wg.Go(func() {
			for D := range jobs {
				v, l, ok := NoRealZero(D)
				out <- result{D, v, l, ok}
			}
		})
	}
	go func() {
		for D := -*limit; D <= *limit; D++ {
			if characters.Fundamental(D) {
				jobs <- D
			}
		}
		close(jobs)
		wg.Wait()
		close(out)
	}()
	count, first, total := 0, 0, 0
	most, least := result{}, result{least: math.Inf(1)}
	for r := range out {
		if !r.ok {
			t.Errorf("no proof for D = %d", r.D)
		}
		count++
		total += r.values
		if r.values == 0 {
			first++
		}
		if r.values > most.values {
			most = r
		}
		if r.least < least.least {
			least = r
		}
	}
	t.Logf("%d discriminants, %d without a negative partial sum, %d values of L, at most %d (D = %d), least value %.6f (D = %d)",
		count, first, total, most.values, most.D, least.least, least.D)
	if *limit == 1000 && (count != 607 || first != 158 || most.D != -163 || most.values != 30) {
		t.Error("the counts of the text are wrong")
	}
}
