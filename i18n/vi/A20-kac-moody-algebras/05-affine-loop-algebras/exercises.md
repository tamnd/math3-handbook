---
title: "Bài tập"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/exercises.md
source_hash: "d9cc83b8"
translator: agent
reviewed_by: ""
---

Trừ khi bài tập nói khác, $\dot{\mathfrak{g}}$ là đại số đơn với dạng chuẩn hóa, còn $\hat L$, $\hat{\mathfrak{g}}$ như trong @sec:afla-loop và @sec:afla-realization.

::: exercise exr:afla-bracket-sl2 {level=1}
Trong $\widehat{\mathfrak{sl}}_2$, với các ký hiệu của @sec:afla-opening, tính $[e_2, f_{-2}]$, $[h_1, e_{-1}]$ và $[e_1, e_{-1}]$.
:::

::: exercise exr:afla-psi-alternating {level=1}
Từ @eq:afla-psi, chỉ ra rằng $\psi(b, a) = -\psi(a, b)$ và $\psi(a, a) = 0$ với mọi $a, b \in L\dot{\mathfrak{g}}$.
:::

::: exercise exr:afla-loop-centre {level=1}
Chỉ ra rằng tâm của $L\dot{\mathfrak{g}}$ bằng $0$, và tâm của $\hat L$ là $\mathbb{C}K$.
:::

::: exercise exr:afla-marks-sln {level=1}
Với $\dot{\mathfrak{g}} = \mathfrak{sl}_n$, $n \ge 2$, chỉ ra rằng mọi nhãn và mọi đối nhãn của $A_{n-1}^{(1)}$ đều bằng $1$, rằng $h^\vee = n$, và rằng $\alpha_0^\vee = K - (E_{11} - E_{nn})$.
:::

::: exercise exr:afla-residue {level=2}
Với $a = p(t)x$ và $b = q(t)y$, đặt $(a \mid b)_t = p(t)q(t)(x \mid y)$, và mở rộng song tuyến tính. Cho $\operatorname{Res}$ là ánh xạ gán cho mỗi đa thức Laurent hệ số của $t^{-1}$ trong nó. Chỉ ra rằng $\psi(a, b) = \operatorname{Res}\,(\tfrac{da}{dt} \mid b)_t$. Dùng $\operatorname{Res}\tfrac{df}{dt} = 0$ để chứng minh lại rằng $\psi$ là một 2-đối chu trình.
:::

::: exercise exr:afla-derived {level=2}
Chỉ ra rằng các phần tử $e_0, \dots, e_\ell, f_0, \dots, f_\ell$ của @thm:afla-realization sinh ra $\hat L$.
:::

::: exercise exr:afla-witt {level=2}
Với $n \in \mathbb{Z}$, cho $D_n(t^m x) = m\,t^{m+n}x$ và $D_n(K) = 0$ trên $\hat L$. Chỉ ra rằng mỗi $D_n$ là một phép suy dẫn của $\hat L$ và $[D_m, D_n] = (n - m)D_{m+n}$. Kiểm tra cả hai khẳng định bằng một chương trình với $\mathfrak{sl}_2$ và các bậc $|m| \le 3$.
:::

::: exercise exr:afla-level-count {level=2}
Chỉ ra rằng $\widehat{\mathfrak{sl}}_n$ có $\binom{k + n - 1}{n - 1}$ phần tử của $P_+$ có mức $k$, modulo $\mathbb{C}\delta$. Liệt kê chúng với $n = 3$ và $k = 2$.
:::

::: exercise exr:afla-scale {level=2}
Cho $r \ne 0$, và cho $\hat L_r$ được dựng như $\hat L$ với đối chu trình $r\psi$ và phần tử tâm $K_r$. Chỉ ra rằng $t^n x \mapsto t^n x$, $K_r \mapsto K/r$ là một đẳng cấu $\hat L_r \to \hat L$. Với $e_0 = tE_0$ và $f_0 = t^{-1}F_0$, giá trị nào của $(E_0 \mid F_0)$ cho $[e_0, f_0] = rK_r - \theta^\vee$?
:::

