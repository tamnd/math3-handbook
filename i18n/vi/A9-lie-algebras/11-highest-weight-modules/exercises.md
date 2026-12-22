---
title: "Bài tập"
source: content/A9-lie-algebras/11-highest-weight-modules/exercises.md
source_hash: "e64bcebf"
translator: agent
reviewed_by: ""
---

::: exercise exr:hwm-fundamental-a2 {level=1}
1. Giải $\langle\omega_i, \alpha_j\rangle = \delta_{ij}$ với $A_2$, trong đó $\omega_i = x\alpha_1 + y\alpha_2$. Chứng tỏ rằng $\omega_1 = \tfrac13(2\alpha_1 + \alpha_2)$ và $\omega_2 = \tfrac13(\alpha_1 + 2\alpha_2)$.
2. Cho các nghiệm có độ dài $\sqrt2$. Tìm $\lvert\omega_1\rvert$ và góc giữa $\omega_1$ và $\omega_2$.
:::

::: exercise exr:hwm-index-a2 {level=1}
Cho $\Lambda$ và $Q$ là các dàn của $A_2$. Đừng dùng @prop:hwm-index.

1. Chứng tỏ rằng $a\omega_1 + b\omega_2 \in Q$ khi và chỉ khi $a - b$ chia hết cho $3$.
2. Suy ra rằng $\Lambda/Q$ có cấp $3$, và rằng $0$, $\omega_1$ và $\omega_2$ đại diện cho các phần tử của nó.
:::

::: exercise exr:hwm-triangles {level=1}
Cho $\mathfrak{g} = \mathfrak{sl}_3$, với các nghiệm đơn $\alpha_1$ và $\alpha_2$.

1. Viết các trọng của $\mathbb{C}^3$ và của đối ngẫu của nó dưới dạng $\lambda - k\alpha_1 - l\alpha_2$, trong đó $\lambda$ là trọng cao nhất.
2. Với mỗi trọng $\mu$ trong sáu trọng, tìm cặp $(\mu(h_{\alpha_1}), \mu(h_{\alpha_2}))$.
:::

::: exercise exr:hwm-partition {level=1}
1. Với $\mathfrak{sl}_3$ liệt kê các họ mà $p(2\alpha_1 + 2\alpha_2) = 3$ đếm.
2. Cho các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$, như trong $B_2$. Liệt kê các họ cho $\alpha_1 + 2\alpha_2$.
3. Chứng tỏ rằng $p(\gamma) \geq 1$ với mọi $\gamma \in Q^+$, và rằng $p(k\alpha_i) = 1$ với mỗi nghiệm đơn $\alpha_i$ và mỗi số nguyên $k \geq 0$.
:::

::: exercise exr:hwm-index-rank-two {level=2}
1. Với $B_2$ chứng tỏ trực tiếp rằng $a\omega_1 + b\omega_2 \in Q$ khi và chỉ khi $b$ chẵn. Với $G_2$ chứng tỏ trực tiếp rằng $\omega_1$ và $\omega_2$ thuộc $Q$.
2. Với $A_{n-1}$ chứng tỏ rằng $\Lambda/Q$ là cyclic cấp $n$, sinh bởi lớp của $\omega_1$. Dùng ánh xạ $\sum c_i\varepsilon_i \mapsto \sum c_i$.
:::

::: exercise exr:hwm-finite-dominant {level=2}
Đây là một chứng minh thứ hai của @prop:hwm-finite-dominant. Cho $V$ là một môđun bất khả quy hữu hạn chiều, và cho $h \in H$ là phần tử thỏa mãn $\alpha_i(h) = 1$ với mọi $i$.

1. Cho $\lambda$ là một trọng của $V$ mà phần thực của $\lambda(h)$ lớn nhất có thể. Chứng tỏ rằng mọi vectơ khác không $v \in V_\lambda$ là một vectơ trọng cao nhất.
2. Chứng tỏ rằng $\mu(h) < \lambda(h)$ với mọi trọng $\mu$ khác của $V$, theo nghĩa $\lambda(h) - \mu(h)$ là một số nguyên $\geq 1$.
3. Áp dụng điều này cho $\mu = s_i\lambda$ và suy ra rằng $\lambda$ là trội.
:::

::: exercise exr:hwm-sl-n-fundamental {level=2}
Cho $\mathfrak{g} = \mathfrak{sl}_n$.

