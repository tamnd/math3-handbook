---
title: Dữ kiện giải tích
source: content/N9-partial-differential-equations/01-examples-classification/06-pcl-kovalevskaya.md
source_hash: "bde1e753"
translator: agent
reviewed_by: ""
---

Với một phương trình vi phân thường có hệ số giải tích, giá trị ban đầu cho chuỗi lũy thừa của nghiệm. Định lý Cauchy-Kovalevskaya làm điều tương tự trên một mặt không đặc trưng.

## Hàm nhiều biến phức

Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở. Ta gọi $v \colon \Omega \to \mathbb{C}$ là chỉnh hình nếu nó liên tục và là một [[holomorphic-function|hàm chỉnh hình]] theo mỗi biến $x_j$ khi các biến còn lại cố định. Một hàm giải tích thực gần $0$ trong $\mathbb{R}^n$ mở rộng được thành một hàm chỉnh hình gần $0$ trong $\mathbb{C}^n$, vì chuỗi lũy thừa của nó hội tụ ở đó. Với $r > 0$, đặt
$$ P_r = \{ x \in \mathbb{C}^n : |x_j| < r \text{ với } j = 1, \dots, n \} , \qquad \lVert v \rVert_r = \sup_{x \in P_r} \max_i |v_i(x)| $$
với $v \colon P_r \to \mathbb{C}^N$. Với một hàm ma trận $A$ cỡ $N \times N$, đặt $\lVert A \rVert_r = \sup_{x \in P_r} \max_i \sum_l |A_{il}(x)|$. Khi đó $\lVert Av \rVert_r \le \lVert A \rVert_r \lVert v \rVert_r$.

::: lemma lem:pcl-loss (Một đạo hàm tốn một phần bán kính) {lean="none: thư viện này chỉ có kết quả cho một biến phức, chưa có cho đa đĩa"}
Cho $v \colon P_r \to \mathbb{C}^N$ chỉnh hình, và cho $0 < \varepsilon < r$. Khi đó mỗi $v_{x_j}$ chỉnh hình trên $P_r$. Nếu $\lVert v \rVert_r < \infty$ thì $\lVert v_{x_j} \rVert_{r - \varepsilon} \le \frac{1}{\varepsilon} \lVert v \rVert_r$.
:::

::: proof
Trước hết ta chứng minh bất đẳng thức. Cho $\lVert v \rVert_r < \infty$, $x \in P_{r - \varepsilon}$ và $0 < \rho < \varepsilon$. Như một hàm chỉ của biến $x_j$, mỗi thành phần $v_i$ chỉnh hình trên một tập mở chứa đĩa đóng bán kính $\rho$ tâm $x_j$. Ước lượng Cauchy (@thm:cif-estimates) cho $|\partial_{x_j} v_i(x)| \le \lVert v \rVert_r / \rho$. Cho $\rho \to \varepsilon$. Với khẳng định thứ nhất, cho $x$ gần một điểm $x^0 \in P_r$. Theo @thm:cif-derivative-formula, với một đường tròn nhỏ cố định $\Gamma$ tâm $x^0_j$,
$$ v_{x_j}(x) = \frac{1}{2\pi i} \oint_\Gamma \frac{v(x_1, \dots, \zeta, \dots, x_n)}{(\zeta - x_j)^2} \, d\zeta , $$
với $\zeta$ ở vị trí thứ $j$. Hàm dưới dấu tích phân liên tục theo $(\zeta, x)$ và chỉnh hình theo mỗi $x_l$. Vậy tích phân liên tục theo $x$, và nó chỉnh hình theo mỗi $x_l$ theo @prop:cif-integral-holomorphic.
:::

## Định lý

