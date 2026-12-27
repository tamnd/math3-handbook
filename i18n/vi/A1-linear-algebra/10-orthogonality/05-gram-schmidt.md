---
title: Quá trình Gram-Schmidt
source: content/A1-linear-algebra/10-orthogonality/05-gram-schmidt.md
source_hash: "eb248d5b"
translator: agent
reviewed_by: ""
---

Các công thức của hai mục trước rất gọn khi cơ sở là trực chuẩn. Nhưng các cơ sở gặp trong thực tế hiếm khi trực chuẩn: các cột của một ma trận, các đơn thức $1, x, x^2$, các nghiệm đặc biệt của một hệ. Mục này biến một cơ sở bất kỳ thành một cơ sở trực chuẩn của cùng không gian đó, mỗi lần một vectơ. Mỗi bước là một phép chiếu: lấy vectơ tiếp theo trừ đi hình chiếu của nó lên bao tuyến tính của các vectơ đã dựng, rồi co giãn phần còn lại về độ dài 1.

## Quá trình trên ba vectơ

Lấy $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (1, 0, 1)$ và $\mathbf{a}_3 = (0, 1, 1)$ trong $\mathbb{R}^3$. @fig:gram-schmidt-steps vẽ ba bước.

Bước 1. Co giãn $\mathbf{a}_1$ về độ dài 1: $\mathbf{q}_1 = \mathbf{a}_1 / \sqrt2 = (1, 1, 0)/\sqrt2$.

Bước 2. Lấy $\mathbf{a}_2$ trừ đi hình chiếu của nó lên đường thẳng của $\mathbf{q}_1$. Vì $\mathbf{a}_2 \cdot \mathbf{q}_1 = 1/\sqrt2$,
$$ \mathbf{v}_2 = \mathbf{a}_2 - (\mathbf{a}_2 \cdot \mathbf{q}_1)\mathbf{q}_1 = (1, 0, 1) - (\tfrac12, \tfrac12, 0) = (\tfrac12, -\tfrac12, 1) . $$
Kiểm tra: $\mathbf{v}_2 \cdot \mathbf{q}_1 = 0$. Khi đó $\lVert \mathbf{v}_2 \rVert = \sqrt{3/2}$ và $\mathbf{q}_2 = \mathbf{v}_2 / \lVert \mathbf{v}_2 \rVert = (1, -1, 2)/\sqrt6$.

Bước 3. Lấy $\mathbf{a}_3$ trừ đi hình chiếu của nó lên mặt phẳng của $\mathbf{q}_1$ và $\mathbf{q}_2$. Vì $\mathbf{a}_3 \cdot \mathbf{q}_1 = 1/\sqrt2$ và $\mathbf{a}_3 \cdot \mathbf{q}_2 = 1/\sqrt6$, hình chiếu là $(\tfrac12, \tfrac12, 0) + \tfrac16(1, -1, 2) = (\tfrac23, \tfrac13, \tfrac13)$, và
$$ \mathbf{v}_3 = (0, 1, 1) - (\tfrac23, \tfrac13, \tfrac13) = (-\tfrac23, \tfrac23, \tfrac23) . $$
Khi đó $\lVert \mathbf{v}_3 \rVert = 2/\sqrt3$ và $\mathbf{q}_3 = (-1, 1, 1)/\sqrt3$. Bạn có thể kiểm tra rằng ba vectơ $\mathbf{q}_i$ là trực chuẩn.

::: figure fig:gram-schmidt-steps {fig=a1-gram-schmidt-steps width=0.95}
Quá trình Gram-Schmidt trên $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (1, 0, 1)$, $\mathbf{a}_3 = (0, 1, 1)$. (a) Vectơ thứ nhất được co giãn về độ dài 1. (b) Vectơ thứ hai bị trừ đi hình chiếu của nó lên đường thẳng của $\mathbf{q}_1$, và phần còn lại trực giao với $\mathbf{q}_1$. (c) Vectơ thứ ba bị trừ đi hình chiếu của nó lên mặt phẳng của $\mathbf{q}_1$ và $\mathbf{q}_2$, và phần còn lại trực giao với mặt phẳng đó.
:::

## Quá trình tổng quát