1. Chứng tỏ rằng một vectơ của $\Lambda^k\mathbb{C}^n$ bị $E_{12}, E_{23}, \dots, E_{n-1,n}$ triệt tiêu là một bội của $e_1 \wedge \dots \wedge e_k$. Suy ra bằng định lý Weyl rằng $\Lambda^k\mathbb{C}^n$ bất khả quy.
2. Cho $p_1, \dots, p_{n-1} \geq 0$ là các số nguyên. Tìm một vectơ trọng cao nhất có trọng $\sum p_k\omega_k$ trong một tích tensor của các lũy thừa ngoài của $\mathbb{C}^n$.
3. Suy ra, không dùng @thm:hwm-dominant-finite, rằng $L(\lambda)$ có số chiều hữu hạn với mỗi trọng trội $\lambda$ của $\mathfrak{sl}_n$.
:::

::: exercise exr:hwm-verma-free {level=2}
Đây là một chứng minh thứ hai của @prop:hwm-verma-free, không dùng tổng trực tiếp của các tích tensor. Cho $I_\lambda$ là iđêan trái của $U(\mathfrak{g})$ sinh bởi $\mathfrak{n}^+$ và mọi $h - \lambda(h)$ với $h \in H$.

1. Chứng tỏ rằng $U(\mathfrak{g}) = U(\mathfrak{n}^-) \oplus I_\lambda$ như các không gian vectơ.
2. Chứng tỏ rằng $U(\mathfrak{g})/I_\lambda$ là một môđun trọng cao nhất với trọng cao nhất $\lambda$, và rằng các lớp của các đơn thức $y^a$ là một cơ sở của nó.
3. Chứng tỏ rằng $U(\mathfrak{g})/I_\lambda \cong M(\lambda)$. Suy ra rằng các vectơ $y^av_\lambda$ độc lập tuyến tính.
:::

::: exercise exr:hwm-sl2-verma {level=2}
Cho $\mathfrak{g} = \mathfrak{sl}_2$ và $\lambda \in \mathbb{C}$. Bài tập này tìm các môđun con của $M(\lambda)$ theo một cách thứ hai. Chỉ dùng các công thức @eq:hwm-sl2-action và việc $c$ là số $\tfrac12\lambda(\lambda + 2)$ trên $M(\lambda)$.

1. Cho $W \neq 0$ là một môđun con, và cho $i$ là chỉ số nhỏ nhất với $v_i \in W$. Chứng tỏ rằng $i$ tồn tại và $v_i$ là một vectơ trọng cao nhất.
2. Dùng $c$ để chứng tỏ rằng $i = 0$, hoặc $\lambda$ là một số nguyên $\geq 0$ và $i = \lambda + 1$. Tìm mọi môđun con của $M(\lambda)$.
3. Tìm $\dim \operatorname{Hom}(M(\mu), M(\lambda))$ với mọi $\lambda, \mu \in \mathbb{C}$.
:::

::: exercise exr:hwm-endomorphisms {level=2}
Cho $V$ là một môđun trọng cao nhất với trọng cao nhất $\lambda$.

1. Chứng tỏ rằng mọi đồng cấu $V \to V$ là phép nhân với một số.
2. Chứng tỏ rằng mỗi phần tử của tâm của $U(\mathfrak{g})$ tác động lên $V$ như một số, và rằng số này chỉ phụ thuộc vào $\lambda$.
:::

::: exercise exr:hwm-depth {level=2 compute=true}
Độ sâu của trọng $\lambda - (k_1\alpha_1 + \dots + k_\ell\alpha_\ell)$ của $M(\lambda)$ là $k_1 + \dots + k_\ell$.

1. Dùng @alg:hwm-verma-dims để tính $p(a\alpha_1 + b\alpha_2)$ với $\mathfrak{sl}_3$ và mọi $a + b \leq 4$. Cho $d_k$ là tổng của các bội ở độ sâu $k$. Tìm $d_0, \dots, d_4$.
2. Làm tương tự với $B_2$, với các nghiệm dương của @exr:hwm-partition.
3. Chứng minh rằng $d_k = \lfloor (k + 2)^2/4 \rfloor$ với $\mathfrak{sl}_3$ và mọi $k \geq 0$.
:::

::: exercise exr:hwm-lean {level=2 lean=true}
Trong Mathlib, `LieModule.genWeightSpace M χ` là không gian trọng suy rộng của một hàm `χ` trong một môđun `M` trên một đại số Lie lũy linh. Số chiều của `M` có thể vô hạn. Chứng minh bằng Lean rằng hai không gian như vậy ứng với hai hàm khác nhau có giao bằng $0$. Dùng `LieModule.iSupIndep_genWeightSpace`, nói rằng mọi không gian này độc lập với nhau.

