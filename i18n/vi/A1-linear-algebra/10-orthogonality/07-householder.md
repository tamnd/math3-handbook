---
title: Phép phản xạ Householder
source: content/A1-linear-algebra/10-orthogonality/07-householder.md
source_hash: "990ff523"
translator: agent
reviewed_by: ""
---

Gram-Schmidt dựng $Q$ từng cột một từ các cột của $A$, và $R$ xuất hiện như một sản phẩm phụ. Có một cách thứ hai để đi đến $A = QR$, theo chiều ngược lại. Nhân $A$ về bên trái với các ma trận trực giao, được chọn để khử các phần tử dưới đường chéo, mỗi lần một cột, như phép khử làm bằng các phép biến đổi hàng. Kết quả là một ma trận tam giác, và đó là $R$. Mỗi thừa số là một phép phản xạ qua một tấm gương, và các phép phản xạ cho một ma trận $Q$ có các cột trực chuẩn tới chữ số cuối cùng của máy, dù các cột của $A$ gần phụ thuộc tuyến tính đến đâu.

## Phép phản xạ

::: definition def:householder-reflection (Phép phản xạ Householder)
Cho $\mathbf{v}$ là một vectơ khác không của $\mathbb{R}^m$. **Phép phản xạ Householder** với pháp tuyến $\mathbf{v}$ là ma trận cỡ $m \times m$
$$ H = I - \frac{2\,\mathbf{v}\mathbf{v}^{\mathsf T}}{\mathbf{v}^{\mathsf T}\mathbf{v}} . $$ {#eq:orth-householder}
:::

::: lean def:householder-reflection
:::

Theo @eq:orth-line-matrix, ma trận $\mathbf{v}\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$ là phép chiếu lên đường thẳng của $\mathbf{v}$. Vậy $H\mathbf{x}$ bằng $\mathbf{x}$ trừ đi hai lần thành phần của nó theo $\mathbf{v}$: phần nằm trong mặt phẳng $\mathbf{v}^{\perp}$ được giữ nguyên, còn phần theo $\mathbf{v}$ bị lật ngược. Đây là phép đối xứng qua tấm gương $\mathbf{v}^{\perp}$, như @ex:orth-symmetric-reflection đã thấy với một vectơ $\mathbf{v}$ cụ thể trong $\mathbb{R}^3$. Chỉ hướng của $\mathbf{v}$ là quan trọng: $c\mathbf{v}$ cho cùng một $H$ với mọi $c \neq 0$.

::: proposition prop:orth-householder (Các tính chất của một phép phản xạ)
Cho $H$ là phép phản xạ Householder với pháp tuyến $\mathbf{v}$. Khi đó $H^{\mathsf T} = H$, $H^{\mathsf T}H = H^2 = I$, $H\mathbf{v} = -\mathbf{v}$, và $H\mathbf{w} = \mathbf{w}$ với mọi $\mathbf{w}$ trực giao với $\mathbf{v}$. Nói riêng, $H$ là ma trận trực giao.
:::

::: proof
Đặt $P = \mathbf{v}\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$, khi đó $H = I - 2P$. Như mọi ma trận chiếu (@prop:orth-projection-matrix), $P^{\mathsf T} = P$ và $P^2 = P$. Do đó $H^{\mathsf T} = H$, và $H^2 = I - 4P + 4P^2 = I$. Tiếp theo, $P\mathbf{v} = \mathbf{v}(\mathbf{v}^{\mathsf T}\mathbf{v})/(\mathbf{v}^{\mathsf T}\mathbf{v}) = \mathbf{v}$, nên $H\mathbf{v} = \mathbf{v} - 2\mathbf{v} = -\mathbf{v}$. Nếu $\mathbf{v}^{\mathsf T}\mathbf{w} = 0$ thì $P\mathbf{w} = \mathbf{0}$ và $H\mathbf{w} = \mathbf{w}$.
:::

::: lean prop:orth-householder
:::

Một phép phản xạ có thể đưa một vectơ tới bất kỳ vectơ nào khác có cùng độ dài. Tấm gương là mặt phẳng nằm chính giữa hai vectơ đó.

::: proposition prop:orth-householder-target (Phép phản xạ tới một vectơ cho trước)
Cho $\mathbf{x} \neq \mathbf{y}$ là các vectơ của $\mathbb{R}^m$ với $\lVert \mathbf{x} \rVert = \lVert \mathbf{y} \rVert$, và cho $H$ là phép phản xạ Householder với pháp tuyến $\mathbf{v} = \mathbf{x} - \mathbf{y}$. Khi đó $H\mathbf{x} = \mathbf{y}$.
:::

::: proof
Vì $\lVert \mathbf{x} \rVert^2 = \lVert \mathbf{y} \rVert^2$,
$$ \mathbf{v}^{\mathsf T}\mathbf{v} = \lVert \mathbf{x} \rVert^2 - 2\,\mathbf{x}^{\mathsf T}\mathbf{y} + \lVert \mathbf{y} \rVert^2 = 2(\lVert \mathbf{x} \rVert^2 - \mathbf{y}^{\mathsf T}\mathbf{x}) = 2\,\mathbf{v}^{\mathsf T}\mathbf{x} . $$
Vậy $H\mathbf{x} = \mathbf{x} - \mathbf{v}\,(2\mathbf{v}^{\mathsf T}\mathbf{x})/(\mathbf{v}^{\mathsf T}\mathbf{v}) = \mathbf{x} - \mathbf{v} = \mathbf{y}$.
:::

::: lean prop:orth-householder-target
:::

Để khử một cột bên dưới phần tử đầu tiên của nó, lấy $\mathbf{y} = \alpha\mathbf{e}_1$ với $\alpha = \pm\lVert \mathbf{x} \rVert$. Cả hai dấu đều dùng được.

::: example ex:orth-reflect-34 (Hai tấm gương cho một vectơ)
Cho $\mathbf{x} = (3, 4)$, khi đó $\lVert \mathbf{x} \rVert = 5$. Với $\mathbf{y} = (5, 0)$, pháp tuyến là $\mathbf{v} = (-2, 4)$, $\mathbf{v}^{\mathsf T}\mathbf{v} = 20$, và
$$ H = I - \frac{2}{20}\begin{bmatrix} 4 & -8 \\ -8 & 16 \end{bmatrix} = \begin{bmatrix} 0.6 & 0.8 \\ 0.8 & -0.6 \end{bmatrix}, \qquad H\mathbf{x} = \begin{bmatrix} 1.8 + 3.2 \\ 2.4 - 2.4 \end{bmatrix} = \begin{bmatrix} 5 \\ 0 \end{bmatrix} . $$
Với $\mathbf{y} = (-5, 0)$, pháp tuyến là $\mathbf{v} = (8, 4)$, $\mathbf{v}^{\mathsf T}\mathbf{v} = 80$, và
$$ H = I - \frac{2}{80}\begin{bmatrix} 64 & 32 \\ 32 & 16 \end{bmatrix} = \begin{bmatrix} -0.6 & -0.8 \\ -0.8 & 0.6 \end{bmatrix}, \qquad H\mathbf{x} = \begin{bmatrix} -5 \\ 0 \end{bmatrix} . $$
@fig:householder-mirror vẽ hai tấm gương.
:::

::: figure fig:householder-mirror {fig=a1-householder-mirror width=0.95}
Hai phép phản xạ đưa $\mathbf{x} = (3, 4)$ về trục thứ nhất. (a) Tấm gương trực giao với $\mathbf{v} = (-2, 4)$ đưa $\mathbf{x}$ tới $(5, 0)$. (b) Tấm gương trực giao với $\mathbf{v} = (8, 4)$ đưa $\mathbf{x}$ tới $(-5, 0)$. Cung tròn bán kính 5 cho thấy độ dài không đổi.
:::

Trong số học chính xác, hai cách chọn tốt như nhau. Với dấu phẩy động, một trong hai tốt hơn hẳn. Thành phần đầu tiên của $\mathbf{v} = \mathbf{x} - \alpha\mathbf{e}_1$ là $x_1 - \alpha$. Nếu $\alpha$ cùng dấu với $x_1$ và $\mathbf{x}$ gần như cùng hướng với $\mathbf{e}_1$ thì $x_1$ và $\alpha$ gần bằng nhau, và hiệu của chúng mất phần lớn chữ số do triệt tiêu. Nếu $\alpha$ trái dấu với $x_1$ thì hiệu đó là tổng của hai số cùng dấu, và không mất gì cả. Vì vậy ta lấy $\alpha = -\operatorname{sign}(x_1)\lVert \mathbf{x} \rVert$. Hàm Go `Reflector` chọn như vậy.

```go file=examples/A1/qr/householder.go region=reflector
alpha = Norm(x)
if x[0] > 0 {
    alpha = -alpha // alpha has the sign opposite to x_1
}
v = append([]float64(nil), x...)
v[0] -= alpha // v = x - alpha e_1, the normal of the mirror
return v, alpha
```

Với $\mathbf{x} = (3, 4)$, hàm trả về $\mathbf{v} = (8, 4)$ và $\alpha = -5$, tấm gương thứ hai của @fig:householder-mirror.

::: pitfall pit:orth-householder-sign
Lấy $\mathbf{x} = (1, 10^{-9})$ và chọn dấu đưa nó tới $+\lVert \mathbf{x} \rVert\mathbf{e}_1$. Với độ chính xác kép, $\lVert \mathbf{x} \rVert = \sqrt{1 + 10^{-18}}$ được làm tròn thành 1, nên thành phần đầu tiên tính được của $\mathbf{v}$ là $1 - 1 = 0$, trong khi giá trị đúng xấp xỉ $-5 \cdot 10^{-19}$. Vectơ tính được $\mathbf{v} = (0, 10^{-9})$ hướng theo $\mathbf{e}_2$, và phép phản xạ của nó đưa $\mathbf{x}$ tới $(1, -10^{-9})$, chứ không phải $(1, 0)$: thành phần lẽ ra bằng 0 lại bằng $10^{-9}$, gấp mười triệu lần sai số làm tròn của máy. Với dấu kia, $\mathbf{v} = (2, 10^{-9})$, và kết quả đúng tới chữ số cuối cùng.
:::

## Phân tích QR bằng phép phản xạ

Cho $A$ có cỡ $m \times n$ với $m \ge n$. Phép phản xạ thứ nhất $H_1$ đưa cột đầu tiên của $A$ tới $\alpha_1\mathbf{e}_1$, nên $H_1A$ có các số 0 bên dưới phần tử đầu tiên của cột đó. Phép phản xạ thứ hai chỉ tác động lên các phần tử $2, \dots, m$: pháp tuyến của nó có số 0 ở vị trí 1, nên nó giữ nguyên hàng 1 và giữ nguyên các số 0 của cột 1. Nó khử cột 2 bên dưới đường chéo. Sau $n$ bước (hoặc $n - 1$ bước, nếu $m = n$), ma trận $R = H_n \cdots H_2H_1A$ là tam giác trên. Mỗi $H_k$ trực giao và bằng nghịch đảo của chính nó, nên
$$ A = H_1H_2 \cdots H_n R = QR, \qquad Q = H_1H_2 \cdots H_n . $$ {#eq:orth-householder-qr}
Ở đây $Q$ là một ma trận trực giao cỡ $m \times m$ theo @prop:orth-matrix-group, và $R$ có cỡ $m \times n$ với các số 0 bên dưới đường chéo. $n$ cột đầu của $Q$ và $n$ hàng đầu của $R$ cho một phân tích như trong @def:qr-factorization.

::: algorithm alg:householder-qr (Phân tích QR bằng Householder)
1. $R \leftarrow A$, $Q \leftarrow I_m$
2. với $k = 1, \dots, \min(n, m - 1)$:
3. | $\mathbf{x} \leftarrow$ các phần tử $k, \dots, m$ của cột $k$ của $R$
4. | $\alpha \leftarrow -\operatorname{sign}(x_1)\lVert \mathbf{x} \rVert$, $\mathbf{v} \leftarrow \mathbf{x} - \alpha\mathbf{e}_1$
5. | với mỗi cột $j = k, \dots, n$ của $R$: thay các phần tử $k, \dots, m$ của nó, gọi là $\mathbf{r}$, bằng $\mathbf{r} - 2\mathbf{v}(\mathbf{v}^{\mathsf T}\mathbf{r})/\mathbf{v}^{\mathsf T}\mathbf{v}$
6. | với mỗi hàng của $Q$: thay các phần tử $k, \dots, m$ của nó, gọi là $\mathbf{s}^{\mathsf T}$, bằng $\mathbf{s}^{\mathsf T} - 2(\mathbf{s}^{\mathsf T}\mathbf{v})\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$
7. trả về $Q$ và $R$
:::

Bước 5 áp dụng $H_k$ cho $R$ và bước 6 nhân $Q$ với $H_k$ về bên phải, cả hai đều không cần lập ma trận $H_k$. Hàm Go `Householder` làm theo các bước này; Go đếm từ 0, nên vòng lặp chạy khi `k < n` và `k < m-1`.

```go file=examples/A1/qr/householder.go region=factor
for k := 0; k < n && k < m-1; k++ {
    v, _ := Reflector(Column(r, k)[k:]) // the part of column k on and below the diagonal
    vv := Dot(v, v)
    if vv == 0 {
        continue // that part is already zero
    }
    for j := k; j < n; j++ { // r <- H r, one column at a time
        s := 0.0
        for i := k; i < m; i++ {
            s += v[i-k] * r[i][j]
        }
        for i := k; i < m; i++ {
            r[i][j] -= 2 * s / vv * v[i-k]
        }
    }
    for i := 0; i < m; i++ { // q <- q H, one row at a time
        s := 0.0
        for l := k; l < m; l++ {
            s += q[i][l] * v[l-k]
        }
        for l := k; l < m; l++ {
            q[i][l] -= 2 * s / vv * v[l-k]
        }
    }
}
```

::: example ex:orth-householder-qr (Phân tích QR bằng Householder của một ma trận $2 \times 2$)
Cho $A = \begin{bmatrix} 3 & 1 \\ 4 & 3 \end{bmatrix}$. Cột 1 là $(3, 4)$, nên $\alpha = -5$ và $\mathbf{v} = (8, 4)$, và $H_1$ là ma trận thứ hai của @ex:orth-reflect-34. Khi đó $H_1(3, 4) = (-5, 0)$ và $H_1(1, 3) = (-0.6 - 2.4, -0.8 + 1.8) = (-3, 1)$:
$$ R = H_1A = \begin{bmatrix} -5 & -3 \\ 0 & 1 \end{bmatrix}, \qquad Q = H_1 = \begin{bmatrix} -0.6 & -0.8 \\ -0.8 & 0.6 \end{bmatrix} . $$
Đây là các số mà phần kiểm thử của `Householder` kiểm tra. Đường chéo của $R$ có phần tử $-5 < 0$. Đổi dấu hàng 1 của $R$ và cột 1 của $Q$; tích không đổi, vì ta đã chèn $D^2 = I$ với $D = \operatorname{diag}(-1, 1)$. Kết quả là $R = \begin{bmatrix} 5 & 3 \\ 0 & 1 \end{bmatrix}$ và $Q = \begin{bmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{bmatrix}$. Theo @thm:qr, đây phải là kết quả của Gram-Schmidt, và quả đúng như vậy: $\mathbf{q}_1 = (3, 4)/5$, $r_{12} = (1, 3) \cdot \mathbf{q}_1 = 3$, $\mathbf{v}_2 = (1, 3) - 3\mathbf{q}_1 = (-0.8, 0.6)$, $r_{22} = 1$.
:::

## Chi phí và độ chính xác

Ở giai đoạn $k$, bước 5 làm việc trên một khối gồm $m - k + 1$ hàng và $n - k + 1$ cột, với khoảng 4 phép tính cho mỗi phần tử. Tổng theo $k$ là khoảng $2mn^2 - \tfrac23 n^3$ phép tính để tính $R$, hay $\tfrac43 n^3$ với một ma trận vuông [@trefethenbau1997, Lecture 10]. Gram-Schmidt cần khoảng $2mn^2$. Vậy với một ma trận vuông, Householder rẻ hơn, còn với một ma trận cao thì hai cách tốn khoảng như nhau. Bước 6 là công việc thêm, và các chương trình chỉ cần $Q^{\mathsf T}\mathbf{b}$ thì bỏ qua nó: chúng giữ lại các vectơ $\mathbf{v}$ và áp dụng lần lượt từng phép phản xạ cho $\mathbf{b}$.

Khác biệt về độ chính xác thì lớn. @fig:loss-of-orthogonality đo nó trên các ma trận Hilbert của @sec:cost, có các cột gần phụ thuộc tuyến tính. Với mỗi phương pháp, ta tính $\lVert Q^{\mathsf T}Q - I \rVert$, căn bậc hai của tổng bình phương các phần tử, bằng 0 khi các cột trực chuẩn chính xác. Phép kiểm thử Go `TestLossOfOrthogonality` làm như vậy với cấp 10 và nhận được khoảng $3.5$ cho Gram-Schmidt cổ điển, $2.6 \cdot 10^{-4}$ cho Gram-Schmidt cải biên và $2.5 \cdot 10^{-15}$ cho Householder.

::: figure fig:loss-of-orthogonality {fig=a1-loss-of-orthogonality width=0.75}
Độ mất trực giao $\lVert Q^{\mathsf T}Q - I \rVert$ của ma trận $Q$ tính được cho ma trận Hilbert cấp $n$, trên thang lũy thừa của 10. Gram-Schmidt cổ điển mất hết tính trực giao khi $n = 7$, Gram-Schmidt cải biên giữ được vài chữ số, còn Householder giữ được mọi chữ số với mọi $n$.
:::

Mỗi bước Householder nhân với một ma trận trực giao sai khác một sai số làm tròn, và tích của các ma trận trực giao vẫn trực giao, nên ma trận $Q$ tính được trực giao tới các chữ số cuối, dù $A$ là gì [@higham2002, Chapter 19]. Khi các cột của $A$ gần phụ thuộc tuyến tính, các cột do Gram-Schmidt tạo ra là hiệu của những vectơ gần bằng nhau, và sai số làm tròn trong chúng không nhỏ so với phần còn lại. Gram-Schmidt cải biên mất tính trực giao tỉ lệ với mức độ gần phụ thuộc của các cột; Gram-Schmidt cổ điển có thể mất tính trực giao tỉ lệ với bình phương của mức độ đó. Chương 11 đo mức độ “gần phụ thuộc” bằng một con số, số điều kiện, và cho thấy cùng sự phân biệt đó giữa hệ phương trình chuẩn và phân tích QR.

Cách thứ ba để đi đến $R$ dùng phép quay thay cho phép phản xạ. Một phép quay trong mặt phẳng của hai tọa độ, gọi là phép quay Givens, khử mỗi lần một phần tử. Với ma trận đầy, cách này tốn hơn, nhưng nó là phương pháp được ưa chuộng khi $A$ có ít phần tử khác không bên dưới đường chéo.

::: pitfall pit:orth-householder-form-h
Đừng bao giờ lập $H$ thành một ma trận cỡ $m \times m$. Tích $H\mathbf{r} = \mathbf{r} - 2\mathbf{v}(\mathbf{v}^{\mathsf T}\mathbf{r})/(\mathbf{v}^{\mathsf T}\mathbf{v})$ cần khoảng $4m$ phép tính, trong khi lập $H$ rồi nhân với nó cần $m^2$ ô nhớ và $2m^2$ phép tính cho mỗi cột.
:::

::: check chk:householder
1. Tìm phép phản xạ Householder đưa $(0, 1)$ tới $(1, 0)$, và mô tả tấm gương của nó.
2. `Reflector` trả về vectơ $\mathbf{v}$ nào với $\mathbf{x} = (-3, 4)$, và phép phản xạ đưa $\mathbf{x}$ tới đâu?
3. Vì sao phép phản xạ thứ hai trong quá trình QR giữ nguyên các số 0 mà phép phản xạ thứ nhất đã tạo ra ở cột 1?
:::
