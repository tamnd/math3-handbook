---
title: Các cơ sở xếp chồng
source: content/A4-rings/09-pid-modules/04-snf-stacked.md
source_hash: "ab621413"
translator: agent
reviewed_by: ""
---

Một không gian con $W$ của $F^n$ có một cơ sở mở rộng được thành một cơ sở của $F^n$. Một môđun con của $R^n$ thì không nhất thiết: cơ sở $2$ của $2\mathbb{Z}$ không mở rộng được thành một cơ sở của $\mathbb{Z}$. Dạng chuẩn Smith cho điều tốt nhất có thể đúng. Các cơ sở của $R^n$ và của môđun con có thể được chọn sao cho mỗi vectơ của cơ sở thứ hai là một bội của một vectơ của cơ sở thứ nhất.

::: definition def:snf-stacked (Các cơ sở xếp chồng)
Cho $N$ là một môđun con của $R^n$. Một cơ sở $e_1, \dots, e_n$ của $R^n$ và các phần tử khác không $d_1, \dots, d_r$ của $R$, với $r \leq n$, tạo thành **các cơ sở xếp chồng** cho $N \subseteq R^n$ khi $d_1 \mid d_2 \mid \dots \mid d_r$ và $d_1 e_1, \dots, d_r e_r$ là một cơ sở của $N$.
:::

::: proposition prop:snf-stacked (Các cơ sở xếp chồng tồn tại)
Cho $R$ là một miền iđêan chính. Mọi môđun con $N$ của $R^n$ đều có các cơ sở xếp chồng.
:::

::: proof
Theo @thm:snf-submodule-free, $N$ có một cơ sở $c_1, \dots, c_r$ với $r \leq n$. Cho $A$ là ma trận cỡ $n \times r$ với các cột $c_j$. Theo @thm:snf-smith, có $P$ và $Q$ khả nghịch với $PAQ = D$ có dạng chuẩn Smith.

Cho $e_1, \dots, e_n$ là các cột của $P^{-1}$. Chúng tạo thành một cơ sở của $R^n$, vì $v \mapsto P^{-1}v$ là một tự đẳng cấu của $R^n$ gửi cơ sở chính tắc đến chúng. Các cột của $AQ$ sinh ra $N$, vì $Q$ khả nghịch. Chúng cũng độc lập tuyến tính: nếu $AQv = 0$, thì $Qv = 0$, vì các cột của $A$ độc lập tuyến tính, và do đó $v = 0$. Vậy các cột của $AQ = P^{-1}D$ tạo thành một cơ sở của $N$. Cột $j$ của $D$ bằng $d_j$ lần vectơ thứ $j$ của cơ sở chính tắc, nên cột $j$ của $P^{-1}D$ là $d_j e_j$. Một cơ sở không chứa vectơ không, nên $d_1, \dots, d_r$ đều khác không, và chúng lần lượt chia hết cho nhau vì $D$ có dạng chuẩn Smith.
:::

Trong các cơ sở xếp chồng, phép nhúng $N \to R^n$ có ma trận $D$: nó gửi vectơ thứ $j$ của cơ sở của $N$ đến $d_j e_j$. Một cách chọn cơ sở ở cả hai phía làm phép nhúng thành đường chéo. Đây là dạng mà A2 phát biểu định lý cho các không gian con, với mọi $d_j = 1$.

::: example ex:snf-stacked (Các cơ sở xếp chồng trong mặt phẳng)
Cho $N \subseteq \mathbb{Z}^2$ được sinh ra bởi $(4, 2)$ và $(2, 4)$. Ma trận $A = \begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix}$ có dạng chuẩn Smith $\operatorname{diag}(2, 6)$: các phần tử có ước chung lớn nhất $2$, và $\det A = 12$. Một lần chạy @alg:snf-smith đổi chỗ hai cột, trừ $2$ lần hàng $1$ khỏi hàng $2$, và làm sạch hàng $1$. Trước phép đổi dấu cuối cùng, nó có
$$ P = \begin{pmatrix} 1 & 0 \\ -2 & 1 \end{pmatrix}, \qquad PAQ = \begin{pmatrix} 2 & 0 \\ 0 & -6 \end{pmatrix}, \qquad P^{-1} = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} . $$
Vậy $e_1 = (1, 2)$ và $e_2 = (0, 1)$ là một cơ sở của $\mathbb{Z}^2$, và $2e_1 = (2, 4)$ và $-6e_2$ là một cơ sở của $N$. $2e_1, 6e_2$ cũng vậy, với $6e_2 = (0, 6)$. Thật vậy $(4, 2) = 2 \cdot (2, 4) - (0, 6)$. @fig:snf-stacked cho thấy các cơ sở cũ và các cơ sở xếp chồng. Cả hai hình bình hành của $N$ đều có diện tích $12$, là chỉ số của $N$ trong $\mathbb{Z}^2$, và $\mathbb{Z}^2 / N \cong \mathbb{Z}/2 \oplus \mathbb{Z}/6$.
:::

