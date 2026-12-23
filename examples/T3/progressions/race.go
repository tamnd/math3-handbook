package progressions

// Lead says that at the prime X the class Class becomes the only leader, after another class or at the start.
type Lead struct{ X, Class int }

// Race is the record of a race between classes modulo q.
type Race struct {
	Changes []Lead      // the changes of the leader
	Primes  map[int]int // for each class, the number of primes at which it is the only leader
	Ties    int         // the number of primes at which two or more classes share the first place
	Count   map[int]int // the counts at the end
}

// RunRace counts the primes up to x in the given classes modulo q. After each prime of these classes it looks for the
// class with the strictly greatest count.
func RunRace(x, q int, classes []int) Race {
	// region race
	r := Race{Primes: map[int]int{}, Count: map[int]int{}}
	in := make([]bool, q)
	for _, a := range classes {
		in[a] = true
	}
	last := -1 // the last class that was the only leader
	EachPrime(x, func(p int) {
		if !in[p%q] {
			return
		}
		r.Count[p%q]++
		best, first := -1, 0
		for _, a := range classes {
			if n := r.Count[a]; n > first {
				best, first = a, n
			} else if n == first {
				best = -1 // a tie
			}
		}
		if best < 0 {
			r.Ties++
			return
		}
		r.Primes[best]++
		if best != last {
			r.Changes, last = append(r.Changes, Lead{p, best}), best
		}
	})
	return r
	// endregion
}