::: algorithm alg:gram-schmidt (Gram-Schmidt)
1. đầu vào: các vectơ độc lập tuyến tính $\mathbf{a}_1, \dots, \mathbf{a}_n$ của một không gian tích trong
2. với $j = 1, \dots, n$:
3. | $\mathbf{v}_j \leftarrow \mathbf{a}_j$
4. | với $i = 1, \dots, j - 1$:
5. | | $r_{ij} \leftarrow \langle \mathbf{a}_j, \mathbf{q}_i \rangle$
6. | | $\mathbf{v}_j \leftarrow \mathbf{v}_j - r_{ij}\mathbf{q}_i$
7. | $r_{jj} \leftarrow \lVert \mathbf{v}_j \rVert$
8. | $\mathbf{q}_j \leftarrow \mathbf{v}_j / r_{jj}$
9. trả về $\mathbf{q}_1, \dots, \mathbf{q}_n$ và các số $r_{ij}$
:::

Các bước 3 đến 6 tính $\mathbf{v}_j = \mathbf{a}_j - \sum_{i<j} \langle \mathbf{a}_j, \mathbf{q}_i \rangle \mathbf{q}_i$, tức là $\mathbf{a}_j$ trừ đi hình chiếu @eq:orth-projection của nó lên $\operatorname{span}(\mathbf{q}_1, \dots, \mathbf{q}_{j-1})$. Đây là **quá trình Gram-Schmidt**.

::: theorem thm:gram-schmidt (Gram-Schmidt)
Cho $\mathbf{a}_1, \dots, \mathbf{a}_n$ là các vectơ độc lập tuyến tính của một không gian tích trong. Khi đó mỗi $r_{jj}$ của @alg:gram-schmidt đều dương, các vectơ $\mathbf{q}_1, \dots, \mathbf{q}_n$ là trực chuẩn, và
$$ \operatorname{span}(\mathbf{q}_1, \dots, \mathbf{q}_j) = \operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_j) \quad\text{với } j = 1, \dots, n . $$ {#eq:orth-gs-span}
:::

::: proof
Ta quy nạp theo $j$. Giả sử $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ là trực chuẩn và bao tuyến tính $S$ của chúng bằng $\operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_{j-1})$; với $j = 1$, danh sách là rỗng và $S = \{\mathbf{0}\}$.

Vectơ $\mathbf{v}_j$ khác $\mathbf{0}$. Thật vậy, nếu không thì $\mathbf{a}_j = \sum_{i<j} r_{ij}\mathbf{q}_i$ thuộc $S = \operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_{j-1})$, và các vectơ $\mathbf{a}$ phụ thuộc tuyến tính theo @prop:independence-criterion. Vậy $r_{jj} = \lVert \mathbf{v}_j \rVert > 0$, và $\mathbf{q}_j$ là một vectơ đơn vị.

Với $k < j$, trong tổng chỉ còn lại số hạng $i = k$, nên
$$ \langle \mathbf{v}_j, \mathbf{q}_k \rangle = \langle \mathbf{a}_j, \mathbf{q}_k \rangle - \sum_{i<j} \langle \mathbf{a}_j, \mathbf{q}_i \rangle \langle \mathbf{q}_i, \mathbf{q}_k \rangle = \langle \mathbf{a}_j, \mathbf{q}_k \rangle - \langle \mathbf{a}_j, \mathbf{q}_k \rangle = 0 . $$
Vậy $\mathbf{q}_j$ trực giao với $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$, và $\mathbf{q}_1, \dots, \mathbf{q}_j$ là trực chuẩn.

Về các bao tuyến tính: $\mathbf{q}_j = (\mathbf{a}_j - \sum_{i<j} r_{ij}\mathbf{q}_i)/r_{jj}$ là một tổ hợp của $\mathbf{a}_j$ và các vectơ của $S$, nên nó thuộc $\operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_j)$. Ngược lại, $\mathbf{a}_j = r_{1j}\mathbf{q}_1 + \dots + r_{j-1,j}\mathbf{q}_{j-1} + r_{jj}\mathbf{q}_j$ thuộc $\operatorname{span}(\mathbf{q}_1, \dots, \mathbf{q}_j)$. Mỗi bao tuyến tính chứa các vectơ của bao tuyến tính kia, nên hai bao tuyến tính bằng nhau.
:::

::: lean thm:gram-schmidt
:::

Chứng minh cho thấy nhiều hơn phát biểu: quá trình còn phát hiện được sự phụ thuộc tuyến tính. Nếu các vectơ đầu vào phụ thuộc tuyến tính thì có một $\mathbf{v}_j$ bằng $\mathbf{0}$, và chỉ số $j$ nhỏ nhất như vậy ứng với vectơ $\mathbf{a}_j$ đầu tiên nằm trong bao tuyến tính của các vectơ đứng trước nó.