::: figure fig:snf-stacked {fig=a4-snf-stacked width=0.85}
Các cơ sở xếp chồng cho lưới con $N$ sinh bởi $(4, 2)$ và $(2, 4)$. Các chấm lớn là các điểm của $N$. Trái: cơ sở chính tắc của $\mathbb{Z}^2$ và cơ sở đã cho của $N$, với hình bình hành của nó. Phải: cơ sở $e_1 = (1, 2)$, $e_2 = (0, 1)$ của $\mathbb{Z}^2$ và cơ sở $2e_1$, $6e_2$ của $N$. Mỗi vectơ của cơ sở thứ hai là một bội của một vectơ của cơ sở thứ nhất.
:::

Các cơ sở không duy nhất. Trong ví dụ, $e_1$ và $e_2 + e_1 = (1, 3)$ cũng dùng được, với $2e_1$ và $6(e_2 + e_1)$ làm cơ sở của $N$, vì $6e_1 = 3 \cdot 2e_1$ nằm trong $N$. Các phần tử $d_j$ là duy nhất sai khác các phần tử khả nghịch, như @sec:snf-uniqueness chỉ ra, vì chúng được xác định bởi môđun $R^n / N$.

::: corollary cor:snf-quotient-of-stacked (Thương cho một môđun con xếp chồng)
Nếu $e_1, \dots, e_n$ và $d_1, \dots, d_r$ là các cơ sở xếp chồng cho $N \subseteq R^n$, thì
$$ R^n / N \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} . $$
:::

::: proof
Ánh xạ $\varphi: R^n \to R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r}$ với
$$ \varphi(a_1 e_1 + \dots + a_n e_n) = (a_1 + (d_1), \dots, a_r + (d_r), a_{r+1}, \dots, a_n) $$
được xác định tốt, vì các $e_i$ tạo thành một cơ sở, và nó là một đồng cấu toàn ánh. Hạt nhân của nó gồm các $\sum a_i e_i$ với $d_i \mid a_i$ với $i \leq r$ và $a_i = 0$ với $i > r$. Đây là các tổ hợp của $d_1 e_1, \dots, d_r e_r$, tức là $N$. Định lý đẳng cấu thứ nhất (@thm:modh-isomorphism-theorems) cho kết quả.
:::

Trên $\mathbb{Z}$ với $r = n$, thương có $|d_1 d_2 \cdots d_n|$ phần tử, và số này bằng $|\det A|$ với mọi ma trận $A$ mà các cột tạo thành một cơ sở của $N$, theo @prop:snf-minors. Đây là @prop:fab-index-det của A3.

::: check chk:snf-stacked
1. Cho $N \subseteq \mathbb{Z}^2$ được sinh ra bởi $(2, 0)$ và $(0, 3)$. Chứng minh rằng $e_1 = (2, 3)$, $e_2 = (1, 1)$ với $d_1 = 1$, $d_2 = 6$ là các cơ sở xếp chồng cho $N$.
2. Tìm các cơ sở xếp chồng cho $N = 2\mathbb{Z}^2$. Những cơ sở nào của $\mathbb{Z}^2$ có thể dùng làm $e_1, e_2$?
3. Với một môđun con $N \subseteq \mathbb{Z}^n$ có hạng $n$, chứng minh rằng $|\mathbb{Z}^n / N| = |d_1 \cdots d_n|$.
:::
