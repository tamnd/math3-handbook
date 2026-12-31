---
title: Solutions
---

## Check yourself

::: answer chk:obsv-opening
1. Yes, all three. The output gives $r_0 = y(0)$ and $r_0' = y'(0)$. By the first equation of motion $y''(0) = 3 r_0 + 2 s_0'$, so $s_0' = \tfrac12 (y''(0) - 3 y(0))$. A short piece of the output is enough.
2. $C = e_4^{\mathsf T}$, $CA = (0, -2, 0, 0)$, $CA^2 = (-6, 0, 0, -4)$ and $CA^3 = (0, 2, 0, 0)$. These rows span the space of $e_1$, $e_2$ and $e_4$, so the rank is $3$. The station misses $s_0$.
3. $k = s_0' + 2 r_0 = 0.2$ and $r(t) = 0.4 - 0.3 \cos t$. Then $s' = k - 2r = -0.6 + 0.6 \cos t$ and $s(t) = -0.6 t + 0.6 \sin t$. The angle drifts, so the satellite does not return.
:::

::: answer chk:obsv-observability
1. $C e^{At} = (1, t)$, so $M_2 = \int_0^2 \begin{bmatrix} 1 & t \\ t & t^2 \end{bmatrix} dt = \begin{bmatrix} 2 & 2 \\ 2 & 8/3 \end{bmatrix}$ and $\det M_2 = 16/3 - 4 = 4/3$.
2. Yes. $CA = (0, 1)$, and the rows $(1, 1)$ and $(0, 1)$ have the determinant $1$, so the rank is $2$.
3. $N(C, A) = \mathbb{R}^n$. Here $\ker C = \mathbb{R}^n$ is invariant under $A$, so it is the largest invariant subspace in $\ker C$ by @thm:obsv-kalman.
:::

::: answer chk:obsv-duality
1. The station gives $C = e_1^{\mathsf T}$, and the dual pair is $(A^{\mathsf T}, e_1)$. By @thm:obsv-duality, $\operatorname{rank} \mathcal{C}(A^{\mathsf T}, e_1) = \operatorname{rank} \mathcal{O}(e_1^{\mathsf T}, A) = 3$, so the dual pair is not controllable.
2. The target is $d = (1, 1)$, and the energy is $d^{\mathsf T} W_1^{-1} d = 12 - 6 - 6 + 4 = 4$.
3. $\int_0^T |C e^{At} z|^2 \, dt = z^{\mathsf T} M_T z \ge \lambda_{\min} |z|^2$, with equality for an eigenvector of the least eigenvalue $\lambda_{\min}$ of $M_T$. So $c = 1/\lambda_{\min}(M_T)$.
:::

::: answer chk:obsv-detectability
1. For $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$, $N = \operatorname{span} \{ e_2 \}$ and $A_N = 2$: the pair is neither observable nor detectable. For $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$, $N = \operatorname{span} \{ e_1 \}$ and $A_N = -1$: the pair is detectable but not observable.
2. At $\lambda = 0$ the matrix has the rows $(0, -1)$, $(0, 0)$ and $(0, 1)$, so its rank is $1$. Here $N = \operatorname{span} \{ e_1 \}$ and $A_N = 0$, so the pair is not detectable by @thm:obsv-detectable.
3. $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ and $C = 0$. No other row works for this $A$: the subspace $N$ is invariant, $A$ has no real eigenvector, so $N$ is $0$ or $\mathbb{R}^2$.
:::

::: answer chk:obsv-external
1. $G(s) = 1/(s + 1)$. The vectors $B$ and $AB = (-1, -3)$ span $\mathbb{R}^2$, so $R = \mathbb{R}^2$, and $N = \operatorname{span} \{ e_2 \}$. So $e_2$ spans $V_1 = R \cap N$: the second coordinate is reached but not seen.
2. $Ab = (1, -3)$ and $A^2 b = (-3, 7)$. So $cb = 1$, $cAb = -2$ and $cA^2 b = 4$.
3. Only of the dimension $0$. Each Markov parameter is $0$, so $\mathcal{O}(C, A) \, \mathcal{C}(A, B) = H_{n,n} = 0$ by @eq:obsv-factor. Both factors have the rank $n$, so $n = 0$.
:::