::: corollary cor:orth-basis-exists (Cơ sở trực chuẩn tồn tại)
Mọi không gian tích trong hữu hạn chiều $V$ đều có một cơ sở trực chuẩn. Mọi danh sách trực chuẩn của $V$ đều bổ sung được thành một cơ sở trực chuẩn của $V$.
:::

::: proof
Áp dụng quá trình cho một cơ sở của $V$. Theo @thm:gram-schmidt, kết quả là một danh sách trực chuẩn có cùng bao tuyến tính $V$, nên nó là một cơ sở trực chuẩn. Với khẳng định thứ hai, cho $\mathbf{q}_1, \dots, \mathbf{q}_k$ là trực chuẩn. Theo @thm:orthogonal-independent, danh sách này độc lập tuyến tính, và theo @thm:basis-exists, nó bổ sung được thành một cơ sở $\mathbf{q}_1, \dots, \mathbf{q}_k, \mathbf{a}_{k+1}, \dots, \mathbf{a}_n$ của $V$. Áp dụng quá trình. Với $j \le k$, vectơ $\mathbf{q}_j$ trực giao với các vectơ đứng trước nó, nên $\mathbf{v}_j = \mathbf{q}_j$ và quá trình giữ nguyên nó. Kết quả là một cơ sở trực chuẩn bắt đầu bằng $\mathbf{q}_1, \dots, \mathbf{q}_k$.
:::

::: lean cor:orth-basis-exists
:::

Giờ đây @thm:complement mở rộng được từ $\mathbb{R}^n$ sang mọi không gian tích trong hữu hạn chiều.

::: corollary cor:orth-complement-any (Phần bù trong một không gian hữu hạn chiều bất kỳ)
Cho $W$ là một không gian con của không gian tích trong hữu hạn chiều $V$. Khi đó mỗi $\mathbf{b}$ thuộc $V$ có một hình chiếu trực giao lên $W$, và
$$ V = W \oplus W^{\perp}, \qquad \dim W + \dim W^{\perp} = \dim V, \qquad (W^{\perp})^{\perp} = W . $$
:::

::: proof
Theo @prop:subspace-dimension, không gian con $W$ hữu hạn chiều, và tích trong của $V$ là một tích trong trên $W$. Theo @cor:orth-basis-exists, $W$ có một cơ sở trực chuẩn, và @prop:orth-projection-formula cho hình chiếu $\mathbf{p}$ của mỗi $\mathbf{b}$. Khi đó $\mathbf{b} = \mathbf{p} + (\mathbf{b} - \mathbf{p})$ với $\mathbf{p}$ thuộc $W$ và $\mathbf{b} - \mathbf{p}$ thuộc $W^{\perp}$, nên $W + W^{\perp} = V$. Tổng này là tổng trực tiếp theo @thm:direct-sum-criterion, vì $W \cap W^{\perp} = \{\mathbf{0}\}$, và @thm:dimension-of-sum cho $\dim W + \dim W^{\perp} = \dim V$. Khẳng định cuối suy ra từ khẳng định thứ hai như trong chứng minh của @thm:complement.
:::

::: lean cor:orth-complement-any
:::

## Phân tích $A = QR$

Cho các vectơ $\mathbf{a}_j$ là các cột của một ma trận $A$ cỡ $m \times n$, với tích vô hướng. Dòng cuối của chứng minh @thm:gram-schmidt nói rằng cột $j$ của $A$ là một tổ hợp của $j$ cột đầu $\mathbf{q}_i$:
$$ \mathbf{a}_j = r_{1j}\mathbf{q}_1 + r_{2j}\mathbf{q}_2 + \dots + r_{jj}\mathbf{q}_j . $$
Dưới dạng ma trận, đây là $A = QR$, trong đó $Q$ có các cột $\mathbf{q}_j$, còn cột $j$ của $R$ chứa các hệ số $r_{1j}, \dots, r_{jj}$ rồi đến các số 0, như @fig:qr-columns cho thấy.

::: definition def:qr-factorization (Phân tích QR)
Một **phân tích QR** của ma trận $A$ cỡ $m \times n$ là một tích $A = QR$, trong đó ma trận $Q$ cỡ $m \times n$ có các cột trực chuẩn và ma trận $R$ cỡ $n \times n$ là tam giác trên.
:::

