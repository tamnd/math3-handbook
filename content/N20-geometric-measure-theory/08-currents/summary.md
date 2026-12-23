---
title: Summary
---

- The comass is the largest value on simple unit $m$-vectors, and the mass norm is its dual (@def:curr-comass).
- A current is a continuous linear functional on forms, with $\partial T(\omega) = T(d\omega)$ (@def:curr-current). Mass is lower semicontinuous (@eq:curr-lsc). A current of finite mass is a measure with a field of $m$-vectors (@prop:curr-finite-mass).
- A homotopy from $f$ to $g$ gives $g_\# T - f_\# T = \partial Q + R$ (@thm:curr-homotopy). A cone fills a current without boundary, with $\mathbf{M} \le \frac{R}{m+1} \mathbf{M}(T)$ (@cor:curr-cone).
- Normal currents have Lipschitz images (@prop:curr-lipschitz-image). In top dimension they are functions of bounded variation (@thm:curr-top-dimension), constant if there is no boundary (@cor:curr-constancy).
- Rectifiable currents have whole multiplicities, and integral currents have a rectifiable boundary too (@def:curr-integral).
- The masses of the slices satisfy $\int \mathbf{M}(\langle T, f, r \rangle) \, dr \le L \, \mathbf{M}(T)$ (@thm:curr-slicing). Almost every slice of an integral current is integral (@prop:curr-integral-slices).
- The flat norm allows a filling and a rest (@def:curr-flat-norm). In codimension $1$ an integral current without boundary is a sum of boundaries of nested sets (@thm:curr-codim-one).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{D}^m(U)$, $\mathcal{D}_m(U)$ | the $m$-forms with compact support in $U$, and the $m$-currents on $U$ | @sec:curr-currents |
| $\lVert \varphi \rVert$, $\lVert \xi \rVert$ | the comass of an $m$-covector $\varphi$, and the mass norm of an $m$-vector $\xi$ | @sec:curr-comass |
| $\partial T$ | the boundary of a current $T$ | @sec:curr-currents |
| $[\![M]\!]$ | the current of integration over an oriented surface $M$ | @sec:curr-currents |
| $\mathbf{M}(T)$, $\lVert T \rVert$ | the mass of $T$, and its mass measure | @sec:curr-currents |
| $T \llcorner h$ | the restriction of $T$ by a function or a form $h$ | @sec:curr-currents |
| $f_\# T$ | the image of $T$ under a map $f$ | @sec:curr-pushforward |
| $\langle T, f, r \rangle$ | the slice of $T$ by $f$ at $r$ | @sec:curr-slicing |
| $\mathbf{F}(T)$, $\mathbf{F}_{\mathbb{Z}}(T)$ | the flat norm of $T$, and the same with integral currents | @sec:curr-flat-norm |
