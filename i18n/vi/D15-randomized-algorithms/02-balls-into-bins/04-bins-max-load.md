---
title: "Tải lớn nhất"
source: content/D15-randomized-algorithms/02-balls-into-bins/04-bins-max-load.md
source_hash: "8be47dfb"
translator: agent
reviewed_by: ""
---

Bỏ $n$ viên bi vào $n$ hộp. Tải trung bình là $1$, nhưng tải lớn nhất tăng theo $n$. Mục này chứng minh một cận trên với một ngưỡng tường minh: với xác suất ít nhất là $1 - \frac{1}{n}$, không hộp nào chứa $3\ln n/\ln \ln n$ viên bi hoặc hơn. Chứng minh chặn đuôi của một tải rồi lấy cận hợp trên $n$ hộp.

Với một hộp, ta có thể dùng @thm:bins-chernoff với $\mu = 1$. Một phép đếm trực tiếp cho một cận tốt hơn một chút, và chứng minh của nó ngắn hơn.

::: proposition prop:bins-max-load-upper (Cận trên của tải lớn nhất) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Bỏ $m = n$ viên bi vào $n \ge 3$ hộp như trong @def:bins-model, và gọi $X_j$ là tải của hộp $j$. Khi đó với mỗi hộp $j$ và mỗi số nguyên $M$ với $1 \le M \le n$,

