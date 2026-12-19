---
title: Bài tập
source: content/N10-dynamical-systems/11-ergodic-basics/exercises.md
source_hash: "7aad3760"
translator: agent
reviewed_by: ""
---

::: exercise exr:erg-periodic-average {level=1}
Cho $x$ là một điểm tuần hoàn chu kỳ $p$, và cho $J_x$ như trong @prop:erg-periodic-integral.

1. Chứng minh rằng $A_{mp} \varphi(x) = J_x(\varphi)$ với mọi $m \ge 1$.
2. Tìm $A_n \varphi(0)$ với mọi $n$, cho phép quay $R_{1/3}$ và $\varphi(x) = \cos 2\pi x$.
:::

::: exercise exr:erg-identity-integrals {level=1}
1. Tìm mọi tích phân bất biến của ánh xạ đồng nhất của một tập hữu hạn $\{1, \ldots, m\}$.
2. Chứng minh rằng mọi ánh xạ tuyến tính $J \colon C(X) \to \mathbb{R}$ dương với $J(1) = 1$ là một tích phân bất biến của ánh xạ đồng nhất của $X$. Khi nào ánh xạ đồng nhất là ergodic duy nhất?
:::

::: exercise exr:erg-n-sevenths {level=1}
1. Dãy $x_n = \frac n7 \bmod 1$ có phân bố đều không?
2. Tính $D_{70}^*$ cho $x_1, \ldots, x_{70}$ bằng @eq:erg-sorted, và chứng minh rằng $D_N^* \ge \frac1{14}$ với mọi $N \ge 1$.
:::

::: exercise exr:erg-benford-seven {level=2}
1. Chứng minh rằng tỉ lệ các $n \le N$ mà $2^n$ có chữ số đầu là $7$ dần tới $\log_{10} \frac87 = 0.05799$. Gói đếm được $5797$ giá trị $n$ như vậy với $N = 10^5$. Tìm $n$ nhỏ nhất.
2. Tìm giới hạn của tỉ lệ các $n \le N$ mà $2^n$ bắt đầu bằng hai chữ số $77$.
:::

::: exercise exr:erg-tent-average {level=2}
Cho $T(y) = 1 - |2y - 1|$ là ánh xạ lều và $h(y) = \sin^2(\pi y/2)$.

1. Tìm các trung bình của $\varphi(y) = y$ dọc theo quỹ đạo của $\frac15$.
2. Cho $y_k = T^k(y)$. Chứng minh rằng các trung bình của $\varphi(x) = x$ dọc theo quỹ đạo của $h(y)$ dưới $L$ là các trung bình của $h$ dọc theo quỹ đạo của $y$ dưới $T$.
3. Tính quỹ đạo của $0.3$ dưới $T$ trong số dấu phẩy động. Vì sao nó tới $0$ sau $55$ bước, và các trung bình của nó dần tới đâu?
:::

::: exercise exr:erg-unique-not-minimal {level=2}
1. Chứng minh rằng $f(x) = x/2$ trên $[0, 1]$ là ergodic duy nhất, với tích phân $\varphi \mapsto \varphi(0)$, và rằng $[0, 1]$ không là một tập cực tiểu.
2. Cho một đồng phôi của đường tròn là ergodic duy nhất và có đúng một điểm bất động.
:::

::: exercise exr:erg-logistic-invariance {level=2}
Cho $\rho$ là mật độ @eq:erg-logistic-density.

1. Chứng minh rằng $\int_0^c \rho \, dx = \frac2\pi \arcsin \sqrt c$ với $0 \le c \le 1$.
2. Chứng minh rằng $L^{-1}([0, c]) = [0, u] \cup [1 - u, 1]$ với $u = \frac12 (1 - \sqrt{1 - c})$, và rằng tập này có cùng khối lượng dưới $\rho$ như $[0, c]$. Điều này chứng minh tính bất biến của @prop:erg-logistic-density cho các khoảng, không cần ánh xạ lều.
:::

::: exercise exr:erg-doubling-many {level=2}
Cho $D(x) = 2x \bmod 1$ và $\varphi(x) = \cos 2\pi x$.

