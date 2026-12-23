---
title: Hai dạng Smith, một định lý
source: content/A4-rings/09-pid-modules/01-snf-two-forms.md
source_hash: "a81993e5"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với hai phép rút gọn từ các tập trước, đặt cạnh nhau. Phép thứ nhất trên vành $\mathbb{Q}[x]$, phép thứ hai trên $\mathbb{Z}$.

::: example ex:snf-two-reductions (Hai phép rút gọn)
1. Cho $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$, khi đó $xI - A = \begin{pmatrix} x - 2 & -1 \\ 0 & x - 2 \end{pmatrix}$ trên $\mathbb{Q}[x]$. Phần tử có bậc nhỏ nhất là $-1$. Đổi chỗ hai cột, cộng $x - 2$ lần hàng $1$ vào hàng $2$, cộng $x - 2$ lần cột $1$ vào cột $2$, và đổi dấu hàng $1$:
$$ \begin{pmatrix} -1 & x - 2 \\ x - 2 & 0 \end{pmatrix} \to \begin{pmatrix} -1 & x - 2 \\ 0 & (x - 2)^2 \end{pmatrix} \to \begin{pmatrix} -1 & 0 \\ 0 & (x - 2)^2 \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ 0 & (x - 2)^2 \end{pmatrix} . $$
2. Cho $B = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$ trên $\mathbb{Z}$. Phần tử có giá trị tuyệt đối nhỏ nhất là $4$. Phép chia cho $6 = 1 \cdot 4 + 2$, nên trừ hàng $1$ khỏi hàng $2$. Số dư $2$ nhỏ hơn $4$, nên đổi chỗ hai hàng. Sau đó trừ $2$ lần hàng $1$ khỏi hàng $2$, và cộng cột $1$ vào cột $2$:
$$ \begin{pmatrix} 4 & 6 \\ 2 & -2 \end{pmatrix} \to \begin{pmatrix} 2 & -2 \\ 4 & 6 \end{pmatrix} \to \begin{pmatrix} 2 & -2 \\ 0 & 10 \end{pmatrix} \to \begin{pmatrix} 2 & 0 \\ 0 & 10 \end{pmatrix} . $$
:::

@fig:snf-two-forms đặt hai kết quả cạnh nhau. Trong trường hợp thứ nhất $\mathbb{Q}[x]^2 / (xI - A)\mathbb{Q}[x]^2 \cong \mathbb{Q}[x]/((x - 2)^2)$, nên môđun $V_A$ của Chương 8 là cyclic, và $A$ đồng dạng với ma trận đồng hành của $(x - 2)^2$. Trong trường hợp thứ hai $\mathbb{Z}^2 / B\mathbb{Z}^2 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$, một nhóm cấp $20 = |\det B|$, như Chương 8 đã tìm ra bằng @alg:modh-quotient-order.

::: figure fig:snf-two-forms {fig=a4-snf-two-forms width=0.9}
Một phép rút gọn trong hai vành. Trái: ma trận $xI - A$ trên $\mathbb{Q}[x]$ và dạng chuẩn Smith $\operatorname{diag}(1, (x - 2)^2)$ của nó. Phải: ma trận nguyên $B$ và dạng chuẩn Smith $\operatorname{diag}(2, 10)$ của nó. Dưới mỗi ma trận là môđun mà nó trình bày.
:::

Hai lần chạy dùng cùng ba sự kiện về vành. Mỗi phần tử khác không có một cỡ: bậc của một đa thức, giá trị tuyệt đối của một số nguyên. Phép chia để lại một số dư có cỡ nhỏ hơn. Và một phần tử khả nghịch, một hằng số khác không hoặc $\pm 1$, có thể được chia đi để làm các phần tử trên đường chéo thành monic hoặc dương. Đây là các tính chất của một miền Euclid (@def:ufd-euclidean). Bảng dưới đây liệt kê bộ từ điển.