```lean
import Mathlib

example (L M : Type*) [LieRing L] [LieAlgebra ℂ L] [LieRing.IsNilpotent L]
    [AddCommGroup M] [Module ℂ M] [LieRingModule L M] [LieModule ℂ L M]
    (χ ψ : L → ℂ) (h : χ ≠ ψ) :
    Disjoint (LieModule.genWeightSpace M χ) (LieModule.genWeightSpace M ψ) := by
  sorry
```
:::

::: exercise exr:hwm-structure {level=3}
Cho $V$ là một môđun trọng cao nhất với trọng cao nhất $\lambda$, sinh bởi vectơ trọng cao nhất $v$. Định nghĩa hàm tuyến tính $\xi : V \to \mathbb{C}$ bởi $\xi(v) = 1$ và $\xi(V_\mu) = 0$ với $\mu \neq \lambda$. Đặt
$$ V' = \{w \in V : \xi(uw) = 0 \text{ với mọi } u \in U(\mathfrak{g})\} . $$

1. Chứng tỏ rằng $V'$ là một môđun con, rằng $V' \neq V$, và rằng $V'$ chứa mọi môđun con $W \neq V$. Đây là một chứng minh thứ hai của phần 4 của @thm:hwm-structure.
2. Chứng tỏ rằng chỉ cần kiểm tra điều kiện với $u \in U(\mathfrak{n}^+)$.
3. Cho $\mathfrak{g} = \mathfrak{sl}_3$ và $V = M(\lambda)$, và đặt $a = \lambda(h_{\alpha_1})$, $b = \lambda(h_{\alpha_2})$. Áp dụng $E_{23}E_{12}$ và $E_{12}E_{23}$ lên $E_{21}E_{32}v$ và lên $E_{32}E_{21}v$. Tìm số chiều của $L(\lambda)$ tại trọng $\lambda - \alpha_1 - \alpha_2$ với mọi $a, b \in \mathbb{C}$. So sánh kết quả với các hình của @sec:hwm-opening.
:::

::: exercise exr:hwm-dominant-finite {level=3}
Cho $\lambda$ là một trọng trội, $m_i = \langle\lambda, \alpha_i\rangle$, và cho $v = v_\lambda$ là vectơ trọng cao nhất của $M(\lambda)$. Cho $N'$ là môđun con của $M(\lambda)$ mà các vectơ $f_1^{m_1+1}v, \dots, f_\ell^{m_\ell+1}v$ sinh ra.

1. Chứng tỏ rằng $M(\lambda)/N' \neq 0$.
2. Chứng tỏ rằng $M(\lambda)/N'$ có số chiều hữu hạn.
3. Suy ra rằng $N' = N(\lambda)$.
4. Với $\mathfrak{sl}_3$ và $\lambda = \omega_1$ tìm số chiều của $L(\lambda)$ tại $\lambda - \alpha_1 - \alpha_2$ từ các hệ thức này.
:::

::: exercise exr:hwm-dual {level=3}
Cho $V = L(\lambda)$ với $\lambda \in \Lambda^+$.

1. Chứng tỏ rằng $V_{w_0\lambda}$ sinh bởi một vectơ $u$, và rằng $f_iu = 0$ với mọi $i$.
2. Cho $\xi \in V^*$ bằng $1$ trên $u$ và bằng $0$ trên mọi không gian trọng khác. Chứng tỏ rằng $\xi$ là một vectơ trọng cao nhất của $V^*$, và tìm trọng của nó. Suy ra @prop:hwm-dual lần thứ hai, bằng định lý Weyl hoặc bằng @cor:hwm-irreducible.
3. Chứng tỏ rằng tích ngoài cho một $\mathfrak{sl}_n$-đồng cấu khác không $\Lambda^k\mathbb{C}^n \otimes \Lambda^{n-k}\mathbb{C}^n \to \Lambda^n\mathbb{C}^n$, và rằng môđun cuối là tầm thường. Suy ra $(\Lambda^k\mathbb{C}^n)^* \cong \Lambda^{n-k}\mathbb{C}^n$.
4. Với những $(a, b)$ nào thì môđun $L(a, b)$ của $\mathfrak{sl}_3$ đẳng cấu với đối ngẫu của nó?
:::

