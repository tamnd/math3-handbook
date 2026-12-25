---
title: Những môđun bạn đã gặp
source: content/A6-modules/01-modules-over-rings/01-lmod-concrete.md
source_hash: "0d27e411"
translator: agent
reviewed_by: ""
---

A4 đã gặp môđun trên ba loại vành giao hoán, và mục này xem lại chúng trước khi vành mất đi luật giao hoán. Trong mỗi trường hợp, một môđun là một tập gồm những thứ ta đã biết, cùng với thêm một cấu trúc.

## Môđun trên các số nguyên và trên các số nguyên modulo n

Một $\mathbb{Z}$-môđun là một nhóm abel, và mọi nhóm abel là một $\mathbb{Z}$-môđun theo đúng một cách, với $na = a + \dots + a$ (A4, @prop:modh-abelian-z). Vành không thêm gì: các [[submodule|môđun con]] là các nhóm con, và các [[module-homomorphism|đồng cấu]] là các đồng cấu nhóm. Vậy nhóm $\mathbb{Z}/12$ là một $\mathbb{Z}$-môđun có sáu môđun con, mỗi môđun con ứng với một ước của 12, và $\mathbb{Z}/4 \oplus \mathbb{Z}/2$ là một $\mathbb{Z}$-môđun có tám môđun con.

Một đồng cấu vành $\varphi: R \to S$ biến mỗi $S$-môđun thành một $R$-môđun, với $rm = \varphi(r)m$ (A4, @ex:modh-examples). Với ánh xạ $\mathbb{Z} \to \mathbb{Z}/n$, chiều ngược lại cũng đúng.

::: proposition prop:lmod-zn-modules (Môđun trên các số nguyên modulo n)
Cho $n \geq 1$. Một $\mathbb{Z}/n$-môđun cũng chính là một nhóm abel $A$ thỏa mãn $na = 0$ với mọi $a \in A$. Phép nhân là $(k + n\mathbb{Z})a = ka$.
:::

::: proof
Nếu $A$ là một $\mathbb{Z}/n$-môđun, thì nó là một $\mathbb{Z}$-môđun qua $\mathbb{Z} \to \mathbb{Z}/n$, nên $ka$ là bội thứ $k$ của $a$, và $na = (n + n\mathbb{Z})a = 0 \cdot a = 0$. Ngược lại, nếu $na = 0$ với mọi $a$, thì $ka$ chỉ phụ thuộc vào $k + n\mathbb{Z}$, vì $(k + nt)a = ka + t(na) = ka$. Vậy phép nhân $(k + n\mathbb{Z})a = ka$ được xác định tốt, và bốn tiên đề của môđun đúng vì chúng đúng cho phép nhân của $\mathbb{Z}$.
:::

::: lean prop:lmod-zn-modules
:::

Vậy $\mathbb{Z}/4 \oplus \mathbb{Z}/2$ là một môđun trên $\mathbb{Z}/4$ và trên $\mathbb{Z}/8$, nhưng không là môđun trên $\mathbb{Z}/2$, vì $2 \cdot (1, 0) \neq 0$. Một môđun trên $\mathbb{Z}/p$ với $p$ nguyên tố là một không gian vectơ trên trường $\mathbb{F}_p$.

## Môđun trên k[x]

Cho $k$ là một trường. Một $k[x]$-môđun là một không gian vectơ $V$ trên $k$ cùng một ánh xạ tuyến tính $T: V \to V$, là tác động của $x$, và $f \cdot v = f(T)v$ (A2, @def:rcf-module-of-operator). Khi $V = k^n$ và $T$ là một ma trận $A$, ta viết $V_A$. Các môđun con của $V_A$ là các không gian con mà $A$ biến vào chính nó, và một đồng cấu $V_A \to V_B$ là một ánh xạ tuyến tính $P$ với $PA = BP$. Vậy $V_A \cong V_B$ khi và chỉ khi $B = PAP^{-1}$ với một $P$ khả nghịch nào đó: các môđun đẳng cấu ứng với các ma trận đồng dạng. A4, Chương 10 đã phân loại các môđun này trên một trường bằng dạng hữu tỉ và dạng Jordan (A4, @thm:canf-rational, @thm:canf-jordan).

::: example ex:lmod-three-planes (Ba môđun trên mặt phẳng)
Lấy $k = \mathbb{Q}$ và $V = \mathbb{Q}^2$.

1. $A = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$. Các môđun con là $0$, hai trục và $V$. Một đường thẳng qua $0$ mà $A$ biến vào chính nó được sinh bởi một vectơ riêng, và các vectơ riêng nằm trên các trục.
2. $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Các môđun con là $0$, đường thẳng $\langle e_1 \rangle = \ker N$ và $V$. Đường thẳng $\langle e_1 \rangle$ không có phần bù nào là môđun con, nên $V_N$ không tách thành tổng trực tiếp của hai đường thẳng.
3. $R = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, phép quay một góc vuông. Nó không có vectơ riêng trong $\mathbb{Q}^2$, nên các môđun con chỉ là $0$ và $V$. Ở đây $x^2 + 1$ triệt tiêu mọi vectơ, và $V_R \cong \mathbb{Q}[x]/(x^2 + 1) = \mathbb{Q}(i)$.
:::

Ba môđun có cùng một không gian vectơ nhưng có các vành tự đồng cấu khác nhau. Các ánh xạ $P$ với $PA = AP$ trong trường hợp 1 là các ma trận đường chéo. Trong trường hợp 2 chúng là các ma trận $aI + bN$, và trong trường hợp 3 chúng là các ma trận $aI + bR$, một bản sao của $\mathbb{Q}(i)$. @sec:lmod-endomorphisms tính các vành như vậy trong trường hợp tổng quát.

