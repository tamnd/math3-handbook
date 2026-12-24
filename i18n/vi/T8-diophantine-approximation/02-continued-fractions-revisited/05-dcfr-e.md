---
title: "Liên phân số của e"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/05-dcfr-e.md
source_hash: "65738f41"
translator: agent
reviewed_by: ""
---

T1 đã phát biểu **liên phân số của $e$** mà không chứng minh (@sec:cfr-famous). Chứng minh trong mục này mở đầu cho một phương pháp xuyên suốt quyển này: các tích phân vừa nhỏ, vừa là tổ hợp của $1$ và $e$ với hệ số nguyên.

::: theorem thm:dcfr-e (Liên phân số của $e$) {lean="none: Mathlib has no continued fraction of e"}
Ta có $e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, \dots]$. Điều này có nghĩa là $a_0 = 2$, còn $a_{3n-2} = a_{3n} = 1$, $a_{3n-1} = 2n$ với $n \geq 1$.
:::

## Ba họ tích phân

Gọi $p_j/q_j$ là các phân số hội tụ của liên phân số trong định lý, và gọi $\xi$ là giá trị của nó. Ta chưa biết rằng $\xi = e$. Đặt $d_j = q_je - p_j$. Hệ thức truy hồi của các phân số hội tụ cũng đúng với $d_j$, nên $d_j = a_jd_{j-1} + d_{j-2}$ với $j \geq 1$, trong đó $d_{-1} = -1$ và $d_0 = e - 2$. Với $n \geq 0$, xét các tích phân
$$ \begin{aligned} A_n &= \int_0^1 \frac{x^n(x-1)^n}{n!}\,e^x\,dx, \\ B_n &= \int_0^1 \frac{x^{n+1}(x-1)^n}{n!}\,e^x\,dx, \\ C_n &= \int_0^1 \frac{x^n(x-1)^{n+1}}{n!}\,e^x\,dx . \end{aligned} $$ {#eq:dcfr-integrals}

Kế hoạch của chứng minh có bốn dòng.

1. Các hàm phụ trợ là ba hàm dưới dấu tích phân (@fig:dcfr-e-integrals).
2. Tích phân từng phần cho các hệ thức truy hồi, và chúng là các hệ thức truy hồi của các $d_j$. Vậy mỗi $\pm d_j$ là một trong các tích phân này.
3. Các tích phân này nhỏ, vì $\lvert x(x-1)\rvert \leq \frac14$ trên $[0, 1]$ và $n!$ lớn.
4. Vậy $q_je - p_j \to 0$, và $e$ là giới hạn của các phân số hội tụ của nó.

::: figure fig:dcfr-e-integrals {fig=t8-dcfr-e-integrals width=0.95}
Ba hàm dưới dấu tích phân của @eq:dcfr-integrals với $n = 1$ và $n = 2$. Các đường nét đứt đánh dấu cận $e/(n!\,4^n)$ cho độ lớn của chúng. Hai thang đo trên trục đứng khác nhau.
:::

::: proof
*Hệ thức truy hồi.* Ta chứng minh rằng với $n \geq 1$
$$ A_n = -B_{n-1} - C_{n-1}, \qquad B_n = -2nA_n + C_{n-1}, \qquad C_n = B_n - A_n . $$ {#eq:dcfr-e-recurrences}
Đẳng thức thứ ba đúng với các hàm dưới dấu tích phân, vì $x^n(x-1)^{n+1} = x^{n+1}(x-1)^n - x^n(x-1)^n$. Với đẳng thức thứ nhất, hàm $\frac{1}{n!}x^n(x-1)^ne^x$ bằng $0$ tại $0$ và tại $1$, nên tích phân của đạo hàm của nó bằng $0$. Đạo hàm đó là
$$ \frac{x^{n-1}(x-1)^n}{(n-1)!}e^x + \frac{x^n(x-1)^{n-1}}{(n-1)!}e^x + \frac{x^n(x-1)^n}{n!}e^x , $$
và ba phần có các tích phân $C_{n-1}$, $B_{n-1}$ và $A_n$. Với đẳng thức thứ hai, ta làm tương tự với $\frac{1}{n!}x^n(x-1)^{n+1}e^x$. Trong phần thứ nhất, phần có $x^{n-1}(x-1)^{n+1}/(n-1)!$, viết $(x-1)^{n+1} = x(x-1)^n - (x-1)^n$. Tích phân của phần này là $nA_n - C_{n-1}$. Hai phần còn lại cho $(n+1)A_n$ và $C_n = B_n - A_n$. Tổng là $2nA_n - C_{n-1} + B_n = 0$.

*So sánh.* Ta khẳng định rằng
$$ d_{3n-2} = A_n \ (n \geq 1), \qquad d_{3n-1} = -B_n, \qquad d_{3n} = -C_n \ (n \geq 0) . $$ {#eq:dcfr-e-errors}
Với $n = 0$, điều này đúng, vì $B_0 = \int_0^1xe^x\,dx = 1 = -d_{-1}$ và $C_0 = \int_0^1(x-1)e^x\,dx = 2 - e = -d_0$. Cho $n \geq 1$ và giả sử khẳng định đúng với $n - 1$. Dùng @eq:dcfr-e-recurrences và các thương riêng trong định lý, ta lần lượt được
$$ \begin{aligned} d_{3n-2} &= d_{3n-3} + d_{3n-4} = -C_{n-1} - B_{n-1} = A_n, \\ d_{3n-1} &= 2n\,d_{3n-2} + d_{3n-3} = 2nA_n - C_{n-1} = -B_n, \\ d_{3n} &= d_{3n-1} + d_{3n-2} = -B_n + A_n = -C_n . \end{aligned} $$

*Giới hạn.* Trên $[0, 1]$ ta có $\lvert x(x-1)\rvert \leq \frac14$ và $e^x \leq e$. Vậy mỗi tích phân trong ba tích phân có giá trị tuyệt đối không quá $\frac{e}{n!\,4^n}$, và $d_j \to 0$. Vì $q_j \geq 1$, ta có $\lvert e - p_j/q_j\rvert = \lvert d_j\rvert/q_j \to 0$. Vậy $e = \lim p_j/q_j = \xi$.
:::

Các tích phân $A_1 = e - 3$, $-B_1 = 3e - 8$ và $-C_1 = 4e - 11$ ứng với các phân số hội tụ $3$, $\frac83$ và $\frac{11}{4}$. Các phân số hội tụ đứng ngay trước một thương riêng lớn là tốt nhất. Chúng ứng với $A_n$: $\frac{19}{7}$, $\frac{193}{71}$, $\frac{2721}{1001}$ với $n = 2, 3, 4$.

## Các phân số đến gần e đến mức nào

::: corollary cor:dcfr-e-error (Cấp đúng của sai số) {lean="none: Mathlib has no continued fraction of e"}
Đặt $\ell(q) = \log\log q/\log q$ với $q \geq 3$. Có một số $c > 0$ sao cho $\lvert e - p/q\rvert > c\,\ell(q)/q^2$ với mọi số nguyên $p$ và $q \geq 3$. Bất đẳng thức $\lvert e - p/q\rvert < c'\ell(q)/q^2$ có vô hạn nghiệm nếu $c' > \frac12$, và chỉ có hữu hạn nghiệm nếu $c' < \frac12$.
:::

::: proof
Cho $3m - 2 \leq j \leq 3m$. Một bước với thương riêng $1$ nhân mẫu số với một thừa số nằm giữa $1$ và $2$, và bước với $2i$ nhân với một thừa số nằm giữa $2i$ và $2i + 1$. Vậy $\log q_j = \log m! + O(m) = m\log m + O(m)$, và $\log\log q_j = \log m + O(\log\log m)$. Do đó $m\,\ell(q_j) \to 1$.

Với $j = 3m - 2$, thương riêng tiếp theo là $2m$. Theo @thm:cfr-error, $q_j^2\lvert e - p_j/q_j\rvert$ nằm giữa $\frac{1}{2m+2}$ và $\frac{1}{2m}$. Vậy thương của nó với $\ell(q_j)$ tiến đến $\frac12$. Điều này cho vô hạn phân số với mỗi $c' > \frac12$. Với các $j$ khác, thương riêng tiếp theo là $1$, và $q_j^2\lvert e - p_j/q_j\rvert > \frac13$, trong khi $\ell(q_j) \to 0$.

Bây giờ cho $c' < \frac12$ và $\lvert e - p/q\rvert < c'\ell(q)/q^2$ với $p/q$ tối giản. Vì $\ell(q) \leq e^{-1} < 1$, sai số nhỏ hơn $\frac{1}{2q^2}$. Theo @thm:cfr-legendre-criterion, $p/q$ là một phân số hội tụ, và theo đoạn trên chỉ có hữu hạn phân số hội tụ như vậy. Nếu $p/q = (sp_j)/(sq_j)$ với $s \geq 2$, thì $q^2\lvert e - p/q\rvert = s^2q_j^2\lvert e - p_j/q_j\rvert$. Hàm $\ell$ giảm khi $q \geq 16$, nên $\ell(sq_j) \leq \ell(q_j)$ với $q_j$ lớn. Vậy lại chỉ có thể có hữu hạn $j$. Với mỗi chỉ số như vậy, $s^2q_j^2\lvert e - p_j/q_j\rvert < 1$ chỉ để lại hữu hạn $s$.

Vậy bất đẳng thức thứ nhất đúng với $c = \frac14$, trừ hữu hạn ngoại lệ. Sai số của các ngoại lệ đều dương, vì $e$ vô tỉ. Vậy một số $c > 0$ nhỏ hơn dùng được cho mọi phân số.
:::

Giới hạn này đến chậm. Với các phân số hội tụ tốt, $q^2\lvert e - p/q\rvert/\ell(q)$ là $0.572$ với $q = 7$, $0.415$ với $q = 71$ và $0.395$ với $q = 1001$.

## Xấp xỉ Padé

Nếu thay $e^x$ bằng $e^{zx}$ trong các tích phân, ta tìm được các hàm hữu tỉ gần $e^z$.

::: definition def:dcfr-pade (Xấp xỉ Padé)
Cho $f(z) = \sum_{k \geq 0} c_kz^k$ là một chuỗi lũy thừa, và cho $m, n \geq 0$. Một **xấp xỉ Padé** (Padé approximant) của $f$ có kiểu $(m, n)$ là một thương $P/Q$ của hai đa thức với $\deg P \leq m$, $\deg Q \leq n$, $Q \neq 0$. Ngoài ra, chuỗi lũy thừa $Q(z)f(z) - P(z)$ phải không có số hạng $z^k$ nào với $k \leq m + n$.
:::

Xấp xỉ này tồn tại: các điều kiện với $k > m$ là $n$ phương trình tuyến tính cho $n + 1$ hệ số của $Q$. Chúng có một nghiệm $Q \neq 0$, và $P$ là phần của $Qf$ đến $z^m$. Nó là duy nhất: nếu $P_1/Q_1$ là một xấp xỉ khác, thì $QP_1 - Q_1P = Q_1(Qf - P) - Q(Q_1f - P_1)$ chỉ có các số hạng trên $z^{m+n}$. Nhưng bậc của nó không quá $m + n$, nên nó bằng $0$.

::: proposition prop:dcfr-pade-exp (Các xấp xỉ Padé của hàm mũ) {lean="none: Mathlib has no approximants of Padé"}
Cho $m, n \geq 0$ và $g(x) = x^n(x-1)^m$. Đặt $N = m + n$ và
$$ Q(z) = \sum_{k=0}^{N}(-1)^kg^{(k)}(1)\,z^{N-k}, \qquad P(z) = \sum_{k=0}^{N}(-1)^kg^{(k)}(0)\,z^{N-k} . $$
Khi đó $P/Q$ là xấp xỉ của $e^z$ có kiểu $(m, n)$, và
$$ Q(z)e^z - P(z) = z^{N+1}\int_0^1 g(x)\,e^{zx}\,dx . $$
:::

::: proof
Lấy tích phân từng phần $N + 1$ lần. Với $z \neq 0$, việc này cho $\int_0^1ge^{zx}\,dx = \sum_{k=0}^{N}(-1)^kz^{-k-1}\bigl(g^{(k)}(1)e^z - g^{(k)}(0)\bigr)$, vì $g^{(N+1)} = 0$. Nhân với $z^{N+1}$. Hàm $g$ có một không điểm cấp $m$ tại $1$, nên trong $Q$ chỉ xuất hiện $k \geq m$, và $\deg Q \leq N - m = n$. Tương tự, $\deg P \leq m$. Số hạng với $k = N$ là $Q(0) = (-1)^NN! \neq 0$. Tích phân này là một chuỗi lũy thừa theo $z$, nên vế phải bắt đầu từ $z^{N+1}$ hoặc muộn hơn.
:::

Với $z = 1$, các tích phân $A_n$, $B_n$ và $C_n$ ứng với các kiểu $(n, n)$, $(n, n+1)$ và $(n+1, n)$. Vậy các phân số hội tụ của $e$ là giá trị tại $1$ của các xấp xỉ của $e^z$ ở gần đường chéo. Chương 10 dùng các xấp xỉ của $(1 - z)^{1/3}$ để có một cận cho $\sqrt[3]{2}$.

::: check chk:dcfr-e
1. Tính các phân số hội tụ của $e$ đến $\frac{19}{7}$ từ định lý.
2. Tính xấp xỉ Padé của $e^z$ có kiểu $(1, 1)$, rồi đặt $z = 1$.
3. Vì sao chứng minh của @thm:dcfr-e không dùng việc $e$ vô tỉ? Định lý nói gì về điều đó?
:::