1. Chứng minh rằng $D$ có vô hạn tích phân bất biến.
2. Cho $x$ có các chữ số nhị phân $0^{m_1} (01)^{m_2} 0^{m_3} (01)^{m_4} \cdots$, trong đó $0^m$ là một khối gồm $m$ số không và $(01)^m$ là $m$ bản sao của $01$. Chứng minh rằng nếu $m_k$ tăng đủ nhanh, chẳng hạn $m_k = k!$, thì $A_n \varphi(x)$ có giới hạn trên $1$ và giới hạn dưới $-\frac12$.
:::

::: exercise exr:erg-kac-two-state {level=2}
Lấy xích của @ex:mk-two-state với $0 < a, b \le 1$, sao cho trạng thái thứ nhất chuyển sang trạng thái thứ hai với xác suất $a$ và trạng thái thứ hai chuyển sang trạng thái thứ nhất với xác suất $b$.

1. Bắt đầu tại trạng thái thứ nhất, tìm xác suất để lần quay lại đầu tiên mất đúng $k$ bước, với mỗi $k \ge 1$.
2. Chứng minh rằng thời gian quay lại trung bình là $1 + a/b = 1/q_1$, đúng như bổ đề Kac nói.
:::

::: exercise exr:erg-sqrt-n {level=2}
1. Cho $0 \le a < b \le 1$. Chứng minh rằng số các $n$ với $m^2 \le n < (m + 1)^2$ và $\sqrt n - m \in [a, b)$ là $2m(b - a) + O(1)$, với một chặn không phụ thuộc vào $m$.
2. Suy ra rằng $\sqrt n$ phân bố đều modulo $1$, với $D_N^* = O(1/\sqrt N)$.
3. Chứng minh rằng $\log n$ không phân bố đều modulo $1$.
:::

::: exercise exr:erg-compute {level=2 compute=true}
Dùng các hàm `Average`, `Discrepancy`, `Rotation`, `LeadingDigits` và `LeadingDigitsLog` của gói `ergodic`.

1. Tính $N D_N^*$ cho $k\alpha$, $k < N$, với $\alpha$ là số vàng và $\alpha = \sqrt2$, với $N = 10, 10^2, \ldots, 10^5$. Cái nào tăng nhanh hơn, và $N D_N^* / \log N$ có dáng điệu ra sao?
2. Đếm các chữ số đầu của $2^n$ với $n \le 10^5$ theo cả hai cách và tìm $n$ tại đó phần lẻ $n \log_{10} 2$ đến gần một $\log_{10} d$ nhất.
3. Cộng $10^7$ bản sao của $0.1$ có và không có phép cộng có bù, và so sánh cả hai tổng với $10^6$.
:::

::: exercise exr:erg-lean {level=2 lean=true}
Mathlib định nghĩa `birkhoffSum f g n x` là tổng của `g (f^[k] x)` trên `k ∈ Finset.range n`, và `birkhoffAverage` là tổng này chia cho `n`. Cho `x` là một điểm bất động của `f`, tức là `Function.IsFixedPt f x`. Chứng minh rằng `birkhoffSum f g n x = n • g x` bằng quy nạp theo `n`, với `birkhoffSum_succ_apply`. Sau đó tìm bổ đề `Function.IsFixedPt.birkhoffSum_eq` và kiểm tra rằng nó cho cùng một phát biểu.
:::

::: exercise exr:erg-krylov-limits {level=3}
1. Chứng minh lại @thm:erg-krylov-bogolyubov với $X = [0, 1]$, dùng các đơn thức $x^m$ thay cho dãy trù mật của @cor:sw-separable.
2. Cho $\varphi \in C(X)$ và $x \in X$. Chứng minh rằng mọi điểm giới hạn của dãy $A_n \varphi(x)$ là $J(\varphi)$ với một tích phân bất biến $J$ nào đó.
3. Suy ra rằng nếu mọi tích phân bất biến trùng nhau tại $\varphi$ thì $A_n \varphi$ hội tụ tại mọi điểm.
:::

