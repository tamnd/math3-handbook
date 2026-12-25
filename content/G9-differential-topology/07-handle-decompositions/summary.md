---
title: Summary
---

- A handle of index $\lambda$ is a brick $D^\lambda \times D^{n-\lambda}$ that is glued along $S^{\lambda-1} \times D^{n-\lambda}$ (@def:hndl-handle). The smooth structure of the result is unique up to a diffeomorphism that is the identity on the brick and outside a neighbourhood of the glued part (@lem:hndl-side). Up to homotopy the handle is a cell of dimension $\lambda$ (@lem:hndl-core).
- An isotopy of the attaching map does not change the manifold. The data of the attachment are an embedded sphere and a framing of its normal bundle (@prop:hndl-isotopy). The framings of a knot in $S^3$ are the integers (@ex:hndl-unknot-framings).
- To cross a critical point of index $\lambda$ is to attach a handle of index $\lambda$ (@thm:hndl-morse). So each compact manifold with $\partial W = V \sqcup V'$ has a handle decomposition relative to $V$ (@cor:hndl-existence), and each decomposition comes from a Morse function (@prop:hndl-function).
- The handles can be attached in the order of their indices, and all handles of one index at the same time (@thm:hndl-rearrangement). Read from the top, a handle of index $\lambda$ is one of index $n - \lambda$ (@prop:hndl-dual). In a connected manifold one 0-handle or none is enough (@prop:hndl-one-zero-handle).
- The chain complex of an ordered decomposition has one generator for each handle, and the entries of its matrices are the intersection numbers $S_\beta \cdot B_\alpha$ of attaching spheres and belt spheres. Its homology is $H_*(W, V; \mathbb{Z})$ (@thm:hndl-boundary-operator).
- The dual decomposition has the transposed matrices, up to signs. For an oriented $W$ this proves $H_k(W, V) \cong H^{n-k}(W, V')$ (@thm:hndl-duality).
- A compact oriented $4k$-manifold with boundary has an intersection form and a signature (@def:hndl-form-boundary). The form is unimodular if each component of the boundary has the homology of a sphere (@prop:hndl-radical).
- A slide of one handle over another adds a column of a matrix to another column, and the inverse step to the rows of the next matrix (@prop:hndl-slide). A standard pair of handles can be put in or taken out (@prop:hndl-standard-pair).
- Slides classify the closed surfaces. A twisted strip changes two interlaced plain strips into two twisted ones (@lem:hndl-three-bands, @thm:hndl-surfaces).
- Each closed connected oriented 3-manifold has a Heegaard splitting (@prop:hndl-heegaard). Surgery on a sphere is what a handle does to the boundary, and its trace is the cobordism with this one handle (@def:hndl-surgery, @prop:hndl-trace).
- A framed link $L$ in $S^3$ gives a 4-manifold $W_L$. Its intersection form is the linking matrix, and $H_1(\partial W_L)$ is the cokernel of this matrix (@prop:hndl-linking-matrix). Each closed connected oriented 3-manifold is such a boundary (@thm:hndl-lickorish-wallace, without proof).
- A program computes homology groups and cycles from the matrices with exact integers, and it reduces a matrix by a list of slides (@alg:hndl-homology, @alg:hndl-slides).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D^\lambda \times D^{n-\lambda}$ | a handle of index $\lambda$ in dimension $n$ | @sec:hndl-handles |
| $W \cup_\varphi h$ | the manifold $W$ with a handle $h$ along an attaching map $\varphi$ | @sec:hndl-handles |
| $W_{(\lambda)}$ | the collar with all handles of index at most $\lambda$ | @sec:hndl-order |
| $N_\lambda$ | the upper boundary after these handles | @sec:hndl-order |
| $S_\beta$, $B_\alpha$ | an attaching sphere and a belt sphere | @sec:hndl-complex |
| $D_\lambda$ | the matrix of the boundary map on the handles of index $\lambda$ | @sec:hndl-complex |
| $Q_W$ | the intersection form of a manifold $W$ with boundary | @sec:hndl-complex |
| $\sigma(W)$ | the signature of $W$ | @sec:hndl-complex |
| $V_g$ | the handlebody of genus $g$ | @sec:hndl-order |
| $M_\varphi$ | the result of a surgery on $M$ | @sec:hndl-low |
| $W_L$ | the 4-manifold of a framed link $L$ | @sec:hndl-low |
| $Q_L$ | the linking matrix of a framed link $L$ | @sec:hndl-low |
