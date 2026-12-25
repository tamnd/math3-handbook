---
title: "Bài tập"
source: content/A9-lie-algebras/08-weyl-group/exercises.md
source_hash: "89757bdc"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác đi, $\Phi$ là một hệ nghiệm trong $E$ với cơ sở nghiệm $\alpha_1, \dots, \alpha_\ell$ và nhóm Weyl $W$.

::: exercise exr:wgrp-a2-elements {level=1}
Với mỗi hoán vị trong sáu hoán vị $w \in W(A_2)$ viết danh sách $w(1)w(2)w(3)$, các nghiệm $w\alpha_1$ và $w\alpha_2$, và độ dài $\ell(w)$ bằng cách đếm nghịch thế. So sánh với @fig:wgrp-cayley-a2.
:::

::: exercise exr:wgrp-b2-lengths {level=1}
Viết tám phần tử của $W(B_2)$ thành các hoán vị có dấu $(v_1, v_2) \mapsto \dots$ và thành các từ ngắn nhất. Tìm độ dài của mỗi phần tử như số các nghiệm trong $\varepsilon_1 - \varepsilon_2$, $\varepsilon_2$, $\varepsilon_1$, $\varepsilon_1 + \varepsilon_2$ mà nó biến thành âm.
:::

::: exercise exr:wgrp-minus-one {level=1}
1. Chứng tỏ bằng tọa độ rằng $s_1s_2s_1s_2 = -1$ trong $W(B_2)$.
2. Chứng tỏ bằng hoán vị rằng $-1 \notin W(A_2)$.
3. Chứng tỏ rằng $\ell(-w) = N - \ell(w)$ với mọi $w \in W$ nếu $-1 \in W$.
:::

::: exercise exr:wgrp-reading {level=1}
Cho $\Phi = A_2$. Hành lang của từ $(1, 2)$ vượt qua những gương nào, và theo thứ tự nào? Hành lang của $(2, 1)$ vượt qua những gương nào? Tìm điểm cuối của cả hai hành lang trong @fig:wgrp-opening.
:::

::: exercise exr:wgrp-finite {level=2}
Đây là một chứng minh thứ hai của @prop:wgrp-finite. Cho $w \in W$.

1. Chứng tỏ rằng ma trận của $w$ trong cơ sở $\Delta$ có các phần tử nguyên, và mỗi cột thuộc về một nghiệm. Suy ra rằng $\lvert W\rvert \leq \lvert\Phi\rvert^\ell$.
2. Chứng minh phần 3 mà không dùng công thức của $s_\alpha$: tìm các vectơ mà $ws_\alpha w^{-1}$ cố định, và ảnh của $w\alpha$.
:::

::: exercise exr:wgrp-simple-permutes {level=2}
Chứng minh @lem:wgrp-simple-permutes bằng các buồng. Chứng tỏ rằng có $\gamma \in C$ với $(\gamma, \beta) > \langle\gamma, \alpha_i\rangle\,\lvert(\alpha_i, \beta)\rvert$ với mọi nghiệm dương $\beta \neq \alpha_i$. Tìm dấu của $(s_i\gamma, \beta)$ với $\beta \in \Phi^+$.
:::

::: exercise exr:wgrp-length-inversions {level=2}
Đây là một chứng minh của $\ell(w) = n(w)$ không dùng @lem:wgrp-deletion. Cho $(i_1, \dots, i_k)$ là một từ ngắn nhất của $w$, và $\gamma_a = s_{i_k}\cdots s_{i_{a+1}}(\alpha_{i_a})$.

1. Chứng tỏ rằng $ws_{\gamma_a}$ là tích của từ này sau khi bỏ chữ cái $i_a$ của nó.
2. Chứng tỏ rằng $\gamma_a \neq \pm\gamma_b$ với $a \neq b$.
3. Cho $\beta \in \Phi^+$. Theo dõi $\beta$ qua từ này. Chứng tỏ rằng dấu thay đổi ở bước $a$ khi và chỉ khi $\beta = \pm\gamma_a$. Suy ra rằng $n(w) = k$.
:::