::: exercise exr:erg-strictly-ergodic {level=3}
Cho $f$ là ergodic duy nhất với tích phân $J$.

1. Chứng minh @thm:erg-unique-uniform dưới dạng: với mọi $\varphi$ và $\varepsilon > 0$ có một $N$ với $|A_n \varphi(x) - J(\varphi)| < \varepsilon$ với mọi $n \ge N$ và mọi $x$.
2. Giả sử $J(\psi) > 0$ với mọi $\psi \ge 0$ không đồng nhất bằng $0$. Chứng minh rằng mọi quỹ đạo của $f$ đều trù mật.
3. Chứng minh chiều ngược lại của phần 2: nếu mọi quỹ đạo đều trù mật thì $J(\psi) > 0$ với mọi $\psi \ge 0$ không đồng nhất bằng $0$. Kiểm tra rằng cả hai tính chất đều không đúng với ánh xạ của @exr:erg-unique-not-minimal.
:::

::: exercise exr:erg-weyl-torus {level=3}
1. Phát biểu và chứng minh tiêu chuẩn Weyl cho các dãy trong xuyến $[0, 1)^2$, với các hàm $e^{2\pi i (k x + l y)}$, $(k, l) \ne (0, 0)$.
2. Chứng minh rằng $(n\alpha, n\beta)$ phân bố đều trong xuyến đúng khi $k\alpha + l\beta$ không là số nguyên với mọi cặp số nguyên $(k, l) \ne (0, 0)$.
3. Suy ra rằng quỹ đạo của @fig:erg-recurrence, với $\alpha = \sqrt2 - 1$ và $\beta = \sqrt3 - 1$, là trù mật, và rằng $(0, 0)$ là một điểm hồi quy.
:::

::: exercise exr:erg-recurrence-proofs {level=3}
1. Chứng minh @prop:erg-minimal-exists không dùng bổ đề Zorn. Cho $U_1, U_2, \ldots$ là một cơ sở đếm được của $X$. Dựng các tập đóng bất biến lồng nhau $Y_0 = X \supseteq Y_1 \supseteq \cdots$, trong đó $Y_m$ không gặp $U_m$ nếu có một tập con đóng bất biến khác rỗng của $Y_{m-1}$ cũng như vậy.
2. Cho $M$ là một tập cực tiểu, $x \in M$ và $U$ là một tập mở gặp $M$. Chứng minh rằng có một $N$ với $M \subseteq U \cup f^{-1}(U) \cup \cdots \cup f^{-N}(U)$.
3. Suy ra rằng các thời điểm $n$ với $f^n(x) \in U$ có các khoảng cách không quá $N + 1$. Một điểm như vậy là hồi quy đều.
:::

::: exercise exr:erg-weyl-paper {level=4 source=weyl1916}
Hãy đọc phần đầu bài báo năm 1916 của Weyl.

1. Weyl chứng minh tiêu chuẩn của ông với các hàm $e^{2\pi i k x}$ và một phép kẹp bằng các hàm liên tục. So sánh lập luận của ông với chứng minh của @thm:erg-weyl.
2. Weyl xét các đa thức $p(n)$ bằng quy nạp theo bậc, với một bước lấy hiệu. Hãy thực hiện chi tiết bước từ bậc $1$ lên bậc $2$, và qua đó hoàn thành phác thảo cho $n^2\alpha$ trong @sec:erg-weyl.
:::

::: exercise exr:erg-birkhoff-paper {level=4 source=birkhoff1927}
Hãy đọc Chương VII của cuốn sách năm 1927 của Birkhoff.

1. Birkhoff gọi một chuyển động là hồi quy khi mỗi cung của nó với một độ dài cố định đến gần mọi điểm của chuyển động trong khoảng $\varepsilon$. So sánh điều này với @def:erg-recurrent và với phần 3 của @exr:erg-recurrence-proofs.
2. Theo dõi chứng minh của Birkhoff rằng một tập đóng bất biến chứa một tập cực tiểu, được viết trước bổ đề Zorn. So sánh nó với @prop:erg-minimal-exists và với phần 1 của @exr:erg-recurrence-proofs.
:::
