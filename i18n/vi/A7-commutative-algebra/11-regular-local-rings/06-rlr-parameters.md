---
title: "Hệ tham số chính quy"
label: sec:rlr-parameters
source: content/A7-commutative-algebra/11-regular-local-rings/06-rlr-parameters.md
source_hash: "14707d83"
translator: agent
reviewed_by: ""
---

## Tọa độ tại một điểm

::: definition def:rlr-regular-parameters (Hệ tham số chính quy)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương chính quy có chiều $d$. Một **hệ tham số chính quy** của $A$ là một dãy gồm $d$ phần tử $x_1, \dots, x_d$ sinh ra $\mathfrak{m}$.
:::

::: lean def:rlr-regular-parameters
:::

Đó là một [[system-of-parameters|hệ tham số]], và định nghĩa còn đòi hỏi nhiều hơn. Trong $k[x, y]_{(x, y)}$, dãy $x, y^2$ là một hệ tham số nhưng không phải là một hệ tham số chính quy. Theo @prop:rlr-dim-edim, $d$ phần tử của $\mathfrak{m}$ là một hệ tham số chính quy đúng khi các lớp của chúng tạo thành một cơ sở của $\mathfrak{m}/\mathfrak{m}^2$. Với một vành định giá rời rạc, hệ này gồm một phần tử, là một phần tử đơn trị hóa.

::: proposition prop:rlr-quotient (Các vành thương chính quy)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương chính quy có chiều $d$.

1. Cho $x_1, \dots, x_i \in \mathfrak{m}$. Ba điều kiện sau tương đương. Vành $A/(x_1, \dots, x_i)$ chính quy với chiều $d - i$. Các lớp của $x_1, \dots, x_i$ trong $\mathfrak{m}/\mathfrak{m}^2$ độc lập tuyến tính. Các phần tử $x_1, \dots, x_i$ là một phần của một hệ tham số chính quy của $A$.
2. Cho $I \subseteq \mathfrak{m}$ là một iđêan sao cho $A/I$ chính quy. Khi đó $I$ sinh bởi một phần của một hệ tham số chính quy của $A$.
:::

::: proof
1. Các lớp độc lập mở rộng được thành một cơ sở của $\mathfrak{m}/\mathfrak{m}^2$, và các phần tử nâng của một cơ sở là một hệ tham số chính quy. Vậy hai điều kiện sau tương đương. Đặt $B = A/(x_1, \dots, x_i)$, và gọi $w$ là số chiều của không gian sinh bởi các lớp ấy. Theo @lem:rlr-cut, $\operatorname{edim} B = d - w \ge d - i$. Nếu $B$ chính quy với chiều $d - i$, thì $w = i$, và các lớp độc lập. Ngược lại, cho $w = i$. Theo @prop:hsam-parameters-exist, $\dim B \ge d - i = \operatorname{edim} B$. Vì $\dim B \le \operatorname{edim} B$, vành $B$ chính quy với chiều $d - i$.
2. Gọi $W$ là ảnh của $I$ trong $\mathfrak{m}/\mathfrak{m}^2$ và $i = \dim_k W$. Theo @lem:rlr-cut, $\dim A/I = \operatorname{edim} A/I = d - i$. Chọn $x_1, \dots, x_i \in I$ có các lớp là một cơ sở của $W$. Theo phần 1, $B = A/(x_1, \dots, x_i)$ chính quy với chiều $d - i$, nên nó là một miền nguyên theo @thm:rlr-domain. Đặt $J = I/(x_1, \dots, x_i)$, một iđêan của $B$ với $B/J = A/I$. Nếu $J \neq 0$, lấy một xích các iđêan nguyên tố của $B$ chứa $J$, có độ dài $\dim B/J$. Iđêan nguyên tố $0$ của $B$ không chứa $J$, nên nó làm xích dài thêm, và $\dim B > \dim B/J = d - i$, điều này sai. Vậy $J = 0$ và $I = (x_1, \dots, x_i)$.
:::

::: lean prop:rlr-quotient
:::

::: corollary cor:rlr-hypersurface (Chia cho một phần tử)
Cho $A$ là một vành địa phương chính quy và $f \in \mathfrak{m}$ khác không. Khi đó $A/(f)$ chính quy khi và chỉ khi $f \notin \mathfrak{m}^2$.
:::

::: proof
Vì $A$ là một miền nguyên, $\dim A/(f) = \dim A - 1$ (@prop:hsam-hypersurface). Theo @lem:rlr-cut, $\operatorname{edim} A/(f)$ là $\dim A - 1$ khi $f \notin \mathfrak{m}^2$ và là $\dim A$ khi $f \in \mathfrak{m}^2$.
:::

::: lean cor:rlr-hypersurface
:::

