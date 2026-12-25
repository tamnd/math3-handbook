---
title: "Nhóm Weyl"
source: content/A9-lie-algebras/08-weyl-group/02-wgrp-definition.md
source_hash: "3c7db813"
translator: agent
reviewed_by: ""
---

Các phép phản xạ của một hệ nghiệm bất kỳ sinh ra một nhóm. Ta chứng tỏ rằng nó hữu hạn và tìm nó cho các kiểu cổ điển.

## Định nghĩa

::: definition def:wgrp-weyl-group (Nhóm Weyl)
Theo định nghĩa, **nhóm Weyl** $W = W(\Phi)$ của một hệ nghiệm $\Phi$ trong $E$ là nhóm các ánh xạ tuyến tính của $E$ được sinh bởi các phép phản xạ $s_\alpha$ với $\alpha \in \Phi$.
:::

::: lean def:wgrp-weyl-group
:::

Vì $s_\alpha^{-1} = s_\alpha$, các phần tử của $W$ là các tích $s_{\beta_1}s_{\beta_2}\cdots s_{\beta_k}$ với $\beta_1, \dots, \beta_k \in \Phi$. Tích rỗng là $e$. Với hệ nghiệm của một đại số Lie nửa đơn, $W$ được gọi là nhóm Weyl của đại số đó.

::: proposition prop:wgrp-finite (Tác động trên các nghiệm) {lean="none: thư viện này chỉ có phần thứ nhất, rằng W giữ các dạng bất biến và hoán vị các nghiệm, chưa có việc W hữu hạn và công thức liên hợp các phép phản xạ"}
Cho $w \in W$.

1. $w$ giữ nguyên tích trong, $w\Phi = \Phi$, và $\langle wv, w\alpha\rangle = \langle v, \alpha\rangle$ với $v \in E$ và $\alpha \in \Phi$.
2. Nếu $w\alpha = \alpha$ với mọi $\alpha \in \Phi$, thì $w = e$. Vậy $W$ đẳng cấu với một nhóm các hoán vị của $\Phi$, và nó hữu hạn.
3. $ws_\alpha w^{-1} = s_{w\alpha}$ với mọi $\alpha \in \Phi$.
:::

::: proof
1. Một phép phản xạ giữ nguyên tích trong, và nó đưa $\Phi$ lên $\Phi$ theo (R3). Cả hai tính chất truyền sang các tích. Số $\langle v, \alpha\rangle$ được định nghĩa bằng các tích trong, nên $w$ giữ nguyên nó.

2. Theo (R1) các nghiệm sinh ra $E$. Một ánh xạ tuyến tính cố định một tập sinh là ánh xạ đồng nhất. Vậy đồng cấu từ $W$ đến nhóm các hoán vị của $\Phi$ là đơn ánh. Tập $\Phi$ hữu hạn, và nhóm này cũng vậy.