::: answer chk:obsv-minimal
1. $TB = \tilde B$ gives $T = 3$. Then $T A T^{-1} = 1$ and $C T^{-1} = 3/3 = 1$ also hold.
2. $D = 1$, $d(s) = s^2 + 3s + 2$, $N_0 = 3$ and $N_1 = 2$. So $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, $B = e_2$ and $C = \begin{bmatrix} 3 & 2 \end{bmatrix}$. The pair $(A, B)$ is controllable, and $CA = (-4, -3)$ gives $\det \mathcal{O}(C, A) = -9 + 8 = -1$. So the realization is minimal. Its Markov parameters begin with $2, -3, 5, -9, 17$.
3. Only $T = I$. The system is a second minimal realization of its own $G$, and $T = I$ satisfies @eq:obsv-similar, so part 2 of @thm:obsv-minimal excludes each other $T$.
:::

::: answer chk:obsv-hankel
1. Each row of $H_{r,s}$ is $3 \cdot 2^{i-1} (1, 2, 4, \dots)$, so $\rho = 1$. Take $A = 2$, $B = 1$ and $C = 3$.
2. $H_{r,s}$ has only the entry $1$ at the top left, so $\rho = 1$. Take $A = 0$, $B = 1$ and $C = 1$. Then $G(s) = 1/s$.
3. For $r \le r'$ and $s \le s'$ the matrix $H_{r,s}$ is the upper left corner of $H_{r',s'}$. A part of a matrix has at most the rank of the matrix.
:::

::: answer chk:obsv-sampling
1. Yes. With $h = \pi/2$, $y(0) = x_1^0$ and $y(\pi/2) = x_2^0$, and the determinant is $\sin(\pi/2) = 1$. So $x^0 = (y(0), y(\pi/2))$.
2. Here $x_1(t) = x_1^0 \cos 2t + \tfrac12 x_2^0 \sin 2t$. The rows $C$ and $C e^{Ah}$ give the determinant $\tfrac12 \sin 2h$. So the sampled pair is observable exactly when $h$ is not a multiple of $\pi/2$.
3. Yes. Here $n = 1$ and $g(x) = x + x^2$, and $Dg(0) = 1 \ne 0$ already gives one independent derivative.
:::

## Exercises

::: solution exr:obsv-three-pairs
1. $CA = (0, 0)$, so the rank is $1$ and $N = \operatorname{span} \{ e_1 \}$. The pair is not observable.
2. $CA = (1, 2)$, and the rows $(1, 1)$ and $(1, 2)$ have the determinant $1$. The pair is observable and $N = 0$.
3. $CA = (-1, 0)$, and the rows $(0, 1)$ and $(-1, 0)$ have the determinant $1$. The pair is observable and $N = 0$.
:::

::: solution exr:obsv-mass-spring
With $x_1 = x$ and $x_2 = x'$,
$$ A = \begin{bmatrix} 0 & 1 \\ -k/m & -c/m \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1/m \end{bmatrix} , \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix} , $$
and $D = 0$. The pair is observable, since $\mathcal{O}(C, A) = I$. Here $\det(sI - A) = s^2 + (c/m) s + k/m$ and $(sI - A)^{-1} B = (1, s)^{\mathsf T} / (m s^2 + c s + k)$. So $G(s) = 1/(m s^2 + c s + k)$.
:::

::: solution exr:obsv-tanks
The rows of $A$ are $(-1, 0, 0)$, $(1, -1, 0)$ and $(0, 1, -1)$.

