---
title: Giải bằng chương trình
source: content/N4-ordinary-differential-equations/01-first-order/07-foe-numerics.md
source_hash: "b0301a6a"
translator: agent
reviewed_by: ""
---

Phần lớn các phương trình trong cuốn sách này không có công thức cho nghiệm, và ví dụ xuyên suốt $y' = y^2 - t$ là một trong số đó. Thay vào đó, một chương trình tính các giá trị xấp xỉ. N1 đã đưa ra hai phương pháp (@alg:euler-method và @alg:heun-method): [[euler-method|phương pháp Euler]] có cấp 1, nên chia đôi bước thì sai số giảm một nửa, và phương pháp Heun có cấp 2. Mục này bổ sung phương pháp mà phần lớn các chương trình dùng cho các bài toán không cứng, và thử ba phương pháp trên một phương trình có nghiệm đã biết.

## Phương pháp Runge-Kutta cổ điển

Phương pháp Euler lấy hệ số góc tại đầu mỗi bước. Phương pháp Heun lấy trung bình của các hệ số góc tại đầu bước và tại một điểm cuối được dự đoán. Phương pháp cấp 4 lấy bốn hệ số góc: một tại đầu bước, hai tại điểm giữa và một tại cuối bước.

::: algorithm alg:foe-rk4 (Phương pháp Runge-Kutta cổ điển)
1. đầu vào: hàm $f$, điểm xuất phát $(t_0, y_0)$, bước $h > 0$ và số bước $n$
2. với $k = 0, 1, \dots, n - 1$:
3. $\quad$ đặt $s_1 = f(t_k, y_k)$ và $s_2 = f(t_k + \tfrac12 h, y_k + \tfrac12 h s_1)$
4. $\quad$ đặt $s_3 = f(t_k + \tfrac12 h, y_k + \tfrac12 h s_2)$ và $s_4 = f(t_k + h, y_k + h s_3)$
5. $\quad$ đặt $y_{k+1} = y_k + \tfrac16 h (s_1 + 2 s_2 + 2 s_3 + s_4)$ và $t_{k+1} = t_0 + (k + 1) h$
6. trả về $y_0, y_1, \dots, y_n$
:::

Gói Go `rk` của tập này có ba phương pháp cho $y$ trong $\mathbb{R}^n$. Một trường là một hàm `Field` của $t$ và một lát cắt $y$, và một phương pháp thực hiện một bước. Các bước 3 tới 5 là những dòng sau của hàm `RK4`.

```go file=examples/N4/rk/rk.go region=rk4
k1 := f(t, y)
k2 := f(t+h/2, axpy(y, h/2, k1))
k3 := f(t+h/2, axpy(y, h/2, k2))
k4 := f(t+h, axpy(y, h, k3))
z := make([]float64, len(y))
for i := range y {
    z[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
}
return z
```

Ở đây `axpy(y, a, x)` là $y + a x$. Hàm `Solve` chạy một phương pháp trên lưới và là vòng lặp của bước 2.

```go file=examples/N4/rk/rk.go region=solve
h := (t1 - t0) / float64(n)
ts := make([]float64, n+1)
ys := make([][]float64, n+1)
ts[0], ys[0] = t0, append([]float64(nil), y0...)
for k := 0; k < n; k++ {
    ys[k+1] = m(f, ts[k], ys[k], h)
    ts[k+1] = t0 + float64(k+1)*h
}
return ts, ys
```