## Môđun trên k[x, y]

Vành $k[x, y]$ các đa thức hai biến cho ta một loại môđun mới. Hai biến của nó giao hoán với nhau, nên tác động của chúng cũng phải giao hoán với nhau.

::: proposition prop:lmod-commuting-pairs (Môđun trên k[x, y]) {lean="none: thư viện này chỉ có một chiều, và chỉ cho phần 1"}
Cho $k$ là một trường và $V$ là một không gian vectơ trên $k$.

1. Một cấu trúc $k[x, y]$-môđun trên $V$ cũng chính là một cặp ánh xạ tuyến tính $X, Y: V \to V$ với $XY = YX$. Phép nhân là $f \cdot v = f(X, Y)v$.
2. Các môđun con là các không gian con mà cả $X$ và $Y$ đều biến vào chính nó.
3. Với $V = k^n$, các môđun cho bởi các cặp $(A, B)$ và $(A', B')$ đẳng cấu với nhau khi và chỉ khi có một $P$ khả nghịch với $A' = PAP^{-1}$ và $B' = PBP^{-1}$.
:::

::: proof
1. Cho một môđun, gọi $X$ và $Y$ là tác động của $x$ và $y$. Chúng tuyến tính, vì các hằng số tác động như các vô hướng. Chúng giao hoán với nhau, vì $xy = yx$ trong vành, nên $XYv = x \cdot (y \cdot v) = (xy) \cdot v = (yx) \cdot v = YXv$. Ngược lại, với $X$ và $Y$ giao hoán, giá trị $f(X, Y)$ không phụ thuộc vào thứ tự viết các đơn thức, và $(fg)(X, Y) = f(X, Y)g(X, Y)$ và $(f + g)(X, Y) = f(X, Y) + g(X, Y)$. Đây là các tiên đề của một môđun.
2. $f(X, Y)$ là một tổng các tích của $X$, $Y$ và các vô hướng.
3. Một đồng cấu là một ánh xạ tuyến tính $P$ với $P(f \cdot v) = f \cdot Pv$ với mọi $f$. Điều này đúng với mọi $f$ khi và chỉ khi nó đúng với $x$ và $y$, tức là khi $PA = A'P$ và $PB = B'P$. Một đẳng cấu là một $P$ như vậy mà khả nghịch.
:::

Vậy một $k[x, y]$-môđun có số chiều $n$ là một cặp ma trận $n \times n$ giao hoán với nhau, xét sai khác phép liên hợp cả hai ma trận bởi cùng một ma trận. Với một ma trận, dạng hữu tỉ và dạng Jordan cho ta danh sách mọi lớp. Với hai ma trận, người ta chưa biết một danh sách như vậy khi $n$ lớn. Trong số chiều 2, ta vẫn làm được bằng tay.

::: example ex:lmod-pairs-plane (Các cặp giao hoán trên mặt phẳng)
Cho $V = k^2$ và $X = A$ là một trong các ma trận của @ex:lmod-three-planes, với $k = \mathbb{Q}$.

1. Với $A = \operatorname{diag}(1, 2)$, một ma trận $B$ giao hoán với $A$ khi và chỉ khi nó là ma trận đường chéo. Vậy $B = \operatorname{diag}(b_1, b_2)$, và các môđun con của cặp là các môđun con của $V_A$: $0$, hai trục và $V$.
2. Với $A = N$, các ma trận giao hoán với $N$ là các $B = bI + cN$. Mỗi ma trận này biến $\langle e_1 \rangle$ vào chính nó, nên các môđun con lại là $0$, $\langle e_1 \rangle$ và $V$.
3. Với $A = 0$, mọi $B$ đều giao hoán với $A$, và cặp $(0, B)$ là $k[y]$-môđun $V_B$. Nếu thêm $B = 0$, thì mọi không gian con đều là môđun con, và có vô hạn môđun con.
:::

@fig:lmod-commuting-pair vẽ các môđun con của cặp $(N, 0)$ và của cặp $(\operatorname{diag}(1, 2), \operatorname{diag}(3, 3))$ dưới dạng các dàn. @exr:lmod-compute-pairs dùng một chương trình để đếm mọi $k[x, y]$-môđun trên $\mathbb{F}_2^2$.

::: figure fig:lmod-commuting-pair {fig=a6-lmod-commuting-pair width=0.9}
Các dàn môđun con của hai $\mathbb{Q}[x, y]$-môđun trên mặt phẳng. Bên trái: $x$ tác động như $\operatorname{diag}(1, 2)$ và $y$ như $\operatorname{diag}(3, 3)$; dàn gồm $0$, hai trục và mặt phẳng, có dạng một hình thoi. Bên phải: $x$ tác động như ma trận lũy linh $N$ và $y$ như $0$; dàn là một dây chuyền $0 \subset \langle e_1 \rangle \subset \mathbb{Q}^2$. Một đoạn thẳng nối hai môđun con khi môđun con này chứa môđun con kia và không có môđun con nào nằm giữa chúng.
:::

::: check chk:lmod-concrete
1. $\mathbb{Z}/6$ có là một môđun trên $\mathbb{Z}/3$ không? Còn $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ thì sao?
2. Tìm các môđun con của $V_A$ với $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ trên $\mathbb{Q}$.
3. Các ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$ có cho một $\mathbb{Q}[x, y]$-môđun trên $\mathbb{Q}^2$ không?
:::
