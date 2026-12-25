---
title: Vành đơn
source: content/A6-modules/11-artin-wedderburn/02-artw-simple-rings.md
source_hash: "a0d360fc"
translator: agent
reviewed_by: ""
---

## Các iđêan hai phía của một vành ma trận

Trong $M_2(\mathbb{Z})$, các ma trận có các phần tử chẵn tạo thành một iđêan hai phía $M_2(2\mathbb{Z})$. Vậy $M_2(\mathbb{Z})$ không đơn. Các iđêan $M_2(n\mathbb{Z})$ là tất cả các iđêan hai phía của $M_2(\mathbb{Z})$, theo @prop:artw-matrix-ideals. Chứng minh của @thm:artw-matrix-simple không áp dụng được ở đây, vì $a_{kl}$ không khả nghịch được trên $\mathbb{Z}$.

::: proposition prop:artw-matrix-ideals (Các iđêan hai phía của một vành ma trận)
Cho $R$ là một vành và $n \geq 1$. Các iđêan hai phía của $M_n(R)$ là các tập $M_n(I)$, trong đó $I$ là một iđêan hai phía của $R$, và các $I$ khác nhau cho các iđêan khác nhau. Nói riêng, $M_n(R)$ đơn khi và chỉ khi $R$ đơn.
:::

::: proof
Với một iđêan hai phía $I$ của $R$, tập $M_n(I)$ đóng với phép cộng, và các phần tử của $BA$ và $AB$ là tổng của các tích có một nhân tử nằm trong $I$. Vậy $M_n(I)$ là một iđêan hai phía. Nó xác định $I$ như tập các phần tử ở vị trí $(1, 1)$ của nó.

Cho $J$ là một iđêan hai phía của $M_n(R)$, và cho $I = \{ a \in R : a E_{11} \in J \}$. Khi đó $I$ là một iđêan hai phía, vì $(rE_{11})(aE_{11})(sE_{11}) = ras E_{11}$. Với $A \in J$,
$$ E_{1k} \, A \, E_{l1} = a_{kl} E_{11} \in J , $$
nên mỗi phần tử của $A$ nằm trong $I$, và $J \subseteq M_n(I)$. Ngược lại, với $A \in M_n(I)$, mỗi số hạng của $A = \sum_{k,l} E_{k1}(a_{kl} E_{11}) E_{1l}$ nằm trong $J$, nên $M_n(I) \subseteq J$.
:::

::: lean prop:artw-matrix-ideals
:::

Vậy các iđêan hai phía của $M_2(\mathbb{Z})$ là các $M_2(n\mathbb{Z})$ với $n \geq 0$, và chúng được sắp thứ tự giống như các iđêan của $\mathbb{Z}$ (@fig:artw-two-sided). Các iđêan trái thì nhiều hơn nhiều. Các ma trận có các hàng nằm trong $\mathbb{Z} \cdot (1, 2)$ tạo thành một iđêan trái, theo lập luận của @prop:artw-left-ideals, và iđêan này không có dạng $M_2(I)$.

::: figure fig:artw-two-sided {fig=a6-artw-two-sided width=0.9}
Các iđêan của $\mathbb{Z}$ chứa $12\mathbb{Z}$, và các iđêan hai phía của $M_2(\mathbb{Z})$ chứa $M_2(12\mathbb{Z})$. Một đoạn thẳng nối mỗi iđêan với các iđêan lớn nhất nằm bên trong nó. Ánh xạ $I \mapsto M_2(I)$ của @prop:artw-matrix-ideals cho tương ứng hai biểu đồ.
:::

## Đại số Weyl

Một vành đơn không nhất thiết là vành Artin. Cho $k$ là một trường có đặc số $0$, và cho $A_1 = A_1(k)$ là đại số Weyl của @def:lmod-weyl-algebra, sinh bởi $X$ và $\partial$ với $\partial X - X \partial = 1$ (@eq:lmod-weyl). Trên cơ sở $x^m$ của $k[x]$, toán tử $X$ đi lên một bậc và $\partial$ đi xuống một bậc với hệ số $m$ (@fig:artw-weyl).

::: figure fig:artw-weyl {fig=a6-artw-weyl width=0.9}
Tác động của $X$ và $\partial$ lên $1, x, \dots, x^4$. Mỗi mũi tên sang phải là phép nhân với $x$. Mỗi mũi tên sang trái là đạo hàm, gửi $x^m$ thành $m x^{m-1}$; nhãn của nó là $m$. Trong đặc số $0$, không nhãn nào bằng $0$, nên $\partial^m x^m = m!$ là một hằng số khác không.
:::