::: exercise exr:wgrp-longest {level=2}
Chứng minh @prop:wgrp-longest không dùng @thm:wgrp-regular. Bắt đầu với một phần tử có độ dài lớn nhất, và dùng phần 2 của @prop:wgrp-length-inversions.
:::

::: exercise exr:wgrp-dn {level=2}
Chứng minh phần 3 của @prop:wgrp-classical. Cho $H$ là tập các hoán vị có dấu của $\mathbb{R}^n$ với một số chẵn lần đổi dấu, $n \geq 2$.

1. Chứng tỏ rằng $H$ là một nhóm con của $W(B_n)$ với $2^{n-1}n!$ phần tử.
2. Chứng tỏ rằng $W(D_n) \subseteq H$.
3. Chứng tỏ rằng $H \subseteq W(D_n)$.
:::

::: exercise exr:wgrp-b3-orbits {level=2}
Với $v = (1, 0, 0)$, $(1, 1, 0)$, $(1, 1, 1)$, $(2, 1, 0)$ và $(3, 2, 1)$ tìm các phép phản xạ đơn của $B_3$ cố định $v$, cấp của nhóm con ổn định, và kích thước của quỹ đạo. Mô tả ba quỹ đạo đầu bằng một hình lập phương.
:::

::: exercise exr:wgrp-compute {level=2 compute=true}
1. Tính cấp của $W(E_7)$ bằng @alg:wgrp-order.
2. Chứng tỏ bằng chương trình rằng $W(E_8)$ có một quỹ đạo gồm $240$ điểm trên các nghiệm, và một trong các nghiệm này là vectơ với $\langle v, \alpha_8\rangle = 1$ và $\langle v, \alpha_j\rangle = 0$ với $j < 8$.
3. Suy ra rằng $\lvert W(E_8)\rvert = 240 \cdot 2903040$, và tính số này.
:::

::: exercise exr:wgrp-lean {level=2 lean=true}
Chứng minh trong Lean rằng phép phản xạ theo một nghiệm thuộc nhóm Weyl của một phép ghép cặp nghiệm. Dùng `RootPairing.reflection_mem_weylGroup`.

```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (P : RootPairing ι R M N) (i : ι) :
    RootPairing.Equiv.reflection P i ∈ P.weylGroup := by
  sorry
```
:::

::: exercise exr:wgrp-generated {level=3}
Đây là một chứng minh của @thm:wgrp-generated không dùng @prop:rsys-add-simple. Cho $W'$ là nhóm được sinh bởi $s_1, \dots, s_\ell$, và cho $\beta \in \Phi$.

