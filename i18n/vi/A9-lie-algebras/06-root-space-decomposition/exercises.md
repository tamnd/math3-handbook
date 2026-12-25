---
title: "Bài tập"
source: content/A9-lie-algebras/06-root-space-decomposition/exercises.md
source_hash: "583d7b0f"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác, $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, $H$ là một đại số con xuyến tối đại, và $\Phi$ là tập các nghiệm.

::: exercise exr:rtsp-sl3-roots {level=1}
Đặt $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2 - \varepsilon_3$ trong $\mathfrak{sl}_3$. Viết cả sáu nghiệm thành các tổ hợp của $\alpha_1$ và $\alpha_2$, cho một vectơ nghiệm của mỗi nghiệm, và tìm các giá trị của chúng tại $\operatorname{diag}(3, -1, -2)$.
:::

::: exercise exr:rtsp-toral-sl2 {level=1}
1. Chứng tỏ rằng các đại số con xuyến của $\mathfrak{sl}_2(\mathbb{C})$ là $0$ và các đường thẳng $\mathbb{C}x$ với $x \neq 0$ nửa đơn.
2. Những đường thẳng nào trong các đường thẳng của $e + h$, $e - f$ và $h + e - f$ là đại số con xuyến?
:::

::: exercise exr:rtsp-a2-strings {level=1}
Cho $\alpha_1, \alpha_2$ là các nghiệm của $\mathfrak{sl}_3$ từ @exr:rtsp-sl3-roots. Với mỗi nghiệm $\alpha \neq \pm\alpha_2$ tìm dây của $\alpha_2$ dọc theo $\alpha$, và so sánh $r - q$ với $\alpha_2(h_\alpha)$.
:::

::: exercise exr:rtsp-tensor-dual {level=1}
Tìm các trọng của các ma trận đường chéo của $\mathfrak{sl}_3$ trên $\mathbb{C}^3 \otimes (\mathbb{C}^3)^*$, cùng các bội của chúng. So sánh chúng với các trọng của môđun phụ hợp.
:::

::: exercise exr:rtsp-toral-abelian {level=2}
Đưa ra một chứng minh thứ hai của @prop:rtsp-toral-abelian. Cho $x, y$ nằm trong một đại số con xuyến với $[x, y] = ay$ và $a \neq 0$. Áp dụng @cor:nsol-triangular cho không gian sinh bởi $\operatorname{ad} x$ và $\operatorname{ad} y$.
:::

::: exercise exr:rtsp-additive {level=2}
Đưa ra một chứng minh thứ hai của $L_\alpha V_\mu \subseteq V_{\mu + \alpha}$. Chứng tỏ rằng $x \otimes v \mapsto xv$ là một đồng cấu của các môđun trên $L$, $L \otimes V \to V$, và tìm trọng của $x \otimes v$.
:::

::: exercise exr:rtsp-orthogonality {level=2}
Đưa ra một chứng minh thứ hai của phần 1 của @prop:rtsp-orthogonality từ định nghĩa của $\kappa$ là một vết. $\operatorname{ad} x \operatorname{ad} y$ dịch các không gian trọng của $L$ như thế nào?
:::

::: exercise exr:rtsp-sp4 {level=2}
Viết phần tử tổng quát của $\mathfrak{sp}_4$ thành một ma trận $4 \times 4$ với mười tham số. Đọc ra $H$, tám nghiệm và các không gian nghiệm mà không dùng @prop:rtsp-classical-roots.
:::

::: exercise exr:rtsp-sln-length {level=2}
Với một nghiệm $\alpha$ của $\mathfrak{sl}_n$ đếm các nghiệm $\gamma$ có $\langle\gamma, \alpha\rangle = 2, 1, 0, -1, -2$. Suy ra $(\alpha, \alpha) = \tfrac1n$ từ @eq:rtsp-length.
:::

::: exercise exr:rtsp-direct-sum {level=2}
Cho $L = L_1 \oplus L_2$ với các iđêan nửa đơn $L_1$ và $L_2$, và cho $H_i$ là một đại số con xuyến tối đại của $L_i$ với tập các nghiệm $\Phi_i$. Chứng tỏ rằng $H = H_1 \oplus H_2$ là một đại số con xuyến tối đại của $L$. Tìm các nghiệm của $L$, và chứng tỏ rằng các nghiệm từ các hạng tử khác nhau trực giao.
:::

::: exercise exr:rtsp-compute {level=2 compute=true}
Dùng các hàm Go `SP`, `SO` và `Roots` để in ra các nghiệm của $\mathfrak{sp}_4$ và $\mathfrak{so}_5$ cùng các đường chéo của các đối nghiệm của chúng. So sánh đầu ra với @eq:rtsp-classical-coroots.
:::