Cho $R > 0$. Cho $A_1, \dots, A_n$ và $B$ là các ma trận cỡ $N \times N$ có các phần tử là những hàm chỉnh hình bị chặn trên $P_R$. Đặt
$$ Lv = \sum_{j=1}^{n} A_j(x) v_{x_j} + B(x) v . $$ {#eq:pcl-operator}

::: theorem thm:pcl-kovalevskaya (Cauchy-Kovalevskaya, hệ tuyến tính) {lean="none: Mathlib has no Cauchy-Kovalevskaya theorem and no majorant method for power series in several variables"}
Cho $u_0 \colon P_R \to \mathbb{C}^N$ chỉnh hình và bị chặn, cho $0 < \delta < R$, và đặt
$$ C = \sum_{j=1}^{n} \lVert A_j \rVert_R + \delta \lVert B \rVert_R , \qquad T = \frac{\delta}{eC} \quad (T = \infty \text{ nếu } C = 0) . $$

1. Chuỗi
$$ u(t, x) = \sum_{k=0}^{\infty} \frac{t^k}{k!} L^k u_0(x) $$ {#eq:pcl-exponential-series}
hội tụ với $|t| < T$, $x \in P_{R - \delta}$, và hội tụ đều với $|t| \le T'$ nếu $T' < T$. Tổng chỉnh hình theo $(t, x)$, thỏa mãn $|u_i(t, x)| \le \frac{\lVert u_0 \rVert_R}{1 - |t|/T}$, và
$$ u_t = Lu , \qquad u(0, x) = u_0(x) . $$ {#eq:pcl-system}
2. Cho $w$ chỉnh hình với $|t| < T_1$, $x \in P_{r}$, trong đó $r \le R - \delta$, và cho $w$ thỏa mãn @eq:pcl-system ở đó. Khi đó $w = u$ với $|t| < \min(T, T_1)$ và $x \in P_r$.
:::

Đây là **định lý Cauchy-Kovalevskaya** cho các hệ tuyến tính. Với một ma trận $L$, chuỗi là $e^{tL} u_0$, và nó luôn hội tụ. Ở đây $L$ chứa các đạo hàm, và @fig:pcl-radius cho thấy chứng minh trả giá cho chúng như thế nào.

::: figure fig:pcl-radius {fig=n9-pcl-radius width=0.85}
Sự mất bán kính trong chứng minh, với $k = 5$. Mỗi lần dùng $L$ chuyển sang một đa đĩa nhỏ hơn. Mỗi bước trong $k$ bước có độ dài $\delta/k$, và chúng dẫn từ bán kính $R$ đến $R - \delta$.
:::

::: proof
Kế hoạch có bốn bước. Bước 1 đánh giá một lần dùng $L$. Bước 2 đánh giá $L^k u_0$ bằng cách chia phần mất $\delta$ cho $k$ bước. Bước 3 lấy tổng chuỗi, và Bước 4 chứng minh tính duy nhất.

Bước 1. Cho $v$ chỉnh hình và bị chặn trên $P_r$ với $r \le R$, và cho $0 < \varepsilon < r$. Theo @lem:pcl-loss, $Lv$ chỉnh hình trên $P_r$, và
$$ \lVert Lv \rVert_{r - \varepsilon} \le \Big( \frac{1}{\varepsilon} \sum_j \lVert A_j \rVert_R + \lVert B \rVert_R \Big) \lVert v \rVert_r . $$

Bước 2. Cố định $k \ge 1$ và đặt $\varepsilon = \delta/k$. Vì $\varepsilon \lVert B \rVert_R \le \delta \lVert B \rVert_R$, thừa số trong Bước 1 không quá $C/\varepsilon = Ck/\delta$. Đặt $r_i = R - i\delta/k$ với $i = 0, \dots, k$. Các hàm $L^i u_0$ chỉnh hình trên $P_R$. Bước 1 với $v = L^i u_0$, $r = r_i$ cho
$$ \lVert L^{i+1} u_0 \rVert_{r_{i+1}} \le \frac{Ck}{\delta} \lVert L^i u_0 \rVert_{r_i} , \qquad i = 0, \dots, k - 1 . $$
Ở đây $L^i u_0$ bị chặn trên $P_{r_i}$ theo bất đẳng thức ở bước trước. Sau $k$ bước,
$$ \lVert L^k u_0 \rVert_{R - \delta} \le \Big( \frac{Ck}{\delta} \Big)^k \lVert u_0 \rVert_R . $$ {#eq:pcl-power-bound}

Bước 3. Một số hạng của chuỗi $e^k = \sum_m k^m/m!$ là $k^k/k!$, nên $k^k \le e^k k!$. Với @eq:pcl-power-bound, với $x \in P_{R - \delta}$,
$$ \Big| \frac{t^k}{k!} (L^k u_0)_i(x) \Big| \le \frac{|t|^k}{k!} \cdot \frac{C^k e^k k!}{\delta^k} \lVert u_0 \rVert_R = \Big( \frac{|t|}{T} \Big)^k \lVert u_0 \rVert_R . $$ {#eq:pcl-term-bound}
Điều này cũng đúng với $k = 0$. Với $|t| \le T' < T$, chuỗi có một chuỗi trội hình học hội tụ. Vậy nó hội tụ đều, tổng liên tục, và có cận của phần 1. Theo @cor:cif-series, tổng chỉnh hình theo $t$ và theo mỗi $x_j$, và có thể lấy đạo hàm từng số hạng. Đạo hàm theo $t$ là
$$ u_t = \sum_{k=1}^{\infty} \frac{t^{k-1}}{(k-1)!} L^k u_0 = \sum_{k=0}^{\infty} \frac{t^k}{k!} L (L^k u_0) = L u . $$
Trong đẳng thức cuối, ta đã đưa $L$ ra ngoài tổng. Điều này được phép, vì $L$ chỉ chứa các đạo hàm cấp một theo các $x_j$ và các phép nhân với hàm của $x$. Tại $t = 0$, tổng bằng $u_0$.

Bước 4. Cho $w$ như trong phần 2. Theo @lem:pcl-loss, mọi đạo hàm của $w$ đều chỉnh hình, nên chúng liên tục và thứ tự lấy đạo hàm không quan trọng. Các hệ số của $L$ không chứa $t$. Vậy $\partial_t (Lw) = L(\partial_t w)$, và bằng quy nạp $\partial_t^k w = L^k w$. Tại $t = 0$, điều này là $\partial_t^k w(0, x) = L^k u_0(x)$. Vậy với $x$ cố định, các hàm $w$ và $u$ của $t$ có cùng chuỗi Taylor tại $0$, và chúng trùng nhau với $|t| < \min(T, T_1)$ theo @thm:cif-analytic.
:::

Một phép tịnh tiến cho định lý gần một điểm $x^0$ bất kỳ. Nếu các hệ số và $u_0$ là thực với $x$ thực thì mọi $L^k u_0$ cũng vậy, và $u$ là thực với $t$ thực. Vậy dữ kiện giải tích thực gần một điểm của $\mathbb{R}^n$ cho một nghiệm giải tích thực gần điểm đó.

::: example ex:pcl-laplace-system (Phương trình Laplace như một hệ)
Đặt $p = u_x$ và $q = u_y$ với một hàm điều hòa $u(x, y)$, và cho $y$ đóng vai trò của $t$. Khi đó $p_y = q_x$ và $q_y = -p_x$. Vậy $w = (p, q)$ thỏa mãn $w_y = A w_x$ với $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Ở đây $\lVert A \rVert = 1$ và $B = 0$, nên $C = 1$ với mọi $\delta$. Nếu dữ kiện chỉnh hình và bị chặn với $|x| < R$ thì nghiệm tồn tại với $|x| < R - \delta$ và $|y| < \delta/e$. Điều này không mâu thuẫn với @prop:pcl-hadamard. Cận của định lý dùng đĩa $|x| < R$ trong $\mathbb{C}$, và ở đó dữ kiện Hadamard lớn: $|\sin nx|$ gần bằng $\frac12 e^{nR}$ gần $x = iR$.
:::

## Các phương trình tổng quát hơn

::: remark rem:pcl-time-dependent (Hệ số phụ thuộc vào $t$, và một vế phải)
Cho các hệ số là những hàm chỉnh hình $A_j(t, x)$, $B(t, x)$. Thêm một biến $s$ và giải
$$ W_t = -W_s + \sum_j A_j(s, x) W_{x_j} + B(s, x) W , \qquad W(0, s, x) = u_0(x) . $$
Các hệ số của nó không chứa $t$. Khi đó $u(t, x) = W(t, t, x)$ thỏa mãn $u_t = W_t + W_s = \sum_j A_j(t, x) u_{x_j} + B(t, x) u$ và $u(0, x) = u_0(x)$. Một vế phải $f(t, x)$ cần thêm một ẩn hàm: ta viết nó thành $f \cdot u_{N+1}$, với phương trình $\partial_t u_{N+1} = 0$ và dữ kiện $u_{N+1} = 1$.
:::

::: corollary cor:pcl-second-order (Phương trình cấp hai) {lean="none: follows from the Cauchy-Kovalevskaya theorem, which Mathlib does not have"}
Cho $a_{ij}$, $b_i$, $e_i$, $d$, $g$ là các hàm chỉnh hình bị chặn trên $P_R$, và cho $u_0$, $u_1$ chỉnh hình trên $P_R$ với $u_0$, $\nabla u_0$ và $u_1$ bị chặn. Khi đó với mỗi $r < R$ có một $T > 0$ sao cho bài toán
$$ u_{tt} = \sum_{i,j} a_{ij} u_{x_i x_j} + \sum_i e_i u_{t x_i} + \sum_i b_i u_{x_i} + d u_t + g u , \qquad u(0, x) = u_0 , \ u_t(0, x) = u_1 $$ {#eq:pcl-ck-second}
có đúng một nghiệm chỉnh hình với $|t| < T$, $x \in P_r$.
:::

::: proof
Đặt $q = u_t$ và $p_i = u_{x_i}$. Một nghiệm của @eq:pcl-ck-second cho một nghiệm của hệ
$$ u_t = q , \qquad (p_i)_t = q_{x_i} , \qquad q_t = \sum_{i,j} a_{ij} (p_i)_{x_j} + \sum_i e_i q_{x_i} + \sum_i b_i p_i + d q + g u $$ {#eq:pcl-first-order-system}
với dữ kiện $u_0$, $\partial_{x_i} u_0$, $u_1$. Hệ này có dạng @eq:pcl-system với $N = n + 2$, nên theo @thm:pcl-kovalevskaya với $\delta = R - r$, nó có đúng một nghiệm chỉnh hình. Vậy @eq:pcl-ck-second có nhiều nhất một nghiệm. Ngược lại, cho $(u, p, q)$ là nghiệm của hệ. Khi đó $(p_i - u_{x_i})_t = q_{x_i} - q_{x_i} = 0$, và $p_i = u_{x_i}$ tại $t = 0$, nên $p_i = u_{x_i}$ với mọi $t$. Thế điều này và $q = u_t$ vào phương trình cuối, ta được @eq:pcl-ck-second.
:::

Một phương trình cấp $2$ giải được theo $u_{tt}$ khi và chỉ khi hệ số của $u_{tt}$ khác $0$, tức là khi mặt $t = 0$ không đặc trưng. Cùng phương pháp này dùng được cho cấp $m$. Một mặt giải tích không đặc trưng trở thành một mặt phẳng sau một phép đổi biến giải tích.

::: remark rem:pcl-nonlinear (Định lý phi tuyến, chỉ phát biểu)
Cho $F(t, x, u, p_1, \dots, p_n)$ giải tích thực gần $(0, 0, u_0(0), \nabla u_0(0))$ và cho $u_0$ giải tích thực gần $0$. Khi đó hệ $u_t = F(t, x, u, u_{x_1}, \dots, u_{x_n})$ với $u(0, x) = u_0(x)$ có đúng một nghiệm giải tích thực gần $(0, 0)$. Chứng minh so sánh chuỗi lũy thừa với chuỗi của một bài toán đơn giản hơn có các hệ số lớn hơn. Chứng minh có trong [@evans2010, Section 4.6] và [@john1982, Chapter 3], và @exr:pcl-majorants làm trường hợp tuyến tính.
:::

::: check chk:pcl-kovalevskaya
1. Với $u_t = 3u_x$, $n = N = 1$ và $\delta = 1$, tìm $C$ và $T$.
2. Chứng minh dùng ở đâu điều kiện $L$ chỉ chứa các đạo hàm cấp $1$ theo $x$?
3. Phương trình truyền nhiệt $u_t = u_{xx}$ có giải được gần $x = 0$ với dữ kiện giải tích $u(0, t)$ và $u_x(0, t)$ trên đường thẳng $x = 0$ không?
:::