Mỗi phần tử của $A_1$ có một dạng duy nhất $P = \sum_{i=0}^{m} f_i(x) \partial^i$. Nếu một tổng như vậy bằng $0$ như một toán tử, lấy $i$ nhỏ nhất với $f_i \neq 0$ và áp dụng tổng đó vào $x^i$. Kết quả là $i! \, f_i(x) = 0$, một mâu thuẫn. Khi $f_m \neq 0$, ta gọi $m$ là cấp của $P$. Bằng quy nạp theo $i$, hệ thức @eq:lmod-weyl cho
$$ \partial^i X - X \partial^i = i \, \partial^{i-1} . $$ {#eq:artw-weyl-commutator}

::: proposition prop:artw-weyl-simple (Đại số Weyl đơn và không Artin) {lean="none: chứng minh cần đại số Weyl như một vành các toán tử trên đa thức và một lập luận giao hoán tử dài, mà Lean chưa có"}
Cho $k$ là một trường có đặc số $0$. Khi đó $A_1(k)$ là một vành đơn, và nó không là vành Artin trái cũng không là một vành ma trận trên một vành chia.
:::

::: proof
Cho $J \neq 0$ là một iđêan hai phía, và cho $P = \sum_{i \leq m} f_i \partial^i \in J$ là một phần tử khác không có cấp $m$ nhỏ nhất. Các đa thức $f_i$ giao hoán với $X$, nên theo @eq:artw-weyl-commutator
$$ PX - XP = \sum_{i=1}^{m} i \, f_i \, \partial^{i-1} \in J . $$
Nếu $m \geq 1$, phần tử này có cấp $m - 1$, vì $m f_m \neq 0$ trong đặc số $0$. Điều đó mâu thuẫn với cách chọn $m$. Vậy $m = 0$ và $P = f(x)$ là một đa thức khác không. Bây giờ $\partial f - f \partial = f'$ như các toán tử, vì $(fg)' - fg' = f'g$. Lấy hoán tử này $\deg f$ lần. Kết quả là một hằng số khác không trong $J$, nên $J = A_1$.

Dây chuyền $A_1 \partial \supseteq A_1 \partial^2 \supseteq \cdots$ các iđêan trái giảm ngặt. Nếu $\partial^m = Q \partial^{m+1}$, áp dụng hai vế vào $x^m$: vế trái cho $m!$ và vế phải cho $0$. Vậy $A_1$ không là vành Artin trái, và nó không là một vành ma trận trên một vành chia, theo @thm:artw-matrix-simple.
:::

Trong đặc số $p$, chứng minh hỏng tại nhãn $p$ của @fig:artw-weyl, và @exr:artw-weyl-char-p chỉ ra điều gì sai.

## Vành đơn có một iđêan trái tối tiểu

Một vành đơn có một iđêan trái tối tiểu được xây dựng từ các bản sao của iđêan đó. Đây là bước đầu tiên của mục tiếp theo.

::: lemma lem:artw-minimal-semisimple (Một vành đơn có một iđêan trái tối tiểu)
Cho $R$ là một vành đơn có một iđêan trái tối tiểu $L$. Khi đó $R$ là một vành nửa đơn, ${}_R R \cong L^n$ với một $n \geq 1$ nào đó, và mỗi $R$-môđun trái đơn đều đẳng cấu với $L$.
:::

::: proof
Với $r \in R$, ánh xạ $L \to R$, $x \mapsto xr$, là một ánh xạ môđun trái có ảnh $Lr$. Hạt nhân của nó là $0$ hoặc $L$, vì $L$ đơn. Vậy $Lr$ bằng $0$ hoặc đẳng cấu với $L$. Tổng $\sum_{r \in R} Lr$ là một iđêan trái, và nó đóng với phép nhân phải, vì $(Lr)s = L(rs)$. Vậy nó là một iđêan hai phía. Nó chứa $L = L \cdot 1 \neq 0$, nên nó bằng $R$. Do đó ${}_R R$ là một tổng các môđun con đơn, mỗi môđun đẳng cấu với $L$, và $R$ nửa đơn. Theo @thm:ssm-equivalent và @cor:ssm-ring-finite, $R$ là một tổng trực tiếp hữu hạn của một số $Lr$, nên $R \cong L^n$. Khẳng định cuối là @cor:ssm-ring-finite.
:::

::: lean lem:artw-minimal-semisimple
:::

::: check chk:artw-simple-rings
1. Tìm iđêan hai phía của $M_2(\mathbb{Z})$ sinh bởi $\begin{bmatrix} 6 & 0 \\ 0 & 9 \end{bmatrix}$.
2. $M_3(\mathbb{H})$ có là một vành đơn không? Còn $M_2(\mathbb{Z}/4)$ thì sao?
3. Chứng minh rằng $A_1(k)$ đơn dùng $\operatorname{char} k = 0$ ở đâu?
:::