::: lean def:qr-factorization
:::

::: figure fig:qr-columns {fig=a1-qr-columns width=0.8}
Hình dạng các ma trận trong $A = QR$ cho một ma trận cỡ $5 \times 3$. Cột 2 của $A$ là $r_{12}\mathbf{q}_1 + r_{22}\mathbf{q}_2$: nó chỉ dùng hai cột đầu của $Q$, vì các phần tử của $R$ nằm dưới đường chéo bằng 0.
:::

::: theorem thm:qr (Phân tích QR)
Cho $A$ là một ma trận cỡ $m \times n$ có các cột độc lập tuyến tính. Khi đó có đúng một phân tích $A = QR$ trong đó $Q$ là ma trận cỡ $m \times n$ có các cột trực chuẩn và $R$ là ma trận tam giác trên cỡ $n \times n$ có các phần tử đường chéo dương. Quá trình Gram-Schmidt trên các cột của $A$ cho phân tích này.
:::

::: proof
@thm:gram-schmidt cho $Q$ có các cột trực chuẩn và các số $r_{ij}$ với $i \le j$, trong đó $r_{jj} > 0$, và đẳng thức ở trên cho $A = QR$.

Về tính duy nhất, cho $A = QR$ là một phân tích như vậy, với các cột $\mathbf{q}_j$ của $Q$. Ta chứng minh bằng quy nạp theo $j$ rằng cột $j$ của $Q$ và của $R$ trùng với các cột do quá trình tạo ra. Cột $j$ của $A = QR$ nói rằng $\mathbf{a}_j = \sum_{i \le j} r_{ij}\mathbf{q}_i$. Giả sử $\mathbf{q}_1, \dots, \mathbf{q}_{j-1}$ là các vectơ của quá trình. Tích vô hướng với $\mathbf{q}_i$, $i < j$, cho $r_{ij} = \mathbf{a}_j \cdot \mathbf{q}_i$, chính là số ở bước 5. Khi đó $r_{jj}\mathbf{q}_j = \mathbf{a}_j - \sum_{i<j} r_{ij}\mathbf{q}_i = \mathbf{v}_j$. Một vectơ đơn vị $\mathbf{q}_j$ và một số $r_{jj} > 0$ với $r_{jj}\mathbf{q}_j = \mathbf{v}_j$ buộc phải là $r_{jj} = \lVert \mathbf{v}_j \rVert$ và $\mathbf{q}_j = \mathbf{v}_j / \lVert \mathbf{v}_j \rVert$.
:::

::: lean thm:qr
:::

::: example ex:orth-qr (Phân tích QR của ví dụ)
Với các cột $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, 1)$, các số của ba bước ở trên cho
$$ \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix} = \begin{bmatrix} 1/\sqrt2 & 1/\sqrt6 & -1/\sqrt3 \\ 1/\sqrt2 & -1/\sqrt6 & 1/\sqrt3 \\ 0 & 2/\sqrt6 & 1/\sqrt3 \end{bmatrix} \begin{bmatrix} \sqrt2 & 1/\sqrt2 & 1/\sqrt2 \\ 0 & \sqrt{3/2} & 1/\sqrt6 \\ 0 & 0 & 2/\sqrt3 \end{bmatrix} . $$
Kiểm tra cột 2: $\tfrac{1}{\sqrt2}\mathbf{q}_1 + \sqrt{\tfrac32}\,\mathbf{q}_2 = (\tfrac12, \tfrac12, 0) + (\tfrac12, -\tfrac12, 1) = (1, 0, 1)$. Vì $Q^{\mathsf T}Q = I$, khi đã biết $Q$, bạn cũng có thể tính $R$ bằng $R = Q^{\mathsf T}A$.
:::

Phân tích này cho hình chiếu lên $C(A)$ dưới một dạng không cần nghịch đảo. Theo @eq:orth-gs-span, các cột của $Q$ sinh ra $C(A)$, nên ma trận chiếu là $QQ^{\mathsf T}$. Còn hệ phương trình chuẩn @eq:orth-normal-equations trở thành $R^{\mathsf T}Q^{\mathsf T}QR\hat{\mathbf{x}} = R^{\mathsf T}Q^{\mathsf T}\mathbf{b}$, tức là $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$, một hệ tam giác giải được bằng thế ngược. Chương 11 dùng điều này.

## Gram-Schmidt bằng Go

