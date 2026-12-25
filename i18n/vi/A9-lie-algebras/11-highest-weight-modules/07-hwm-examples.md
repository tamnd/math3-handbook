---
title: "Ví dụ và đối ngẫu"
source: content/A9-lie-algebras/11-highest-weight-modules/07-hwm-examples.md
source_hash: "634bf068"
translator: agent
reviewed_by: ""
---

Ta viết $L(a, b)$ cho $L(a\omega_1 + b\omega_2)$ khi $\mathfrak{g}$ có hạng hai.

## Các môđun của $\mathfrak{sl}_n$

Với $\mathfrak{sl}_3$ ta có $\omega_1 = \varepsilon_1$ và $\omega_2 = \varepsilon_1 + \varepsilon_2 = -\varepsilon_3$. Các hình của @sec:hwm-opening cho $L(1, 0) \cong \mathbb{C}^3$ và $L(0, 1) \cong (\mathbb{C}^3)^*$. Môđun phụ hợp là $L(1, 1)$, vì $\alpha_1 + \alpha_2 = \omega_1 + \omega_2$. Lũy thừa đối xứng bậc hai của @ex:hwm-sym2 là $L(2, 0)$.

Với $n$ lớn hơn các trọng cơ bản ứng với các lũy thừa ngoài (@def:wedge-exterior-power). Đại số $\mathfrak{sl}_n$ tác động lên $\Lambda^k\mathbb{C}^n$ bởi $x(v_1 \wedge \dots \wedge v_k) = \sum_i v_1 \wedge \dots \wedge xv_i \wedge \dots \wedge v_k$.

::: proposition prop:hwm-sl-n-fundamental (Các môđun cơ bản của $\mathfrak{sl}_n$) {lean="none: needs exterior powers as modules of sl n and the theorem of the highest weight; Mathlib has neither"}
Cho $n \geq 2$ và $1 \leq k \leq n - 1$. Khi đó $L(\omega_k) \cong \Lambda^k\mathbb{C}^n$ như các $\mathfrak{sl}_n$-môđun. Số chiều của nó là $\binom{n}{k}$, mọi bội là $1$, và $W = S_n$ hoán vị các trọng một cách bắc cầu.
:::

::: proof
Theo @thm:wedge-basis các vectơ $e_S$, với các tập con $S$ của $\{1, \dots, n\}$ có $k$ phần tử, tạo thành một cơ sở. Trọng của $e_S$ là $\varepsilon_S = \sum_{i \in S} \varepsilon_i$. Hệ thức duy nhất giữa các $\varepsilon_i$ trên $H$ là tổng của chúng bằng $0$. Nếu $\varepsilon_S = \varepsilon_T$ trên $H$, thì $\varepsilon_S - \varepsilon_T$ là một bội của $\varepsilon_1 + \dots + \varepsilon_n$ với tổng các hệ số $k - k = 0$, nên $S = T$. Do đó mọi không gian trọng có số chiều $1$.

Nếu $i \in S$ và $j \notin S$, thì $E_{ji}e_S = \pm e_T$, trong đó $T$ là $S$ với $j$ thay cho $i$. Các bước như vậy dẫn từ $S$ đến mọi tập con có $k$ phần tử. Cho $N \neq 0$ là một môđun con. Nó là một tổng của các không gian trọng, nên nó chứa một $e_S$ nào đó, và khi đó chứa tất cả. Vậy $\Lambda^k\mathbb{C}^n$ bất khả quy. Với $S = \{1, \dots, k\}$ và $i < j$ ta có $E_{ij}e_S = 0$. Vậy $e_S$ là một vectơ trọng cao nhất, có trọng $\varepsilon_1 + \dots + \varepsilon_k = \omega_k$. Nhóm $S_n$ hoán vị các $\varepsilon_i$, và nó bắc cầu trên các tập con có $k$ phần tử.
:::

## Các bội