Các trọng số $\frac16, \frac26, \frac26, \frac16$ đến từ một quy tắc quen thuộc. Khi $f$ chỉ phụ thuộc vào $t$, phương trình là $y' = f(t)$ và nghiệm của nó là một tích phân. Khi đó $s_2 = s_3 = f(t_k + \frac12 h)$, và bước là
$$ y_{k+1} = y_k + \frac{h}{6} \Big( f(t_k) + 4 f\big(t_k + \tfrac{h}{2}\big) + f(t_k + h) \Big) , $$ {#eq:foe-rk4-simpson}
chính là [[simpson-rule|công thức Simpson]] trên $[t_k, t_k + h]$. Theo @thm:simpson-error, sai số của nó trên một bước không quá một hằng số nhân $h^5$, và trên $n = (t_1 - t_0)/h$ bước thì không quá một hằng số nhân $h^4$.

## Một phép thử với nghiệm đã biết

Với $y' = y$, $y(0) = 1$, giá trị chính xác tại $t = 1$ là $e$. Một bước của mỗi phương pháp nhân $y$ với một đa thức theo $h$:
$$ 1 + h , \qquad 1 + h + \frac{h^2}{2} , \qquad 1 + h + \frac{h^2}{2} + \frac{h^3}{6} + \frac{h^4}{24} . $$ {#eq:foe-rk-factors}
Đây là các đa thức Taylor bậc $1$, $2$ và $4$ của $e^h$. Với $h = 1/n$, giá trị tính được là lũy thừa bậc $n$ của thừa số đó. Bảng cho các sai số $|y_n - e|$ với $n$ bước có độ dài $h = 1/n$.

| $n$ | Euler | Heun | Runge-Kutta |
| --- | --- | --- | --- |
| 10 | $1.2454 \cdot 10^{-1}$ | $4.2010 \cdot 10^{-3}$ | $2.0843 \cdot 10^{-6}$ |
| 20 | $6.4984 \cdot 10^{-2}$ | $1.0908 \cdot 10^{-3}$ | $1.3580 \cdot 10^{-7}$ |
| 40 | $3.3218 \cdot 10^{-2}$ | $2.7788 \cdot 10^{-4}$ | $8.6662 \cdot 10^{-9}$ |
| 80 | $1.6797 \cdot 10^{-2}$ | $7.0127 \cdot 10^{-5}$ | $5.4731 \cdot 10^{-10}$ |
| 160 | $8.4463 \cdot 10^{-3}$ | $1.7614 \cdot 10^{-5}$ | $3.4385 \cdot 10^{-11}$ |

Mỗi lần $n$ tăng gấp đôi, sai số của phương pháp Euler chia cho khoảng $2$, của phương pháp Heun cho khoảng $4$, và của phương pháp Runge-Kutta cho khoảng $16$. Vậy trên bài toán này, ba phương pháp có cấp $1$, $2$ và $4$. Với $40$ bước, phương pháp cấp $4$ chính xác hơn phương pháp Euler với mười triệu bước, với cái giá là bốn lần tính $f$ mỗi bước. @fig:foe-rk-errors vẽ bảng trên các trục logarit, nơi một sai số $C h^p$ là một đường thẳng có hệ số góc $p$.

::: figure fig:foe-rk-errors {fig=n4-foe-rk-errors width=0.8}
Các sai số của bảng theo bước $h$, trên các trục logarit, với $h = 1/10, \dots, 1/320$. Các điểm của ba phương pháp nằm gần các đường thẳng có hệ số góc $1$ (Euler), $2$ (Heun) và $4$ (Runge-Kutta).
:::

Phép thử Go `TestOrder` của gói chạy ba phương pháp trên bài toán này và kiểm tra các cấp đo được. Phép thử `TestSpring` giải hệ $x' = v$, $v' = -x$ trong $\mathbb{R}^2$, có nghiệm là $(\cos t, -\sin t)$ với $x(0) = 1$, $v(0) = 0$. Các phương pháp chạy trên các hệ mà không cần thay đổi gì, vì các bước chỉ dùng tổng và bội của các vectơ. Chương 2 chỉ ra rằng mỗi phương trình cấp $n$ là một hệ gồm $n$ phương trình cấp một, nên cùng chương trình đó cũng giải được các phương trình cấp cao hơn.

::: pitfall pit:foe-blow-up-numerics
Một chương trình cho một con số tại mỗi bước, kể cả ở nơi không có nghiệm nào tồn tại. Nghiệm của $y' = y^2$, $y(0) = 1$ là $1/(1 - t)$, dần tới vô cực tại $t = 1$. Phương pháp Runge-Kutta với $h = 0.1$ cho $y(1) \approx 82.0$, và với $h = 0.05$ nó cho $y(1) \approx 164.0$. Cả hai đều hữu hạn, và không giá trị nào gần với một giá trị của nghiệm. Dấu hiệu của vấn đề là kết quả thay đổi nhiều khi $h$ giảm một nửa. Không nên tin một giá trị tính được khi chưa so sánh nó với một lần chạy với bước bằng một nửa.
:::

Bảng cho thấy cấp, nhưng nó không chứng minh được gì cho các phương trình khác. Vì sao sai số của một phương pháp cấp $p$ không quá một hằng số nhân $h^p$ trên một khoảng bị chặn, và hằng số đó phụ thuộc vào gì? Làm thế nào một chương trình có thể chọn bước của nó từ một ước lượng sai số? Đây là những câu hỏi của Chương 4, chương chứng minh rằng nghiệm phụ thuộc trơn vào dữ liệu của nó. Lý thuyết đó là điều làm cho các chặn sai số trở nên khả thi.

::: check chk:foe-numerics
1. Thực hiện một bước của phương pháp Runge-Kutta với $h = 1$ cho $y' = 2t$, $y(0) = 0$. Vì sao kết quả là chính xác?
2. Với $y' = -y$, $y(0) = 1$, tìm thừa số của một bước Runge-Kutta, và điều kiện đối với $h$ để các giá trị tính được giảm.
3. Một lần chạy với $n = 100$ cho $2.4512$ và một lần chạy với $n = 200$ cho $2.4513$, cả hai đều bằng phương pháp Runge-Kutta. Hãy ước lượng sai số của lần chạy thứ hai.
:::