$$ \mathbb{P}(X_j \ge M) \le \binom{n}{M} \frac{1}{n^M} \le \frac{1}{M!} \le \Bigl(\frac{e}{M}\Bigr)^{M} . $$ {#eq:bins-one-load}

Hơn nữa, tải lớn nhất thỏa mãn

$$ \mathbb{P}\Bigl(\max_j X_j \ge \frac{3 \ln n}{\ln \ln n}\Bigr) \le \frac{1}{n} . $$ {#eq:bins-max-load-upper}
:::

::: proof
Khẳng định thứ nhất. Nếu $X_j \ge M$ thì một tập $M$ viên bi nào đó nằm trong hộp $j$. Có $\binom{n}{M}$ tập gồm $M$ viên bi. Với một tập cố định, $M$ viên bi của nó nằm trong hộp $j$ với xác suất $n^{-M}$, vì các viên bi độc lập. Cận hợp (@thm:union-bound) cho bất đẳng thức thứ nhất. Bất đẳng thức thứ hai suy ra từ
$$ \binom{n}{M} = \frac{n(n-1)\cdots(n-M+1)}{M!} \le \frac{n^M}{M!} . $$
Với bất đẳng thức thứ ba, chuỗi $e^M = \sum_{k \ge 0} M^k/k!$ có số hạng $M^M/M!$, nên $M! \ge (M/e)^M$.

Khẳng định thứ hai. Đặt $\ell = \ln n$, $\lambda = \ln \ell$ và $x = 3\ell/\lambda$. Vì $n \ge 3$, ta có $\ell > 1$ và $\lambda > 0$, nên $x$ xác định. Ngoài ra $\lambda < \ell$, nên $x > 3$. Đặt $M = \lceil x \rceil$. Nếu $M > n$ thì biến cố $X_j \ge M$ là rỗng, nên ta có thể coi $M \le n$. Các tải là số nguyên, nên $\mathbb{P}(X_j \ge x) = \mathbb{P}(X_j \ge M) \le (e/M)^M$ theo khẳng định thứ nhất.

Hàm $y \mapsto y(1 - \ln y)$ có đạo hàm $-\ln y \le 0$ với $y \ge 1$. Vậy $(e/y)^y = e^{y(1 - \ln y)}$ giảm trên $[1, \infty)$, và $(e/M)^M \le (e/x)^x$. Còn phải chứng minh $(e/x)^x \le n^{-2}$, nghĩa là $x(\ln x - 1) \ge 2\ell$. Ở đây $\ln x = \ln 3 + \lambda - \ln \lambda$. Đặt $u = \lambda/3$. Một phép tính ngắn cho

$$ x(\ln x - 1) = \frac{3\ell}{\lambda}\bigl(\lambda + \ln 3 - \ln \lambda - 1\bigr) = 2\ell + \frac{3\ell}{\lambda}\bigl(u - \ln u - 1\bigr) . $$

Vì $\ln u \le u - 1$ với $u > 0$, số hạng cuối ít nhất là $0$. Vậy $\mathbb{P}(X_j \ge x) \le n^{-2}$ với mỗi $j$. Cận hợp trên $n$ hộp cho $\mathbb{P}(\max_j X_j \ge x) \le n \cdot n^{-2} = \frac{1}{n}$.
:::

Cận hợp không cần các biến cố độc lập. Các tải $X_1, \dots, X_n$ phụ thuộc nhau, vì tổng của chúng là $n$, nhưng chứng minh không bao giờ dùng một phân phối đồng thời. Nó chỉ dùng phân phối $\operatorname{Bin}(n, \frac{1}{n})$ của mỗi tải.

Chứng minh này còn xa mới chặt. Bảng dưới đây cho thấy $1/M!$ nhỏ hơn $n^{-2}$ rất nhiều tại $M = \lceil 3\ln n/\ln \ln n \rceil$. Hằng số $3$ làm cho phép tính ngắn, và mọi hằng số lớn hơn $1$ đều dùng được khi $n$ lớn. Với hằng số $1$, phát biểu sai: @sec:bins-poisson chứng minh rằng tải lớn nhất ít nhất là $\ln n/\ln \ln n$ với xác suất cao.

| $n$ | $3\ln n/\ln \ln n$ | $M$ | $\ln(1/M!)$ | $-2\ln n$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $10.7227$ | $11$ | $-17.50$ | $-13.82$ |
| $10^6$ | $15.7844$ | $16$ | $-30.67$ | $-27.63$ |
| $10^9$ | $20.5096$ | $21$ | $-45.38$ | $-41.45$ |

Số hạng chính $\ln n/\ln \ln n$ là $3.574$, $5.261$ và $6.837$ với ba giá trị này của $n$. Nó tăng chậm: tại $n = 10^{12}$ nó vẫn chỉ là $8.325$. @fig:bins-growth trong phần tổng quan của chương này vẽ nó.

::: example ex:bins-max-load-thousand (Một nghìn viên bi)
Cho $m = n = 1000$. Mỗi tải có phân phối $\operatorname{Bin}(1000, \frac{1}{1000})$. Các đuôi chính xác của nó là $\mathbb{P}(X_j \ge 4) = 0.0189268$, $\mathbb{P}(X_j \ge 5) = 0.00363688$, $\mathbb{P}(X_j \ge 6) = 0.00058807$ và $\mathbb{P}(X_j \ge 7) = 8.197 \cdot 10^{-5}$. Với $M = 4$, cận @eq:bins-one-load cho $\binom{1000}{4}/1000^4 = 0.0414171$ và $1/4! = 0.0416667$.

Số hộp kỳ vọng có tải ít nhất là $4$ bằng $1000 \cdot 0.0189268 = 18.9$. Trong lần chạy của @sec:bins-opening có $17$ hộp như vậy, trong đó $3$ hộp có tải $5$. Số hộp kỳ vọng có tải ít nhất là $7$ bằng $0.082$, nên theo cận hợp, tải lớn nhất nhiều nhất là $6$ với xác suất ít nhất là $0.918$. Ngưỡng của @prop:bins-max-load-upper là $10.72$. Cận đầu tiên của @eq:bins-one-load cho $\mathbb{P}(X_j \ge 11) \le 2.37 \cdot 10^{-8}$, so với giá trị chính xác $9.59996 \cdot 10^{-9}$.
:::

Cùng phép đếm này dùng được cho mọi số $m$ viên bi. Tải $X_j$ chỉ ít nhất là $M$ nếu một tập $M$ viên bi nào đó nằm trong hộp $j$, nên với $1 \le M \le m$

$$ \mathbb{P}(X_j \ge M) \le \binom{m}{M} \frac{1}{n^M} \le \frac{1}{M!}\Bigl(\frac{m}{n}\Bigr)^{M} \le \Bigl(\frac{em}{nM}\Bigr)^{M} . $$ {#eq:bins-one-load-m}

Với $n \ln n \le m \le 2n \ln n$ viên bi, @exr:bins-heavy chặn tải lớn nhất bằng @cor:bins-chernoff-forms.

::: pitfall pit:bins-mean-max (Trung bình không phải là giá trị lớn nhất)
Tải trung bình $m/n$ nói rất ít về tải lớn nhất khi $m/n$ nhỏ. Với $m = n$, trung bình là $1$ với mọi $n$, nhưng tải lớn nhất tiến ra vô cùng. Một hệ thống được thiết kế cho tải trung bình sẽ hỏng ở hộp đầy nhất.
:::

::: check chk:bins-max-load

1. Dùng @eq:bins-one-load để chặn xác suất để một hộp cố định nhận ít nhất $3$ trong $n$ viên bi.
2. Vì sao chứng minh được phép dùng cận hợp, dù các tải phụ thuộc nhau?
3. Với $n = 10^6$, @prop:bins-max-load-upper nói gì về tải lớn nhất?
:::