@prop:hwm-weight-set cho các trọng của $L(\lambda)$, nhưng không cho các bội của chúng. Một phương pháp trực tiếp dùng điều sau: một vectơ có trọng $\nu \neq \lambda$ trong $L(\lambda)$ mà mọi $e_j$ triệt tiêu thì bằng $0$. Thật vậy, nếu không nó là một vectơ trọng cao nhất và sinh ra một môđun con thực sự. Vậy một vectơ $w$ có trọng $\nu$ được biết khi các vectơ $e_1w, \dots, e_\ell w$ được biết. Theo @lem:hwm-generators, các vectơ $f_iu$ với $u$ có trọng $\nu + \alpha_i$ sinh ra $L(\lambda)_\nu$. Các ảnh $e_jf_iu$ suy ra từ $[e_j, f_i] = \delta_{ij}h_i$. Với $i \neq j$ điều này đúng vì $\alpha_j - \alpha_i$ không phải là một nghiệm. Vậy ta có thể tính các không gian trọng theo từng mức từ $\lambda$ trở xuống, với một phép tính hạng cho mỗi trọng. Hàm `Multiplicities` trong `examples/A9/weights` làm điều này với các phân số chính xác. Chương 12 chứng minh hai công thức cho các bội và một công thức cho số chiều.

::: example ex:hwm-27 (Một môđun của $\mathfrak{sl}_3$ có số chiều $27$)
Cho $\lambda = 2\omega_1 + 2\omega_2$. Theo @ex:hwm-dominant $19$ trọng là năm quỹ đạo. Chương trình cho bội $1$ với $(2, 2)$, $(3, 0)$ và $(0, 3)$, rồi $2$ với $(1, 1)$, và $3$ với $(0, 0)$. Vậy $\dim L(2, 2) = 12 \cdot 1 + 6 \cdot 2 + 1 \cdot 3 = 27$. Bội $2$ cũng suy ra từ @exr:hwm-structure, vì $\omega_1 + \omega_2 = \lambda - \alpha_1 - \alpha_2$. @fig:hwm-27 cho thấy các hình lục giác.
:::

::: figure fig:hwm-27 {fig=a9-hwm-27 width=0.72}
Các trọng của môđun $L(2, 2)$ của $\mathfrak{sl}_3$ cùng các bội của chúng. Hình lục giác ngoài có $12$ trọng với bội $1$, và hình lục giác trong có $6$ trọng với bội $2$. Trọng $0$ có bội $3$.
:::

::: example ex:hwm-g2-seven (Môđun của $G_2$ có số chiều $7$)
Cho $\mathfrak{g}$ có kiểu $G_2$ với nghiệm đơn ngắn $\alpha_1$. Theo @ex:hwm-lattice-rank-two, $\omega_1 = 2\alpha_1 + \alpha_2$, tức nghiệm ngắn cao nhất. Trọng cơ bản còn lại $\omega_2 = 3\alpha_1 + 2\alpha_2$ là nghiệm cao nhất, nên $L(0, 1)$ là môđun phụ hợp, có số chiều $14$.

Một $\mu \leq \omega_1$ trội thuộc $Q$ và thỏa mãn $(\mu, \mu) \leq (\omega_1, \omega_1)$ theo @eq:hwm-norm. Với $\mu = a\omega_1 + b\omega_2$ có các số nguyên $a, b \geq 0$ điều này chỉ để lại $\omega_1$ và $0$, vì $\omega_2$ dài hơn và $(\omega_1, \omega_2) > 0$. Vậy các trọng của $L(1, 0)$ là sáu nghiệm ngắn, với bội $1$, và $0$ (@fig:hwm-g2-seven). Nghiệm dài $\alpha_2$ không phải là một trọng, nên $L(1, 0)_0 = f_1L(1, 0)_{\alpha_1}$ có số chiều $1$. Do đó $\dim L(1, 0) = 7$.
:::

::: figure fig:hwm-g2-seven {fig=a9-hwm-g2-seven width=0.6}
Bảy trọng của môđun $L(1, 0)$ của $G_2$: sáu nghiệm ngắn và $0$, mỗi trọng có bội $1$. Các mũi tên mảnh là sáu nghiệm dài, không phải là các trọng. Đường đi cho thấy các ánh xạ $f_1$ và $f_2$ từ trọng cao nhất $\omega_1$ đến trọng thấp nhất $-\omega_1$.
:::

::: example ex:hwm-b2 (Các môđun của $B_2$)
Cho $\mathfrak{g} = \mathfrak{so}_5$, với $\omega_1 = \varepsilon_1$ và $\omega_2 = \tfrac12(\varepsilon_1 + \varepsilon_2)$. Trọng trội $\leq \omega_2$ duy nhất là chính $\omega_2$, vì không có trọng trội ngắn hơn nào nằm trong $\omega_2 + Q$. Vậy $L(0, 1)$ có bốn trọng $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2)$ với bội $1$. Môđun này có số chiều $4$ là môđun spin của $\mathfrak{so}_5$.

