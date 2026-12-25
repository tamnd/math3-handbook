---
title: Sai số thuận và sai số ngược
source: content/C1-numerical-analysis/01-floating-point/06-flp-stability.md
source_hash: "f9bdce40"
translator: agent
reviewed_by: ""
---

Các tích phân
$$ I_n = \int_0^1 x^{n} e^{x - 1} \, dx , \qquad n = 0, 1, 2, \ldots $$ {#eq:flp-integrals}
thỏa mãn $I_0 = 1 - 1/e$ và $I_n = 1 - n I_{n - 1}$. Chạy hệ thức truy hồi chính xác này trong độ chính xác kép, và nó cho $I_{20} = -30.19$, dù mọi $I_n$ đều dương và $I_{20} < 1/21$. Mỗi bước có một sai số tương đối gần $u$. Để tìm nguyên nhân, ta cần hai cách đo một sai số.

## Hai thước đo sai số

Cho một thuật toán tính $\hat{y}$ như một giá trị xấp xỉ của $y = f(x)$, với $x \ne 0$ và $y \ne 0$.

::: definition def:flp-forward-backward (Sai số thuận và sai số ngược)
**Sai số thuận** tương đối của $\hat{y}$ là $\lvert \hat{y} - y \rvert / \lvert y \rvert$. **Sai số ngược** tương đối của $\hat{y}$ là
$$ \eta(\hat{y}) = \inf \Bigl\{ \frac{\lvert \Delta x \rvert}{\lvert x \rvert} : f(x + \Delta x) = \hat{y} \Bigr\} , $$ {#eq:flp-backward-error}
thay đổi tương đối nhỏ nhất của dữ liệu để $\hat{y}$ là kết quả chính xác. Nó bằng $+\infty$ nếu không có thay đổi nào như vậy. Với dữ liệu và kết quả trong $\mathbb{R}^n$ và $\mathbb{R}^m$, các giá trị tuyệt đối trở thành chuẩn.
:::

::: lean def:flp-forward-backward
:::

Sai số thuận hỏi đáp số sai đến đâu; sai số ngược hỏi đáp số đúng cho bài toán nào. Một thuật toán có sai số ngược không quá một bội vừa phải của $u$ với mọi dữ liệu thì có [[backward-stability|tính ổn định ngược]] của A2 (@def:nla-backward-stable).

::: example ex:flp-backward-sum (Sai số ngược của một tổng)
Theo @thm:flp-recursive-sum, tổng tính được là tổng chính xác của dữ liệu $x_i (1 + \theta_i)$ với $\lvert \theta_i \rvert \le \gamma_{n - 1}$. Trong chuẩn $\max_i \lvert \Delta x_i \rvert / \lvert x_i \rvert$, sai số ngược không quá $\gamma_{n - 1}$, nên phép cộng đệ quy là ổn định ngược. Một phép toán có sai số ngược không quá $u$ (@exr:flp-backward-subtraction).
:::

Một phản ví dụ: giá trị $0.77$ của $(1 - \cos x)/x^2$ trong @sec:flp-cancellation có sai số ngược vô hạn, vì $1 - \cos t \le t^2/2$ với mọi số thực $t$. Công thức đó không ổn định ngược. @fig:flp-error-model cho thấy hai sai số trong một hình.

::: figure fig:flp-error-model {fig=c1-flp-error-model width=0.9}
Dữ liệu $x$ trong không gian dữ liệu (bên trái) và kết quả $f(x)$ trong không gian kết quả (bên phải). Thuật toán trả về $\hat{y}$ thay cho $f(x)$ (mũi tên nét đứt $\hat{f}$). Sai số thuận là khoảng cách từ $f(x)$ đến $\hat{y}$. Sai số ngược là khoảng cách từ $x$ đến dữ liệu $\hat{x}$ với $f(\hat{x}) = \hat{y}$. Số điều kiện của $f$ chặn mức bên phải dịch chuyển khi bên trái dịch chuyển.
:::

## Quy tắc kinh nghiệm

Hình gợi ý rằng sai số thuận không quá số điều kiện nhân với sai số ngược. Điều này đúng đến bậc nhất.

::: theorem thm:flp-forward-backward (Sai số thuận từ sai số ngược)
Cho $f$ khả vi liên tục hai lần trên một khoảng quanh $x \ne 0$, với $f(x) \ne 0$, và cho $\hat{y} = f(x + \Delta x)$ với $\lvert \Delta x \rvert \le \eta \lvert x \rvert$. Khi đó có một hằng số $C$, phụ thuộc vào $f$ và $x$, sao cho với mọi $\eta$ đủ nhỏ
$$ \frac{\lvert \hat{y} - y \rvert}{\lvert y \rvert} \le \kappa_f(x) \, \eta + C \eta^2 . $$ {#eq:flp-rule}
:::

::: proof
Cho $\lvert f'' \rvert \le M$ trên $[x - \eta_0 \lvert x \rvert, x + \eta_0 \lvert x \rvert]$ nằm trong khoảng đó, và cho $\eta \le \eta_0$. Theo định lý Taylor với phần dư dạng Lagrange,
$$ f(x + \Delta x) - f(x) = f'(x) \Delta x + \tfrac{1}{2} f''(\xi) \Delta x^2 $$
với một $\xi$ nào đó nằm giữa $x$ và $x + \Delta x$. Chia cho $\lvert f(x) \rvert$ và dùng $\lvert \Delta x \rvert \le \eta \lvert x \rvert$:
$$ \frac{\lvert \hat{y} - y \rvert}{\lvert y \rvert} \le \Bigl\lvert \frac{x f'(x)}{f(x)} \Bigr\rvert \eta + \frac{M x^2}{2 \lvert f(x) \rvert} \eta^2 . $$
Thừa số đầu là $\kappa_f(x)$ theo @prop:flp-kappa-derivative, và $C = M x^2 / (2 \lvert f(x) \rvert)$.
:::

::: lean thm:flp-forward-backward
:::

Vậy một thuật toán ổn định ngược cho một sai số thuận khoảng $\kappa_f(x) \, u$, và không thuật toán nào có thể hứa hẹn ít hơn, vì dù sao dữ liệu cũng bị làm tròn. Một sai số thuận lớn đến từ một bài toán có điều kiện xấu hoặc từ một sai số ngược lớn, và định lý tách hai nguyên nhân này ra. Với một tổng, nó cho lại @eq:flp-sum-forward (@exr:flp-condition-examples). Đây là quy tắc @eq:nla-rule của A2 cho một biến.

## Một hệ thức truy hồi không ổn định

Trở lại với các tích phân @eq:flp-integrals. Hàm Go chạy hệ thức truy hồi theo chiều thuận.

```go file=examples/C1/floating/cancel.go region=recurrence
in := make([]float64, n+1)
in[0] = 1 - math.Exp(-1)
for k := 1; k <= n; k++ {
    in[k] = 1 - float64(float64(k)*in[k-1]) // multiplies the error by k
}
return in
```

::: proposition prop:flp-recurrence-unstable (Hệ thức truy hồi theo chiều thuận và chiều ngược)
Các tích phân @eq:flp-integrals thỏa mãn $I_n = 1 - n I_{n - 1}$ và $1/(n + 2) < I_n < 1/(n + 1)$ với $n \ge 1$. Nếu hệ thức truy hồi được chạy trong số học chính xác từ $I_0 + \varepsilon$, nó cho $I_n + (-1)^{n} n! \, \varepsilon$. Nếu hệ thức truy hồi $I_{k - 1} = (1 - I_k)/k$ được chạy từ $I_m + \varepsilon$ xuống đến $n < m$, nó cho $I_n + (-1)^{m - n} \varepsilon \, n!/m!$.
:::

::: proof
Tích phân từng phần cho
$$ I_n = \Bigl[ x^{n} e^{x - 1} \Bigr]_0^1 - n \int_0^1 x^{n - 1} e^{x - 1} \, dx = 1 - n I_{n - 1} , $$
và $I_0 = 1 - e^{-1}$. Với $0 < x < 1$, ta có $x < e^{x - 1} < 1$; nhân với $x^{n}$ và lấy tích phân để được cận. Các sai số $\varepsilon_n$ của hệ thức truy hồi thuận thỏa mãn $\varepsilon_n = -n \varepsilon_{n - 1}$, nên $\varepsilon_n = (-1)^{n} n! \, \varepsilon_0$. Theo chiều ngược, chúng thỏa mãn $\varepsilon_{k - 1} = -\varepsilon_k / k$, nên $\varepsilon_n = (-1)^{m - n} \varepsilon_m \, n!/m!$.
:::

::: lean prop:flp-recurrence-unstable
:::

Giá trị $I_0$ được lưu nhỏ hơn giá trị đúng $1.24 \cdot 10^{-17}$, và $20!$ nhân với lượng này là $30.24$, sai số của $I_{20}$ tính được đến bốn chữ số. Hệ thức truy hồi thuận không ổn định: ánh xạ $I_0 \mapsto I_{20}$ có số điều kiện trên $10^{19}$. Theo chiều ngược, thừa số là $n!/m!$, nên ngay cả giá trị đoán $I_m = 0$ cũng dùng được:

```go file=examples/C1/floating/cancel.go region=backward
in := make([]float64, m+1)
in[m] = 0 // wrong by less than 1/(m+1)
for k := m; k >= 1; k-- {
    in[k-1] = (1 - in[k]) / float64(k)
}
return in[:n+1]
```

Với $m = 60$, sai số tại $n = 25$ không quá $25!/(61 \cdot 60!) \approx 2 \cdot 10^{-59}$. Ví dụ Go in ra các giá trị thuận và ngược, và @fig:flp-recurrence vẽ chúng:

```text
 0    6.321206e-01  0.6321205588285577
 5    1.455329e-01  0.1455329405730786
10    8.387707e-02  0.0838770701033942
15    5.903379e-02  0.0590175408792978
17    5.719187e-02  0.0527711191689948
18   -2.945367e-02  0.0501198549580943
19    1.559620e+00  0.0477227557962091
20   -3.019239e+01  0.0455448840758181
25    1.927850e+08  0.0370862144237392
```

::: figure fig:flp-recurrence {fig=c1-flp-recurrence width=0.9}
Các giá trị $\lvert I_n \rvert$ với $n = 0, \dots, 25$, tính theo chiều thuận từ $I_0$ (các chấm) và theo chiều ngược từ giá trị đoán $I_{60} = 0$ (màu nhấn), cả hai trong độ chính xác kép. Các giá trị ngược đúng đến $2u$. Các giá trị thuận đi theo chúng đến khoảng $n = 10$, rồi đi theo đường nét đứt $1.24 \cdot 10^{-17} \, n!$, sai số của $I_0$ được lưu nhân với $n!$.
:::

Mô hình này trở lại trong cả tập sách: một hệ thức truy hồi, một phép lặp hay một phương pháp cho phương trình vi phân là ổn định khi nó làm tắt dần các sai số trước đó. Chương 11 biến điều này thành một định lý cho các phương pháp đa bước.

::: pitfall pit:flp-small-residual
Đừng hiểu một sai số ngược nhỏ là một sai số thuận nhỏ. Với một bài toán có điều kiện xấu, một đáp số đúng cho dữ liệu lân cận có thể ở xa đáp số đúng (@thm:flp-forward-backward).
:::

::: check chk:flp-stability
1. Chứng tỏ rằng tích tính được $\operatorname{fl}(xy)$ có sai số ngược không quá $u$, khi chỉ thay đổi $x$.
2. Tổng tính được của $1$ và $-1 + 2^{-52}$ trong độ chính xác kép là chính xác. Sai số thuận và sai số ngược của nó bằng bao nhiêu?
3. Với $m = 30$, sai số của hệ thức truy hồi ngược tại $n = 10$ nhỏ đến mức nào?
:::
