---
title: Tính các tích phân bội
source: content/N2-multivariable-calculus/10-multiple-integrals/07-mult-cubature.md
source_hash: "2304a81b"
translator: agent
reviewed_by: ""
---

Định lý Fubini biến một tích phân kép thành hai tích phân một biến, nhưng tích phân trong thường không có công thức, và miền có thể khó xử lý. Khi đó ta tính số. Một công thức xấp xỉ một tích phân bội bằng một tổng có trọng số các giá trị của $f$ là một **công thức lập phương**, cũng như một công thức một biến là một công thức cầu phương. Mục này trình bày hai loại: các công thức tích, dùng một lưới, và phương pháp Monte Carlo, dùng các điểm ngẫu nhiên.

## Công thức tích

Lấy một công thức trên $[0, 1]$ với các nút $t_1, \dots, t_m$ và các trọng số $w_1, \dots, w_m$, sao cho $\int_0^1 g \approx \sum_j w_j g(t_j)$. Công thức trung điểm tổng hợp với $k$ đoạn con có $t_j = (j - \frac12)/k$ và $w_j = 1/k$. Công thức Simpson tổng hợp của N1 (@def:simpson-rule) với một số chẵn $k$ đoạn con có $t_j = j/k$ với $j = 0, \dots, k$ và các trọng số $1, 4, 2, 4, \dots, 2, 4, 1$ nhân với $1/(3k)$. Áp dụng công thức theo từng biến, lần lượt từng biến một, như định lý Fubini cho phép. Trên hình vuông đơn vị,
$$ \iint_{[0,1]^2} f \, dA = \int_0^1 \Big( \int_0^1 f(x, y) \, dy \Big) dx \approx \sum_{i=1}^m w_i \sum_{j=1}^m w_j f(t_i, t_j) . $$
Trên một hộp có các đỉnh $\mathbf{a}$ và $\mathbf{b}$, trước hết ta ánh xạ $[0, 1]^n$ lên hộp đó.

::: algorithm alg:cubature (Công thức tích trên một hộp)
1. cho $f$ trên hộp $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$, và một công thức trên $[0, 1]$ với các nút $t_1, \dots, t_m$ và các trọng số $w_1, \dots, w_m$
2. đặt $s = 0$
3. với mỗi bộ chỉ số $(j_1, \dots, j_n)$ với $1 \le j_i \le m$
4. | đặt $x_i = a_i + t_{j_i} (b_i - a_i)$ với $i = 1, \dots, n$
5. | cộng $w_{j_1} \cdots w_{j_n} f(\mathbf{x})$ vào $s$
6. trả về $v(Q) \, s$
:::

Công thức trung điểm tích là một tổng Riemann với các điểm là tâm của các hộp con, nên nó hội tụ tới tích phân của mọi hàm liên tục theo @eq:mult-riemann-sum-error. Với các hàm trơn, nó tốt hơn nhiều so với một tổng Riemann với các điểm tùy ý.

::: proposition prop:mult-midpoint-error (Sai số của công thức trung điểm) {lean="none: phát biểu dùng phân hoạch của một hộp, mà thư viện này chưa định nghĩa"}
Cho $f$ thuộc lớp $C^2$ trên một tập mở chứa hộp $Q$, và giả sử ma trận Hesse (@def:hessian) của nó thỏa mãn $|\mathbf{v} \cdot H_f(\mathbf{x}) \mathbf{v}| \le M \lVert \mathbf{v} \rVert^2$ với mọi $\mathbf{x}$ trong $Q$ và mọi $\mathbf{v}$. Cho $P$ là một phân hoạch của $Q$ thành các hộp con có đường kính không quá $d$, với các tâm $\mathbf{c}_R$. Khi đó
$$ \Big| \int_Q f - \sum_R f(\mathbf{c}_R) \, v(R) \Big| \le \frac{M d^2}{8} \, v(Q) . $$
:::

