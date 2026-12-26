---
title: Giả nghịch đảo
source: content/A1-linear-algebra/13-svd/05-pseudoinverse.md
source_hash: "2442beaf"
translator: agent
reviewed_by: ""
---

Một ma trận không vuông, hoặc vuông nhưng suy biến, không có ma trận nghịch đảo. Tuy vậy, công thức @eq:svd-inverse vẫn có nghĩa nếu ta chỉ nghịch đảo các giá trị kỳ dị dương. Kết quả là vật thay thế tốt nhất cho ma trận nghịch đảo, và nó giải được mọi loại bài toán bình phương tối thiểu.

::: definition def:pseudoinverse (Giả nghịch đảo)
Cho $A = U\Sigma V^{\mathsf T}$ là một phân tích giá trị kỳ dị của ma trận $A$ cỡ $m \times n$ có hạng $r$. **Giả nghịch đảo** của $A$ là ma trận cỡ $n \times m$
$$ A^{+} = V\Sigma^{+}U^{\mathsf T} = \frac{1}{\sigma_1}\mathbf{v}_1\mathbf{u}_1^{\mathsf T} + \dots + \frac{1}{\sigma_r}\mathbf{v}_r\mathbf{u}_r^{\mathsf T} , $$ {#eq:pinv}
trong đó $\Sigma^{+}$ là ma trận cỡ $n \times m$ có $1/\sigma_1, \dots, 1/\sigma_r$ trên đường chéo và các số không ở mọi chỗ khác.
:::

::: lean def:pseudoinverse
:::

Giả nghịch đảo hoàn lại tác động của $A$ ở những chỗ có thể. Nó đưa $\mathbf{u}_i$ trở về $\mathbf{v}_i/\sigma_i$ với $i \le r$, và biến không gian null trái thành không. Vậy $A^{+}A\mathbf{v}_i = \mathbf{v}_i$ với $i \le r$ và $A^{+}A\mathbf{v}_i = \mathbf{0}$ với $i > r$. Nói cách khác, $A^{+}A$ là phép chiếu trực giao lên không gian hàng, và tương tự, $AA^{+}$ là phép chiếu trực giao lên không gian cột. Trên không gian hàng và không gian cột, $A$ và $A^{+}$ là nghịch đảo của nhau.

Định nghĩa có vẻ phụ thuộc vào cách chọn $U$ và $V$, vốn không duy nhất. Thật ra không phải vậy: @thm:pseudoinverse mô tả $A^{+}\mathbf{b}$ mà không cần đến phân tích, nên mọi cách chọn đều cho cùng một ma trận.

::: theorem thm:pseudoinverse (Giả nghịch đảo giải bài toán bình phương tối thiểu)
Với mỗi $\mathbf{b}$ thuộc $\mathbb{R}^m$, vectơ $\mathbf{x}^{+} = A^{+}\mathbf{b}$ làm cực tiểu $\lVert A\mathbf{x} - \mathbf{b} \rVert$. Trong mọi vectơ làm cực tiểu đại lượng này, $\mathbf{x}^{+}$ là vectơ duy nhất có độ dài nhỏ nhất, và là vectơ duy nhất nằm trong không gian hàng của $A$.
:::

::: proof
Đặt $\mathbf{y} = V^{\mathsf T}\mathbf{x}$ và $\mathbf{c} = U^{\mathsf T}\mathbf{b}$. Các ma trận trực giao giữ nguyên độ dài, nên
$$ \lVert A\mathbf{x} - \mathbf{b} \rVert^2 = \lVert U^{\mathsf T}(U\Sigma V^{\mathsf T}\mathbf{x} - \mathbf{b}) \rVert^2 = \lVert \Sigma\mathbf{y} - \mathbf{c} \rVert^2 = \sum_{i=1}^{r} (\sigma_iy_i - c_i)^2 + \sum_{i=r+1}^{m} c_i^2 . $$
Tổng cuối không phụ thuộc vào $\mathbf{y}$. Tổng đầu bằng không khi và chỉ khi $y_i = c_i/\sigma_i$ với $i \le r$, còn $y_{r+1}, \dots, y_n$ tùy ý. Vậy các vectơ làm cực tiểu là các vectơ $\mathbf{x} = V\mathbf{y}$ với $y_1, \dots, y_r$ như trên và các thành phần còn lại tùy ý. Vì $\lVert \mathbf{x} \rVert = \lVert \mathbf{y} \rVert$, vectơ ngắn nhất có $y_{r+1} = \dots = y_n = 0$. Vectơ đó là $\mathbf{x} = \sum_{i \le r} (c_i/\sigma_i)\mathbf{v}_i = \sum_{i \le r} \mathbf{v}_i(\mathbf{u}_i^{\mathsf T}\mathbf{b})/\sigma_i = A^{+}\mathbf{b}$. Nó là vectơ làm cực tiểu duy nhất nằm trong bao tuyến tính của $\mathbf{v}_1, \dots, \mathbf{v}_r$, mà theo @thm:svd-rank, đó chính là không gian hàng.
:::

::: lean thm:pseudoinverse
:::

@fig:pseudoinverse-geometry minh họa định lý cho một ma trận suy biến cỡ $2 \times 2$. Trong $\mathbb{R}^m$, vectơ $\mathbf{b}$ không thuộc không gian cột, và điểm tốt nhất ta đạt được là hình chiếu $\mathbf{p}$ của nó. Trong $\mathbb{R}^n$, mọi nghiệm của $A\mathbf{x} = \mathbf{p}$ tạo thành một đường thẳng song song với không gian null. Giả nghịch đảo chọn điểm của đường thẳng đó gần gốc tọa độ nhất, chính là giao điểm của đường thẳng với không gian hàng.

::: figure fig:pseudoinverse-geometry {fig=a1-pseudoinverse-geometry width=0.9}
Giả nghịch đảo của $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ và $\mathbf{b} = (3, 1)$. Bên phải, trong $\mathbb{R}^m$: không gian cột là đường thẳng đi qua $(1, 2)$, và $\mathbf{p} = (1, 2)$ là hình chiếu của $\mathbf{b}$. Bên trái, trong $\mathbb{R}^n$: các nghiệm của $A\mathbf{x} = \mathbf{p}$ tạo thành một đường thẳng song song với không gian null. Điểm của nó nằm trong không gian hàng là $\mathbf{x}^{+} = A^{+}\mathbf{b} = (0.2, 0.4)$, nghiệm ngắn nhất.
:::

::: example ex:pinv-rank-one
Với $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} = \mathbf{w}\mathbf{w}^{\mathsf T}$, trong đó $\mathbf{w} = (1, 2)$, SVD rút gọn có một số hạng: $\sigma_1 = 5$ và $\mathbf{u}_1 = \mathbf{v}_1 = (1, 2)/\sqrt5$. Vậy
$$ A^{+} = \frac{1}{5}\mathbf{v}_1\mathbf{u}_1^{\mathsf T} = \frac{1}{25}\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} = \frac{A}{25} . $$
Với $\mathbf{b} = (3, 1)$, ta được $\mathbf{x}^{+} = (3 + 2, 6 + 4)/25 = (0.2, 0.4)$, và $A\mathbf{x}^{+} = (1, 2) = \mathbf{p}$, như trong hình.
:::