Cùng với @prop:rlr-polynomial-local, điều này giải quyết xong các siêu mặt trên mọi trường. Cho $P = k[x_1, \dots, x_n]$, và cho $f \ne 0$ nằm trong một iđêan tối đại $\mathfrak{n}$ của $P$. Vành địa phương của $P/(f)$ tại $\mathfrak{n}$ chính quy đúng khi $f$ không thuộc $\mathfrak{n}^2P_{\mathfrak{n}}$.

Như @fig:rlr-parameters gợi ý, một hệ tham số chính quy cắt $A$ xuống mỗi lần một chiều. Mọi vành $A/(x_1, \dots, x_i)$ trên đường đi đều là vành địa phương chính quy, nên là miền nguyên. Vậy các iđêan nguyên tố
$$ 0 \subset (x_1) \subset (x_1, x_2) \subset \dots \subset (x_1, \dots, x_d) = \mathfrak{m} $$ {#eq:rlr-chain}
tạo thành một xích có độ dài $d$. Trong mỗi vành thương, phần tử tiếp theo $x_{i+1}$ không là ước của không.

::: figure fig:rlr-parameters {fig=a7-rlr-parameters width=0.6}
Một mặt trơn gần một điểm, trên đó có hai đường cong $x_1 = 0$ và $x_2 = 0$ cắt nhau tại điểm ấy theo hai phương khác nhau. Các hàm $x_1$ và $x_2$ là một hệ tham số chính quy. Chia cho một trong hai hàm cho vành địa phương của một đường cong, và chia cho cả hai thì chỉ còn lại điểm ấy.
:::

## Đầy đủ hóa

::: proposition prop:rlr-completion (Tính chính quy và phép đầy đủ hóa)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có đầy đủ hóa $\mathfrak{m}$-adic $\hat A$. Khi đó $A$ chính quy khi và chỉ khi $\hat A$ chính quy. Trong trường hợp ấy, một hệ tham số chính quy của $A$ cũng là một hệ tham số chính quy của $\hat A$.
:::

::: proof
Theo @thm:acmp-noetherian và @prop:acmp-local, $\hat A$ là một vành địa phương Noether với iđêan tối đại $\hat{\mathfrak{m}} = \mathfrak{m}\hat A$ và trường thặng dư $k$. Theo @prop:acmp-complete, $\hat A/\hat{\mathfrak{m}}^2 \cong A/\mathfrak{m}^2$. Các iđêan tối đại của hai vành này tương ứng với nhau, nên $\hat{\mathfrak{m}}/\hat{\mathfrak{m}}^2 \cong \mathfrak{m}/\mathfrak{m}^2$, và $\operatorname{edim} \hat A = \operatorname{edim} A$. Ta cũng có $\dim \hat A = \dim A$ (@cor:hsam-completion). Điều này chứng minh khẳng định thứ nhất. Nếu $x_1, \dots, x_d$ sinh ra $\mathfrak{m}$, thì chúng sinh ra $\mathfrak{m}\hat A$.
:::

::: lean prop:rlr-completion
:::

Vậy đầy đủ hóa của một vành địa phương chính quy lại là một miền nguyên (@thm:rlr-domain). Điều này nói nhiều hơn cùng khẳng định ấy cho $A$. Vành địa phương của đường cong nút trong @ex:rlr-two-branches là một miền nguyên, nhưng khi $\operatorname{char} k \ne 2$ thì đầy đủ hóa của nó không phải là miền nguyên. Theo nghĩa này, chỉ có một nhánh đi qua một điểm chính quy.

Chẳng hạn, $k[x, y]_{(x, y)}$ và vành địa phương của mặt cầu $x^2 + y^2 + z^2 = 1$ trên $\mathbb{Q}$ tại $(0, 0, 1)$ là chính quy với chiều $2$. Cả hai có đầy đủ hóa $k[[X, Y]]$ với $k = \mathbb{Q}$. Tổng quát, xét một vành địa phương chính quy có chiều $d$, chứa một trường đẳng cấu với trường thặng dư của nó qua ánh xạ thương. Khi đó đầy đủ hóa của vành ấy là $k[[X_1, \dots, X_d]]$ (@exr:rlr-completion).

::: check chk:rlr-parameters
1. Cặp nào trong các cặp $(x + y, x - y)$, $(x + y^2, y)$ và $(x, xy)$ là hệ tham số chính quy của $\mathbb{Q}[x, y]_{(x, y)}$?
2. Với những số nguyên tố $p$ nào thì $\mathbb{Z}[x]_{(p, x)}/(x^2 - p)$ chính quy? Với những số nguyên tố nào thì $\mathbb{Z}[x]_{(p, x)}/(x^2 - p^2)$ chính quy?
3. Cho biết xích @eq:rlr-chain của $\mathbb{Z}[x]_{(p, x)}$ với $x_1 = p$.
:::