Hàm Go `Classical` của gói `qr` thực hiện @alg:gram-schmidt trên các cột của một ma trận. Nó lưu các vectơ $\mathbf{q}_j$ làm các cột của `q` và các số $r_{ij}$ trong `r`, và trả về lỗi `ErrDependent` khi có một $\mathbf{v}_j$ đúng bằng $\mathbf{0}$.

```go file=examples/A1/qr/gramschmidt.go region=classical
for j := 0; j < n; j++ {
    aj := Column(a, j)
    v := Column(a, j)
    for i := 0; i < j; i++ {
        qi := Column(q, i)
        r[i][j] = Dot(qi, aj) // the coordinate of a_j along q_i
        for k := range v {
            v[k] -= r[i][j] * qi[k]
        }
    }
    r[j][j] = Norm(v) // what is left of a_j is orthogonal to q_1, ..., q_{j-1}
    if r[j][j] == 0 {
        return nil, nil, ErrDependent
    }
    for k := range v {
        q[k][j] = v[k] / r[j][j]
    }
}
```

Có một cách thứ hai để tính cùng các số đó. Ở bước 5, lấy tích trong của $\mathbf{q}_i$ với vectơ $\mathbf{v}_j$ như nó đang có tại thời điểm đó, thay vì với $\mathbf{a}_j$. Tại thời điểm đó $\mathbf{v}_j = \mathbf{a}_j - \sum_{l<i} r_{lj}\mathbf{q}_l$, và mỗi $\mathbf{q}_l$ với $l < i$ trực giao với $\mathbf{q}_i$, nên $\langle \mathbf{v}_j, \mathbf{q}_i \rangle = \langle \mathbf{a}_j, \mathbf{q}_i \rangle$. Trong số học chính xác, hai cách cho cùng $Q$ và $R$. Cách thứ hai là quá trình [Gram-Schmidt cải biên]{.idx}, và hàm `Modified` chỉ thay đổi vòng lặp bên trong:

```go file=examples/A1/qr/gramschmidt.go region=modified
r[i][j] = Dot(qi, v) // v, not a_j: the part along q_1, ..., q_{i-1} is gone
for k := range v {
    v[k] -= r[i][j] * qi[k]
}
```

Với dấu phẩy động, hai cách cho kết quả khác nhau. Mỗi vectơ $\mathbf{q}_i$ tính được chỉ trực giao với các vectơ khác sai khác một sai số làm tròn. Cách cổ điển lấy tọa độ của $\mathbf{a}_j$ đối với tất cả các vectơ này cùng một lúc, nên sai số về tính trực giao của chúng chuyển nguyên vẹn vào $\mathbf{v}_j$. Cách cải biên trừ từng phần khỏi vectơ còn lại, nên nó trừ lại cả phần mà một sai số trước đó đã đưa vào. @fig:loss-of-orthogonality trong @sec:householder đo sự khác biệt này.

::: pitfall pit:orth-gs-order
Kết quả phụ thuộc vào thứ tự các vectơ. Vectơ thứ nhất $\mathbf{q}_1$ luôn là $\mathbf{a}_1 / \lVert \mathbf{a}_1 \rVert$, và quá trình không bao giờ thay đổi hướng của vectơ đầu tiên. Với $(1, 0, 1)$, $(1, 1, 0)$, $(0, 1, 1)$, vectơ $\mathbf{q}_1$ là $(1, 0, 1)/\sqrt2$, không phải là một trong các $\mathbf{q}_i$ ở trên. Danh sách chỉ xác định các bao tuyến tính @eq:orth-gs-span.
:::

::: pitfall pit:orth-gs-normalize
Ở bước 5, các vectơ $\mathbf{q}_i$ phải có độ dài 1. Nếu bạn bỏ qua bước co giãn 8 và chiếu lên các vectơ $\mathbf{v}_i$ thì bạn phải chia cho $\langle \mathbf{v}_i, \mathbf{v}_i \rangle$, như trong @prop:orth-coordinates. Nếu không chia, kết quả không trực giao.
:::

::: check chk:gram-schmidt
1. Áp dụng quá trình cho $(3, 4)$ và $(1, 0)$ trong $\mathbb{R}^2$.
2. Áp dụng quá trình cho $1$ và $x$ với $\langle f, g \rangle = \int_0^1 f g \, dx$.
3. Các cột của $A$ đã trực chuẩn. Tìm $Q$ và $R$ trong $A = QR$.
:::
