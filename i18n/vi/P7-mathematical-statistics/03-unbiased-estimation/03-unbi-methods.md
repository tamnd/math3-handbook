---
title: "Ba cách tìm ước lượng tốt nhất"
source: content/P7-mathematical-statistics/03-unbiased-estimation/03-unbi-methods.md
source_hash: "7a351e5b"
translator: agent
reviewed_by: ""
---

Nếu $T$ là đầy đủ và đủ, ta chỉ cần một hàm của $T$ có đúng trung bình cần có (@thm:unbi-convex-loss).

## Giải phương trình

::: example ex:unbi-bernoulli (Các đa thức từ những lần tung đồng xu)
Cho $X$ là số mặt ngửa trong $n$ lần tung với xác suất ngửa $p \in (0, 1)$. Thống kê này đủ và đầy đủ. Với mọi $\eta$, trung bình
$$ E_p \, \eta(X) = \sum_{x=0}^n \eta(x) \binom{n}{x} p^x (1 - p)^{n - x} $$
là một đa thức của $p$ có bậc không quá $n$. Ngược lại, với $m \le n$, thống kê $\binom{X}{m}/\binom{n}{m}$ có trung bình $p^m$, vì nó là tỉ lệ các tập gồm $m$ lần tung chỉ có mặt ngửa. Vậy $\psi(p)$ có một ước lượng không chệch khi và chỉ khi $\psi$ là một đa thức bậc không quá $n$.

- Với $n \ge 2$ và $p(1 - p) = p - p^2$, ước lượng không chệch tốt nhất là $\frac{X}{n} - \frac{X(X - 1)}{n(n - 1)} = \frac{X(n - X)}{n(n - 1)}$. Sau $7$ mặt ngửa trong $10$ lần tung, nó là $\frac{7 \cdot 3}{90} = 0.2333$.
- Thời gian chờ trung bình $\frac1p$ để có một mặt ngửa không có ước lượng không chệch nào: nó không bị chặn khi $p \to 0$, còn một đa thức thì bị chặn.
:::

::: proposition prop:unbi-tanks (Số sê-ri lớn nhất) {lean="none: Mathlib không có thống kê đầy đủ"}
Từ các số $1, \ldots, N$, ta rút một mẫu gồm $n$ số không lặp lại, và mỗi tập gồm $n$ số có cùng xác suất. Ở đây $n$ đã biết còn $N \in \{n, n + 1, \ldots\}$ thì chưa biết. Gọi $M$ là số lớn nhất trong mẫu.

1. Thống kê $M$ là đủ và đầy đủ.
2. Thống kê $( 1 + \frac1n ) M - 1$ là ước lượng không chệch tốt nhất của $N$, với phương sai $\frac{(N - n)(N + 1)}{n(n + 2)}$.
:::