Môđun tự nhiên $\mathbb{C}^5$ có trọng cao nhất $\varepsilon_1$. Các trọng của $L(1, 0)$ là $\pm\varepsilon_1$, $\pm\varepsilon_2$ và $0$, nên số chiều của nó ít nhất là $5$, và $L(1, 0) \cong \mathbb{C}^5$. Bảng ghi các bội lấy từ chương trình. Một quỹ đạo có $4$ điểm, trừ $1$ với $(0, 0)$ và $8$ với $(1, 1)$.

| Môđun | Các trọng trội | Các bội | Số chiều |
| --- | --- | --- | --- |
| $L(1, 0)$ | $(1, 0)$, $(0, 0)$ | $1$, $1$ | $5$ |
| $L(0, 1)$ | $(0, 1)$ | $1$ | $4$ |
| $L(0, 2)$, phụ hợp | $(0, 2)$, $(1, 0)$, $(0, 0)$ | $1$, $1$, $2$ | $10$ |
| $L(1, 1)$ | $(1, 1)$, $(0, 1)$ | $1$, $2$ | $16$ |
:::

## Đối ngẫu của một môđun bất khả quy

Cho $w_0$ là [[longest-element|phần tử dài nhất]] của $W$, với $w_0(\Phi^+) = \Phi^-$.

::: proposition prop:hwm-dual (Đối ngẫu) {lean="none: needs the theorem of the highest weight and the longest element, which Mathlib does not have"}
Cho $\lambda \in \Lambda^+$. Khi đó $L(\lambda)^* \cong L(-w_0\lambda)$. Với $\mathfrak{sl}_3$ đây là $L(a, b)^* \cong L(b, a)$.
:::

::: proof
Cho $V = L(\lambda)$. Nếu $N \subseteq V^*$ là một môđun con, thì $\{v \in V : \varphi(v) = 0 \text{ với mọi } \varphi \in N\}$ là một môđun con của $V$, nên nó là $0$ hoặc $V$. Do đó $N$ là $V^*$ hoặc $0$, và $V^*$ bất khả quy. Theo @prop:hwm-finite-dominant, $V^* \cong L(\lambda')$ với một $\lambda' \in \Lambda^+$ nào đó.

Theo @prop:lalg-new-modules một phần tử $h \in H$ tác động lên $V^*$ bởi $(h\varphi)(v) = -\varphi(hv)$. Vậy các trọng của $V^*$ là các đối của các trọng của $V$. Cho $\mu$ là một trọng của $V$. Khi đó $w_0^{-1}\mu$ là một trọng, nên $\lambda - w_0^{-1}\mu \in Q^+$. Vì $w_0$ ánh xạ $Q^+$ lên $-Q^+$, ta được $w_0\lambda - \mu \in -Q^+$, tức là $\mu \geq w_0\lambda$. Vậy mọi trọng $-\mu$ của $V^*$ đều $\leq -w_0\lambda$, và $-w_0\lambda$ là một trọng của $V^*$. Do đó $\lambda' = -w_0\lambda$.

Trong $A_2$ ta có $w_0(\alpha_1) = -\alpha_2$ và $w_0(\alpha_2) = -\alpha_1$ (@ex:wgrp-longest-plane). Vậy $-w_0$ đổi chỗ $\omega_1$ và $\omega_2$.
:::

Với $\mathfrak{sl}_n$ phần tử $w_0$ đưa $\varepsilon_i$ đến $\varepsilon_{n+1-i}$, nên $-w_0\omega_k = \omega_{n-k}$ và $(\Lambda^k\mathbb{C}^n)^* \cong \Lambda^{n-k}\mathbb{C}^n$. Trong $B_2$ và $G_2$ ta có $w_0 = -1$ (@ex:wgrp-longest-plane), nên mọi môđun hữu hạn chiều đẳng cấu với đối ngẫu của nó.

::: check chk:hwm-examples
1. $L(\lambda)$ nào là $\Lambda^2\mathbb{C}^4$ với $\mathfrak{sl}_4$? Nó có đẳng cấu với đối ngẫu của nó không?
2. Đối ngẫu của lũy thừa đối xứng bậc hai $L(2, 0)$ của $\mathfrak{sl}_3$ là gì? Tìm các trọng của nó.
3. Cho $\theta$ là trọng cao nhất của môđun phụ hợp của một $\mathfrak{g}$ đơn. Dùng @prop:hwm-dual để chứng tỏ rằng $w_0\theta = -\theta$.
:::
