---
title: Định lý luân phiên Fredholm
source: content/N7-functional-analysis/09-compact-fredholm/05-fred-alternative.md
source_hash: "3cb33099"
translator: agent
reviewed_by: ""
---

Với một ma trận vuông, đơn ánh và toàn ánh là cùng một tính chất, theo định lý hạng và số khuyết. Trong trường hợp vô hạn chiều điều này sai: phép dịch phải là đơn ánh nhưng không là toàn ánh, và phép dịch trái là toàn ánh nhưng không là đơn ánh. Mục này chứng minh rằng với $z - T$, trong đó $T$ compact và $z \ne 0$, hai tính chất này lại trùng nhau. @fig:fred-alternative minh họa hai trường hợp.

::: figure fig:fred-alternative {fig=n7-fred-alternative width=0.95}
Hai trường hợp của định lý luân phiên Fredholm cho $z - T$. Trái: hạt nhân là $\{0\}$, và $z - T$ ánh xạ $X$ lên $X$. Phải: hạt nhân có số chiều $n \ge 1$, và ảnh là một không gian con đóng có đối chiều $n$. Các phiếm hàm triệt tiêu trên ảnh chính là hạt nhân của $z - T'$.
:::

::: theorem thm:fred-alternative (Định lý luân phiên Fredholm)
Cho $X$ là một không gian Banach, cho $T \in B(X)$ compact, và cho $z \in \mathbb{K}$ với $z \ne 0$.

