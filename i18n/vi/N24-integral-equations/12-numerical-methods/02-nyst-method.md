---
title: "Phương pháp Nyström"
source: content/N24-integral-equations/12-numerical-methods/02-nyst-method.md
source_hash: "ff2a198d"
translator: agent
reviewed_by: ""
---

Cho $k$ là một hàm liên tục trên $[a, b]^2$, nhận giá trị thực hoặc phức, và đặt $(Ku)(x) = \int_a^b k(x, y) u(y) \, dy$. Lấy một công thức cầu phương với các nút khác nhau $x_1, \dots, x_n$ thuộc $[a, b]$ và các trọng số thực $w_1, \dots, w_n$. Trong toán tử $K$, ta thay tích phân bằng công thức cầu phương này. Ta được toán tử
$$ (K_n u)(x) = \sum_{j=1}^n w_j \, k(x, x_j) \, u(x_j) , \qquad u \in C[a, b] . $$ {#eq:nyst-operator}
**Phương pháp Nyström**, còn gọi là phương pháp của Nyström, giải $u_n - K_n u_n = g$ thay cho $u - Ku = g$. Ở đây, một tham số $\lambda$ như trong Chương 2 được gộp vào $k$.

Toán tử $K_n$ cần giá trị của $u$ tại từng điểm. Vì vậy ta làm việc trong $C[a, b]$ với chuẩn cực đại. Một hàm thuộc $L^2(a, b)$ không có giá trị tại từng điểm, nên $K_n$ không có nghĩa trong không gian đó. Trên $C[a, b]$, toán tử này bị chặn, và
$$ \lVert K_n \rVert = \max_{a \le x \le b} \, \sum_{j=1}^n |w_j| \, |k(x, x_j)| . $$ {#eq:nyst-operator-norm}
Thật vậy, tổng này là một cận trên. Với một $x$ cố định, một hàm liên tục $u$ với $|u| \le 1$ có thể nhận $n$ giá trị tùy ý có môđun không vượt quá 1 tại các nút, nên cận này đạt được. Miền giá trị của $K_n$ được sinh bởi $n$ hàm $k(\cdot, x_j)$. Vậy $K_n$ có hạng hữu hạn, và do đó compact.

## Hệ phương trình

::: proposition prop:nyst-system (Toán tử và ma trận) {lean="none: thư viện không có công thức cầu phương cho phương trình tích phân"}
Cho $A$ là ma trận cỡ $n \times n$ có các phần tử $a_{ij} = w_j k(x_i, x_j)$, và cho $g \in C[a, b]$.

1. Nếu $u_n \in C[a, b]$ là nghiệm của $u_n - K_n u_n = g$, thì các số $z_i = u_n(x_i)$ thỏa mãn
$$ z_i - \sum_{j=1}^n w_j k(x_i, x_j) z_j = g(x_i) , \qquad i = 1, \dots, n . $$ {#eq:nyst-system}
2. Nếu $z_1, \dots, z_n$ là nghiệm của @eq:nyst-system, thì hàm
$$ u_n(x) = g(x) + \sum_{j=1}^n w_j k(x, x_j) z_j $$ {#eq:nyst-interpolation}
là nghiệm của $u_n - K_n u_n = g$, và $u_n(x_i) = z_i$.
3. Toán tử $I - K_n$ là một song ánh của $C[a, b]$ khi và chỉ khi ma trận $I - A$ khả nghịch.
4. Trong trường hợp này, $\lVert (I - A)^{-1} \rVert \le \lVert (I - K_n)^{-1} \rVert$ và $\lVert I - A \rVert \le 1 + \lVert K_n \rVert$, trong đó chuẩn của các ma trận là chuẩn ứng với chuẩn cực đại trên $\mathbb{C}^n$.
:::

::: proof
1. Thay $x = x_i$ vào phương trình.

2. Hàm @eq:nyst-interpolation liên tục. Tại $x = x_i$, giá trị của hàm này là $g(x_i) + \sum_j w_j k(x_i, x_j) z_j = z_i$, theo @eq:nyst-system. Vậy ta có thể viết $u_n(x_j)$ thay cho $z_j$ trong @eq:nyst-interpolation, và đó là $u_n = g + K_n u_n$.

3. Các phần 1 và 2 cho một song ánh giữa các nghiệm $u_n$ của phương trình và các nghiệm $z$ của hệ có vế phải $b = (g(x_i))_i$. Nếu $I - A$ khả nghịch, thì hệ có đúng một nghiệm với mỗi $b$, nên phương trình có đúng một nghiệm với mỗi $g$. Ngược lại, giả sử $I - K_n$ là một song ánh, và cho $b \in \mathbb{C}^n$. Các nút khác nhau, nên có một hàm $g \in C[a, b]$ với $g(x_i) = b_i$. Phương trình có nghiệm với $g$ này, nên hệ có nghiệm với $b$. Một ma trận vuông là toàn ánh thì khả nghịch.

4. Với $b \in \mathbb{C}^n$, gọi $g$ là hàm có $g(x_i) = b_i$, tuyến tính giữa hai nút kề nhau và là hằng số ở ngoài các nút. Khi đó $\lVert g \rVert = \max_i |b_i|$. Vectơ $z = (I - A)^{-1} b$ có các phần tử $u_n(x_i)$ với $u_n = (I - K_n)^{-1} g$. Vậy $\max_i |z_i| \le \lVert u_n \rVert \le \lVert (I - K_n)^{-1} \rVert \max_i |b_i|$. Cận thứ hai là @eq:nyst-operator-norm tại các điểm $x = x_i$.
:::

Công thức @eq:nyst-interpolation là một phần của phương pháp. Công thức này cho $u_n$ tại mọi điểm và dùng thông tin chứa trong $g$ và $k$. Một đường cong vẽ qua các điểm $(x_i, z_i)$ sẽ không dùng thông tin ấy. @fig:nyst-interpolant minh họa công thức này với phương trình của Mục 1 và ba nút.

::: figure fig:nyst-interpolant {fig=n24-nyst-interpolant width=0.62}
Phương trình của @sec:nyst-opening với công thức hình thang và 2 bước. Các dấu chấm là ba số $z_j$, và đường cong đi qua chúng là $u_2$ từ @eq:nyst-interpolation. Đường nét đứt là nghiệm $e^x$. Đường cong $u_2$ cũng trơn như nghiệm, mặc dù nó được tạo ra từ ba số.
:::

::: algorithm alg:nyst-solve (Phương pháp Nyström)
Đầu vào: một nhân liên tục `k`, một công thức cầu phương `r` với các nút `r.X` và các trọng số `r.W`, và một hàm `g`. Đầu ra: các giá trị của $u_n$ tại các nút, rồi $u_n(x)$ với mỗi $x$.

Bước thứ nhất lập ma trận $I - A$ của @eq:nyst-system và giải hệ bằng phép khử có đổi hàng.

```go file=examples/N24/nystrom/nystrom.go region=solve
b := make([]float64, len(r.X))
for i, x := range r.X {
    b[i] = g(x)
}
u := layers.Solve(Matrix(k, r), b)
```

Bước thứ hai là @eq:nyst-interpolation.

```go file=examples/N24/nystrom/nystrom.go region=at
u := s.G(x)
for j, y := range s.R.X {
    u += s.R.W[j] * s.K(x, y) * s.U[j]
}
return u
```

Bước thứ nhất tốn $n^2$ giá trị của nhân và khoảng $\frac13 n^3$ phép nhân. Ở bước thứ hai, mỗi điểm tốn $n$ giá trị của nhân.
:::

Ma trận $I - A$ cũng là ma trận của @alg:fdet-matrix. Vậy một phép khử cho cả nghiệm lẫn một xấp xỉ của định thức $D$. Phương pháp này là @alg:fred-nystrom, mà N7 đã dùng nhưng không chứng minh. Phần 4 nói rằng hệ có điều kiện tốt ngang với phương trình: nếu $\lVert K_n \rVert$ và $\lVert (I - K_n)^{-1} \rVert$ bị chặn khi $n$ tăng, thì các số điều kiện của các ma trận cũng bị chặn. Với nhân của Mục 1 và công thức hình thang có từ 1 đến 64 bước, các số điều kiện theo chuẩn cực đại nằm giữa 5.0 và 6.8.

Cuốn sách dự kiến *Đại số tuyến tính số ngẫu nhiên hóa* dùng tên Nyström cho một phương pháp khác. Trong phương pháp đó, một ma trận lớn được thay bằng một ma trận hạng thấp, lập từ một vài cột của ma trận lớn.

## Các toán tử không hội tụ theo chuẩn

Nếu $\lVert K_n - K \rVert$ tiến tới 0, thì chuỗi Neumann sẽ cho sự hội tụ của các nghiệm chỉ trong một dòng. Điều này không bao giờ xảy ra, dù nhân là hàm nào khác 0 và dù ta dùng dãy công thức cầu phương nào.

::: proposition prop:nyst-no-norm (Không có sự hội tụ theo chuẩn) {lean="none: thư viện không có công thức cầu phương cho phương trình tích phân"}
Cho $k$ liên tục trên $[a, b]^2$, và cho $K_n$ là toán tử ứng với một công thức cầu phương có hữu hạn nút. Khi đó
$$ \lVert K_n - K \rVert \ge \lVert K \rVert = \max_{a \le x \le b} \int_a^b |k(x, y)| \, dy . $$
:::

::: proof
Đặt $M = \max |k|$. Hàm $x \mapsto \int_a^b |k(x, y)| \, dy$ liên tục. Gọi $x_0$ là một điểm mà tại đó hàm này đạt giá trị lớn nhất $m$. Với $\lVert u \rVert \le 1$, ta có $|(Ku)(x)| \le m$ với mọi $x$, nên $\lVert K \rVert \le m$.

Cho $0 < \delta < 1$. Hàm $s(y) = \overline{k(x_0, y)} \, / \, (|k(x_0, y)| + \delta)$ liên tục với $|s| \le 1$. Chọn một hàm liên tục $\eta$ với $0 \le \eta \le 1$, bằng 0 tại mọi nút và bằng 1 ở ngoài một số khoảng nhỏ quanh các nút có tổng độ dài $\delta$. Đặt $u = \eta s$. Khi đó $\lVert u \rVert \le 1$. Số $p = |k(x_0, y)|$ thỏa mãn $\frac{p^2}{p + \delta} \ge p - \delta$. Vậy
$$ (Ku)(x_0) = \int_a^b \eta(y) \, \frac{|k(x_0, y)|^2}{|k(x_0, y)| + \delta} \, dy \ge \int_a^b \big( |k(x_0, y)| - \delta \big) \, dy - M \delta = m - (b - a + M) \delta . $$
Ở đây số hạng $M\delta$ dành cho các khoảng nhỏ, nơi $1 - \eta$ khác 0. Vì $\delta$ tùy ý, $\lVert K \rVert \ge m$. Nhưng $u = 0$ tại các nút, nên $K_n u = 0$. Cũng với hàm $u$ này, ta được $\lVert (K_n - K) u \rVert \ge m - (b - a + M) \delta$, và do đó $\lVert K_n - K \rVert \ge m = \lVert K \rVert$.
:::

Hàm $u$ trong chứng minh có môđun gần 1 và có một khe hẹp tại mỗi nút. Công thức cầu phương chỉ nhìn thấy đáy của các khe. Với nhiều nút hơn, các khe nằm ở những chỗ khác, và luôn có một hàm như vậy. Nhưng hàm này phụ thuộc vào $n$. Với một hàm liên tục $u$ *cố định*, các tổng hội tụ tới tích phân, vì các khe của một hàm duy nhất không thể chạy theo các nút. Mục tiếp theo chỉ dùng điều này.

::: check chk:nyst-method
1. Viết ra @eq:nyst-system cho nhân hằng $k = c$ và một công thức cầu phương có $\sum_j w_j = b - a$. Giải hệ với $g = 1$. Với $c$ nào thì hệ vô nghiệm?
2. Một công thức cầu phương có hai nút bằng nhau. Chỗ nào trong chứng minh phần 3 của @prop:nyst-system không còn đúng? Bạn sửa công thức ấy thế nào?
3. Một người bạn nói: “Tôi dùng các hàm spline đi qua các số $z_i$, vì nghiệm là hàm trơn.” So với các hàm spline, @eq:nyst-interpolation cho thêm điều gì?
:::