- $y = x_3$: the rows $e_3^{\mathsf T}$, $(0, 1, -1)$ and $(1, -2, 1)$ have the determinant $-1$. Only this output gives an observable pair.
- $y = x_2$: the rows $e_2^{\mathsf T}$, $(1, -1, 0)$ and $(-2, 1, 0)$ have the rank $2$, and $N = \operatorname{span} \{ e_3 \}$. The last tank does not act on the first two.
- $y = x_1$: the rows are $e_1^{\mathsf T}$, $-e_1^{\mathsf T}$ and $e_1^{\mathsf T}$, and $N = \operatorname{span} \{ e_2, e_3 \}$.
:::

::: solution exr:obsv-diagonal-parts
$A^k B = ((-1)^k, (-2)^k, 0, 0)^{\mathsf T}$, so $R = \operatorname{span} \{ e_1, e_2 \}$. $C A^k = ((-1)^k, 0, (-3)^k, 0)$, and the rows for $k = 0, 1$ already span the space of $e_1$ and $e_3$, so $N = \operatorname{span} \{ e_2, e_4 \}$. Then $V_1 = R \cap N = \operatorname{span} \{ e_2 \}$, and we may take $V_2 = \operatorname{span} \{ e_1 \}$, $V_3 = \operatorname{span} \{ e_4 \}$ and $V_4 = \operatorname{span} \{ e_3 \}$, since $R + N = \operatorname{span} \{ e_1, e_2, e_4 \}$. With $S = [e_2, e_1, e_4, e_3]$,
$$ S^{-1} A S = \operatorname{diag}(-2, -1, -4, -3) , \qquad S^{-1} B = (1, 1, 0, 0)^{\mathsf T} , \qquad CS = \begin{bmatrix} 0 & 1 & 0 & 1 \end{bmatrix} . $$
The reached and seen part is $A_{22} = -1$, $B_2 = 1$, $C_2 = 1$. So $G(s) = 1/(s + 1)$, and the Markov parameters are $(-1)^{k-1}$.
:::

::: solution exr:obsv-discrete-duality
From $x_0 = 0$ we get $x_n = \sum_{k=0}^{n-1} A^{n-1-k} B u_k$. So the states reached in $n$ steps form $\operatorname{im} \mathcal{C}(A, B)$, and each state is reached if and only if $\operatorname{rank} \mathcal{C}(A, B) = n$. The outputs $y_0, \dots, y_{n-1}$ form the vector $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T}) \, p = \mathcal{C}(A, B)^{\mathsf T} p$. They determine $p$ if and only if this matrix has the kernel $0$, that is, the rank $n$. A matrix and its transpose have the same rank.
:::

::: solution exr:obsv-invariant-direct
Let $z \in N$ and fix $T > 0$. By @eq:obsv-kernels the function $\phi(t) = C e^{At} z$ is $0$ on $[0, T]$. By @prop:lsys-exp-derivative its derivative is $C A e^{At} z = C e^{At} (Az)$, since $A$ commutes with $e^{At}$. The derivative of the zero function is $0$ on $(0, T)$, and by continuity also at $0$ and $T$. So $C e^{At} (Az) = 0$ on $[0, T]$, and $Az \in N$ by @eq:obsv-kernels.
:::

::: solution exr:obsv-known-control
Here $e^{At} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$ and $C e^{A(t-s)} B = t - s$. The known effect of the control is $\int_0^t (t - s) \, ds = t^2/2$, so $z(t) = 1 + 2t$. As in @ex:obsv-car,
$$ M_1 = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{bmatrix} , \qquad M_1^{-1} = \begin{bmatrix} 4 & -6 \\ -6 & 12 \end{bmatrix} . $$
Since $e^{A^{\mathsf T} t} C^{\mathsf T} = (1, t)^{\mathsf T}$, the integral in @eq:obsv-recover is $\int_0^1 (1, t)^{\mathsf T} (1 + 2t) \, dt = (2, 7/6)^{\mathsf T}$. So $x^0 = M_1^{-1} (2, 7/6)^{\mathsf T} = (1, 2)^{\mathsf T}$. Check: $C e^{At} x^0 = 1 + 2t = z(t)$.
:::