3. Với $v \in E$ ta có
$$ ws_\alpha w^{-1}(v) = w\bigl(w^{-1}v - \langle w^{-1}v, \alpha\rangle\alpha\bigr) = v - \langle v, w\alpha\rangle w\alpha = s_{w\alpha}(v) , $$ {#eq:wgrp-conjugate}
trong đó phần 1 cho $\langle w^{-1}v, \alpha\rangle = \langle v, w\alpha\rangle$.
:::

Phần 3 nói rằng $w$ mang gương của $\alpha$ đến gương của $w\alpha$. Ta dùng công thức này trong gần như mọi chứng minh dưới đây.

## Các phần trực giao

Cho $\Phi$ là hợp trực giao của $\Phi_1$ và $\Phi_2$, với $E = E_1 \oplus E_2$. Một phép phản xạ theo một nghiệm của $\Phi_1$ cố định mọi vectơ của $E_2$ và đưa $E_1$ đến chính nó, và điều tương tự đúng khi đổi vai trò hai phần. Vậy các phép phản xạ của hai phần giao hoán với nhau, và mỗi $w \in W$ là một tích $w_1w_2$ với $w_i$ thuộc nhóm sinh bởi các phép phản xạ của $\Phi_i$. Thừa số $w_i$ là thu hẹp của $w$ xuống $E_i$, được mở rộng bằng ánh xạ đồng nhất. Vậy $w$ xác định $w_1$ và $w_2$, và
$$ W(\Phi) \cong W(\Phi_1) \times W(\Phi_2) . $$ {#eq:wgrp-product}
Theo @prop:rsys-decomposition mọi nhóm Weyl là một tích trực tiếp của các nhóm Weyl của những hệ nghiệm bất khả quy. Chẳng hạn, $W(A_1) = \{e, -1\}$ có cấp $2$, và $W(A_1 \times A_1)$ có cấp $4$.

## Các kiểu cổ điển

Ta dùng các hệ nghiệm của @prop:rsys-classical. Một hoán vị có dấu của $\mathbb{R}^n$ là một ánh xạ tuyến tính với $w\varepsilon_i = c_i\varepsilon_{\sigma(i)}$, trong đó $\sigma$ là một hoán vị và mỗi $c_i$ là $1$ hoặc $-1$. Ta nói rằng $w$ có một lần đổi dấu tại $i$ nếu $c_i = -1$.

::: proposition prop:wgrp-classical (Các nhóm Weyl của các kiểu cổ điển) {lean="none: Mathlib does not compute the Weyl groups of the classical types"}

1. $W(A_n)$ đẳng cấu với $S_{n+1}$. Nó gồm các ánh xạ $\varepsilon_i \mapsto \varepsilon_{w(i)}$ với $w \in S_{n+1}$, thu hẹp xuống các vectơ có tổng tọa độ $0$. Cấp của nó là $(n + 1)!$.
2. $W(B_n) = W(C_n)$ là nhóm mọi hoán vị có dấu của $\mathbb{R}^n$. Cấp của nó là $2^nn!$.
3. $W(D_n)$ với $n \geq 2$ là nhóm các hoán vị có dấu với một số chẵn lần đổi dấu. Cấp của nó là $2^{n-1}n!$.
:::

::: proof
1. Theo @eq:wgrp-swap phép phản xạ theo $\varepsilon_i - \varepsilon_j$ đổi chỗ các tọa độ $i$ và $j$. Vậy $W(A_n)$ được sinh bởi các phép chuyển vị, và theo @prop:alt-transpositions-generate chúng sinh ra mọi hoán vị của $n + 1$ tọa độ. Nếu một hoán vị $w$ cố định $\varepsilon_i - \varepsilon_j$, thì $w(i) = i$. Vậy hai hoán vị khác nhau cho hai ánh xạ khác nhau của $E$.

2. Các vectơ $\varepsilon_i$ và $2\varepsilon_i$ có cùng gương, và các nghiệm còn lại của $B_n$ và $C_n$ là như nhau. Vậy cả hai nhóm có cùng các phần tử sinh. Phép phản xạ theo $\varepsilon_i$ đổi dấu của $v_i$. Phép phản xạ theo $\varepsilon_i - \varepsilon_j$ đổi chỗ $v_i$ và $v_j$. Phép phản xạ theo $\varepsilon_i + \varepsilon_j$ gửi $v$ đến $v - (v_i + v_j)(\varepsilon_i + \varepsilon_j)$, nên nó đặt $-v_j$ vào vị trí $i$ và $-v_i$ vào vị trí $j$. Mọi ánh xạ này là hoán vị có dấu. Ngược lại, một hoán vị có dấu là một hoán vị các tọa độ rồi theo sau là các lần đổi dấu, và cả hai đều là tích của các phép phản xạ theo nghiệm. Số các hoán vị có dấu là $2^nn!$ (@prop:sdp-hyperoctahedral-order).

3. Đây là @exr:wgrp-dn. Tích của các phép phản xạ theo $\varepsilon_i - \varepsilon_j$ và $\varepsilon_i + \varepsilon_j$ đổi dấu của $v_i$ và $v_j$, và không đổi gì khác.
:::

A3 gọi nhóm trong phần 2 là nhóm siêu bát diện và viết $B_n$ cho nó. Trong tập này $B_n$ là hệ nghiệm.

::: example ex:wgrp-small-orders (Các cấp nhỏ)
$W(A_3)$ có $4! = 24$ phần tử, $W(B_3)$ có $2^3 \cdot 3! = 48$ và $W(D_4)$ có $2^3 \cdot 4! = 192$. Nhóm $W(D_3)$ có $2^2 \cdot 3! = 24$ phần tử, đúng như phải có: $A_3$ và $D_3$ đẳng cấu với nhau (@exr:rsys-a3-d3), và một đẳng cấu của các hệ nghiệm mang phép phản xạ đến phép phản xạ.
:::

::: check chk:wgrp-definition
1. Cho $w \in W(A_3)$ là chu trình độ dài $4$ với $w(1) = 2$, $w(2) = 3$, $w(3) = 4$, $w(4) = 1$, và cho $\alpha = \varepsilon_1 - \varepsilon_2$. Tìm $w\alpha$ và kiểm tra phần 3 của @prop:wgrp-finite bằng các phép chuyển vị.
2. $W(\Phi)$ lớn bao nhiêu với hợp trực giao của $A_2$ và $B_2$?
3. $-1$ có thuộc $W(D_3)$ không? Nó có thuộc $W(D_4)$ không?
:::
