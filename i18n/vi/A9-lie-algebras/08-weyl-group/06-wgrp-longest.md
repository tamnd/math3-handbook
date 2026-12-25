---
title: "Phần tử dài nhất"
source: content/A9-lie-algebras/08-weyl-group/06-wgrp-longest.md
source_hash: "0a0d07b4"
translator: agent
reviewed_by: ""
---

Theo công thức độ dài không phần tử nào của $W$ dài hơn $N = \lvert\Phi^+\rvert$. Đúng một phần tử có độ dài này.

::: proposition prop:wgrp-longest (Phần tử dài nhất) {lean="none: the existence and uniqueness of the longest element need Weyl chambers, which Mathlib does not have"}

1. Có đúng một $w_0 \in W$ với $w_0(\Phi^+) = \Phi^-$.
2. $\ell(w_0) = N$, và mọi phần tử khác của $W$ ngắn hơn.
3. $w_0^2 = e$, và $\ell(ww_0) = \ell(w_0w) = N - \ell(w)$ với mọi $w \in W$.
:::

::: proof
1. Tập $-\Delta$ là một cơ sở nghiệm, và tập các nghiệm dương của nó là $\Phi^-$. Một cơ sở nghiệm và tập các nghiệm dương của nó xác định lẫn nhau (Mục 7.5). Vậy $w(\Phi^+) = \Phi^-$ đúng khi và chỉ khi $w\Delta = -\Delta$. Theo @thm:wgrp-regular có đúng một $w$ như vậy.

2. Theo @prop:wgrp-length-inversions, $\ell(w)$ là số các nghiệm dương có ảnh âm. Nó là $N$ khi và chỉ khi mọi nghiệm dương có ảnh âm, tức là chỉ với $w = w_0$.

3. Phần tử $w_0^2$ đưa $\Phi^+$ đến $\Phi^+$, nên nó đưa $\Delta$ đến $\Delta$. Theo @thm:wgrp-regular nó là $e$. Cho $w \in W$. Ánh xạ $\beta \mapsto -w_0\beta$ là một hoán vị của $\Phi^+$. Nghiệm $ww_0\beta = -w(-w_0\beta)$ âm khi và chỉ khi $w(-w_0\beta)$ dương. Vậy $n(ww_0) = N - n(w)$. Với phía kia, $\ell(w_0w) = \ell(w^{-1}w_0) = N - \ell(w^{-1}) = N - \ell(w)$.
:::

::: definition def:wgrp-longest (Phần tử dài nhất)
Theo định nghĩa, **phần tử dài nhất của nhóm Weyl** đối với $\Delta$ là phần tử $w_0$ của @prop:wgrp-longest.
:::

::: lean def:wgrp-longest
:::

Nó gửi buồng cơ bản $C$ đến buồng đối diện $-C$. Vậy cả $N$ gương ngăn cách $C$ với $w_0C$, và một hành lang của một từ ngắn nhất của $w_0$ vượt qua mỗi gương một lần.

## Nó có phải là $-1$ không?

Ánh xạ $-1$ gửi $\Phi^+$ đến $\Phi^-$. Vậy $w_0 = -1$ khi và chỉ khi $-1 \in W$. Nếu không phải thế, thì $-w_0$ vẫn là một ánh xạ tuyến tính hoán vị các nghiệm đơn.

::: example ex:wgrp-longest-plane ($A_2$, $B_2$ và $G_2$)
Trong $A_2$ ta có $N = 3$, và $w_0 = s_1s_2s_1$ là một phép phản xạ, nên nó không phải là $-1$. Nó đổi chỗ $\varepsilon_1$ và $\varepsilon_3$, nên $w_0(\alpha_1) = -\alpha_2$ và $w_0(\alpha_2) = -\alpha_1$. Trong $B_2$ phép quay $s_1s_2$ góc $90^\circ$ có bình phương $-1$, nên $w_0 = s_1s_2s_1s_2 = -1$. Trong $G_2$ phép quay $s_1s_2$ có góc $60^\circ$ theo một chiều nào đó, nên $w_0 = (s_1s_2)^3 = -1$. Độ dài của các từ là $N = 4$ và $N = 6$. @fig:wgrp-longest cho thấy hai trường hợp đầu.
:::

::: figure fig:wgrp-longest {fig=a9-wgrp-longest width=1}
Phần tử dài nhất. (a) Trong $A_2$ nó đổi chỗ $\alpha_1$ với $-\alpha_2$ và $\alpha_2$ với $-\alpha_1$. (b) Trong $B_2$ nó là $-1$. Các buồng $C$ và $w_0C$ được tô đậm.
:::

Trong các kiểu cổ điển @prop:wgrp-classical quyết định câu hỏi.

- $A_n$: các nghiệm dương là $\varepsilon_i - \varepsilon_j$ với $i < j$, nên $w_0$ là hoán vị $i \mapsto n + 2 - i$ đảo ngược thứ tự. Nó gửi $\alpha_i$ đến $-\alpha_{n+1-i}$, và nó là $-1$ chỉ khi $n = 1$.
- $B_n$ và $C_n$: phép đổi mọi dấu thuộc $W$, nên $w_0 = -1$.
- $D_n$: ánh xạ $-1$ có $n$ lần đổi dấu. Vậy $w_0 = -1$ khi và chỉ khi $n$ chẵn.

Với các đại số Lie điều này có một ý nghĩa mà Chương 11 giải thích: $-w_0$ mô tả một môđun và đối ngẫu của nó liên hệ với nhau như thế nào.

## Đếm theo độ dài

Bảng dưới đây liệt kê số phần tử ứng với mỗi độ dài.

| Kiểu | $N$ | Số phần tử có độ dài $0, 1, \dots, N$ |
| --- | --- | --- |
| $A_2$ | $3$ | $1, 2, 2, 1$ |
| $B_2$ | $4$ | $1, 2, 2, 2, 1$ |
| $G_2$ | $6$ | $1, 2, 2, 2, 2, 2, 1$ |
| $A_3$ | $6$ | $1, 3, 5, 6, 5, 3, 1$ |

Ba hàng đầu đọc được từ các hình vẽ buồng: có hai đường đi vòng quanh gốc, và chúng gặp nhau tại $w_0C$. Mỗi hàng đọc từ hai đầu là như nhau, vì $w \mapsto ww_0$ là một song ánh của $W$ đổi độ dài từ $k$ thành $N - k$. @exr:wgrp-a3-counts tìm ra hàng cuối như các hệ số của một tích đa thức.

::: check chk:wgrp-longest
1. Viết $w_0$ của $A_3$ thành một danh sách $w(1)w(2)w(3)w(4)$, tìm độ dài của nó, và cho một từ ngắn nhất.
2. Phần tử dài nhất dài bao nhiêu với $B_3$, $D_4$ và $A_n$?
3. Chứng tỏ rằng một từ của $w \in W$ với $\ell(w) = k$ có thể được nối tiếp ở bên phải thành một từ ngắn nhất của $w_0$, nếu nó là một từ ngắn nhất của $w$.
:::