::: exercise exr:rtsp-lean {level=2 lean=true}
Chứng minh trong Lean rằng các không gian nghiệm của một đại số Lie có dạng Killing không suy biến có số chiều $1$. Dùng `LieAlgebra.IsKilling.finrank_rootSpace_eq_one`.

```lean
import Mathlib

open LieAlgebra LieModule

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L] [LieAlgebra.IsKilling K L]
    (H : LieSubalgebra K L) [H.IsCartanSubalgebra] [IsTriangularizable K H L]
    (α : Weight K H L) (hα : α.IsNonZero) :
    Module.finrank K (rootSpace H α) = 1 := by
  sorry
```
:::

::: exercise exr:rtsp-dim-one {level=3}
Đưa ra một chứng minh thứ hai của @thm:rtsp-dim-one bằng vết. Xét tổng của $\mathbb{C}f_\alpha$, $H$ và mọi $L_{k\alpha}$ với $k \geq 1$, và tính vết của $\operatorname{ad} h_\alpha$ trên nó theo hai cách.
:::

::: exercise exr:rtsp-string {level=3}
Đưa ra một chứng minh thứ hai của @prop:rtsp-string không dùng @cor:sltw-count. Với một dãy các số nguyên liên tiếp $a \leq i \leq b$ sao cho mọi $\beta + i\alpha$ là nghiệm còn $\beta + (a - 1)\alpha$, $\beta + (b + 1)\alpha$ thì không, tính vết của $\operatorname{ad} h_\alpha$ trên tổng của các $L_{\beta + i\alpha}$.
:::

::: exercise exr:rtsp-so-odd {level=3}
Cho $V = \mathbb{C}^{2n+1}$ với dạng đối xứng $B$ của Mục 6.9. Với $v, w \in V$ cho $\varphi(v \wedge w)$ là toán tử $u \mapsto B(w, u)v - B(v, u)w$. Chứng tỏ rằng $\varphi$ là một đẳng cấu của các môđun trên $\mathfrak{so}_{2n+1}$ từ $\Lambda^2V$ lên $\mathfrak{so}_{2n+1}$. Suy ra các nghiệm của $\mathfrak{so}_{2n+1}$ từ các trọng của $V$.
:::

::: exercise exr:rtsp-nilpotent-cartan {level=3}
1. Cho $L$ là một đại số Lie lũy linh hữu hạn chiều trên $\mathbb{C}$, và cho $K \neq L$ là một đại số con. Dùng @thm:nsol-engel-common để chứng tỏ rằng $N_L(K) \neq K$.
2. Suy ra rằng $L$ là đại số con Cartan duy nhất của nó. Kiểm tra điều này trên đại số Heisenberg với $K = \mathbb{C}p$: những phần tử nào chuẩn hóa $K$?
:::

::: exercise exr:rtsp-sln-conjugate {level=4 source=humphreys1972}
Cho $n \geq 2$, và cho $D$ là không gian các ma trận đường chéo trong $\mathfrak{sl}_n(\mathbb{C})$.

1. Cho $T$ là một đại số con xuyến của $\mathfrak{sl}_n$. Chứng tỏ rằng $gTg^{-1} \subseteq D$ với một $g \in \operatorname{SL}_n(\mathbb{C})$ nào đó.
2. Suy ra rằng mọi đại số con xuyến tối đại của $\mathfrak{sl}_n$ là $gDg^{-1}$ với một $g \in \operatorname{SL}_n(\mathbb{C})$ nào đó.
3. Cho $K$ là một đại số con Cartan của $\mathfrak{sl}_n$. Chứng tỏ rằng $K$ chứa $x_s$ và $x_n$ với mỗi $x \in K$, và rằng các $x_s$ lập thành một đại số con xuyến $T$ với $[T, K] = 0$.
4. Chứng tỏ rằng $K = T$, và rằng $K$ là một đại số con xuyến tối đại. Xét các không gian trọng của $T$ trên $\mathbb{C}^n$, và dùng @exr:rtsp-nilpotent-cartan.
:::

::: exercise exr:rtsp-g2 {level=4 source=killing1888b}
Killing nghiên cứu các nghiệm của phương trình đặc trưng $\det(t - \operatorname{ad} x) = 0$. Cho $\dim H = 2$, và cho $\alpha, \beta \in \Phi$ với $\beta(h_\alpha) = -3$ và $\alpha(h_\beta) = -1$.

1. Chứng tỏ rằng $12$ hàm $\pm\alpha$, $\pm\beta$, $\pm(\alpha + \beta)$, $\pm(2\alpha + \beta)$, $\pm(3\alpha + \beta)$, $\pm(3\alpha + 2\beta)$ là nghiệm.
2. Tìm các độ dài và các góc của các vectơ này, và chứng tỏ rằng không có nghiệm nào khác.
3. Cho $h \in H$ với $a = \alpha(h)$ và $b = \beta(h)$. Viết ra đa thức đặc trưng của $\operatorname{ad} h$, và tìm $\dim L$.
:::
