---
title: Vành không giao hoán
source: content/A6-modules/09-length-krull-schmidt/02-flen-rings.md
source_hash: "296580f7"
translator: agent
reviewed_by: ""
---

## Trái và phải

Một vành $R$ là một môđun trái trên chính nó, và các môđun con của nó là các iđêan trái. Nó cũng là một môđun phải trên chính nó, và các môđun con của nó là các iđêan phải.

::: definition def:flen-left-artinian (Điều kiện dây chuyền trái và phải)
Một vành $R$ là *Noether trái* (*Artin trái*) khi $R$, xem như một môđun trái trên chính nó, là Noether (Artin). Nó là *Noether phải* (*Artin phải*) khi $R$, xem như một môđun phải trên chính nó, là Noether (Artin).
:::

::: lean def:flen-left-artinian
:::

Một $R$-môđun phải là một môđun trái trên vành đối $R^{\mathrm{op}}$ (@prop:lmod-right-is-left). Vậy @sec:flen-chains cũng áp dụng cho các môđun phải, và $R$ là Artin phải đúng khi $R^{\mathrm{op}}$ là Artin trái. Với một vành giao hoán, các iđêan trái và các iđêan phải chính là các iđêan, và cả hai điều kiện đều là các điều kiện của A4. Tổng quát, hai phía có thể khác nhau.

## Một vành chỉ Noether ở một phía

Cho $R$ là vành các ma trận
$$ \begin{bmatrix} a & b \\ 0 & c \end{bmatrix} \qquad (a \in \mathbb{Z},\ b, c \in \mathbb{Q}) , $$
với phép cộng và phép nhân thông thường. Tích của hai ma trận như vậy có các phần tử $aa'$, $ab' + bc'$ và $cc'$, nên nó lại thuộc $R$.

::: proposition prop:flen-left-not-right (Chỉ Noether ở bên phải) {lean="none: chứng minh cần một mô tả các iđêan một phía của vành tam giác, một lập luận dài mà Lean chưa có"}
Vành $R$ ở trên là Noether phải và không là Noether trái. Nó không là Artin trái cũng không là Artin phải.
:::

::: proof
Với một nhóm con $B$ của $\mathbb{Q}$, cho $L_B$ là tập các ma trận với $a = c = 0$ và $b \in B$. Phép nhân bên trái cho
$$ \begin{bmatrix} a & b' \\ 0 & c \end{bmatrix} \begin{bmatrix} 0 & b \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & ab \\ 0 & 0 \end{bmatrix} , $$
và $ab \in B$ vì $a \in \mathbb{Z}$. Vậy $L_B$ là một iđêan trái. Dây chuyền $\mathbb{Z} \subset \frac{1}{2}\mathbb{Z} \subset \frac{1}{4}\mathbb{Z} \subset \cdots$ cho các iđêan trái đi lên mãi mãi, và $\mathbb{Z} \supset 2\mathbb{Z} \supset 4\mathbb{Z} \supset \cdots$ cho các iđêan trái đi xuống mãi mãi. Tiếp theo, các ma trận với $a \in 2^k\mathbb{Z}$ tạo thành một iđêan phải $J_k$, vì phần tử ở góc của một tích là $aa'$. Dây chuyền $J_0 \supset J_1 \supset \cdots$ không dừng.

Bây giờ ta chỉ ra rằng $R$ là Noether phải. Cho $P$ là iđêan phải gồm các ma trận với $c = 0$, và $Q$ là iđêan phải gồm các ma trận với $a = b = 0$. Khi đó $R = P \oplus Q$. Phép nhân bên phải trên $Q$ là phép nhân $c$ với các phần tử của $\mathbb{Q}$, nên các môđun con của $Q$ là $0$ và $Q$. Trong $P$, các ma trận với $a = 0$ tạo thành một môđun con $P_0$. Các môđun con của $P_0$ cũng là $0$ và $P_0$. Trong $P/P_0 \cong \mathbb{Z}$, phép nhân bên phải là phép nhân $a$ với các số nguyên, nên các môđun con là các iđêan của $\mathbb{Z}$. Cả $Q$, $P_0$ và $P/P_0$ đều là Noether, nên $R$ là Noether theo @prop:flen-extension, áp dụng hai lần.
:::

@fig:flen-left-right cho thấy hai loại iđêan. Các iđêan trái nhìn $b$ như một phần tử của $\mathbb{Z}$-môđun $\mathbb{Q}$, môđun này có các dây chuyền dài. Các iđêan phải nhìn $b$ như một phần tử của $\mathbb{Q}$-môđun $\mathbb{Q}$, môđun này là đơn.

::: figure fig:flen-left-right {fig=a6-flen-left-right width=0.9}
Vành $R$ các ma trận tam giác trên với $a \in \mathbb{Z}$ và $b, c \in \mathbb{Q}$. Bên trái: các iđêan trái $L_B$ với $B = \mathbb{Z}, \frac{1}{2}\mathbb{Z}, \frac{1}{4}\mathbb{Z}, \dots$ đi lên mãi mãi, vì thừa số bên trái nhân $b$ với một số nguyên. Bên phải: iđêan phải $P$ có dây chuyền $P \supset P_0 \supset 0$, với $P/P_0 \cong \mathbb{Z}$ là Noether và $P_0 \cong \mathbb{Q}$ là đơn, vì thừa số bên phải nhân $b$ với một số hữu tỉ bất kỳ.
:::

## Đại số hữu hạn chiều

Cho $k$ là một trường. Một $k$-đại số $A$ hữu hạn chiều trên $k$ là Noether và Artin cả trái lẫn phải. Thật vậy, mỗi iđêan trái hay phải đóng với các vô hướng $\lambda \cdot 1$, nên nó là một không gian con, và một dây chuyền ngặt các không gian con có nhiều nhất $\dim A + 1$ phần tử. Điều này áp dụng cho vành ma trận $M_n(k)$, cho vành $T_n(k)$ các ma trận tam giác trên cỡ $n \times n$, và cho đại số nhóm $k[G]$ của một nhóm hữu hạn. Theo @cor:flen-finitely-generated, mỗi môđun hữu hạn sinh trên một đại số như vậy đều là Noether và Artin.

Điều tương tự đúng cho $M_n(D)$ trên một vành chia $D$. Một iđêan trái $L$ của $M_n(D)$ đóng với phép nhân bên trái bởi các ma trận vô hướng $dI$, nên nó là một không gian con của $M_n(D) \cong D^{n^2}$ trên $D$. Một dây chuyền ngặt các không gian con của $D^m$ có nhiều nhất $m + 1$ phần tử, theo @prop:flen-vector-space ở dưới. Với các iđêan phải, dùng tác động bên phải của $D$.

::: check chk:flen-rings
1. Cho $R'$ là vành các ma trận tam giác trên với $a, b \in \mathbb{Q}$ và $c \in \mathbb{Z}$. Tìm một iđêan phải của $R'$ giống như $L_B$, và xác định $R'$ là Noether ở phía nào.
2. Vành $M_2(\mathbb{Z})$ có là Noether trái không? Nó có là Artin trái không?
3. Tìm các iđêan trái của $T_2(k)$ chứa ma trận $E_{12}$.
:::
