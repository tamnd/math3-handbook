---
title: Notes
---

## History

T. E. Harris and F. S. Ross studied the capacity of the railway network from the Soviet Union to Eastern Europe in 1955, and they asked for both the largest flow and the cheapest cut. A. Schrijver tells this story, together with the older history of the transportation problem [@schrijver2002]. L. R. Ford and D. R. Fulkerson proved the max-flow min-cut theorem in a report of 1954, published in 1956 [@ford1956]. P. Elias, A. Feinstein and C. E. Shannon proved it independently in 1956, for networks of communication channels [@elias1956]. Ford and Fulkerson wrote the first book on flows in 1962, with the labelling method, its uses for matchings and paths, and an example with irrational capacities on which the method fails [@ford1962]. U. Zwick found the smallest such networks [@zwick1995].

J. Edmonds and R. M. Karp proved in 1972 that shortest augmenting paths give a bound that is polynomial in the size of the network [@edmonds1972]. Y. Dinitz found the method of layered networks and blocking flows in 1970, and he later described the original version and the version that S. Even made known in the West [@dinitz2006]. A. V. Goldberg and R. E. Tarjan replaced augmenting paths by preflows in 1988 [@goldberg1988]. L. Chen, R. Kyng, Y. P. Liu, R. Peng, M. Probst Gutenberg and S. Sachdeva found an algorithm in almost linear time in 2022 [@chen2022].

The theorems that flows unify are older. K. Menger proved his theorem on disjoint paths in 1927 [@menger1927], D. Kőnig proved the theorem on matchings and covers in 1931 [@konig1931], and P. Hall proved the marriage theorem in 1935 [@hall1935]. J. E. Hopcroft and R. M. Karp found the fast algorithm for bipartite matching in 1973 [@hopcroft1973]. B. L. Schwartz decided the elimination of teams by a flow in 1966 [@schwartz1966], and J.-C. Picard reduced selection problems to a minimum cut in 1976 [@picard1976].

## Where it goes

Chapter 11 contrasts problems such as maximum flow, which have algorithms in polynomial time, with the problems that are NP-hard. C7 Combinatorial Optimization adds costs to the arcs, treats flows of least cost, and shows that the max-flow min-cut theorem is a case of the duality of linear programs. There the integrality theorem returns as the total unimodularity of the matrix of a network. D3 studies Menger's theorem and the connectivity of graphs.

## Other books

J. Kleinberg and É. Tardos [@kleinberg2006, Chapter 7] treat flows, matchings, circulations, project selection and the elimination of teams, with the same proofs as this chapter. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapter 24] give the Ford-Fulkerson method, Edmonds-Karp and bipartite matching. Ford and Fulkerson [@ford1962] is still a clear account of the theory. A. Schrijver [@schrijver2005] covers flows, cuts, disjoint paths and matchings in depth, with their history.
