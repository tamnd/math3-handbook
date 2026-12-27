package matching

// Change is one change of the prices in the Hungarian method: the phase of the person Person, the amount By, the job Job
// that is reached, and the person From whose pair with Job becomes tight.
type Change struct {
	Person, By, Job, From int
}

// Hungarian finds a cheapest assignment of n persons to n jobs. A pair with the cost None is not allowed. It returns the
// job of each person and the prices u of the persons and v of the jobs. If there is no assignment, then job is nil, and
// hall is a set of persons who know fewer jobs than they are.
func Hungarian(c [][]int) (job, u, v, hall []int, log []Change) {
	n := len(c)
	u, v = make([]int, n), make([]int, n)
	job = make([]int, n)
	person := make([]int, n)
	for i := range n {
		job[i], person[i] = -1, -1
		u[i] = None
		for j := range n {
			u[i] = min(u[i], c[i][j])
		}
		if u[i] == None {
			return nil, nil, nil, []int{i}, log
		}
	}
	for s := range n {
		slack, from, in := make([]int, n), make([]int, n), make([]bool, n)
		for j := range slack {
			slack[j] = None
		}
		tree := []int{s} // the persons in the tree of the free person s
		j := -1          // the job that was reached last
		for j < 0 || person[j] >= 0 {
			if j >= 0 {
				tree = append(tree, person[j])
			}
			// region round-of-prices
			i := tree[len(tree)-1] // the new person makes some slacks smaller
			next := -1
			for k := range n {
				if in[k] {
					continue
				}
				if c[i][k] < None && c[i][k]-u[i]-v[k] < slack[k] {
					slack[k], from[k] = c[i][k]-u[i]-v[k], i
				}
				if slack[k] < None && (next < 0 || slack[k] < slack[next]) {
					next = k
				}
			}
			if next < 0 {
				return nil, nil, nil, tree, log // Hall: the tree knows only the jobs in it
			}
			by := slack[next]
			for _, i := range tree {
				u[i] += by
			}
			for k := range n {
				if in[k] {
					v[k] -= by
				} else if slack[k] < None {
					slack[k] -= by
				}
			}
			j, in[next] = next, true
			// endregion
			log = append(log, Change{s, by, j, from[j]})
		}
		for i := -1; i != s; { // change the pairs along the path back to s
			i = from[j]
			person[j], job[i], j = i, j, job[i]
		}
	}
	return job, u, v, nil, log
}
