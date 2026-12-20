---
title: Định lý Weierstrass, một lần nữa
source: content/N3-real-analysis/14-stone-weierstrass/01-sw-weierstrass.md
source_hash: "664f0a0e"
translator: agent
reviewed_by: ""
---

N1 đã chứng minh rằng mỗi hàm liên tục trên $[a, b]$ là giới hạn đều của các đa thức (@thm:weierstrass-approximation). Chứng minh đó dùng các đa thức Bernstein của @def:bernstein-polynomial. Mục này nhắc lại ý tưởng của chứng minh đó và đưa ra một chứng minh thứ hai, trong đó một tổng được thay bằng một tích phân.

## Ý tưởng của chứng minh Bernstein

Đa thức Bernstein $B_n f(x) = \sum_k f(k/n)\, b_{n,k}(x)$ là một trung bình của các giá trị của $f$ với các trọng số $b_{n,k}(x) \ge 0$ có tổng bằng $1$. Với $n$ lớn, hầu hết trọng số nằm trên các điểm $k/n$ gần $x$. Vậy $B_n f(x)$ gần một trung bình của các giá trị của $f$ gần $x$, và các giá trị này gần $f(x)$ khi $f$ liên tục đều. Mỗi trọng số là một đa thức theo $x$, nên $B_n f$ là một đa thức.

Ý tưởng đó cũng dùng được với một tích phân. Ta lấy trung bình $f$ gần $x$ theo một hàm trọng, gọi là một nhân, có khối lượng tập trung tại $0$. Nếu nhân là một đa thức, trung bình là một đa thức theo $x$.

## Các nhân Landau