::: proof
Xác suất của một tập $x$ có phần tử lớn nhất $M(x)$ là $\binom{N}{n}^{-1}$ nếu $M(x) \le N$, và là $0$ nếu không. Vậy $M$ là đủ theo @thm:smod-factorization. Có $\binom{m - 1}{n - 1}$ tập có phần tử lớn nhất là $m$, do đó
$$ P_N(M = m) = \binom{m - 1}{n - 1} \Big/ \binom{N}{n} , \qquad m = n, \ldots, N . $$ {#eq:unbi-tanks}
Cho $E_N g(M) = 0$ với mọi $N \ge n$. Với $N = n$, điều này nói rằng $g(n) = 0$. Nếu $g(n) = \cdots = g(N - 1) = 0$, thì $E_N g(M) = 0$ chỉ còn lại số hạng với $m = N$, và xác suất của số hạng này là dương. Vậy $g(N) = 0$, và $M$ là đầy đủ.

Để tính trung bình, dùng $m \binom{m - 1}{n - 1} = n \binom mn$ và @thm:hockey-stick: $E_N M = n \binom{N + 1}{n + 1} / \binom Nn = \frac{n(N + 1)}{n + 1}$. Vậy ước lượng này không chệch, và theo @thm:unbi-convex-loss nó là tốt nhất. Cũng như vậy, $m(m + 1) \binom{m - 1}{n - 1} = n(n + 1) \binom{m + 1}{n + 1}$ cho $E_N M(M + 1) = \frac{n(N + 1)(N + 2)}{n + 2}$. Do đó $\operatorname{Var}_N M = \frac{n(N + 1)(N - n)}{(n + 1)^2 (n + 2)}$. Nhân với $(1 + \frac1n)^2$.
:::

Nếu số lớn nhất trong $4$ số là $60$, thì ước lượng là $60 \cdot \frac54 - 1 = 74$. Với $N = 74$, độ lệch chuẩn của nó là $\sqrt{70 \cdot 75/24} = 14.8$ (@fig:unbi-tanks). Người ta đã làm những ước lượng như vậy từ các số sê-ri trong Chiến tranh thế giới thứ hai [@ruggles1947].

::: figure fig:unbi-tanks {fig=p7-unbi-tanks width=0.8}
Phân phối của số lớn nhất trong bốn số lấy từ $1, \ldots, 74$. Giá trị $60$ (đường nét đứt) là trung bình của phân phối này, và nó cho ước lượng $74$.
:::

## Lấy kỳ vọng có điều kiện

Lấy một ước lượng không chệch $\delta$ bất kỳ và tính $E(\delta \mid T)$. Với $n$ số đếm Poisson, lấy hàm chỉ thị của $\{X_1 = 0\}$. Khi biết $S = s$, mỗi hạt tránh giây đầu tiên với xác suất $1 - \frac1n$. Vậy $P(X_1 = 0 \mid S) = (1 - \frac1n)^S$.

::: example ex:unbi-normal-chance (Một xác suất dưới một phân phối chuẩn)
Cho $X_1, \ldots, X_n$ độc lập có phân phối $N(\theta, 1)$, $n \ge 2$. Ta muốn tìm xác suất $P_\theta(X_1 \le c) = \Phi(c - \theta)$ với một $c$ cố định. Trung bình $\bar X$ là đủ và đầy đủ. Hiệu $X_1 - \bar X$ có phân phối $N(0, 1 - \frac1n)$ và độc lập với $\bar X$. Vậy
$$ P(X_1 \le c \mid \bar X) = P ( X_1 - \bar X \le c - \bar X \mid \bar X ) = \Phi \Big( \sqrt{\tfrac{n}{n - 1}} \, (c - \bar X) \Big) $$ {#eq:unbi-normal-chance}
là ước lượng không chệch tốt nhất. Ước lượng hợp lý cực đại là $\Phi(c - \bar X)$, không có thừa số đó.
:::

## Trừ đi một ước lượng của số 0

Khi không có thống kê đầy đủ, ta vẫn có thể làm cho $\delta + aU$ tốt hơn với một $U$ đã biết. Theo @eq:unbi-parabola, hệ số tốt nhất là $a = -E(\delta U)/E \, U^2$. Hệ số này thường không phụ thuộc vào tham số. Cho $X$ và $Y$ là hai phép đo độc lập, không chệch của $\theta$, với các phương sai đã biết $\sigma^2$ và $\tau^2$. Khi đó $X - Y$ ước lượng số 0. Hệ số tốt nhất là $-\frac{\sigma^2}{\sigma^2 + \tau^2}$, và
$$ X - \frac{\sigma^2}{\sigma^2 + \tau^2} (X - Y) = \frac{\tau^2 X + \sigma^2 Y}{\sigma^2 + \tau^2} $$
có các trọng số tỉ lệ với $\sigma^{-2}$ và $\tau^{-2}$.

## Một ước lượng tốt nhất mà vô dụng

::: example ex:unbi-useless (Ba giây im lặng)
Một giây cho một số đếm $X$ có phân phối Poisson với trung bình $\lambda$. Ta muốn tìm xác suất $e^{-3\lambda}$ để ba giây tiếp theo im lặng. Một ước lượng không chệch $\eta(X)$ phải thỏa mãn $\sum_x \eta(x) \frac{\lambda^x}{x!} = e^{\lambda} e^{-3\lambda} = e^{-2\lambda} = \sum_x (-2)^x \frac{\lambda^x}{x!}$ với mọi $\lambda > 0$. Như trong @ex:unbi-integers, các hệ số của hai chuỗi lũy thừa bằng nhau. Vậy
$$ \eta(X) = (-2)^X $$ {#eq:unbi-useless}
là ước lượng không chệch duy nhất, nên nó là tốt nhất. Với các số đếm $0, 1, 2, 3$, nó cho $1, -2, 4, -8$ làm ước lượng của một xác suất.
:::

::: check chk:unbi-methods
1. Tìm ước lượng không chệch tốt nhất của $p^2$ từ $7$ mặt ngửa trong $10$ lần tung. So sánh với $0.49$.
2. Số lớn nhất trong $4$ số là $4$. Ước lượng của $N$ trong @prop:unbi-tanks là bao nhiêu, và phương sai của nó là bao nhiêu nếu đó là giá trị đúng?
3. Với mười số đếm Poisson có tổng $S$, tìm ước lượng không chệch tốt nhất của $e^{-3\lambda}$. Nó có ích không?
:::