1. Toán tử $z - T$ là đơn ánh khi và chỉ khi nó là toàn ánh. Khi đó nghịch đảo của nó bị chặn.
2. Ta có $\dim \ker(z - T) = \dim \ker(z - T')$, và số này hữu hạn.
:::

::: lean thm:fred-alternative
:::

Đây là **định lý luân phiên Fredholm**: hoặc $(z - T) x = y$ có đúng một nghiệm với mỗi $y$, hoặc phương trình thuần nhất $(z - T) x = 0$ có một nghiệm khác không.

::: proof
Lấy $z = 1$, và dùng các xích $N_k$ và $R_k$ của Mục 9.4.

1. Cho $I - T$ là đơn ánh, và giả sử $R_1 \ne X$. Mỗi lũy thừa $(I - T)^k$ là đơn ánh. Nó ánh xạ $X$ lên $R_k$ và $R_1$ lên $R_{k+1}$. Vì $R_1 \ne X$, ta được $R_{k+1} \ne R_k$ với mọi $k$, trái với @prop:fred-chains. Ngược lại, cho $I - T$ là toàn ánh, và giả sử $x_1 \ne 0$ nằm trong $N_1$. Vì mỗi lũy thừa của $I - T$ là toàn ánh, có các $x_k$ với $(I - T)^{k-1} x_k = x_1$. Khi đó $x_k \in N_k$ và $x_k \notin N_{k-1}$, nên xích các hạt nhân không bao giờ dừng, lại trái với @prop:fred-chains. Nghịch đảo bị chặn theo @thm:omap-bounded-inverse.
2. Theo @thm:fred-schauder, $T'$ compact trên không gian Banach $X^*$. Vậy $n = \dim \ker(I - T)$ và $m = \dim \ker(I - T')$ hữu hạn theo @thm:fred-riesz. Giả sử $n < m$. Cho $x_1, \dots, x_n$ là một cơ sở của $\ker(I - T)$, và lấy $f_1, \dots, f_n \in X^*$ với $f_i(x_j) = 1$ khi $i = j$ và bằng $0$ trong các trường hợp khác (@prop:hahn-finite-complemented). Cho $g_1, \dots, g_m$ là một cơ sở của $\ker(I - T')$. Ánh xạ $y \mapsto (g_1(y), \dots, g_m(y))$ từ $X$ vào $\mathbb{K}^m$ là toàn ánh. Nếu không, ảnh của nó nằm trong hạt nhân của một phiếm hàm khác không $(a_i) \mapsto \sum_i c_i a_i$ trên $\mathbb{K}^m$, và khi đó $\sum_i c_i g_i = 0$. Vậy có các $y_1, \dots, y_m$ với $g_i(y_j) = 1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Đặt
$$ T_1 x = T x + \sum_{i=1}^{n} f_i(x) \, y_i , $$
một toán tử compact theo @prop:fred-ideal. Cho $x - T_1 x = 0$. Khi đó $(I - T) x = \sum_i f_i(x) y_i$. Với $j \le n$, áp dụng $g_j$. Vì $g_j((I - T) x) = ((I - T') g_j)(x) = 0$, ta được $f_j(x) = 0$. Vậy $(I - T) x = 0$, và $x = \sum_i f_i(x) x_i = 0$. Theo phần 1, $I - T_1$ là toàn ánh, nên $(I - T_1) x = y_{n+1}$ với một $x$ nào đó. Áp dụng $g_{n+1}$: vế trái cho $0 - \sum_{i \le n} f_i(x) g_{n+1}(y_i) = 0$, còn vế phải cho $1$. Mâu thuẫn này chỉ ra rằng $m \le n$.

Áp dụng điều này cho toán tử compact $T'$ trên $X^*$: $\dim \ker(I - T'') \le m$. Phép nhúng chính tắc $J$ thỏa $T'' J = J T$, như trong chứng minh của @thm:fred-schauder, nên $J$ ánh xạ $\ker(I - T)$ vào $\ker(I - T'')$, và nó là đơn ánh. Vậy $n \le m$.
:::

## Tính giải được

Cho $R$ là ảnh của $I - T$. Một phiếm hàm $f$ triệt tiêu trên $R$ đúng khi $f(x - T x) = 0$ với mọi $x$, tức là khi $f - T' f = 0$. Vậy linh hóa tử $R^0$ là $\ker(I - T')$.

::: proposition prop:fred-solvability (Tính giải được)
Cho $X$ là một không gian Banach, cho $T \in B(X)$ compact, và cho $z \ne 0$.

1. Phương trình $(z - T) x = y$ có nghiệm khi và chỉ khi $f(y) = 0$ với mọi $f \in X^*$ thỏa $T' f = z f$.
2. Ảnh của $z - T$ có đối chiều $\dim \ker(z - T)$.
:::

::: proof
Lấy $z = 1$. Ảnh $R$ đóng theo @thm:fred-riesz.

1. Nếu $y \in R$, thì $f(y) = 0$ với $f \in R^0$. Nếu $y \notin R$, thì $\operatorname{dist}(y, R) > 0$, và @prop:hahn-distance cho một $f \in R^0$ với $f(y) \ne 0$.
2. Cho $x_1, \dots, x_k$ độc lập tuyến tính môđulô $R$. Trên $E = R + \operatorname{span}(x_1, \dots, x_k)$, phiếm hàm $\varphi_i(r + \sum_j a_j x_j) = a_i$ bị chặn. Nó là hợp của ánh xạ thương lên $E/R$, một không gian định chuẩn $k$ chiều vì $R$ đóng, với một tọa độ. Thác triển mỗi $\varphi_i$ lên $X$ theo @thm:hahn-norming. Các thác triển là $k$ phần tử độc lập tuyến tính của $R^0$. Vậy đối chiều của $R$ nhiều nhất là $\dim R^0$, một số hữu hạn theo @thm:fred-alternative. Bây giờ cho đối chiều bằng $k$, với $X = R \oplus \operatorname{span}(x_1, \dots, x_k)$. Mỗi $f \in R^0$ được xác định bởi $f(x_1), \dots, f(x_k)$, nên $\dim R^0 \le k$. Do đó đối chiều bằng $\dim R^0 = \dim \ker(I - T') = \dim \ker(I - T)$.
:::

::: lean prop:fred-solvability
:::

Trên một không gian Hilbert, đọc qua định lý Riesz-Fréchet như trong Mục 9.3, các phiếm hàm $f$ với $T' f = z f$ là các $\langle h, \cdot \rangle$ với $T^* h = \bar z h$. Vậy phần 1 của @prop:fred-solvability đòi hỏi $\langle h, y \rangle = 0$ với các $h$ này. Với toán tử $A$ của Mục 9.1 trên $L^2[0, 1]$, toán tử liên hợp $A^*$ có nhân $y x$, nên $A^* = A$. Với $z = \frac13$, hạt nhân của $\frac13 - A^*$ được sinh bởi $x$. Vậy $f - 3 A f = g$ có nghiệm khi và chỉ khi $\int_0^1 y \, g(y) \, dy = 0$, như Mục 9.1 đã thấy. Với $g = 2 - 3 x$ điều kiện này đúng, vì $\int_0^1 (2 y - 3 y^2) \, dy = 1 - 1 = 0$, và các nghiệm là $f = 2 + t x$ với $t \in \mathbb{K}$. Với $g = 1$ điều kiện sai.

## Nhân liên tục

Các phương trình của Fredholm có một nhân liên tục $k$ trên $[0, 1]^2$, và các hàm liên tục. Lấy vô hướng thực. Cho $T$ là toán tử tích phân của $k$ trên $C[0, 1]$, compact theo @thm:asc-integral-operator, và cho $\lambda \ne 0$. Phương trình $f - \lambda T f = g$ là $(z - T) f = z g$ với $z = 1/\lambda$. Một độ đo Radon có dấu $\nu$ nằm trong $\ker(I - \lambda T')$ khi
$$ \nu(f) = \lambda \int_0^1 \!\! \int_0^1 k(x, y) f(y) \, dy \, d\nu(x) = \int_0^1 f(y) \, \psi(y) \, dy , \qquad \psi(y) = \lambda \int_0^1 k(x, y) \, d\nu(x) , $$
với mọi $f$. Dạng thứ hai dùng định lý Fubini (@thm:fub-fubini) cho phần dương và phần âm của $\nu$. Hàm $\psi$ liên tục, vì $k$ liên tục đều. Vậy $\nu$ có mật độ $\psi$, và khi đó $\psi(y) = \lambda \int_0^1 k(x, y) \, \psi(x) \, dx$. Ngược lại, mỗi nghiệm liên tục $\psi$ của phương trình chuyển vị này cho phần tử $\psi \, dy$ của $\ker(I - \lambda T')$. Cùng với @thm:fred-alternative và @prop:fred-solvability, điều này chứng minh dạng của Fredholm cho định lý luân phiên. Hoặc $f - \lambda T f = g$ có đúng một nghiệm liên tục với mỗi $g$ liên tục. Hoặc phương trình thuần nhất có $n \ge 1$ nghiệm độc lập tuyến tính, và phương trình thuần nhất chuyển vị cũng có $n$ nghiệm như vậy. Khi đó $f - \lambda T f = g$ giải được đúng khi $\int_0^1 g \psi = 0$ với mọi nghiệm $\psi$ của phương trình chuyển vị. Trong các Chương 8 và 10, N3 đã hứa rằng tập sách này xét lý thuyết Fredholm với mọi $\lambda$. Mục 9.6 chỉ ra rằng các giá trị ngoại lệ của $\lambda$ tạo thành một tập không có điểm giới hạn hữu hạn nào.

## Giải bằng số

Năm 1930, Nyström giải các phương trình như vậy bằng cách thay tích phân bằng một công thức cầu phương [@nystrom1930]. Với các nút $x_j$ và các trọng số $w_j$, phương trình tại các nút trở thành một hệ tuyến tính cho các giá trị $f_j \approx f(x_j)$.

::: algorithm alg:fred-nystrom (Phương pháp Nyström)
1. cho $\lambda$, nhân $k$, hàm $g$, và một công thức cầu phương với các nút $x_1, \dots, x_n$ và các trọng số $w_1, \dots, w_n$ trên $[0, 1]$
2. giải hệ tuyến tính $f_i - \lambda \sum_j w_j \, k(x_i, x_j) \, f_j = g(x_i)$ với $i = 1, \dots, n$; nếu hệ suy biến, báo lại điều đó
3. trả về hàm $f(x) = g(x) + \lambda \sum_j w_j \, k(x, x_j) \, f_j$
:::

```go file=examples/N7/fredholm/fredholm.go region=nystrom
n := len(r.X)
a := make([][]float64, n)
b := make([]float64, n)
for i := range n {
    a[i] = make([]float64, n)
    for j := range n {
        a[i][j] = -lambda * r.W[j] * k(r.X[i], r.X[j])
    }
    a[i][i] += 1
    b[i] = g(r.X[i])
}
f, err := solve(a, b)
if err != nil {
    return nil, err
}
interp := func(x float64) float64 {
    s := g(x)
    for j := range n {
        s += lambda * r.W[j] * k(x, r.X[j]) * f[j]
    }
    return s
}
```

Hàm ở bước 3 nhận đúng các giá trị $f_i$ tại các nút. Với nhân $x y$, $g = 1$ và công thức hình thang với $n$ nút cách đều và bước $h = 1/(n - 1)$, ta có thể giải phương pháp này bằng tay. Công thức tính đúng tích phân của $y$ và cho $\frac13 + \frac{h^2}{6}$ thay cho $\int_0^1 y^2 \, dy$. Vậy nghiệm Nyström là $1 + \lambda c_n x$ với $c_n = \frac12 / \big( 1 - \lambda (\frac13 + \frac{h^2}{6}) \big)$. @fig:fred-nystrom so sánh nó với nghiệm đúng khi $\lambda = 2$.

::: figure fig:fred-nystrom {fig=n7-fred-nystrom width=0.95}
Trái: các nghiệm Nyström với công thức hình thang trên $4$, $8$ và $16$ nút cho nhân $x y$, $g = 1$ và $\lambda = 2$, so với nghiệm đúng $1 + 3 x$. Phải: sai số tại $x = 1$ theo số nút, trên các thang lôgarit. Các giá trị tại $x = 1$ là $4.375$, $4.0625$ và khoảng $4.0134$.
:::

::: check chk:fred-alternative
1. Cho $T$ compact trên $X$ và $z \ne 0$. Giả sử $(z - T) x = 0$ chỉ có nghiệm $x = 0$. Toán tử $z - T'$ có là toàn ánh lên $X^*$ không?
2. Trong ví dụ với $A$, với những hằng số $a$ nào thì $f - 3 A f = a + x$ giải được?
3. Trong phương pháp Nyström với công thức hình thang cho nhân $x y$ và $\lambda = 2$, với những số nút $n$ nào thì hệ tuyến tính suy biến?
:::