Với $n \ge 1$ đặt
$$ Q_n(t) = c_n (1 - t^2)^n \quad (-1 \le t \le 1) , \qquad c_n = \Big( \int_{-1}^{1} (1 - t^2)^n \, dt \Big)^{-1} . $$ {#eq:sw-landau}
Đây là các [nhân Landau]{.idx}. @fig:sw-landau cho thấy ba nhân trong số đó. Chúng là các đa thức bậc $2n$, và hằng số $c_n$ làm cho tích phân bằng $1$.

::: figure fig:sw-landau {fig=n3-sw-landau width=0.85}
Các nhân Landau $Q_2$, $Q_8$ và $Q_{32}$ trên $[-1, 1]$. Mỗi nhân có tích phân bằng $1$. Các đỉnh là $c_2 = 0.9375$, $c_8 = 1.6692$ và $c_{32} = 3.2288$, và khối lượng tập trung gần $t = 0$ khi $n$ tăng.
:::

::: lemma lem:sw-landau-kernel (Các nhân Landau tập trung)
1. $Q_n \ge 0$ trên $[-1, 1]$, và $\int_{-1}^{1} Q_n = 1$.
2. $c_n < \sqrt n$.
3. Với $0 < \delta < 1$ và $\delta \le |t| \le 1$, ta có $Q_n(t) \le \sqrt n\, (1 - \delta^2)^n$. Cận này tiến tới $0$ khi $n \to \infty$.
:::

::: proof
Phần 1 đúng do cách chọn $c_n$. Với phần 2, bất đẳng thức Bernoulli (@ex:mvt-bernoulli) cho $(1 - t^2)^n \ge 1 - nt^2$ với $|t| \le 1$. Vế phải dương với $|t| < 1/\sqrt n$. Vậy
$$ \int_{-1}^{1} (1 - t^2)^n \, dt \ge 2 \int_0^{1/\sqrt n} (1 - nt^2) \, dt = \frac{4}{3\sqrt n} > \frac{1}{\sqrt n} , $$
và $c_n < \sqrt n$. Với phần 3, hàm $(1 - t^2)^n$ giảm theo $|t|$, nên $Q_n(t) \le c_n (1 - \delta^2)^n < \sqrt n\, (1 - \delta^2)^n$. Đặt $q = 1 - \delta^2 < 1$. Tỉ số của hai số hạng liên tiếp của $\sqrt n\, q^n$ tiến tới $q$, nên các số hạng tiến tới $0$.
:::

::: theorem thm:sw-weierstrass (Định lý Weierstrass bằng các nhân Landau)
Cho $f$ liên tục trên $[0, 1]$ với $f(0) = f(1) = 0$, và đặt $f = 0$ bên ngoài $[0, 1]$. Với $0 \le x \le 1$ đặt
$$ P_n(x) = \int_{-1}^{1} f(x + t)\, Q_n(t) \, dt . $$
Khi đó $P_n$ là một đa thức bậc nhiều nhất là $2n$, và $P_n \to f$ đều trên $[0, 1]$. Do đó mỗi hàm liên tục trên $[a, b]$ là giới hạn đều của các đa thức.
:::

::: proof
Hàm $f$ đã mở rộng liên tục trên $\mathbb{R}$, vì $f(0) = f(1) = 0$. Nó liên tục đều trên $[-1, 2]$ theo @thm:mcont-heine-cantor, và $|f| \le M$ với $M = \lVert f \rVert_\infty$.

Trước hết, $P_n$ là một đa thức. Cố định $x \in [0, 1]$ và đổi biến $u = x + t$. Hàm dưới dấu tích phân bằng không trừ khi $0 \le u \le 1$, và $[0, 1]$ nằm trong $[x - 1, x + 1]$, nên
$$ P_n(x) = \int_0^1 f(u)\, Q_n(u - x) \, du . $$
Khai triển $Q_n(u - x) = c_n \big(1 - (u - x)^2\big)^n$ thành $\sum_{j=0}^{2n} g_j(u)\, x^j$ với các đa thức $g_j$. Khi đó $P_n(x) = \sum_j a_j x^j$ với $a_j = \int_0^1 f(u) g_j(u) \, du$.

Tiếp theo là sự hội tụ. Cho $\varepsilon > 0$, và chọn $\delta \in (0, 1)$ với $|f(y) - f(z)| < \varepsilon/2$ khi $|y - z| < \delta$ và $y, z \in [-1, 2]$. Vì $\int Q_n = 1$,
$$ |P_n(x) - f(x)| = \Big| \int_{-1}^{1} \big( f(x + t) - f(x) \big) Q_n(t) \, dt \Big| \le \int_{|t| < \delta} \frac\varepsilon2 Q_n(t) \, dt + \int_{\delta \le |t| \le 1} 2M Q_n(t) \, dt . $$
Tích phân thứ nhất nhiều nhất là $\varepsilon/2$, và theo @lem:sw-landau-kernel tích phân thứ hai nhiều nhất là $4M\sqrt n\,(1 - \delta^2)^n$. Số này nhỏ hơn $\varepsilon/2$ với mọi $n$ đủ lớn, với một cận không phụ thuộc vào $x$.

Với một $g \in C[0, 1]$ tổng quát, hàm $f(x) = g(x) - g(0) - x\big(g(1) - g(0)\big)$ bằng không tại $0$ và $1$. Các đa thức gần $f$, cộng với hàm tuyến tính $g(0) + x(g(1) - g(0))$, thì gần $g$. Một khoảng $[a, b]$ được đưa về $[0, 1]$ bằng phép đổi biến trong chứng minh của @thm:weierstrass-approximation.
:::

::: lean thm:sw-weierstrass
:::

Chứng minh cần hai tính chất của nhân: nó là một đa thức, và khối lượng của nó tập trung tại $0$. Năm 1885, Weierstrass dùng nhân $e^{-t^2/s}$ của phương trình truyền nhiệt. Nhân này không phải là một đa thức, và ông thay nó bằng một phần của chuỗi lũy thừa của nó.

Với hàm lều $f(x) = \frac12 - |x - \frac12|$, sai số lớn nhất của $P_n$ xảy ra tại $x = \frac12$, với các giá trị $0.1839$, $0.0978$, $0.0496$ và $0.0249$ cho $n = 8$, $32$, $128$ và $512$. Tăng bậc lên bốn lần thì sai số giảm một nửa, như với các đa thức Bernstein trong N1. Đa thức Bernstein cùng bậc $2n$ có sai số bằng khoảng một nửa.

::: pitfall pit:sw-landau-ends
Điều kiện $f(0) = f(1) = 0$ là cần cho dạng này của chứng minh. Với $f = 1$ trên $[0, 1]$, phần mở rộng bằng $0$ có bước nhảy tại $0$ và $1$. Khi đó $P_n(0) = \int_0^1 Q_n = \frac12$ với mọi $n$, và $P_n$ không tiến tới $f$ tại hai đầu mút.
:::

::: check chk:sw-weierstrass
1. Tính $c_1$, và đa thức $P_1$ cho $f(x) = x(1 - x)$.
2. Giải thích vì sao chứng minh dùng tích phân $\int_{-1}^{1} Q_n = 1$, và dùng ở đâu.
3. Tính chất nào của các trọng số Bernstein $b_{n,k}(x)$ đóng vai trò của phần 3 trong @lem:sw-landau-kernel?
:::
