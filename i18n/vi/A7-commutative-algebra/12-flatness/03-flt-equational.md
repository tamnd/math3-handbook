---
title: "Tiêu chuẩn phương trình"
source: content/A7-commutative-algebra/12-flatness/03-flt-equational.md
source_hash: "6838407f"
translator: agent
reviewed_by: ""
---

Trong @sec:flt-opening, một hệ thức mới $x \cdot u + xu \cdot (-1) = 0$ đã cho thấy phép nổ không phẳng. Tiêu chuẩn phương trình nói rằng đó là cách duy nhất khiến tính phẳng không đúng.

::: definition def:flt-trivial-relation (Hệ thức tầm thường)
Cho $M$ là một $A$-môđun, $a_1, \dots, a_n \in A$ và $x_1, \dots, x_n \in M$ với $\sum_i a_i x_i = 0$. Hệ thức này là một **hệ thức tầm thường** khi có $y_1, \dots, y_q \in M$ và $b_{ij} \in A$ sao cho
$$ x_i = \sum_{j = 1}^{q} b_{ij} y_j \ \text{ với mọi } i, \qquad \sum_{i = 1}^{n} a_i b_{ij} = 0 \ \text{ với mọi } j . $$ {#eq:flt-trivial}
:::

::: lean def:flt-trivial-relation
:::

Nhóm phương trình thứ hai diễn ra trong $A$ và không liên quan gì đến $M$. Nó buộc $\sum_i a_i x_i = \sum_j \bigl(\sum_i a_i b_{ij}\bigr) y_j = 0$. Dưới dạng ma trận, với hàng $a = (a_i)$ và các cột $x = (x_i)$, $y = (y_j)$, hệ thức $ax = 0$ là tầm thường khi $x = By$ với $aB = 0$ (@fig:flt-equational). Trong $M = A$ mọi hệ thức đều tầm thường, với $q = 1$, $y_1 = 1$ và $b_{i1} = x_i$. Trong $M = \mathbb{Z}/2$ trên $\mathbb{Z}$, hệ thức $2 \cdot \bar 1 = 0$ thì không. Nếu nó tầm thường thì cần có $b_{1j} \in \mathbb{Z}$ với $2 b_{1j} = 0$ và $\bar 1 = \sum_j b_{1j} y_j$, nên mọi $b_{1j} = 0$ và $\bar 1 = 0$.

::: figure fig:flt-equational {fig=a7-flt-equational width=0.9}
Một hệ thức $ax = 0$ trong $M$ và cách phân tích $x = By$ với $aB = 0$. Các phần tử của $a$ và $B$ nằm trong $A$, còn các phần tử của $x$ và $y$ nằm trong $M$. Các con số cho thấy $6x_1 - 4x_2 = 0$ trong $M = \mathbb{Z}$, với $x = (4, 6)$, $B = (2, 3)$ và $y = 2$.
:::

::: theorem thm:flt-equational (Tiêu chuẩn phương trình)
Với một $A$-môđun $M$, các điều sau tương đương.

1. Môđun $M$ là phẳng.
2. Mọi hệ thức trong $M$ đều tầm thường.
3. Hữu hạn hệ thức thì cùng tầm thường một lúc. Cho $P$ là một ma trận cỡ $m \times n$ trên $A$ và $x \in M^n$ là một cột với $Px = 0$. Khi đó $x = By$ với một ma trận $B$ nào đó cỡ $n \times q$ trên $A$ có $PB = 0$ và một $y \in M^q$ nào đó.
:::

::: proof
*Phần 1 kéo theo phần 3.* Cho $K$ là hạt nhân của $P : A^n \to A^m$. Dãy $0 \to K \to A^n \to A^m$ là khớp, nên phép lấy tích tensor với $M$ cho một dãy khớp
$$ 0 \longrightarrow K \otimes_A M \longrightarrow M^n \xrightarrow{\ P\ } M^m . $$ {#eq:flt-kernel}
Vì $Px = 0$, phần tử $x$ là ảnh của một $\sum_{j = 1}^q b_j \otimes y_j$ nào đó với $b_j \in K$ và $y_j \in M$. Cho $B$ là ma trận có các cột $b_1, \dots, b_q$. Khi đó $PB = 0$ và $x = \sum_j b_j y_j = By$.

*Phần 3 kéo theo phần 2.* Đây là trường hợp $m = 1$.

*Phần 2 kéo theo phần 1.* Theo @thm:flt-ideal-criterion, chỉ cần chứng tỏ rằng $\mu_I$ là đơn ánh với mọi iđêan $I$. Cho $z = \sum_i a_i \otimes x_i \in I \otimes_A M$ với $\sum_i a_i x_i = 0$. Với @eq:flt-trivial,
$$ z = \sum_i a_i \otimes \sum_j b_{ij} y_j = \sum_j \Bigl(\sum_i a_i b_{ij}\Bigr) \otimes y_j = 0 , $$
vì các $b_{ij}$ nằm trong $A$ và chuyển được qua dấu tensor.
:::

::: lean thm:flt-equational
:::

Đây là **tiêu chuẩn phương trình cho tính phẳng**. Nó biến tính phẳng thành một tính chất của các hệ hữu hạn phương trình tuyến tính: mọi nghiệm trong $M$ là một tổ hợp của các nghiệm trong $A$. Phần 3 cũng có thể được suy ra trực tiếp từ phần 2, không cần tích tensor (@exr:flt-equational).

## Xây dựng các môđun phẳng

Các tổng trực tiếp của các môđun phẳng và các hạng tử trực tiếp của chúng là phẳng (A6, @prop:injf-projective-flat). Tiêu chuẩn này bổ sung các giới hạn thuận. Cho $(M_i)$ là các môđun có chỉ số chạy trên một tập định hướng, tức là một tập trong đó hai chỉ số bất kỳ cùng nằm dưới một chỉ số thứ ba. Cho các ánh xạ $M_i \to M_j$ với $i \le j$, hợp thành với nhau một cách tương thích. Giới hạn thuận $M$ của chúng là một môđun cùng các ánh xạ $M_i \to M$ tương thích với các ánh xạ $M_i \to M_j$. Mọi phần tử của $M$ là ảnh của một phần tử của một $M_i$ nào đó, và một phần tử của $M_i$ đi đến $0$ trong $M$ chỉ khi nó đã đi đến $0$ trong một $M_j$ nào đó. Một ví dụ là hợp của một họ môđun con trong đó hai môđun bất kỳ cùng nằm trong một môđun thứ ba.

::: proposition prop:flt-limits (Các môđun phẳng qua phép dựng)
1. Một giới hạn thuận của các $A$-môđun phẳng là phẳng.
2. Nếu $M$ là một $A$-môđun phẳng và $S \subseteq A$ là một tập nhân, thì $S^{-1}M$ là một $A$-môđun phẳng.
:::

::: proof
1. Cho $\sum_i a_i x_i = 0$ trong giới hạn thuận $M$, với hữu hạn các $x_i$. Chúng đến từ các phần tử $x_i'$ của cùng một $M_j$. Phần tử $\sum_i a_i x_i'$ đi đến $0$ trong $M$, nên sau khi chuyển sang một chỉ số lớn hơn nó bằng $0$ trong $M_j$. Hệ thức này là tầm thường, vì $M_j$ phẳng. Các ảnh trong $M$ của các phần tử $y$ trong @eq:flt-trivial, với cùng các $b_{ij}$, cho thấy rằng $\sum_i a_i x_i = 0$ là tầm thường.
2. Cho $\sum_i a_i (x_i/s) = 0$ trong $S^{-1}M$, với một mẫu số chung. Khi đó $\sum_i a_i (u x_i) = 0$ trong $M$ với một $u \in S$ nào đó. Hệ thức này là tầm thường, nên $u x_i = \sum_j b_{ij} y_j$ với $\sum_i a_i b_{ij} = 0$. Do đó $x_i/s = \sum_j b_{ij}\, y_j/(us)$, và hệ thức trong $S^{-1}M$ là tầm thường.
:::

::: lean prop:flt-limits
:::

Chẳng hạn, $\mathbb{Q}$ là hợp của các nhóm tự do $\frac{1}{n!}\mathbb{Z}$, nên nó phẳng trên $\mathbb{Z}$, mặc dù nó không xạ ảnh (A6, @prop:injf-q-not-projective). Lazard đã chứng minh một mệnh đề đảo của phần 1: mọi môđun phẳng là một giới hạn thuận của các môđun tự do hữu hạn sinh [@lazard1969]. Ta không dùng kết quả đó.

::: check chk:flt-equational
1. Viết hệ thức $4 \cdot 3 - 6 \cdot 2 = 0$ trong $M = \mathbb{Z}$ như một hệ thức tầm thường.
2. Chứng tỏ rằng hệ thức $x \cdot \bar 1 = 0$ trong $k[x]$-môđun $k = k[x]/(x)$ không tầm thường.
3. Iđêan $(x, y)$ của $k[x, y]$ có hệ thức $y \cdot x - x \cdot y = 0$ giữa các phần tử sinh của nó. Hệ thức này có tầm thường không?
:::
