---
title: Số mũ Lyapunov
source: content/N10-dynamical-systems/10-chaos/04-chao-lyapunov.md
source_hash: "d945622d"
translator: agent
reviewed_by: ""
---

Trong @fig:chao-sensitive khoảng cách của hai quỹ đạo gần nhau của $L$ tăng như $2^n$. Một sai số nhỏ $h$ tại $x$ trở thành khoảng $(f^n)'(x) \, h$ sau $n$ bước, và theo quy tắc dây chuyền @eq:orb-cycle-derivative
$$ \frac1n \log \bigl| (f^n)'(x) \bigr| = \frac1n \sum_{k=0}^{n-1} \log |f'(x_k)| , \qquad x_k = f^k(x) . $$ {#eq:chao-mean-log}
Đây là tốc độ giãn trung bình dọc theo quỹ đạo.

::: definition def:chao-lyapunov-exponent (Số mũ Lyapunov)
Cho $f$ là một ánh xạ lớp $C^1$ của một khoảng, và cho $x$ là một điểm với $f'(x_k) \ne 0$ với mọi $k \ge 0$. **Số mũ Lyapunov** của $x$ là
$$ \lambda(x) = \lim_{n \to \infty} \frac1n \log \bigl| (f^n)'(x) \bigr| $$
khi giới hạn tồn tại. Số mũ trên $\bar\lambda(x)$ là giới hạn trên, nó luôn tồn tại trong $[-\infty, \infty)$.
:::

Một quỹ đạo tuần hoàn chu kỳ $p$ có $\lambda(x) = \frac1p \log |(f^p)'(x)|$, vì tổng @eq:chao-mean-log lặp lại sau mỗi $p$ số hạng. Vậy số mũ của một chu trình âm khi chu trình hút và dương khi nó đẩy. Một số mũ dương tại một điểm điển hình là dấu hiệu số thông thường của hỗn loạn.

::: proposition prop:chao-tent-exponent (Số mũ của ánh xạ lều và ánh xạ logistic)
1. Nếu quỹ đạo của $x$ dưới ánh xạ lều $T$ không gặp $\frac12$, thì $\lambda(x) = \log 2$.
2. Cho $x \in (0, 1)$, và cho $x_n = L^n(x)$ với $L(x) = 4x(1-x)$. Nếu không có $x_n$ nào bằng $0$, thì
$$ \bigl| (L^n)'(x) \bigr| = 2^n \, \frac{\sqrt{x_n (1 - x_n)}}{\sqrt{x (1 - x)}} , $$ {#eq:chao-logistic-derivative}
và $\bar\lambda(x) = \log 2$. Nếu quỹ đạo của $x$ tuần hoàn, thì $\lambda(x) = \log 2$.
:::

::: proof
1. $T'(y) = \pm 2$ tại mọi $y \ne \frac12$, nên mỗi số hạng của @eq:chao-mean-log bằng $\log 2$.

2. Đặt $h(y) = \sin^2(\pi y/2)$, để $L \circ h = h \circ T$ theo @prop:orb-tent-logistic, và do đó $L^n \circ h = h \circ T^n$. Đặt $x = h(y)$. Lấy đạo hàm ta được $(L^n)'(x) \, h'(y) = h'(T^n y) \, (T^n)'(y)$, trong đó $|(T^n)'(y)| = 2^n$ theo phần 1. Ở đây $h'(y) = \pi \sin(\pi y/2) \cos(\pi y/2) = \pi \sqrt{x(1 - x)}$, và tương tự $h'(T^n y) = \pi \sqrt{x_n(1 - x_n)}$. Điều này cho @eq:chao-logistic-derivative. Nếu $x_n = \frac12$ hoặc $x_n = 1$, thì một điểm sau đó của quỹ đạo bằng $0$. Vậy quỹ đạo tránh các điểm này, và công thức đúng với mọi $n$. Khi đó
$$ \frac1n \log \bigl| (L^n)'(x) \bigr| = \log 2 + \frac{1}{2n} \log \bigl( x_n (1 - x_n) \bigr) - \frac{1}{2n} \log \bigl( x (1 - x) \bigr) , $$
và $x_n(1 - x_n) \le \frac14$, nên $\bar\lambda(x) \le \log 2$. Quỹ đạo không thể ở gần $0$ và $1$ mãi mãi. Từ gần $1$ nó đi tới gần $0$, và gần $0$ nó tăng ít nhất theo hệ số $3$ sau mỗi bước, vì $L(y) \ge 3y$ với $y \le \frac14$. Vậy $x_n(1 - x_n) \ge \eta > 0$ với vô hạn $n$, và $\bar\lambda(x) = \log 2$. Trên một chu trình $x_n(1 - x_n)$ chỉ nhận hữu hạn giá trị dương, nên giới hạn tồn tại.
:::

@fig:chao-lyapunov-logistic chỉ ra số mũ của họ logistic bên dưới biểu đồ rẽ nhánh của nó. Nó âm trên thác và trong các cửa sổ, nơi tập hút là một chu trình. Nó chạm $0$ tại mỗi phép lật, nơi nhân tử của chu trình đi qua $-1$. Phần lớn các tham số sau $\mu_\infty$ cho một số mũ dương, và $\mu = 4$ cho $\log 2$.

::: figure fig:chao-lyapunov-logistic {fig=n10-chao-lyapunov-logistic panels=1 width=1.0}
Ở trên: biểu đồ rẽ nhánh của $f_\mu$ với $2.8 \le \mu \le 4$. Ở dưới: số mũ Lyapunov $\lambda(\mu)$, trung bình của $\log |f_\mu'(x_k)|$ trên $4000$ bước của quỹ đạo của $0.3$ sau $2000$ bước, tại $600$ tham số, cắt ở $-2$. Nó bằng $0$ tại các phép lật $\mu_1 = 3$ và $\mu_2 = 3.449$, âm trong các cửa sổ trắng, và dương trên phần lớn miền hỗn loạn.
:::

Trong $\mathbb{R}^d$ đạo hàm của $F^n$ tại $x$ là một tích các ma trận, theo quy tắc dây chuyền:
$$ DF^n(x) = DF(x_{n-1}) \cdots DF(x_1) \, DF(x_0) . $$ {#eq:chao-product}
Một vectơ $v$ tăng với tốc độ $\lambda(x, v) = \lim \frac1n \log |DF^n(x) v|$. Các hướng khác nhau có thể có các tốc độ khác nhau. Định lý Oseledets [@oseledets1968] nói rằng với hầu hết mọi điểm theo một độ đo bất biến, các giới hạn tồn tại và nhận nhiều nhất $d$ giá trị $\lambda_1 \ge \cdots \ge \lambda_d$, các số mũ Lyapunov. Tổng $\lambda_1 + \cdots + \lambda_j$ là tốc độ tăng của các thể tích $j$ chiều. Nói riêng $\lambda_1 + \cdots + \lambda_d$ là trung bình của $\log |\det DF|$ dọc theo quỹ đạo.

Không thể tính trực tiếp tích @eq:chao-product: mọi cột đều quay về phía hướng nhanh nhất, và các phần tử bị tràn số. Phân tích QR giữ các hướng tách biệt. Bắt đầu với $Q_0 = I$, và ở mỗi bước phân tích $DF(x_k) Q_k = Q_{k+1} R_{k+1}$, với $Q_{k+1}$ trực giao và $R_{k+1}$ tam giác trên có đường chéo dương. Khi đó $DF^n(x) = Q_n R_n \cdots R_1$. Một tích các ma trận tam giác trên có đường chéo là tích các đường chéo. $j$ cột đầu tiên của nó sinh ra ảnh của $j$ hướng tọa độ đầu tiên, và thể tích $j$ chiều của ảnh là tích của $j$ phần tử đường chéo đầu tiên. Vậy
$$ \lambda_j \approx \frac1n \sum_{k=1}^{n} \log (R_k)_{jj} . $$ {#eq:chao-qr}

::: algorithm alg:chao-lyapunov (Các số mũ Lyapunov bằng các bước QR)
1. đầu vào: một ánh xạ $F$ của $\mathbb{R}^d$ và ma trận Jacobi $DF$ của nó, một điểm đầu $x$, một số $T$ bước chuyển tiếp và một số $n$ bước
2. lặp lại $T$ lần: $x \leftarrow F(x)$
3. $Q \leftarrow I$; $S_1, \ldots, S_d \leftarrow 0$
4. lặp lại $n$ lần: $M \leftarrow DF(x) \, Q$; trực chuẩn hóa các cột của $M$ bằng quá trình Gram-Schmidt, giữ lại độ dài $r_j$ của cột $j$ sau khi đã loại bỏ các cột trước; $Q \leftarrow$ kết quả; $S_j \leftarrow S_j + \log r_j$; $x \leftarrow F(x)$
5. trả về $S_1/n, \ldots, S_d/n$
:::

Hàm `Lyapunov` của gói `chaos` làm theo thuật toán.

```go file=examples/N10/chaos/chaos.go region=lyapunov
d := len(x)
for k := 0; k < transient; k++ {
    x = f(x)
}
q := make([][]float64, d) // the columns of Q, start from the identity
for j := range q {
    q[j] = make([]float64, d)
    q[j][j] = 1
}
sum := make([]float64, d)
for k := 0; k < n; k++ {
    J := jac(x)
    for j := range q { // replace each column v by J v
        v := make([]float64, d)
        for i := range v {
            v[i] = dot(J[i], q[j])
        }
        q[j] = v
    }
    for j, r := range qr(q) {
        sum[j] += math.Log(r)
    }
    x = f(x)
}
for j := range sum {
    sum[j] /= float64(n)
}
return sum
```

Các phép thử kiểm tra nó trên ba ánh xạ. Ánh xạ con mèo có $DF = A$ ở mọi nơi, và các số mũ là $\pm \log \frac{3 + \sqrt5}{2} = \pm 0.96242$. Ánh xạ logistic tại $\mu = 4$ cho $0.6931 = \log 2$. Ánh xạ Hénon $H(x, y) = (1 - a x^2 + y, \, b x)$ với $a = 1.4$ và $b = 0.3$, mà @sec:chao-attractors nghiên cứu, có $\det DH = -b$, nên $\lambda_1 + \lambda_2 = \log 0.3$. Các số mũ tính được là $0.4195$ và $-1.6235$.

Với một dòng, $DF$ được thay bằng đạo hàm của dòng, đạo hàm này giải phương trình biến phân của N4 dọc theo nghiệm. `LyapunovFlow` tích phân hệ và phương trình biến phân của nó cùng nhau bằng phương pháp Runge-Kutta, và nó làm một bước QR sau mỗi $\tau$ bước. Với hệ Lorenz với $h = 0.005$ và thời gian $4000$ nó cho
$$ \lambda_1 = 0.908 , \qquad \lambda_2 = -0.0001 , \qquad \lambda_3 = -14.5745 . $$
Các lần chạy ngắn hơn hoặc một bước lớn hơn làm $\lambda_1$ thay đổi giữa $0.90$ và $0.91$, nên chỉ hai chữ số thập phân đầu tiên của nó là chắc chắn. Số mũ ở giữa thuộc về hướng của dòng, dọc theo hướng đó hai điểm của cùng một nghiệm không lại gần nhau cũng không tách xa nhau, nên nó bằng $0$. Tổng là $-13.6667$, độ phân kỳ $-(\sigma + 1 + \beta) = -\frac{41}{3}$ của trường vectơ, như công thức Liouville đòi hỏi. Theo số mũ thứ nhất, một sai số $10^{-8}$ sẽ đạt tới $1$ sau khoảng $\log(10^8)/0.908 = 20$ đơn vị thời gian. Trong @fig:chao-opening nó mất $32$: số mũ là một trung bình dài hạn, và sự giãn dọc theo một đoạn ngắn của một nghiệm có thể khác xa nó.

::: check chk:chao-lyapunov
1. Tìm số mũ của điểm bất động $p_\mu = 1 - 1/\mu$ của $f_\mu$, và các tham số tại đó nó bằng $0$.
2. Các số mũ Lyapunov của một ánh xạ tuyến tính $x \mapsto Mx$ với $M = \operatorname{diag}(3, \frac12)$ là gì?
3. Tại sao @alg:chao-lyapunov bắt đầu bằng một giai đoạn chuyển tiếp?
:::
