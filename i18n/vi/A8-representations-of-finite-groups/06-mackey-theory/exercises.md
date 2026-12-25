---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/06-mackey-theory/exercises.md
source_hash: "f2afde1e"
translator: agent
reviewed_by: ""
---

::: exercise exr:mck-s3-double-cosets {level=1}
Cho $H = K = \{1, (1\ 2)\}$ trong $S_3$. Liệt kê các lớp kép $HgK$, và kiểm tra cỡ của chúng bằng @prop:mck-double-coset-size.
:::

::: exercise exr:mck-a4-inertia {level=1}
Cho $\mu$ là một đặc trưng tuyến tính của $V_4 \le A_4$ khác $1$. Tìm $I_{A_4}(\mu)$, và suy ra rằng $\operatorname{Ind}_{V_4}^{A_4}\mu$ bất khả quy và có bậc $3$.
:::

::: exercise exr:mck-gl2-order {level=1}
Chứng minh rằng $\mathrm{GL}_2$ trên trường có $3$ phần tử có cấp $48$. Tìm $|B|$, số đường thẳng, và số đặc trưng bất khả quy của mỗi bậc.
:::

::: exercise exr:mck-s4-s3 {level=1}
Cho $S_3 \le S_4$ giữ cố định điểm $4$. Tìm các lớp kép $S_3 \backslash S_4 / S_3$, và dùng @thm:mck-formula để tính $\operatorname{Res}_{S_3}\operatorname{Ind}_{S_3}^{S_4}1$. So sánh với tác động lên $\{1, 2, 3, 4\}$.
:::

::: exercise exr:mck-size-fibers {level=2}
Chứng minh @prop:mck-double-coset-size theo một cách khác. Chứng minh rằng mỗi thớ của ánh xạ $H \times K \to HgK$, $(h, k) \mapsto hgk$, có $|H \cap gKg^{-1}|$ phần tử.
:::

::: exercise exr:mck-normal-norm {level=2}
Chứng minh @prop:mck-normal-criterion mà không dùng @thm:mck-criterion. Dùng luật thuận nghịch và $\operatorname{Res}_H\operatorname{Ind}_H\psi = \sum_{sH}{}^s\psi$ để chứng minh rằng $\langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle = [I_G(\psi) : H]$ với $\psi$ bất khả quy.
:::

::: exercise exr:mck-rank-pairs {level=2}
Chứng minh rằng hạng của $G$ trên $G/H$ là $|H \backslash G / H|$. Dùng điều này để tìm hạng của $S_n$ trên các tập con $2$ phần tử của $\{1, \dots, n\}$ với $n \ge 4$.
:::

::: exercise exr:mck-affine-seven {level=2}
Viết bảng đặc trưng của $\operatorname{Aff}(\mathbb{Z}/7)$. Nêu $7$ lớp của nó cùng với cỡ của chúng, và kiểm tra tính trực giao của các hàng.
:::

::: exercise exr:mck-steinberg-norm {level=2}
Chứng minh trực tiếp rằng $\langle \mathrm{St}, \mathrm{St} \rangle = 1$ từ các giá trị trong @prop:mck-steinberg và cỡ của các lớp trong Mục 6.6.
:::

::: exercise exr:mck-index-two-induction {level=2}
Cho $N$ có chỉ số $2$ trong $G$, với $\varepsilon$ như trong @cor:mck-index-two, và cho $\psi \in \operatorname{Irr}(N)$ với ${}^s\psi = \psi$ với mọi $s$. Chứng minh rằng $\operatorname{Ind}_N^G\psi = \chi + \chi\varepsilon$ với $\chi \ne \chi\varepsilon$ và $\operatorname{Res}_N\chi = \psi$.
:::

::: exercise exr:mck-compute {level=2 compute=true}
Chạy `mackey.Principal` với $q = 3, 5, 7$. In ra các bậc, và kiểm tra rằng tổng bình phương của chúng là $48$, $480$ và $2016$. Đối chiếu số đặc trưng cusp với @thm:mck-gl2-degrees.
:::

::: exercise exr:mck-lean-double-coset {level=2 lean=true}
Mathlib viết lớp kép $HaK$ là `DoubleCoset.doubleCoset a H K`. Chứng minh rằng $a$ nằm trong chính lớp kép của nó.

```lean
import Mathlib.GroupTheory.DoubleCoset

example {G : Type*} [Group G] (H K : Subgroup G) (a : G) :
    a ∈ DoubleCoset.doubleCoset a (H : Set G) K := by
  sorry
```
:::

::: lean exr:mck-lean-double-coset
:::

::: exercise exr:mck-intertwining-direct {level=3}
Chứng minh @cor:mck-intertwining trực tiếp từ @def:indr-induced-character, bằng cách lấy tổng trên $G$ rồi trên các lớp kép $KsH$. Sau đó suy ra @thm:mck-formula từ nó bằng luật thuận nghịch.
:::

::: exercise exr:mck-clifford-module {level=3}
Cho $V$ là một biểu diễn bất khả quy của $G$, $N$ chuẩn tắc, và $W \subseteq V$ là một $N$-không gian con bất khả quy. Chứng minh rằng $gW$ bất biến dưới $N$ và đẳng cấu với ${}^gW$, rằng $V = \sum_g gW$, và rằng $G$ hoán vị bắc cầu các thành phần đẳng hình của $\operatorname{Res}_N V$.
:::

::: exercise exr:mck-little-group-count {level=3}
Trong @thm:mck-little-group, chứng minh các phần 2 và 3 mà không dùng định lý Clifford. Tính $\langle \theta_{i, \rho}, \theta_{j, \rho'} \rangle$ bằng luật thuận nghịch và @thm:mck-formula, rồi dùng phép đếm bậc sau chứng minh.
:::

::: exercise exr:mck-borel {level=3}
Dùng @thm:mck-little-group để tìm các đặc trưng bất khả quy của $B = U \rtimes T$ trong $\mathrm{GL}_2(F)$. Suy ra rằng mỗi đặc trưng cusp của $\mathrm{GL}_2(F)$ có thu hẹp về $B$ bất khả quy.
:::

::: exercise exr:mck-cuspidal-values {level=4 source=fultonharris1991}
Cho $\varphi$ là một đặc trưng tuyến tính của $E^{\times}$ với $\varphi^q \ne \varphi$. Gọi $\chi_{\varphi}$ là hàm lớp bằng $(q - 1)\varphi(a)$ tại $aI$, $-\varphi(a)$ tại $J(a)$, $0$ tại các lớp tách, và $-(\varphi(\zeta) + \varphi(\zeta^q))$ tại $\zeta$ eliptic. Chứng minh rằng $\langle \chi_{\varphi}, \chi_{\varphi} \rangle = 1$, rằng $\chi_{\varphi}$ trực giao với các đặc trưng trong danh sách 1 đến 3 của @thm:mck-gl2-degrees, và rằng $\chi_{\varphi} \perp \chi_{\varphi'}$ với $\varphi' \notin \{\varphi, \varphi^q\}$.
:::

::: exercise exr:mck-tensor {level=4 source=curtisreiner1962}
Chứng minh định lý tích tensor của Mackey: $\operatorname{Ind}_H^G\psi \cdot \operatorname{Ind}_K^G\varphi = \sum_{s \in S}\operatorname{Ind}_{K_s}^G(\operatorname{Res}_{K_s}{}^s\psi \cdot \operatorname{Res}_{K_s}\varphi)$. Áp dụng nó cho $\psi = \varphi = 1$, và giải thích nó bằng tác động lên $G/H \times G/K$.
:::
