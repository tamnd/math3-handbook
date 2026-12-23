---
title: Phương pháp Newton trong không gian Banach
source: content/N3-real-analysis/11-banach-derivatives/08-bder-newton.md
source_hash: "51623bc0"
translator: agent
reviewed_by: ""
---

Chứng minh của định lý hàm ngược giải $f(x) = y$ với đạo hàm cố định $A = Df(a)$. Phương pháp Newton thay vào đó dùng đạo hàm tại điểm hiện tại. N1 đã chứng minh rằng nó hội tụ bậc hai với các hàm thực (@thm:newton-quadratic). Cùng chứng minh đó dùng được trong các không gian Banach, với bất đẳng thức giá trị trung bình thay cho công thức Taylor.

## Hội tụ bậc hai

Cho $f \colon U \to Y$ thuộc lớp $C^1$. Bước Newton từ $x \in U$ với $Df(x)$ khả nghịch là
$$ N(x) = x - Df(x)^{-1} f(x) . $$ {#eq:bder-newton-step}
Trong thực hành ta không tính nghịch đảo. Ta giải phương trình tuyến tính $Df(x) s = -f(x)$ để tìm bước $s$, và đặt $N(x) = x + s$.

::: theorem thm:bder-newton (Phương pháp Newton hội tụ bậc hai)
Cho $X$ và $Y$ là các không gian Banach, cho $U \subseteq X$ mở, cho $f \colon U \to Y$ thuộc lớp $C^1$, và cho $p \in U$ với $f(p) = 0$ và $Df(p)$ khả nghịch. Đặt $\beta = \lVert Df(p)^{-1} \rVert$, cho $B(p, \rho) \subseteq U$, và cho $Df$ là Lipschitz trên $B(p, \rho)$ với hằng số $L > 0$. Đặt $r = \min(\rho, 1/(4\beta L))$. Khi đó với mỗi $x_0 \in B(p, r)$, các bước lặp Newton $x_{k+1} = N(x_k)$ được xác định, nằm trong $B(p, r)$ và thỏa mãn
$$ \lVert x_{k+1} - p \rVert \le 2 \beta L \, \lVert x_k - p \rVert^2 \le \tfrac12 \lVert x_k - p \rVert . $$ {#eq:bder-newton-quadratic}
Vậy $x_k \to p$.
:::

::: proof
Cho $x \in B(p, r)$. Khi đó $\lVert Df(x) - Df(p) \rVert \le L \lVert x - p \rVert < 1/(4\beta)$. Theo @prop:bder-inverse-operators, $Df(x)$ khả nghịch với
$$ \lVert Df(x)^{-1} \rVert \le \frac{\beta}{1 - \frac14} = \frac{4\beta}{3} . $$
Vì $f(p) = 0$,
$$ N(x) - p = Df(x)^{-1} \big( Df(x)(x - p) - f(x) + f(p) \big) = Df(x)^{-1} \big( f(p) - f(x) - Df(x)(p - x) \big) . $$
Hình cầu $B(p, r)$ là lồi. Trên đoạn thẳng từ $x$ đến $p$ ta có $\lVert Df(z) - Df(x) \rVert \le L \lVert x - p \rVert$, nên @eq:bder-mean-value với $T = Df(x)$ cho
$$ \lVert f(p) - f(x) - Df(x)(p - x) \rVert \le L \lVert x - p \rVert^2 . $$
Do đó $\lVert N(x) - p \rVert \le \frac{4\beta}{3} L \lVert x - p \rVert^2 \le 2\beta L \lVert x - p \rVert^2$. Vì $\lVert x - p \rVert < 1/(4\beta L)$, vế phải nhiều nhất là $\frac12 \lVert x - p \rVert$, nên $N(x) \in B(p, r)$. Quy nạp theo $k$ cho @eq:bder-newton-quadratic.
:::

Cận @eq:bder-newton-quadratic có nghĩa là số chữ số đúng tăng khoảng gấp đôi sau mỗi bước, một khi sai số đã nhỏ. Đặt $e_k = 2\beta L \lVert x_k - p \rVert$. Khi đó $e_{k+1} \le e_k^2$, nên $e_k \le e_0^{2^k}$.

Định lý giả thiết có một nghiệm $p$. Một định lý của Kantorovich chứng minh rằng nghiệm tồn tại, với các giả thiết chỉ kiểm tra tại điểm xuất phát $x_0$. Nó cũng cho bán kính của một hình cầu chứa nghiệm.

::: theorem thm:bder-kantorovich (Kantorovich)
Cho $X$ và $Y$ là các không gian Banach, cho $U \subseteq X$ mở, và cho $f \colon U \to Y$ thuộc lớp $C^1$ với $Df$ là Lipschitz trên $U$ với hằng số $L$. Cho $x_0 \in U$ với $Df(x_0)$ khả nghịch, và đặt $\beta = \lVert Df(x_0)^{-1} \rVert$ và $\eta = \lVert Df(x_0)^{-1} f(x_0) \rVert$. Đặt
$$ h = \beta L \eta \le \tfrac12 , \qquad t^* = \frac{1 - \sqrt{1 - 2h}}{\beta L} , $$
và cho hình cầu đóng $\bar B(x_0, t^*)$ nằm trong $U$. Khi đó các bước lặp Newton từ $x_0$ được xác định, nằm trong $\bar B(x_0, t^*)$, và hội tụ tới một nghiệm $p$ của $f(p) = 0$ trong hình cầu này.
:::

Ta không chứng minh định lý này ở đây. Chứng minh so sánh các bước lặp với phương pháp Newton cho đa thức bậc hai thực $q(t) = \frac12 \beta L t^2 - t + \eta$, có nghiệm nhỏ hơn là $t^*$ (@exr:bder-kantorovich). Số $\eta$ là độ dài của bước Newton đầu tiên. Vậy một bước đầu ngắn, một $\beta$ nhỏ và một $L$ nhỏ cùng nhau cho một nghiệm gần $x_0$.

## Một bài toán biên trên lưới

Ta trở lại $-u'' = \lambda e^u$ với $u(0) = u(1) = 0$, từ @ex:bder-integral-equation. Chọn $n$ điểm trong $x_i = i h$ với $h = 1/(n + 1)$, và thay $u''(x_i)$ bằng sai phân cấp hai. Với $u_0 = u_{n+1} = 0$, bài toán trở thành hệ $F(u) = 0$ trong $\mathbb{R}^n$, trong đó
$$ F_i(u) = \frac{-u_{i-1} + 2 u_i - u_{i+1}}{h^2} - \lambda e^{u_i} \qquad (i = 1, \dots, n) . $$
Đạo hàm $DF(u)$ là ma trận ba đường chéo với $2/h^2 - \lambda e^{u_i}$ trên đường chéo và $-1/h^2$ ngay cạnh nó. Một hệ ba đường chéo có thể được giải bằng phép khử với khoảng $8n$ phép toán, không phát sinh phần tử khác không mới.

::: algorithm alg:bder-newton (Phương pháp Newton cho bài toán rời rạc)
1. cho $\lambda$, $n$, một điểm xuất phát $u \in \mathbb{R}^n$ và một dung sai $\tau$
2. đặt $h = 1/(n + 1)$
3. lặp lại
4. | đặt $f_i = -F_i(u)$ với $i = 1, \dots, n$
5. | đặt $b_i = 2/h^2 - \lambda e^{u_i}$ và $a_i = c_i = -1/h^2$ với $i = 1, \dots, n$
6. | giải hệ ba đường chéo với các đường chéo $a$, $b$, $c$ và vế phải $f$ để tìm $s$
7. | đặt $u = u + s$
8. cho đến khi $\lVert s \rVert_\infty \le \tau$
9. trả về $u$
:::

Chương trình Go `newtonbvp` làm theo thuật toán. Các bước 4 đến 7 là những dòng sau, trong đó `SolveTridiag` là phép khử của bước 6.

```go file=examples/N3/newtonbvp/newtonbvp.go region=step
f := Residual(lambda, u)
for i := 0; i < n; i++ {
    a[i] = -1 / (h * h)
    b[i] = 2/(h*h) - lambda*math.Exp(u[i])
    c[i] = -1 / (h * h)
    f[i] = -f[i]
}
s, err := SolveTridiag(a, b, c, f)
if err != nil {
    return res, err
}
for i := range u {
    u[i] += s[i]
}
```

Với $\lambda = 1$ và $n = 99$, chương trình tìm được hai nghiệm, cho thấy trong @fig:bder-newton-bvp. Từ điểm xuất phát $u = 0$, độ dài các bước là $0.1395$, $1.045 \cdot 10^{-3}$, $6.02 \cdot 10^{-8}$ và sau đó khoảng $10^{-16}$, và chuẩn max của $F$ là $1$, $1.02 \cdot 10^{-2}$, $6.28 \cdot 10^{-7}$ và $4.39 \cdot 10^{-13}$. Các tỉ số $1.045 \cdot 10^{-3} / 0.1395^2 = 0.054$ và $6.02 \cdot 10^{-8} / (1.045 \cdot 10^{-3})^2 = 0.055$ gần như bằng nhau, như @eq:bder-newton-quadratic dự báo. Nghiệm có $u(\tfrac12) = 0.140541$. Nó khác nghiệm đúng của phương trình vi phân $1.42 \cdot 10^{-6}$ tại các điểm lưới, một sai số cỡ $h^2$ do sai phân cấp hai.

::: figure fig:bder-newton-bvp {fig=n3-bder-newton-bvp width=0.95}
Bài toán $-u'' = e^u$, $u(0) = u(1) = 0$ trên $99$ điểm trong. (a) Hai nghiệm, với giá trị lớn nhất $0.1405$ và $4.0915$. (b) Phương pháp Newton từ $u_0 = 12 x(1 - x)$. Các bước lặp $u_1$ và $u_2$ có giá trị lớn nhất $5.80$ và $4.94$, và các bước lặp tiếp tục đi tới nghiệm trên, vẽ màu đen.
:::

Nghiệm trên có $u(\tfrac12) = 4.0915$. Phương pháp Newton tìm được nó từ một điểm xuất phát gần nó: từ $12 x(1 - x)$, giá trị lớn nhất của các bước lặp là $3$, $5.80$, $4.94$, $4.46$, $4.15$, $4.094$ và $4.091$, và chín bước đạt tới dung sai $10^{-12}$. Từ $10 x(1 - x)$, các bước lặp đi tới nghiệm dưới. Cận của @thm:bder-newton đúng gần một nghiệm, và nó không nói gì về điểm xuất phát dẫn tới mỗi nghiệm.

Một phương pháp đơn giản hơn giữ một ma trận cho mọi bước, như chứng minh của định lý hàm ngược. Phép lặp điểm bất động $T u_{k+1} = \lambda e^{u_k}$, trong đó $T$ là ma trận của sai phân cấp hai, là một ánh xạ co gần nghiệm dưới. @fig:bder-quadratic so sánh nó với phương pháp Newton. Sai số của nó giảm theo thừa số $0.1145$ sau mỗi bước, nên nó cần khoảng mười lăm bước để đạt tới mức sai số làm tròn, mức mà phương pháp Newton đạt được trong ba bước. Nó chỉ tìm được nghiệm dưới, vì nó không là ánh xạ co gần nghiệm trên.

::: figure fig:bder-quadratic {fig=n3-bder-quadratic width=0.62}
Các sai số $\max_i |u_k(x_i) - u(x_i)|$ đối với nghiệm dưới, từ $u_0 = 0$, trên thang lôgarit. Phương pháp Newton (chấm) có các sai số $0.1405$, $1.0 \cdot 10^{-3}$ và $6.0 \cdot 10^{-8}$, rồi đạt tới mức sai số làm tròn. Phép lặp điểm bất động (ô vuông) thu thêm khoảng một chữ số mỗi bước, với tỉ số $0.1145$.
:::

::: check chk:bder-newton
1. Viết một bước Newton cho $f(A) = A^2 - C$ trên $L(X)$, trong đó bước $S$ giải một phương trình tuyến tính theo $S$. Phương trình đó là gì?
2. Trong @thm:bder-newton, cho $\beta = 1$, $L = 2$ và $\lVert x_0 - p \rVert = 0.1$. Chặn $\lVert x_3 - p \rVert$.
3. Với bài toán rời rạc khi $\lambda = 0$, chứng minh rằng một bước Newton từ một điểm xuất phát bất kỳ cho nghiệm $u = 0$.
:::