::: solution exr:obsv-output-injection
Let $N = N(C, A)$ and $w \in N$. Then $Cw = 0$, so $(A + LC) w = Aw$, and $Aw \in N$ by @thm:obsv-kalman. So $N$ is invariant under $A + LC$, and it lies in $\ker C$. By @thm:obsv-kalman for the pair $(C, A + LC)$, $N \subseteq N(C, A + LC)$. The pair $(C, A)$ comes from $(C, A + LC)$ with $-L$ in place of $L$. So the same argument gives the other inclusion.
:::

::: solution exr:obsv-double-integrator-forms
For the first system, $A e_2 = e_1$ and $e_1^{\mathsf T} A = e_2^{\mathsf T}$, so $\mathcal{C} = [e_2, e_1]$ and $\mathcal{O}$ has the rows $e_1^{\mathsf T}$ and $e_2^{\mathsf T}$. For the second, $\tilde A e_1 = e_2$ and $e_2^{\mathsf T} \tilde A = e_1^{\mathsf T}$, so $\tilde{\mathcal{C}} = [e_1, e_2]$ and $\tilde{\mathcal{O}}$ has the rows $e_2^{\mathsf T}$ and $e_1^{\mathsf T}$. All four matrices have the rank $2$, so both systems are minimal by @thm:obsv-minimal. Both have the Markov parameters $0, 1, 0, 0, \dots$. From $\tilde{\mathcal{O}} = \mathcal{O} T^{-1}$ we get $T = \tilde{\mathcal{O}}^{-1} \mathcal{O} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. It swaps the two coordinates, and it satisfies @eq:obsv-similar.
:::

::: solution exr:obsv-noisy-ho-kalman
Computed with numpy. The singular values of $H_{9,9}$ begin with $4.571$, $0.6308$, $0.2962$ and $0.00235$, and the other five lie between $0.00013$ and $0.0015$. With $\rho = 3$ the eigenvalues of $A$ are $-0.60165$, $0.50175$ and $0.79991$. The numbers $C A^{k-1} B$ differ from the exact $h_k$ by at most $6.6 \cdot 10^{-4}$ for $k = 1, \dots, 19$. With $\rho = 4$ the eigenvalue $-0.6$ splits into the pair $-0.5685 \pm 0.0206 i$, and the other two are $0.5059$ and $0.7996$. The largest error grows to $1.2 \cdot 10^{-3}$. The fourth dimension models the noise and not the system.
:::

::: solution exr:obsv-detectable-pair
The rows $C$ and $CA = (-c_1, 2 c_2)$ have the determinant $3 c_1 c_2$, so the pair is observable exactly when $c_1 c_2 \ne 0$. The only eigenvalue with $\operatorname{Re} \lambda \ge 0$ is $2$. At $\lambda = 2$ the matrix of @thm:obsv-detectable has the rows $(3, 0)$, $(0, 0)$ and $(c_1, c_2)$, and the rank $2$ exactly when $c_2 \ne 0$. So the pair is detectable exactly when $c_2 \ne 0$: the output must see the unstable mode.
:::

::: solution exr:obsv-four-entries
Let $\mathbf{1} = (1, 1)^{\mathsf T}$. Then $G(s) = \mathbf{1} \mathbf{1}^{\mathsf T} / (s + 1)$. A realization of dimension $0$ gives the constant $G = D$, so the least dimension is at least $1$. The system $A = -1$, $B = \mathbf{1}^{\mathsf T}$, $C = \mathbf{1}$, $D = 0$ gives $C (s + 1)^{-1} B = G(s)$, so the least dimension is $1$. In agreement with @thm:obsv-ho-kalman, $h_k = (-1)^{k-1} \mathbf{1} \mathbf{1}^{\mathsf T}$, and each $H_{K,K}$ has the rank $1$.
:::