::: exercise exr:hwm-small-modules {level=3}
1. Cho $\mathfrak{g}$ có kiểu $B_2$, và cho $v$ là một vectơ trọng cao nhất của $L(0, 1)$. Chứng tỏ rằng $v$, $f_2v$, $f_1f_2v$ và $f_2f_1f_2v$ tạo thành một cơ sở. Tìm tác động của $e_1, e_2, f_1, f_2$ trên nó.
2. Tìm các trọng của $L(0, 1) \otimes L(0, 1)$ cùng các bội của chúng, và phân tích môđun này thành các môđun bất khả quy.
3. Cho $\mathfrak{g}$ có kiểu $G_2$, và cho $v$ là một vectơ trọng cao nhất của $L(1, 0)$. Chứng tỏ rằng $f_1f_2f_1^2f_2f_1v \neq 0$, và liệt kê các trọng của bảy vectơ trên đường đi.
4. Với $G_2$ tìm các bội của các trọng của $\Lambda^2L(1, 0)$. Chứng tỏ rằng $\Lambda^2L(1, 0) \cong L(0, 1) \oplus L(1, 0)$.
:::

::: exercise exr:hwm-verma-maps {level=4 source=verma1968}
Cho $\mathfrak{g} = \mathfrak{sl}_3$, $\beta = \alpha_1 + \alpha_2$, $f_1 = E_{21}$ và $f_2 = E_{32}$. Với $\lambda \in H^*$ đặt $A = (\lambda + \rho)(h_{\alpha_1})$ và $B = (\lambda + \rho)(h_{\alpha_2})$. Khi đó $(\lambda + \rho)(h_\beta) = A + B$. Giả sử $n = A + B$ là một số nguyên $\geq 1$. Ta tìm một vectơ trọng cao nhất có trọng $\lambda - n\beta$ trong $M(\lambda)$.

1. Với $n = 1$ tìm các số $c_1, c_2$, không đồng thời bằng $0$, sao cho $(c_1f_1f_2 + c_2f_2f_1)v_\lambda$ là một vectơ trọng cao nhất.
2. Với mọi $A \in \mathbb{C}$ đặt
$$ F(A) = \sum_{k=0}^{n} (-1)^k \binom{A}{k} f_1^{n-k} (\operatorname{ad} f_1)^k(f_2^n) \in U(\mathfrak{n}^-) . $$
Chứng tỏ rằng $F(A) \neq 0$, và rằng $f_1^{A-n}F(A) = f_2^nf_1^A$ với mọi số nguyên $A \geq n$.
3. Cho $A \geq n$ là một số nguyên. Chứng tỏ rằng $F(A)v_\lambda$ là một vectơ trọng cao nhất.
4. Chứng tỏ điều tương tự với mọi $A \in \mathbb{C}$. Suy ra với $\mathfrak{sl}_3$ rằng $\mu \preceq \lambda$ kéo theo sự tồn tại của một đồng cấu khác không $M(\mu) \to M(\lambda)$.
:::

::: exercise exr:hwm-harish-chandra {level=4 source=harishchandra1951}
Bài tập này dựng môđun bất khả quy $L(\lambda)$ như một thương của $U(\mathfrak{g})$, không dùng tích tensor. Cho $\lambda \in H^*$.

1. Chứng tỏ rằng $U(\mathfrak{g}) = U(H) \oplus \bigl(\mathfrak{n}^-U(\mathfrak{g}) + U(\mathfrak{g})\mathfrak{n}^+\bigr)$.
2. Cho $\pi : U(\mathfrak{g}) \to U(H)$ là phép chiếu, và cho $\psi(u)$ là giá trị của $\lambda$ trên $\pi(u)$: đồng cấu đại số $U(H) \to \mathbb{C}$ với $h \mapsto \lambda(h)$ được áp dụng lên $\pi(u)$. Chứng tỏ rằng $\psi(uh) = \lambda(h)\psi(u)$ và $\psi(ux) = 0$ với $u \in U(\mathfrak{g})$, $h \in H$ và $x \in \mathfrak{n}^+$.
3. Cho $J_\lambda = \{u \in U(\mathfrak{g}) : \psi(u'u) = 0 \text{ với mọi } u' \in U(\mathfrak{g})\}$. Chứng tỏ rằng $J_\lambda$ là một iđêan trái khác $U(\mathfrak{g})$ chứa $\mathfrak{n}^+$ và mọi $h - \lambda(h)$.
4. Chứng tỏ rằng $J_\lambda$ là iđêan trái tối đại duy nhất chứa các phần tử này, và rằng $U(\mathfrak{g})/J_\lambda \cong L(\lambda)$.
:::