::: example ex:pinv-tall
Với ma trận cao $B$ của @ex:svd-tall, có $\sigma_1 = \sqrt3$ và $\sigma_2 = 1$,
$$ B^{+} = \frac{1}{\sqrt3}\,\frac{1}{\sqrt2}\begin{bmatrix} 1 \\ 1 \end{bmatrix}\frac{1}{\sqrt6}\begin{bmatrix} 2 & 1 & 1 \end{bmatrix} + \frac{1}{\sqrt2}\begin{bmatrix} -1 \\ 1 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 0 & 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 1 & -1 & 2 \\ 1 & 2 & -1 \end{bmatrix} . $$
Kiểm tra: $B^{+}B = I$ cấp 2, vì các cột của $B$ độc lập tuyến tính.
:::

Hai trường hợp đặc biệt nối giả nghịch đảo với các chương trước. Nếu $A$ vuông và khả nghịch thì $r = m = n$, $\Sigma^{+} = \Sigma^{-1}$, và $A^{+} = A^{-1}$. Nếu các cột của $A$ độc lập tuyến tính thì theo @prop:orth-gram-invertible, $A^{\mathsf T}A$ khả nghịch, và
$$ A^{+} = (A^{\mathsf T}A)^{-1}A^{\mathsf T} , $$ {#eq:pinv-full-column-rank}
vì $(A^{\mathsf T}A)^{-1}A^{\mathsf T} = V(\Sigma^{\mathsf T}\Sigma)^{-1}V^{\mathsf T}V\Sigma^{\mathsf T}U^{\mathsf T} = V(\Sigma^{\mathsf T}\Sigma)^{-1}\Sigma^{\mathsf T}U^{\mathsf T}$ và $(\Sigma^{\mathsf T}\Sigma)^{-1}\Sigma^{\mathsf T} = \Sigma^{+}$. Đây là ma trận của hệ phương trình chuẩn @eq:orth-normal-equations. Khi các cột phụ thuộc tuyến tính, hệ phương trình chuẩn có nhiều nghiệm, và giả nghịch đảo chọn nghiệm ngắn nhất, như trong @ex:lsq-normal-dependent.

::: algorithm alg:pinv (Giả nghịch đảo qua SVD)
1. tính $A = U\Sigma V^{\mathsf T}$
2. chọn một ngưỡng sai số và coi mỗi $\sigma_i \le \text{tol} \cdot \sigma_1$ là không
3. trả về tổng các $\mathbf{v}_i\mathbf{u}_i^{\mathsf T}/\sigma_i$ theo các $\sigma_i$ còn lại
:::

Trong Go:

```go file=examples/A1/svd/pinv.go region=pinv
u, sigma, v, _ := SVD(a)
m, n := len(a), len(a[0])
x := zeros(n, m)
for k, s := range sigma {
    if s <= tol*sigma[0] {
        break // the values are sorted, so the rest count as zero too
    }
    for i := 0; i < n; i++ { // add v_k u_k^T / σ_k
        for j := 0; j < m; j++ {
            x[i][j] += v[i][k] * u[j][k] / s
        }
    }
}
return x
```

Ngưỡng sai số rất quan trọng. Trong số học dấu phẩy động, một ma trận hạng 1 như $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ có thể cho ra $\sigma_2 = 10^{-16}$ thay vì 0, và $1/\sigma_2 = 10^{16}$ sẽ phá hỏng kết quả. Giả nghịch đảo không phải là một hàm liên tục của $A$: các ma trận $\operatorname{diag}(1, \varepsilon)$ có các giả nghịch đảo $\operatorname{diag}(1, 1/\varepsilon)$, và chúng không dần tới $\operatorname{diag}(1, 0)^{+} = \operatorname{diag}(1, 0)$ khi $\varepsilon \to 0$. Một ngưỡng như $10^{-12}$ thể hiện một lựa chọn: các giá trị kỳ dị nhỏ hơn ngưỡng được coi là nhiễu. Các phép kiểm thử của gói dùng bốn điều kiện của nhận xét sau để kiểm tra kết quả.

::: remark rem:penrose
Năm 1955, Penrose chứng minh rằng $X = A^{+}$ là ma trận duy nhất thỏa mãn
$$ AXA = A , \qquad XAX = X , \qquad (AX)^{\mathsf T} = AX , \qquad (XA)^{\mathsf T} = XA $$
[@penrose1955]. Bốn phương trình này xác định $A^{+}$ mà không cần đến phân tích nào. @exr:svd-penrose đề nghị bạn kiểm tra rằng $A^{+}$ thỏa mãn chúng.
:::

::: check chk:svd-pinv
1. Giả nghịch đảo của ma trận không cỡ $m \times n$ là gì?
2. Tìm $A^{+}$ với $A = \operatorname{diag}(2, 0, -5)$.
3. Với $B$ của @ex:svd-tall, tính $B^{+}\mathbf{b}$ với $\mathbf{b} = (2, 1, 1)$, và kiểm tra rằng $B\mathbf{x}^{+} = \mathbf{b}$.
:::
