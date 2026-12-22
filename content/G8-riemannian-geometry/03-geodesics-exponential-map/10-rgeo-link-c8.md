---
title: Free motion on a manifold
---

## Hamilton's equations {#sec:rgeo-c8-link link=C8}

In classical mechanics the geodesic equation is the motion of a particle with kinetic energy and no potential. The metric identifies $TM$ with $T^*M$ by $v \mapsto \xi = \langle v, \cdot \rangle$, so $\xi_i = g_{ij} v^j$ in a chart. The energy $\frac12 |v|^2$ becomes the function
$$ H(x, \xi) = \tfrac12 \, g^{ij}(x) \, \xi_i \xi_j . $$ {#eq:rgeo-hamiltonian}
Use the canonical symplectic form of $T^*M$. By @eq:dfm-hamilton-equations the integral curves of $X_H$ satisfy
$$ \dot{x}^i = g^{ij} \xi_j , \qquad \dot{\xi}_k = -\tfrac12 \, \partial_k g^{ij} \, \xi_i \xi_j = \tfrac12 \, \partial_k g_{ij} \, \dot{x}^i \dot{x}^j . $$ {#eq:rgeo-hamilton}
Here we used $\partial_k g^{ij} = -g^{ia} \, \partial_k g_{ab} \, g^{bj}$. The first equation says that $\xi$ belongs to the vector $\dot{x}$. Then the second one is $\frac{d}{dt}(g_{kj} \dot{x}^j) = \frac12 \partial_k g_{ij} \dot{x}^i \dot{x}^j$. With @eq:lcc-christoffel this is @eq:rgeo-geodesic. So the geodesic flow is the Hamiltonian flow of $H$.

By @thm:dfm-hamiltonian-flow it keeps $H$, which is the constant speed. It also keeps the volume form $\omega^n$ of $T^*M$ and each level set of $H$. Together these two give a smooth measure on the unit tangent bundle $UM$ that the flow keeps. If $M$ is compact, its total mass is finite. A Killing field $X$ gives the function $\xi(X)$, which is linear in the momentum and constant along the flow. This is @prop:rgeo-killing-clairaut, a case of Noether's theorem: each symmetry gives a conserved quantity.

The dynamics of the flow depends on the curvature. On a flat torus two nearby geodesics separate at most linearly in time. On a compact surface with curvature $-1$ they separate exponentially, and almost every geodesic is dense. N10 studies such flows.