::: proof
Cố định một hộp con $R$ có tâm $\mathbf{c}$, và một điểm $\mathbf{x}$ của $R$. Đặt $\varphi(t) = f(\mathbf{c} + t(\mathbf{x} - \mathbf{c}))$. Theo quy tắc dây chuyền (@thm:chain-rule-rn), áp dụng hai lần, $\varphi'(0) = \nabla f(\mathbf{c}) \cdot (\mathbf{x} - \mathbf{c})$ và $\varphi''(t) = (\mathbf{x} - \mathbf{c}) \cdot H_f(\mathbf{c} + t(\mathbf{x} - \mathbf{c})) (\mathbf{x} - \mathbf{c})$. Định lý Taylor một biến (@thm:taylor-lagrange) cho
$$ f(\mathbf{x}) = f(\mathbf{c}) + \nabla f(\mathbf{c}) \cdot (\mathbf{x} - \mathbf{c}) + r(\mathbf{x}) , \qquad |r(\mathbf{x})| \le \tfrac12 M \lVert \mathbf{x} - \mathbf{c} \rVert^2 \le \tfrac18 M d^2 , $$
vì $\lVert \mathbf{x} - \mathbf{c} \rVert \le d/2$. Hộp $R$ đối xứng qua $\mathbf{c}$, nên $\int_R (x_i - c_i) \, d\mathbf{x} = 0$ với mỗi $i$, và số hạng tuyến tính có tích phân bằng 0. Do đó $|\int_R f - f(\mathbf{c}) v(R)| \le \frac18 M d^2 v(R)$. Cộng theo $R$ và dùng phần 5 của @thm:mult-integral-properties.
:::

Chia mỗi cạnh của hình lập phương đơn vị $[0, 1]^n$ thành $k$ phần. Khi đó $d = \sqrt{n}/k$, và công thức dùng $N = k^n$ điểm, nên sai số của nó không quá $\frac{nM}{8} N^{-2/n}$. Trong mặt phẳng, đây là $N^{-1}$, nhưng trong không gian 10 chiều nó là $N^{-1/5}$: để giảm sai số đi một nửa, ta cần số điểm gấp 32 lần. Một công thức Simpson tích có sai số cấp $k^{-4} = N^{-4/n}$ với các hàm thuộc lớp $C^4$, và nó cũng gặp cùng bức tường đó khi số chiều cao. Đây là lời nguyền của số chiều.

Hàm `Product` của `examples/N2/cubature` làm theo @alg:cubature. Nó duyệt qua các bộ chỉ số giống như các chữ số của một bộ đếm.

```go file=examples/N2/cubature/cubature.go region=product
n, m := len(a), len(t)
vol := 1.0
for i := range n {
    vol *= b[i] - a[i]
}
j := make([]int, n) // the index of the node in each coordinate
x := make([]float64, n)
s := 0.0
for {
    wt := 1.0
    for i := range n {
        x[i] = a[i] + t[j[i]]*(b[i]-a[i])
        wt *= w[j[i]]
    }
    s += wt * f(x)
    i := 0 // step to the next index, like a counter with n digits
    for i < n && j[i] == m-1 {
        j[i] = 0
        i++
    }
    if i == n {
        return vol * s
    }
    j[i]++
}
```

Với $\iint_{[0,1]^2} e^{x+y} \, dA = (e - 1)^2$, chương trình kiểm thử in ra $k$, rồi số điểm và sai số của công thức trung điểm, rồi số điểm và sai số của công thức Simpson:

```text
k=2      4  -6.1e-02     9  2.0e-03
k=4     16  -1.5e-02    25  1.3e-04
k=8     64  -3.8e-03    81  8.0e-06
k=16   256  -9.6e-04   289  5.0e-07
k=32  1024  -2.4e-04  1089  3.1e-08
```

Mỗi dòng chia sai số của công thức trung điểm cho 4 và sai số của công thức Simpson cho 16, đúng như các cấp $k^{-2}$ và $k^{-4}$ dự đoán.

## Phương pháp Monte Carlo

P1 ước lượng một tích phân một biến bằng trung bình của hàm tại các điểm ngẫu nhiên (@alg:monte-carlo). Cùng ý tưởng đó dùng được trên một hộp với số chiều bất kỳ. Cho $\mathbf{X}$ là một điểm chọn ngẫu nhiên đều trong $Q$, sao cho xác suất nó rơi vào một hộp con $R$ là $v(R)/v(Q)$. Khi đó kỳ vọng của $f(\mathbf{X})$ là giá trị trung bình $\frac{1}{v(Q)} \int_Q f$ của $f$ trên $Q$. Lấy $N$ điểm độc lập như vậy. Theo luật yếu số lớn (@thm:weak-law), $v(Q)$ nhân với trung bình của $N$ giá trị dần tới $\int_Q f$. Độ lệch chuẩn của nó là $v(Q) \, \sigma / \sqrt{N}$, trong đó $\sigma^2$ là phương sai (@def:variance) của $f(\mathbf{X})$. Ta ước lượng $\sigma$ từ chính các giá trị đó.

