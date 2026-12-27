---
title: "Một ma trận có ba đường chéo"
source: content/N24-integral-equations/10-toeplitz-szego/01-tplz-opening.md
source_hash: "f90bf6f6"
translator: agent
reviewed_by: ""
---

Xét ma trận cỡ $n$ có số $\frac52$ trên đường chéo, số $-1$ trên hai đường chéo bên cạnh, và số $0$ ở mọi vị trí khác:
$$ T_4 = \begin{pmatrix} \frac52 & -1 & 0 & 0 \\ -1 & \frac52 & -1 & 0 \\ 0 & -1 & \frac52 & -1 \\ 0 & 0 & -1 & \frac52 \end{pmatrix} . $$
Gọi $D_n$ là định thức của ma trận này. Số $D_n$ tăng theo $n$ như thế nào?

Với ma trận này, ta tính được mọi thứ. Đặt $D_0 = 1$, và chú ý rằng $D_1 = \frac52$. Khai triển theo hàng đầu tiên, rồi khai triển định thức con thứ hai theo cột đầu tiên của nó, ta được
$$ D_n = \tfrac52 D_{n-1} - D_{n-2} , \qquad n \ge 2 . $$ {#eq:tplz-recursion}
Các nghiệm của hệ thức truy hồi này là các tổ hợp tuyến tính của $\lambda^n$ ứng với hai nghiệm của phương trình $\lambda^2 - \frac52 \lambda + 1 = 0$. Hai nghiệm đó là $\lambda = 2$ và $\lambda = \frac12$. Hai giá trị ban đầu cho
$$ D_n = \tfrac43 \, 2^n - \tfrac13 \, 2^{-n} = \tfrac43 \, 2^n \big( 1 - 2^{-2n-2} \big) . $$ {#eq:tplz-opening-formula}

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 2.5 | 5.25 | 10.625 | 21.3125 | 42.65625 | 85.328125 |
| $D_n / D_{n-1}$ | 2.5 | 2.1 | 2.0238 | 2.0059 | 2.0015 | 2.0004 |
| $D_n / 2^n$ | 1.25 | 1.3125 | 1.3281 | 1.3320 | 1.3330 | 1.3333 |

Vậy các định thức tăng như $\frac43 \cdot 2^n$ (@fig:tplz-ratios). Thương của hai định thức liên tiếp tiến tới 2, và $D_n / 2^n$ tiến tới $\frac43$.

::: figure fig:tplz-ratios {fig=n24-tplz-ratios width=0.8}
Các số $D_n / 2^n$ với $n = 1, \dots, 8$. Đường nét đứt nằm ở độ cao $\frac43$.
:::

Các số 2 và $\frac43$ từ đâu mà có? Ma trận không cho ta thấy hai số này, và với một ma trận có năm đường chéo thì hệ thức truy hồi dài hơn nhiều. Chương này trả lời bằng cách đọc cả hai số từ một hàm trên đường tròn.

## Ký hiệu của ma trận

Đường tròn là $\mathbb{T} = \{ z \in \mathbb{C} : |z| = 1 \}$ với độ đo chuẩn hóa $dm = \frac{d\theta}{2\pi}$, trong đó $z = e^{i\theta}$. Cả đường tròn có độ đo 1, và tích phân $\int f \, dm$ là trung bình của $f$. Với $a \in L^1(\mathbb{T})$, các số
$$ a_k = \int a(z) \, z^{-k} \, dm = \frac{1}{2\pi} \int_0^{2\pi} a(e^{i\theta}) \, e^{-ik\theta} \, d\theta , \qquad k \in \mathbb{Z} , $$ {#eq:tplz-coefficients}
là các hệ số Fourier của $a$. Trong chương này ta viết $a_k$ thay cho $\hat a(k)$.

::: definition def:tplz-determinant (Định thức Toeplitz)
Cho $a \in L^1(\mathbb{T})$ và $n \ge 1$. Ma trận $T_n(a) = (a_{j-k})_{0 \le j, k \le n-1}$ là ma trận Toeplitz cỡ $n$ với ký hiệu $a$. Số $D_n(a) = \det T_n(a)$ là một **định thức Toeplitz** của $a$. Ta đặt $D_0(a) = 1$.
:::

Phần tử ở hàng $j$ và cột $k$ chỉ phụ thuộc vào $j - k$, nên các phần tử không đổi dọc theo mỗi đường song song với đường chéo. Ma trận ở đầu mục có $a_0 = \frac52$ và $a_1 = a_{-1} = -1$. Ký hiệu của ma trận này là
$$ a(z) = \tfrac52 - z - \tfrac1z , \qquad a(e^{i\theta}) = \tfrac52 - 2\cos\theta . $$ {#eq:tplz-opening-symbol}
Ký hiệu này dương, có giá trị nhỏ nhất $\frac12$ và giá trị lớn nhất $\frac92$.

Hai định lý giới hạn của Gábor Szegő trả lời câu hỏi của ta cho một lớp rộng các ký hiệu. Định lý thứ nhất ra đời năm 1915 [@szego1915]. Với $a \ge 0$, thương $D_n / D_{n-1}$ tiến tới trung bình nhân của $a$,
$$ G(a) = \exp\Big( \int \log a \, dm \Big) . $$ {#eq:tplz-geometric-mean}
Định lý thứ hai ra đời năm 1952 [@szego1952]. Nếu $a = e^b$ với một hàm $b$ có các hệ số Fourier giảm đủ nhanh, thì
$$ \frac{D_n(a)}{G(a)^n} \longrightarrow \exp\Big( \sum_{k=1}^{\infty} k \, b_k b_{-k} \Big) . $$ {#eq:tplz-strong-preview}

Ta thử cả hai định lý trên @eq:tplz-opening-symbol. Ký hiệu là một tích,
$$ \tfrac52 - z - \tfrac1z = 2 \Big( 1 - \frac z2 \Big) \Big( 1 - \frac{1}{2z} \Big) , $$ {#eq:tplz-opening-factors}
vì vế phải là $2 \big( 1 + \frac14 - \frac z2 - \frac{1}{2z} \big)$. Lôgarit $b = \log a$ là tổng của $\log 2$ và hai chuỗi lũy thừa. Từ $\log(1 - w) = -\sum_{k \ge 1} \frac{w^k}{k}$, ta đọc được
$$ b_0 = \log 2 , \qquad b_k = - \frac{2^{-|k|}}{|k|} \quad (k \ne 0) . $$
Trung bình của $b$ là $b_0 = \log 2$. Vậy $G(a) = 2$. Tổng trong @eq:tplz-strong-preview là $\sum_{k \ge 1} \frac{4^{-k}}{k} = - \log \frac34 = \log \frac43$, nên giới hạn là $\frac43$. Cả hai số của bảng đều được tính ra từ ký hiệu.

Với các ký hiệu khác, ta tính các định thức bằng một chương trình.

::: algorithm alg:tplz-determinant (Một định thức Toeplitz)
Đầu vào: một hàm `a` trả về hệ số Fourier $a_k$, và cỡ $n$. Đầu ra: $D_n(a)$. Chương trình lập ma trận rồi khử các phần tử ở dưới đường chéo. Trong mỗi cột, chương trình lấy phần tử có môđun lớn nhất làm phần tử trụ. Đây là hàm `Det` của gói `examples/N24/toeplitz`.

```go file=examples/N24/toeplitz/toeplitz.go region=det
m, det := Matrix(a, n), complex(1, 0)
for c := 0; c < n; c++ {
    p := c
    for j := c + 1; j < n; j++ {
        if cmplx.Abs(m[j][c]) > cmplx.Abs(m[p][c]) {
            p = j
        }
    }
    if m[p][c] == 0 {
        return 0
    }
    if p != c {
        m[p], m[c] = m[c], m[p]
        det = -det
    }
    det *= m[c][c]
    for j := c + 1; j < n; j++ {
        f := m[j][c] / m[c][c]
        for k := c; k < n; k++ {
            m[j][k] -= f * m[c][k]
        }
    }
}
return det
```
:::

Chương trình cần khoảng $\frac{n^3}{3}$ phép nhân. Các phương pháp nhanh hơn tận dụng việc các phần tử trên mỗi đường chéo bằng nhau, nhưng với các cỡ trong chương này thì phép khử là đủ tốt.

::: pitfall pit:tplz-index (Hàng, cột và dấu)
Phần tử của $T_n(a)$ ở hàng $j$ và cột $k$ là $a_{j-k}$ chứ không phải là $a_{k-j}$. Vậy một lũy thừa dương của $z$ trong ký hiệu cho các phần tử ở dưới đường chéo. Một số cuốn sách dùng quy ước ngược lại. Khi đó $a(z)$ được thay bằng $a(1/z)$, và ma trận được thay bằng ma trận chuyển vị của nó. Các định thức vẫn như cũ, nhưng các tích của toán tử đổi thứ tự.
:::

Phần còn lại của chương giải thích hai định lý. Ma trận $T_n(a)$ là một phần cắt hữu hạn của một toán tử trên một không gian hàm, không gian Hardy, và toán tử này là đối tượng của ba mục tiếp theo.

::: check chk:tplz-opening
1. Viết ra $T_3(a)$ với $a(z) = z + 3 z^{-2}$.
2. Dùng @eq:tplz-strong-preview cho ký hiệu hằng $a = c > 0$. Kết quả có đúng với mỗi $n$ không?
3. Tìm $D_n$ của ma trận có số 2 trên đường chéo và số $-1$ trên hai đường chéo bên cạnh. Tính định thức này với $n = 1, 2, 3$ và so sánh với các giới hạn của ma trận ở đầu mục.
:::