::: exercise exr:afla-heisenberg-centre {level=2}
Chỉ ra rằng tâm của đại số con Heisenberg thuần nhất $\mathfrak{s}$ là $t^0\dot{\mathfrak{h}} \oplus \mathbb{C}K$.
:::

::: exercise exr:afla-highest-dim-one {level=2}
Cho $V$ là một môđun hữu hạn chiều trên $\hat{\mathfrak{g}}$, sinh bởi một vectơ $v$ sao cho $e_i v = 0$ với mọi $i$ và $hv = \lambda(h)v$ với mọi $h \in \mathfrak{h}$. Chỉ ra rằng $\dim V = 1$.
:::

::: exercise exr:afla-window {level=2 compute=true}
Với $\mathfrak{sl}_2$, lấy các vòng có bậc trong cửa sổ $[-4, 4]$. Cố định $s$ với $|s| \le 4$. Xét các ánh xạ song tuyến tính thay phiên trên các cặp có tổng bậc $s$ thỏa @eq:afla-cocycle trên mọi bộ ba nằm trong cửa sổ. Tính số chiều của không gian này modulo các ánh xạ $\mu \circ [\cdot, \cdot]$. So sánh với @thm:afla-cohomology.
:::

::: exercise exr:afla-polynomial {level=3}
Cho $\dot{\mathfrak{g}}[t] = \dot{\mathfrak{g}} \otimes \mathbb{C}[t] \subseteq L\dot{\mathfrak{g}}$. Chỉ ra rằng với mọi không gian vectơ $Z$, mọi 2-đối chu trình $\omega \colon \dot{\mathfrak{g}}[t] \times \dot{\mathfrak{g}}[t] \to Z$ đều là một đối bờ. Suy ra rằng mọi mở rộng tâm của $\dot{\mathfrak{g}}[t]$ bởi $Z$ đều tương đương với tổng trực tiếp.
:::

::: exercise exr:afla-same-point {level=3}
Cho $a \in \mathbb{C}^\times$. Chỉ ra rằng $V(a) \otimes V(a)$ khả quy với mọi môđun $V$ trên $\dot{\mathfrak{g}}$ có $\dim V \ge 2$. Với $\dot{\mathfrak{g}} = \mathfrak{sl}_2$ và $V$, $W$ bất khả quy, chỉ ra rằng $V(a) \otimes W(a)$ chỉ bất khả quy khi $\dim V = 1$ hoặc $\dim W = 1$.
:::

::: exercise exr:afla-inner {level=3}
Cho $\sigma = \operatorname{Ad}\operatorname{diag}(i, -i)$ trên $\mathfrak{sl}_2$, với $\sigma(e) = -e$, $\sigma(f) = -f$, $\sigma(h) = h$. Định nghĩa $\Phi \colon L(\mathfrak{sl}_2, \sigma) \to L\mathfrak{sl}_2$ bởi $\Phi(t^n e) = t^{(n+1)/2}e$ và $\Phi(t^n f) = t^{(n-1)/2}f$ với $n$ lẻ, và $\Phi(t^{2k}h) = t^k h$. Chỉ ra rằng $\Phi$ là một đẳng cấu đại số Lie và $\psi(\Phi a, \Phi b) = \tfrac12\psi(a, b) + \mu([a, b])$, trong đó $\mu(t^j x) = \delta_{j0}\operatorname{tr}(xh)/4$. Suy ra rằng $L(\mathfrak{sl}_2, \sigma)$ cùng với đối chu trình $\tfrac12\psi$ và $d$ được thêm vào, cho $A_1^{(1)}$.
:::

::: exercise exr:afla-lean {level=2 lean=true}
Trong Mathlib, `LieAlgebra.loopAlgebra R A L` là `AddMonoidAlgebra R A ⊗[R] L`. Phát biểu trong Lean móc $[t^m \otimes x, t^n \otimes y] = t^{m+n} \otimes [x, y]$ với $A = \mathbb{Z}$, và cho biết `LieAlgebra.LoopAlgebra.twoCocycleOfBilinear` cần những giả thiết nào về một dạng song tuyến tính.
:::