::: algorithm alg:monte-carlo-integral (Tích phân Monte Carlo trên một hộp)
1. cho $f$ trên một hộp $Q$ và một số điểm $N \ge 2$
2. đặt $\bar y = 0$ và $q = 0$
3. với $k = 1, \dots, N$
4. | lấy $\mathbf{x}$ ngẫu nhiên đều trong $Q$: mỗi tọa độ $x_i = a_i + u_i (b_i - a_i)$ với $u_i$ đều trong $[0, 1]$
5. | đặt $y = f(\mathbf{x})$, $\delta = y - \bar y$, $\bar y = \bar y + \delta / k$ và $q = q + \delta (y - \bar y)$
6. đặt $s = \sqrt{q / (N - 1)}$
7. trả về ước lượng $v(Q) \, \bar y$ và sai số chuẩn $v(Q) \, s / \sqrt{N}$
:::

Bước 5 cập nhật trung bình và tổng $q$ của các bình phương độ lệch theo từng giá trị một, không cần các tổng lớn. Sai số vào khoảng $N^{-1/2}$ trong mọi số chiều. Điều này chậm trong mặt phẳng, nơi công thức trung điểm cho $N^{-1}$, nhưng nó vượt mọi công thức tích khi số chiều cao. Hàm Go làm theo thuật toán.

```go file=examples/N2/cubature/cubature.go region=montecarlo
n := len(a)
vol := 1.0
for i := range n {
    vol *= b[i] - a[i]
}
x := make([]float64, n)
mean, m2 := 0.0, 0.0 // the mean of the values so far, and N-1 times their variance
for k := 1; k <= N; k++ {
    for i := range n {
        x[i] = a[i] + r.Float64()*(b[i]-a[i])
    }
    y := f(x)
    d := y - mean
    mean += d / float64(k)
    m2 += d * (y - mean)
}
s := math.Sqrt(m2 / float64(N-1)) // the sample standard deviation
return vol * mean, vol * s / math.Sqrt(float64(N))
```

Chương trình kiểm thử tính diện tích $\pi$ của hình tròn đơn vị như tích phân trên $[-1, 1]^2$ của hàm bằng 1 trên hình tròn và bằng 0 ở ngoài. Với $N = k^2$ điểm, nó in ra $N$, giá trị theo công thức trung điểm và sai số của nó, rồi ước lượng Monte Carlo, sai số chuẩn của nó và sai số của nó:

```text
N=100      3.20000  +0.05841  2.92000  0.17848  -0.22159
N=900      3.18222  +0.04063  3.13333  0.05496  -0.00826
N=10000    3.14400  +0.00241  3.11520  0.01660  -0.02639
N=90000    3.14169  +0.00010  3.15160  0.00545  +0.01001
N=1000000  3.14182  +0.00023  3.13829  0.00164  -0.00330
```

Các sai số Monte Carlo nằm trong khoảng hai lần sai số chuẩn, và sai số chuẩn giảm $\sqrt{10}$ lần khi $N$ tăng 10 lần, đúng như $N^{-1/2}$ dự đoán. Ở đây công thức trung điểm tốt hơn, nhưng sai số của nó giảm không đều. Hàm nhảy trên đường tròn, nên @prop:mult-midpoint-error không áp dụng được, và sai số đến từ các hình vuông nhỏ mà đường tròn cắt qua.

::: check chk:mult-cubature
1. Áp dụng công thức trung điểm tích với $k = 1$ và với $k = 2$ cho $\iint_{[0,1]^2} (x^2 + y^2) \, dA$, và so sánh với giá trị đúng $\frac23$.
2. Trong không gian 20 chiều, công thức trung điểm tích với $k = 2$ dùng bao nhiêu điểm? Phương pháp Monte Carlo cần bao nhiêu điểm để có sai số chuẩn $0.01$ khi $\sigma = 1$ và $v(Q) = 1$?
:::