1. Chứng tỏ rằng với mọi $\gamma'$ chính quy có $w \in W'$ với $w\gamma' \in C$.
2. Chứng tỏ rằng có một $\gamma'$ chính quy với $0 < (\gamma', \beta) < \lvert(\gamma', \delta)\rvert$ với mọi nghiệm $\delta \neq \pm\beta$.
3. Lấy $w \in W'$ với $w\gamma' \in C$ và chứng tỏ rằng $w\beta \in \Delta$. Suy ra rằng $W' = W$.
:::

::: exercise exr:wgrp-regular {level=3}
Đây là một chứng minh thứ hai của @thm:wgrp-regular.

1. Cho $\gamma \in C$, và cho $C'$ là một buồng. Chứng tỏ rằng có $\gamma' \in C'$ sao cho không điểm nào của đoạn thẳng từ $\gamma$ đến $\gamma'$ nằm trên hai gương khác nhau.
2. Đi theo đoạn thẳng và chứng tỏ rằng $C' = wC$ với một tích $w$ của các phép phản xạ.
3. Chứng minh rằng $wC = C$ chỉ với $w = e$ bằng tính chất trao đổi, và không dùng các số $n(w)$.
:::

::: exercise exr:wgrp-presentation {level=3}
Đây là một chứng minh thứ hai cho bước 1 của @thm:wgrp-presentation. Cho $a$ và $b$ là các từ ngắn nhất của $w$ với các chữ cái cuối $i \neq j$. Cho $m = m_{ij}$, cho $W_{ij}$ là nhóm con được sinh bởi $s_i$ và $s_j$, và cho $u$ là một phần tử có độ dài nhỏ nhất trong $wW_{ij}$, với $w = uv$.

1. Chứng tỏ rằng $u$ gửi mọi nghiệm dương trong không gian sinh của $\alpha_i$ và $\alpha_j$ đến một nghiệm dương. Chứng tỏ rằng $v$ gửi mọi nghiệm này đến các nghiệm âm.
2. Chứng tỏ rằng $\ell(w) = \ell(u) + m$, và tìm hai từ ngắn nhất của $w$ kết thúc bằng $i$ và bằng $j$ và có cùng $X$.
3. Hoàn thành bước 1 bằng quy nạp theo $\ell(w)$.
:::

::: exercise exr:wgrp-a3-counts {level=3}
Chứng tỏ rằng $\sum_{w \in W(A_n)} t^{\ell(w)} = \prod_{k=1}^n (1 + t + \dots + t^k)$. Với $n = 3$ tìm các hệ số. Dựng một danh sách $n + 1$ số từ một danh sách $n$ số bằng cách chèn số lớn nhất.
:::

::: exercise exr:wgrp-reflection-groups {level=4 source=coxeter1934}
Cho $G \neq \{e\}$ là một nhóm hữu hạn các ánh xạ trực giao của $E$ được sinh bởi các phép phản xạ qua các siêu phẳng đi qua $0$. Cho $u_1, \dots, u_\ell$ là một cơ sở của $E$, và giả sử $G$ đưa $L = \mathbb{Z}u_1 + \dots + \mathbb{Z}u_\ell$ đến chính nó.

1. Với mỗi phép phản xạ $s \in G$ chứng tỏ rằng $L$ chứa một vectơ khác không trực giao với gương của $s$. Cho $\pm\alpha_s$ là các vectơ ngắn nhất như vậy.
2. Chứng tỏ rằng các vectơ $\pm\alpha_s$ lập thành một hệ nghiệm trong không gian sinh của chúng, và $G$ là nhóm Weyl của nó, được mở rộng bằng ánh xạ đồng nhất trên các vectơ trực giao với không gian sinh này. Cũng chứng tỏ rằng mọi nhóm Weyl đưa một tập $L$ như vậy đến chính nó.
3. Nhóm đối xứng của khối hai mươi mặt đều là hữu hạn và được sinh bởi các phép phản xạ, và nó chứa một phép quay góc $72^\circ$. Chứng tỏ rằng nó không phải là nhóm Weyl của một hệ nghiệm trong $\mathbb{R}^3$.
:::

::: exercise exr:wgrp-e8-eigenvalues {level=4 source=humphreys1990}
Đánh số các nghiệm đơn của $E_8$ như trong Mục 8.8. Khi đó $(\alpha_i, \alpha_i) = 2$, và $(\alpha_i, \alpha_j) = -1$ với các cặp $13$, $34$, $45$, $56$, $67$, $78$ và $24$, và $0$ với các cặp khác. Cho $c = s_1s_2\cdots s_8$.

1. Cho $U$ là ma trận tam giác trên với $1$ trên đường chéo và $(\alpha_i, \alpha_j)$ ở vị trí $(i, j)$ với $i < j$. Chứng tỏ rằng ma trận của $c$ trong cơ sở $\Delta$ là $-U^{-1}U^{\mathsf{T}}$. Vậy đa thức đặc trưng của nó là $p(x) = \det(xU + U^{\mathsf{T}})$.
2. Chứng tỏ rằng $p(x) = x^8 + x^7 - x^5 - x^4 - x^3 + x + 1$.
3. Chứng tỏ rằng $p(x)(x^5 + 1)(x^3 + 1) = (x^{15} + 1)(x + 1)$. Tìm các trị riêng của $c$ và cấp của nó.
:::
