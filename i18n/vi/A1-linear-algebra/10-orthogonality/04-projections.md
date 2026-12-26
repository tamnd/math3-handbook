---
title: Phép chiếu trực giao
source: content/A1-linear-algebra/10-orthogonality/04-projections.md
source_hash: "9c48ea48"
translator: agent
reviewed_by: ""
---

Bạn đứng giữa một cánh đồng tại điểm $\mathbf{b}$ và tìm điểm gần nhất của một con đường thẳng đi qua gốc tọa độ. Bạn đi tới con đường theo hướng vuông góc với nó. Điểm cuối đường đi của bạn là điểm $\mathbf{p}$ của con đường gần $\mathbf{b}$ nhất, và đường đi $\mathbf{b} - \mathbf{p}$ trực giao với con đường. Hình mở đầu của chương cho thấy cùng điều đó, với một mặt phẳng thay cho con đường. Mục này tìm $\mathbf{p}$ cho một không gian con có số chiều bất kỳ và chứng minh rằng đó là điểm gần nhất.

## Chiếu lên một đường thẳng

Cho đường thẳng sinh bởi một vectơ khác không $\mathbf{a}$. Điểm $\mathbf{p}$ là một bội $\hat{t}\mathbf{a}$, và sai số $\mathbf{e} = \mathbf{b} - \hat{t}\mathbf{a}$ phải trực giao với $\mathbf{a}$:
$$ \langle \mathbf{b} - \hat{t}\mathbf{a}, \mathbf{a} \rangle = 0, \qquad \hat{t} = \frac{\langle \mathbf{b}, \mathbf{a} \rangle}{\langle \mathbf{a}, \mathbf{a} \rangle}, \qquad \mathbf{p} = \frac{\langle \mathbf{b}, \mathbf{a} \rangle}{\langle \mathbf{a}, \mathbf{a} \rangle}\mathbf{a} . $$ {#eq:orth-project-line}
Đây là hình chiếu của @sec:dot-length-angle, và số $\hat t$ chính là số đã xuất hiện trong chứng minh của @thm:orth-cauchy-schwarz. Trong $\mathbb{R}^m$ với tích vô hướng, $\mathbf{p} = \mathbf{a}(\mathbf{a}^{\mathsf T}\mathbf{b}) / (\mathbf{a}^{\mathsf T}\mathbf{a}) = P\mathbf{b}$ với ma trận
$$ P = \frac{\mathbf{a}\mathbf{a}^{\mathsf T}}{\mathbf{a}^{\mathsf T}\mathbf{a}} . $$ {#eq:orth-line-matrix}

::: example ex:orth-project-line (Chiếu lên một đường thẳng trong mặt phẳng)
Cho $\mathbf{a} = (2, 1)$ và $\mathbf{b} = (1, 3)$. Khi đó $\mathbf{a} \cdot \mathbf{b} = 5$ và $\mathbf{a} \cdot \mathbf{a} = 5$, nên $\hat t = 1$, $\mathbf{p} = (2, 1)$ và $\mathbf{e} = (-1, 2)$. Kiểm tra: $\mathbf{e} \cdot \mathbf{a} = -2 + 2 = 0$. Ma trận là
$$ P = \frac15 \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}, \qquad P\mathbf{b} = \frac15 \begin{bmatrix} 4 + 6 \\ 2 + 3 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \end{bmatrix} . $$
@fig:projection-line vẽ ba vectơ này. Đường thẳng ở đây là đường thẳng của @fig:dot-shadow trong Chương 1, và hình chiếu cũng như ở đó.
:::

::: figure fig:projection-line {fig=a1-projection-line width=0.6}
Hình chiếu của $\mathbf{b} = (1, 3)$ lên đường thẳng đi qua $\mathbf{a} = (2, 1)$. Sai số $\mathbf{e} = \mathbf{b} - \mathbf{p} = (-1, 2)$ vuông góc với đường thẳng tại $\mathbf{p} = (2, 1)$.
:::

## Chiếu lên một không gian con

::: definition def:orthogonal-projection (Phép chiếu trực giao)
Cho $W$ là một không gian con của không gian tích trong $V$, và cho $\mathbf{b}$ thuộc $V$. Một vectơ $\mathbf{p}$ là ảnh của $\mathbf{b}$ qua **phép chiếu trực giao** lên $W$ khi $\mathbf{p}$ thuộc $W$ và $\mathbf{b} - \mathbf{p}$ thuộc $W^{\perp}$.
:::

::: lean def:orthogonal-projection
:::

Có nhiều nhất một vectơ $\mathbf{p}$ như vậy. Nếu cả $\mathbf{p}$ và $\mathbf{p}'$ đều thỏa mãn thì $\mathbf{p} - \mathbf{p}' = (\mathbf{b} - \mathbf{p}') - (\mathbf{b} - \mathbf{p})$ thuộc cả $W$ lẫn $W^{\perp}$, nên nó bằng $\mathbf{0}$ theo @prop:orth-complement-subspace. Khi $W$ có một cơ sở trực chuẩn, hình chiếu tồn tại và được cho bởi một công thức.

::: proposition prop:orth-projection-formula (Hình chiếu qua một cơ sở trực chuẩn)
Cho $\mathbf{q}_1, \dots, \mathbf{q}_k$ là một cơ sở trực chuẩn của một không gian con $W$ của $V$. Với mỗi $\mathbf{b}$ thuộc $V$, hình chiếu trực giao của $\mathbf{b}$ lên $W$ là
$$ \mathbf{p} = \langle \mathbf{b}, \mathbf{q}_1 \rangle \mathbf{q}_1 + \dots + \langle \mathbf{b}, \mathbf{q}_k \rangle \mathbf{q}_k . $$ {#eq:orth-projection}
:::

::: proof
Vectơ $\mathbf{p}$ là một tổ hợp của các $\mathbf{q}_i$, nên nó thuộc $W$. Với mỗi $j$,
$$ \langle \mathbf{b} - \mathbf{p}, \mathbf{q}_j \rangle = \langle \mathbf{b}, \mathbf{q}_j \rangle - \sum_{i=1}^{k} \langle \mathbf{b}, \mathbf{q}_i \rangle \langle \mathbf{q}_i, \mathbf{q}_j \rangle = \langle \mathbf{b}, \mathbf{q}_j \rangle - \langle \mathbf{b}, \mathbf{q}_j \rangle = 0 , $$
vì chỉ còn lại số hạng với $i = j$. Vậy $\mathbf{b} - \mathbf{p}$ trực giao với mọi $\mathbf{q}_j$, và theo phần 2 của @prop:orth-complement-subspace, nó thuộc $W^{\perp}$.
:::

::: lean prop:orth-projection-formula
:::

Mỗi số hạng của @eq:orth-projection là hình chiếu của $\mathbf{b}$ lên đường thẳng của một $\mathbf{q}_i$. Với một cơ sở trực chuẩn, tổng các hình chiếu lên các đường thẳng bằng hình chiếu lên không gian con. Nếu $\mathbf{b}$ thuộc $W$ thì $\mathbf{p} = \mathbf{b}$, và @eq:orth-projection lại là @eq:orth-coordinates. @sec:gram-schmidt chứng minh rằng mọi không gian con hữu hạn chiều đều có một cơ sở trực chuẩn, nên hình chiếu lên đó luôn tồn tại.

## Hệ phương trình chuẩn

Trong $\mathbb{R}^m$, không gian con $W$ thường được cho dưới dạng không gian cột $C(A)$ của một ma trận $A$ cỡ $m \times n$ có các cột độc lập tuyến tính, chứ không phải bằng một cơ sở trực chuẩn. Khi đó $\mathbf{p} = A\hat{\mathbf{x}}$ với một vectơ hệ số $\hat{\mathbf{x}}$, và điều kiện $\mathbf{b} - A\hat{\mathbf{x}} \in C(A)^{\perp} = N(A^{\mathsf T})$ của @prop:fundamental-orthogonality được viết là $A^{\mathsf T}(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0}$:
$$ A^{\mathsf T}A\,\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b} . $$ {#eq:orth-normal-equations}
Đây là [hệ phương trình chuẩn]{.idx}, gồm $n$ phương trình nói rằng “sai số trực giao với mọi cột”. Chương 11 gặp lại chúng dưới dạng các phương trình của bài toán bình phương tối thiểu.

::: proposition prop:orth-gram-invertible (Ma trận $A^{\mathsf T}A$)
Cho $A$ là một ma trận cỡ $m \times n$. Khi đó $N(A^{\mathsf T}A) = N(A)$. Do đó nếu các cột của $A$ độc lập tuyến tính thì ma trận $A^{\mathsf T}A$ cỡ $n \times n$ khả nghịch, và hình chiếu của $\mathbf{b}$ lên $C(A)$ là
$$ \mathbf{p} = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b} . $$ {#eq:orth-projection-matrix}
:::

::: proof
Nếu $A\mathbf{x} = \mathbf{0}$ thì $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$. Ngược lại, nếu $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ thì
$$ 0 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = (A\mathbf{x})^{\mathsf T}(A\mathbf{x}) = \lVert A\mathbf{x} \rVert^2 , $$
nên $A\mathbf{x} = \mathbf{0}$. Nếu các cột của $A$ độc lập tuyến tính thì $N(A) = \{\mathbf{0}\}$ theo @prop:independence-test, nên ma trận vuông $A^{\mathsf T}A$ chỉ có nghiệm không và do đó khả nghịch. Khi đó $\hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}$ là nghiệm của @eq:orth-normal-equations, và $A\hat{\mathbf{x}}$ thuộc $C(A)$ với $\mathbf{b} - A\hat{\mathbf{x}}$ thuộc $C(A)^{\perp}$.
:::

::: lean prop:orth-gram-invertible
:::

Ma trận $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ là **ma trận chiếu** lên $C(A)$. Với một cột $\mathbf{a}$, nó là @eq:orth-line-matrix. Nếu các cột của $A = Q$ trực chuẩn thì $Q^{\mathsf T}Q = I$ và công thức trở thành $P = QQ^{\mathsf T}$, chính là @eq:orth-projection dưới dạng ma trận: $QQ^{\mathsf T}\mathbf{b} = \sum \mathbf{q}_i(\mathbf{q}_i^{\mathsf T}\mathbf{b})$.

::: proposition prop:orth-projection-matrix (Các ma trận chiếu)
Cho $P$ là ma trận chiếu lên một không gian con $W = C(A)$ của $\mathbb{R}^m$. Khi đó $P^2 = P$ và $P^{\mathsf T} = P$. Ma trận $I - P$ là ma trận chiếu lên $W^{\perp}$, và $\mathbf{b} = P\mathbf{b} + (I - P)\mathbf{b}$ là cách tách $\mathbf{b}$ theo $\mathbb{R}^m = W \oplus W^{\perp}$.
:::

::: proof
Với $G = A^{\mathsf T}A$ là ma trận đối xứng, $P^2 = AG^{-1}(A^{\mathsf T}A)G^{-1}A^{\mathsf T} = AG^{-1}A^{\mathsf T} = P$. Theo @prop:transpose-product, $P^{\mathsf T} = (A^{\mathsf T})^{\mathsf T}(G^{-1})^{\mathsf T}A^{\mathsf T} = AG^{-1}A^{\mathsf T}$, vì nghịch đảo của một ma trận đối xứng là ma trận đối xứng. Với các khẳng định cuối, $(I - P)\mathbf{b} = \mathbf{b} - P\mathbf{b}$ thuộc $W^{\perp}$, và $\mathbf{b} - (I - P)\mathbf{b} = P\mathbf{b}$ thuộc $W \subseteq (W^{\perp})^{\perp}$. Vậy $(I - P)\mathbf{b}$ là hình chiếu của $\mathbf{b}$ lên $W^{\perp}$.
:::

::: lean prop:orth-projection-matrix
:::

Đẳng thức $P^2 = P$ nói rằng chiếu lần thứ hai không thay đổi gì, vì $P\mathbf{b}$ đã nằm trong $W$.

::: example ex:orth-project-plane (Chiếu lên một mặt phẳng)
Cho $W$ là mặt phẳng trong $\mathbb{R}^3$ sinh bởi $\mathbf{a}_1 = (1, 1, 0)$ và $\mathbf{a}_2 = (0, 1, 1)$, và cho $\mathbf{b} = (2, 2, 3)$. Lấy các vectơ này làm các cột của $A$, ta có
$$ A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{b} = \begin{bmatrix} 4 \\ 5 \end{bmatrix} . $$
Hệ phương trình chuẩn $2\hat x_1 + \hat x_2 = 4$, $\hat x_1 + 2\hat x_2 = 5$ cho $\hat x_1 = 1$ và $\hat x_2 = 2$. Vậy $\mathbf{p} = \mathbf{a}_1 + 2\mathbf{a}_2 = (1, 3, 2)$ và $\mathbf{e} = \mathbf{b} - \mathbf{p} = (1, -1, 1)$. Kiểm tra: $\mathbf{e} \cdot \mathbf{a}_1 = 0$ và $\mathbf{e} \cdot \mathbf{a}_2 = 0$. Ma trận chiếu là
$$ P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T} = \frac13 \begin{bmatrix} 2 & 1 & -1 \\ 1 & 2 & 1 \\ -1 & 1 & 2 \end{bmatrix}, \qquad I - P = \frac13 \begin{bmatrix} 1 & -1 & 1 \\ -1 & 1 & -1 \\ 1 & -1 & 1 \end{bmatrix} . $$
Ma trận $I - P$ bằng $\mathbf{n}\mathbf{n}^{\mathsf T}/3$ với $\mathbf{n} = (1, -1, 1)$, tức là phép chiếu lên đường thẳng $W^{\perp}$. @fig:orthogonality-opening vẽ $\mathbf{b}$, $\mathbf{p}$ và $\mathbf{e}$.
:::

## Điểm gần nhất

::: theorem thm:best-approximation (Xấp xỉ tốt nhất)
Cho $W$ là một không gian con của không gian tích trong $V$, cho $\mathbf{b}$ thuộc $V$, và cho $\mathbf{p}$ là hình chiếu trực giao của $\mathbf{b}$ lên $W$. Khi đó với mọi $\mathbf{w}$ thuộc $W$,
$$ \lVert \mathbf{b} - \mathbf{w} \rVert^2 = \lVert \mathbf{b} - \mathbf{p} \rVert^2 + \lVert \mathbf{p} - \mathbf{w} \rVert^2 . $$
Do đó $\lVert \mathbf{b} - \mathbf{w} \rVert > \lVert \mathbf{b} - \mathbf{p} \rVert$ với mọi $\mathbf{w} \neq \mathbf{p}$ thuộc $W$: hình chiếu là điểm duy nhất của $W$ gần $\mathbf{b}$ nhất.
:::

::: lean thm:best-approximation
:::

@fig:best-approximation vẽ tam giác vuông trong chứng minh.

::: proof
Viết $\mathbf{b} - \mathbf{w} = (\mathbf{b} - \mathbf{p}) + (\mathbf{p} - \mathbf{w})$. Phần thứ nhất thuộc $W^{\perp}$, còn phần thứ hai thuộc $W$, vì cả $\mathbf{p}$ lẫn $\mathbf{w}$ đều thuộc không gian đó. Vậy hai phần trực giao với nhau, và @prop:orth-pythagoras cho đẳng thức cần chứng minh. Nếu $\mathbf{w} \neq \mathbf{p}$ thì số hạng cuối dương.
:::

::: figure fig:best-approximation {fig=a1-best-approximation width=0.6}
Mọi điểm $\mathbf{w}$ của $W$ khác $\mathbf{p}$ đều xa $\mathbf{b}$ hơn $\mathbf{p}$. Các điểm $\mathbf{b}$, $\mathbf{p}$ và $\mathbf{w}$ tạo thành một tam giác vuông tại $\mathbf{p}$, và $\lVert \mathbf{b} - \mathbf{w} \rVert$ là cạnh huyền của nó.
:::

Định lý đúng trong mọi không gian tích trong, nên nó cũng tìm được hàm số gần nhất. Trong không gian các hàm số liên tục trên $[0, 1]$, hằng số gần $f(x) = x$ nhất là hình chiếu lên các hằng số: hằng số 1 có độ dài 1, nên $\mathbf{p} = \langle x, 1 \rangle \cdot 1 = \tfrac12$. Không có hằng số nào có khoảng chênh bình phương trung bình tới $x$ nhỏ hơn $\tfrac12$. Chương 11 chiếu các hàm số lên các không gian đa thức và các không gian tổng lượng giác.

## Tính một hình chiếu

::: algorithm alg:projection (Chiếu lên một không gian cột)
1. làm cho các cột của $A$ trực chuẩn: $\mathbf{q}_1, \dots, \mathbf{q}_n$ (@sec:gram-schmidt)
2. $\mathbf{p} \leftarrow \mathbf{0}$
3. với $i = 1, \dots, n$:
4. | $c \leftarrow \mathbf{q}_i \cdot \mathbf{b}$
5. | $\mathbf{p} \leftarrow \mathbf{p} + c\,\mathbf{q}_i$
6. trả về $\mathbf{p}$
:::

Hàm Go `Project` của gói `qr` làm theo các bước này. Nó làm cho các cột trực chuẩn bằng hàm `Modified` của @sec:gram-schmidt, rồi cộng các thành phần theo các $\mathbf{q}_i$. Phần kiểm thử của nó chiếu $\mathbf{b} = (2, 2, 3)$ lên mặt phẳng của @ex:orth-project-plane và nhận được $(1, 3, 2)$.

```go file=examples/A1/qr/project.go region=project
p := make([]float64, len(b))
for i := range q[0] {
    qi := Column(q, i)
    c := Dot(qi, b) // the coordinate of the projection along q_i
    for k := range p {
        p[k] += c * qi[k]
    }
}
return p, nil
```

Bạn cũng có thể giải hệ phương trình chuẩn @eq:orth-normal-equations bằng phép khử. Với một ví dụ nhỏ có số liệu chính xác, đó là cách nhanh nhất. Với dấu phẩy động, cách này mất độ chính xác khi các cột của $A$ gần phụ thuộc tuyến tính, và @sec:householder cùng Chương 11 giải thích vì sao.

::: pitfall pit:orth-sum-needs-orthogonal
Tổng các hình chiếu lên các đường thẳng chỉ bằng hình chiếu lên không gian con khi cơ sở trực giao. Với mặt phẳng của @ex:orth-project-plane, hình chiếu của $\mathbf{b} = (2, 2, 3)$ lên các đường thẳng của $\mathbf{a}_1$ và $\mathbf{a}_2$ là $2\mathbf{a}_1 = (2, 2, 0)$ và $\tfrac52\mathbf{a}_2 = (0, \tfrac52, \tfrac52)$. Tổng của chúng $(2, \tfrac92, \tfrac52)$ không phải là $(1, 3, 2)$. Các vectơ $\mathbf{a}_1$ và $\mathbf{a}_2$ không trực giao, vì $\mathbf{a}_1 \cdot \mathbf{a}_2 = 1$.
:::

::: pitfall pit:orth-projection-not-invertible
Một ma trận chiếu $P$ lên một không gian con $W \neq \mathbb{R}^m$ không khả nghịch: mọi vectơ của $W^{\perp}$ đều đi tới $\mathbf{0}$. Công thức $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ không rút gọn được thành $AA^{-1}(A^{\mathsf T})^{-1}A^{\mathsf T} = I$, vì một ma trận $A$ không vuông thì không có nghịch đảo.
:::

::: check chk:projections
1. Chiếu $\mathbf{b} = (1, 2, 3)$ lên đường thẳng đi qua $\mathbf{a} = (1, 1, 1)$, và tìm sai số.
2. Tìm ma trận chiếu lên đường thẳng đi qua $(1, 2)$, và kiểm tra rằng $P^2 = P$.
3. Hình chiếu của $\mathbf{b}$ lên $W$ là gì khi $\mathbf{b}$ thuộc $W^{\perp}$?
:::
