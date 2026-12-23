---
title: "Tính vết nhiệt"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/09-trid-computing.md
source_hash: "ab8d12fa"
translator: agent
reviewed_by: ""
---

Các trị riêng Dirichlet của hình tròn đơn vị là $j_{m,k}^2$, trong đó $j_{m,k}$ là không điểm dương thứ $k$ của hàm Bessel $J_m$. Chúng đơn khi $m = 0$ và kép khi $m \ge 1$, do các hàm $J_m(r) e^{\pm im\theta}$. Để tính nhiều trị riêng, ta cần các điểm xuất phát tốt và các khoảng chứa nghiệm an toàn. Khai triển McMahon cho các điểm xuất phát: $j_{m,k} \approx \beta - \frac{\mu - 1}{8\beta} - \frac{4(\mu - 1)(7\mu - 31)}{3(8\beta)^3}$ với $\beta = (k + \frac m2 - \frac14)\pi$ và $\mu = 4m^2$. Các khoảng chứa nghiệm đến từ tính xen kẽ. Vì $(x^{1-m} J_{m-1})' = -x^{1-m} J_m$ và $(x^m J_m)' = x^m J_{m-1}$ nên định lý Rolle cho một không điểm của $J_m$ giữa hai không điểm liên tiếp của $J_{m-1}$, và một không điểm của $J_{m-1}$ giữa hai không điểm liên tiếp của $J_m$.

::: algorithm alg:trid-bessel-zeros (Các trị riêng Dirichlet của hình tròn)
1. đầu vào: một cận $\lambda > 0$, và đặt $x = \sqrt\lambda$
2. tìm các không điểm của $J_0$ nhỏ hơn $x + 2\pi(x + 4)$ bằng phương pháp Newton từ các giá trị đoán của McMahon, mỗi không điểm trong khoảng có độ dài $1$ quanh giá trị đoán của nó
3. với $m = 1, 2, \ldots$ chừng nào không điểm đầu tiên của $J_{m-1}$ còn nhỏ hơn $x$: tìm không điểm của $J_m$ giữa từng cặp không điểm liên tiếp của $J_{m-1}$. Dùng phương pháp Newton từ giá trị đoán của McMahon, và chia đôi khi một bước Newton ra ngoài khoảng chứa nghiệm
4. trả về bình phương của các không điểm nhỏ hơn $x$, các không điểm của $J_m$ với $m \ge 1$ lấy hai lần, theo thứ tự tăng
:::

```go file=examples/N12/heattrace/heattrace.go region=mcmahon
beta := (float64(k) + float64(m)/2 - 0.25) * math.Pi
mu := 4 * float64(m*m)
b8 := 8 * beta
return beta - (mu-1)/b8 - 4*(mu-1)*(7*mu-31)/(3*b8*b8*b8)
```

Mỗi bậc mất không điểm lớn nhất, vì khoảng cuối cùng không có đầu mút trên, nên không điểm lớn nhất giảm nhiều hơn $\pi/2$ một chút. Vì $j_{m,1} > m$ nên cần các bậc tới $x$, và khoảng dự trữ $2\pi(x + 4)$ trong bước 2 bù đủ phần mất này. Phép kiểm thử kiểm tra $j_{0,1}$ và $j_{1,1}$ với độ chính xác $10^{-9}$, và $|J_m| < 10^{-12}$ tại các không điểm với $m \le 20$. Với $\lambda = 9000$, thuật toán trả về hơn $2000$ trị riêng, với $\lambda_{2000} = \lambda_{2001} = 8161.13$, nên cắt tại $2000$ sẽ tách đôi một cặp kép. Tại $\lambda$ này, định luật Weyl với số hạng của Ivrii cho $N(\lambda) \approx \lambda/4 - \sqrt\lambda/2 = 1995$.

Với một miền phẳng có biên trơn, $\operatorname{tr} e^{t\Delta_U} = \frac{A}{4\pi t} - \frac{L}{8\sqrt{\pi t}} + c + o(1)$ với diện tích $A$ và độ dài $L$ của biên, và $c = \frac16$ với một miền không có lỗ. Phép khớp bình phương tối thiểu trên một cửa sổ thời gian tìm lại được $A$, $L$ và $c$.

::: algorithm alg:trid-heat-fit (Diện tích và độ dài từ một vết nhiệt)
1. đầu vào: các trị riêng $\lambda_1, \ldots, \lambda_K$, một cửa sổ $[t_0, t_1]$ và số thời điểm $n \ge 3$
2. với $n$ thời điểm cách đều $t_i \in [t_0, t_1]$, đặt $Z_i = \sum_{k \le K} e^{-t_i \lambda_k}$ và $\phi(t_i) = \big( \frac{1}{4\pi t_i}, -\frac{1}{8\sqrt{\pi t_i}}, 1 \big)$
3. giải hệ phương trình chuẩn $\sum_i \phi(t_i) \phi(t_i)^T x = \sum_i Z_i \phi(t_i)$ bằng phép khử Gauss
4. trả về $(A, L, c) = x$
:::

```go file=examples/N12/heattrace/heattrace.go region=fit
phi := [3]float64{1 / (4 * math.Pi * t), -1 / (8 * math.Sqrt(math.Pi*t)), 1}
z := Trace(eig, t)
for a := 0; a < 3; a++ {
    for b := 0; b < 3; b++ {
        g[a][b] += phi[a] * phi[b]
    }
    r[a] += phi[a] * z
}
```

Với $2000$ trị riêng đầu tiên của hình tròn, $n = 50$ và cửa sổ $[0.002, 0.02]$, phép khớp cho $A = 3.141690$, $L = 6.287627$ và $c = 0.170516$, so với $\pi = 3.141593$, $2\pi = 6.283185$ và $\frac16$. Cửa sổ này là một sự thỏa hiệp. Tại $t_0$, các trị riêng bị thiếu đóng góp khoảng $e^{-t_0 \lambda_{2000}}/(4t_0) \approx 10^{-5}$. Tại $t_1$, các số hạng bậc $\sqrt t$ mà mô hình bỏ qua lớn hơn, và chúng làm lệch $c$ nhiều nhất. Với hình vuông, phép kiểm thử kiểm tra @eq:trid-square-trace với độ chính xác $10^{-8}$ tại $t = 0.01$.

::: check chk:trid-computing
1. Vì sao phép khớp cho hình tròn tìm $A$ chính xác hơn $L$, và $L$ chính xác hơn $c$?
2. Số $j_{2,1}^2$ là trị riêng thứ mấy của hình tròn, kể cả bội, biết $j_{2,1} = 5.1356$ và $j_{0,2} = 5.5201$?
:::