| | $\mathbb{Z}$ | $F[x]$ |
| --- | --- | --- |
| cỡ của $a \neq 0$ | $\lvert a \rvert$ | $\deg a$ |
| phần tử khả nghịch | $\pm 1$ | hằng số khác không |
| phần tử liên kết được chọn | $a > 0$ | $a$ monic |
| phần tử bất khả quy | số nguyên tố $p$ | đa thức bất khả quy |
| một môđun | một nhóm abel | một không gian $V$ với một toán tử $T$ |
| một môđun cyclic | $\mathbb{Z}/(d)$ | $F[x]/(d)$, một ma trận đồng hành |
| trình bày | quan hệ giữa các phần tử sinh | $xI - A$ |

Chương này chứng minh định lý một lần cho mọi miền iđêan chính. Một miền iđêan chính không nhất thiết có phép chia có dư: theo Chương 4, $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ là một miền iđêan chính không phải miền Euclid. Thay vào đó ta dùng đẳng thức Bézout, đúng trong mọi miền iđêan chính (@prop:ufd-pid-bezout). Với các miền Euclid $\mathbb{Z}$ và $F[x]$, thuật toán dùng phép chia vẫn là cách tính nhanh.

## Ma trận tương đương

Trong chương này $R$ là một miền iđêan chính, trừ khi ta nói khác. Định nghĩa sau dùng được trên mọi vành giao hoán.

::: definition def:snf-equivalent (Ma trận tương đương)
Cho $R$ là một vành giao hoán. Hai ma trận cỡ $n \times k$ là $A$ và $B$ trên $R$ là *tương đương* khi $B = PAQ$ với một ma trận khả nghịch $P$ cỡ $n \times n$ và một ma trận khả nghịch $Q$ cỡ $k \times k$ trên $R$.
:::

::: lean def:snf-equivalent
:::

Sự tương đương là một quan hệ tương đương, vì các ma trận khả nghịch của mỗi cỡ tạo thành một nhóm. Theo @prop:modh-free-matrices, một ma trận vuông trên $R$ khả nghịch khi và chỉ khi định thức của nó là một phần tử khả nghịch của $R$. Theo @prop:modh-change-presentation, các ma trận tương đương trình bày các môđun đẳng cấu. Chiều ngược lại sai: ma trận cỡ $1 \times 1$ là $(2)$ và ma trận cỡ $2 \times 2$ là $\operatorname{diag}(1, 2)$ đều trình bày $\mathbb{Z}/2$, và các ma trận khác cỡ không bao giờ tương đương. @sec:snf-uniqueness tìm ra bất biến đúng của môđun.

Các *phép biến đổi sơ cấp* trên các hàng của một ma trận trên $R$ là:

1. đổi chỗ hai hàng;
2. nhân một hàng với một phần tử khả nghịch của $R$;
3. cộng $c$ lần một hàng vào một hàng khác, với một $c \in R$ nào đó.

Mỗi phép là một tích $EA$ với một ma trận khả nghịch $E$, và các phép biến đổi sơ cấp trên các cột là các tích $AE$. Vậy một dãy các phép biến đổi sơ cấp đưa $A$ tới một ma trận tương đương. Trên một miền iđêan chính ta cần thêm một bước, tác động lên hai hàng cùng lúc. Đó là bước Bézout của @sec:snf-smith.

::: check chk:snf-two-forms
1. Tìm dạng chuẩn Smith của $xI - A$ trên $\mathbb{Q}[x]$ với $A = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix}$. Nó trình bày môđun nào?
2. Tìm dạng chuẩn Smith của $\begin{pmatrix} 6 & 4 \\ 4 & 6 \end{pmatrix}$ trên $\mathbb{Z}$, và cấp của nhóm mà nó trình bày.
3. Chứng minh rằng $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ tương đương trên $\mathbb{Z}$. Chứng minh rằng trên $\mathbb{Q}$ cả hai đều tương đương với ma trận đơn vị, còn trên $\mathbb{Z}$ thì không ma trận nào tương đương với nó.
:::