::: solution exr:obsv-two-output-samples
Let $c = \cos h$ and $\sigma = \sin h$. Then $x_1(h) = c x_1^0 + \sigma x_2^0$ and $x_3(h) = c x_3^0 + \sigma x_4^0$. The two samples give the four rows $e_1^{\mathsf T}$, $e_3^{\mathsf T}$, $(c, \sigma, 0, 0)$ and $(0, 0, c, \sigma)$. Their determinant is $\pm \sigma^2$, which is not $0$ when $h$ is not a multiple of $\pi$. Then the four numbers fix $x^0$. In general, $k$ samples give $kp$ numbers that depend linearly on $x^0 \in \mathbb{R}^n$. A linear map from $\mathbb{R}^n$ to $\mathbb{R}^{kp}$ is one to one only if $kp \ge n$.
:::

::: solution exr:obsv-square
Let $z \in N(C, A)$. Then $C A^k z = 0$ for $k = 0, \dots, n - 1$, and by @thm:obsv-kalman for each $k \ge 0$, since $N(C, A)$ is invariant under $A$. In particular $C (A^2)^k z = C A^{2k} z = 0$ for each $k$, so $z \in N(C, A^2)$. So $N(C, A) \subseteq N(C, A^2)$, and the second space is $0$ when $(C, A^2)$ is observable. The converse fails. Take $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ and $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Then $CA = (0, 1)$, so $(C, A)$ is observable. But $A^2 = -I$, and the rows $C$ and $-C$ have the rank $1$.
:::

::: solution exr:obsv-cube
Here $f = 0$ and $g(x) = x^3$. So $L_f g = Dg \cdot f = 0$, and $L_f^k g = 0$ for each $k \ge 1$. At $x^0 = 0$ also $Dg(0) = 0$. All the derivatives $D(L_f^k g)(0)$ vanish, and no one of them is independent, so the hypothesis fails. But the start $a$ gives the constant output $y(t) = a^3$. Since $t \mapsto t^3$ is strictly increasing, $a \ne b$ implies $a^3 \ne b^3$, and different starts give different outputs.
:::

::: solution exr:obsv-harmonic
Let $v \in \mathbb{R}^r$ and $q(t) = \sum_{i=1}^r v_i t^{i-1}$. By the hint,
$$ v^{\mathsf T} H_{r,r} v = \sum_{i,j=1}^r \frac{v_i v_j}{i + j - 1} = \int_0^1 q(t)^2 \, dt . $$
This is positive unless $q = 0$, that is, unless $v = 0$. So $H_{r,r}$ is positive definite and has the rank $r$. If a system of dimension $n$ realized the sequence, then $H_{r,r} = \mathcal{O}_r \mathcal{C}_r$ as in @eq:obsv-factor would have a rank at most $n$ for each $r$. The choice $r = n + 1$ gives a contradiction.
:::

::: solution exr:obsv-lean-kernel
For a $2 \times 2$ matrix, $A^2 = (\operatorname{tr} A) A - (\det A) I$, the theorem of Cayley and Hamilton. So $CA(Av) = C A^2 v = (\operatorname{tr} A) \, CAv - (\det A) \, Cv = 0$. If $v$ lies in the kernel, then $C(Av) = CAv = 0$ and $CA(Av) = 0$, so $Av$ lies in the kernel. Lean with Mathlib accepts this proof.

```lean
import Mathlib

open Matrix

/-- If `C v = 0` and `C (A v) = 0` for a real `2 × 2` matrix `A`,
then also `C (A (A v)) = 0`. -/
theorem obsv_kernel_two {p : Type*} (A : Matrix (Fin 2) (Fin 2) ℝ)
    (C : Matrix p (Fin 2) ℝ) (v : Fin 2 → ℝ) (h0 : C *ᵥ v = 0)
    (h1 : C *ᵥ (A *ᵥ v) = 0) : C *ᵥ (A *ᵥ (A *ᵥ v)) = 0 := by
  have hA : A * A = A.trace • A - A.det • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;>
      ring
  have h2 : A *ᵥ (A *ᵥ v) = A.trace • (A *ᵥ v) - A.det • v := by
    rw [Matrix.mulVec_mulVec, hA, Matrix.sub_mulVec, Matrix.smul_mulVec,
      Matrix.smul_mulVec, Matrix.one_mulVec]
  rw [h2, Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul, h0, h1]
  simp
```
:::
