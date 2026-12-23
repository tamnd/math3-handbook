---
title: "Từ hình lập phương đến hình cầu"
source: content/N13-harmonic-analysis/01-maximal-function/04-hmx-comparison.md
source_hash: "6550a446"
translator: agent
reviewed_by: ""
---

Ta đã có cận yếu tốt nhất cho $M_d$. Để chuyển nó sang các trung bình có tâm, ta so sánh các tập, vì ta không so sánh được các hàm tại từng điểm. Với một hình lập phương $Q$, cho $2Q$ là hình lập phương có cùng tâm và cạnh gấp đôi. Cho $M_c f(x)$ là cận trên đúng của các trung bình của $|f|$ trên các hình lập phương có tâm $x$ và các cạnh song song với các trục. Tập $\{M_c f > \alpha\}$ là mở, như với các hình cầu.

::: proposition prop:hmx-compare (Các hình lập phương có tâm và các hình lập phương nhị phân) {lean="none: Mathlib không có hàm cực đại có tâm trên các hình lập phương"}
Cho $1 \le p < \infty$, $f \in L^p(\mathbb{R}^n)$ và $\alpha > 0$. Cho $Q_1, Q_2, \dots$ là các hình lập phương nhị phân tối đại mà trên đó trung bình của $|f|$ lớn hơn $\alpha$. Khi đó
$$ \{M_c f > 4^n \alpha\} \subseteq \bigcup_j 2Q_j , \qquad |\{M_c f > 4^n \alpha\}| \le 2^n |\{M_d f > \alpha\}| . $$ {#eq:hmx-compare}
:::

::: proof
Theo bất đẳng thức Hölder, trung bình của $|f|$ trên một hình lập phương $Q$ không quá $|Q|^{-1/p} \lVert f \rVert_p$. Vậy các hình lập phương có trung bình lớn hơn $\alpha$ có cạnh bị chặn, và các $Q_j$ tồn tại, rời nhau, và lấp đầy $\{M_d f > \alpha\}$ (@prop:hmx-dyadic-cubes).

Cho $x \notin \bigcup_j 2Q_j$, và cho $Q$ là một hình lập phương có tâm $x$ và cạnh $\ell$. Chọn số nguyên $k$ với $2^{k-1} \le \ell < 2^k$. Theo mỗi tọa độ $Q$ có độ dài nhỏ hơn $2^k$, nên nó gặp nhiều nhất hai khoảng nhị phân độ dài $2^k$. Do đó $Q$ gặp nhiều nhất $2^n$ hình lập phương nhị phân $R$ có cạnh $2^k$.

Không hình nào trong các $R$ này nằm trong một hình lập phương $Q_j$. Giả sử $R \subseteq Q_j$. Khi đó cạnh của $Q_j$ ít nhất là $2^k > \ell$. Hình lập phương $Q$ gặp $Q_j$, nên mỗi tọa độ của $x$ cách hình chiếu của $Q_j$ lên trục đó không quá $\frac{\ell}{2}$. Vì $\frac\ell2 < \frac12 \ell(Q_j)$, điểm $x$ nằm trong $2Q_j$, trái với cách chọn $x$.

Vậy không $R$ nào có trung bình lớn hơn $\alpha$, vì nếu có thì $R$ nằm trong một hình lập phương tối đại. Ta kết luận
$$ \frac{1}{|Q|} \int_Q |f| \, dy \le \frac{1}{\ell^n} \sum_R \int_R |f| \, dy \le \frac{2^n \cdot 2^{kn} \alpha}{\ell^n} \le 4^n \alpha , $$
vì $2^k \le 2\ell$. Do đó $M_c f(x) \le 4^n \alpha$. Đây là khẳng định thứ nhất của @eq:hmx-compare. Khẳng định thứ hai suy ra từ đó, vì độ đo của hợp không quá $\sum_j 2^n |Q_j| = 2^n |\{M_d f > \alpha\}|$.
:::

Một hình cầu $B_r(x)$ nằm trong hình lập phương có tâm $x$ và cạnh $2r$, và hình lập phương này nằm trong hình cầu đóng bán kính $r \sqrt n$. Vậy với mọi $x$
$$ Mf(x) \le \frac{2^n}{\omega_n} M_c f(x) , \qquad M_c f(x) \le \frac{\omega_n n^{n/2}}{2^n} Mf(x) . $$ {#eq:hmx-balls-cubes}
Cùng với @thm:hmx-dyadic, điều này chứng minh lại các cận cho $Mf$. Các hằng số lớn hơn trong N6, nhưng @eq:hmx-compare chỉ ra những hình lập phương làm công việc này, và Mục 1.6 dùng điều đó cho các hàm trọng.

## Các lưới dịch chuyển

Một hình lập phương nhỏ có thể nằm vắt qua một mặt thuộc về các hình lập phương nhị phân mọi cỡ. Khoảng $(-\varepsilon, \varepsilon)$ không nằm trong khoảng nhị phân nào cả. Một lưới thứ hai có các đầu mút xa các đầu mút của lưới thứ nhất sửa được điều này. Dấu của phép dịch của nó đổi từ thế hệ này sang thế hệ tiếp theo. @fig:hmx-shifted cho thấy cả hai lưới.

Với $\tau \in \{0, \frac13\}^n$, cho $\mathcal{D}^\tau_k$ là tập các hình lập phương $2^{-k} \big( j + (-1)^k \tau + [0, 1)^n \big)$ với $j \in \mathbb{Z}^n$, và cho $\mathcal{D}^\tau$ là hợp trên mọi $k \in \mathbb{Z}$. Khi đó $\mathcal{D}^0 = \mathcal{D}$.

::: lemma lem:hmx-shifted-grids (Các lưới dịch chuyển) {lean="none: thư viện này có các hình lập phương nhị phân, nhưng không có các lưới dịch chuyển"}
1. Với mỗi $\tau$ các hình lập phương của $\mathcal{D}^\tau$ có các tính chất 1 đến 4 của @prop:hmx-dyadic-cubes.
2. Với mỗi hình lập phương $Q$ có $\tau \in \{0, \frac13\}^n$ và $Q' \in \mathcal{D}^\tau$ với $Q \subseteq Q'$ và $\ell(Q') \le 6 \, \ell(Q)$.
:::

::: proof
*Phần 1.* Chỉ cần xét một tọa độ và $\tau = \frac13$. Đặt $\sigma = (-1)^k$. Các đầu mút của thế hệ $k$ là các số $2^{-k}( j + \frac\sigma3 )$. Một đầu mút của thế hệ $k - 1$ là $2^{-k+1} ( j - \frac\sigma3 ) = 2^{-k} ( 2j - \sigma + \frac\sigma3 )$, vì $-\frac23 = -1 + \frac13$. Vậy nó cũng là một đầu mút của thế hệ $k$. Do đó mỗi khoảng của thế hệ $k - 1$ là hợp của hai khoảng của thế hệ $k$, và các tính chất khác suy ra từ đây như trước.

*Phần 2.* Cho $\ell = \ell(Q)$, và chọn $k$ với $3\ell < 2^{-k} \le 6\ell$. Theo một tọa độ, các đầu mút của thế hệ $k$ là $2^{-k}\mathbb{Z}$ với phép dịch $0$ và $2^{-k}(\mathbb{Z} \pm \frac13)$ với phép dịch $\frac13$. Một điểm của tập thứ nhất và một điểm của tập thứ hai cách nhau ít nhất $\frac13 2^{-k} > \ell$. Vậy với mỗi $i$, cạnh thứ $i$ của $Q$, một khoảng độ dài $\ell$, không thể chứa các đầu mút của cả hai loại. Cho $\tau_i$ là một phép dịch mà cạnh này không chứa đầu mút nào của nó. Khi đó cạnh này nằm trong một khoảng của thế hệ $k$ với phép dịch $\tau_i$. Tích của các khoảng này là một hình lập phương $Q' \in \mathcal{D}^\tau$ có cạnh $2^{-k}$.
:::

::: figure fig:hmx-shifted {fig=n13-hmx-shifted width=0.95}
Các đầu mút của các lưới với phép dịch $0$ (trên) và $\frac13$ (dưới), cho bốn thế hệ. Khoảng $I = [-0.1, 0.1]$ chứa điểm $0$, là một đầu mút của mỗi thế hệ của lưới thứ nhất. Trong lưới thứ hai $I$ nằm trong $[-\frac16, \frac13)$, và độ dài $\frac12$ của khoảng này nhỏ hơn $6 \cdot 0.2$.
:::

Theo phần 1, @thm:hmx-dyadic đúng với mỗi lưới $\mathcal{D}^\tau$, với hàm cực đại $M^\tau$ của nó và cùng chứng minh. Theo phần 2, một trung bình trên một hình lập phương $Q$ chứa $x$ không quá $6^n$ lần trung bình trên một hình lập phương $Q' \ni x$ của một trong các lưới. Vậy $6^n \max_\tau M^\tau f(x)$ là một cận cho các trung bình của $|f|$ trên mọi hình lập phương chứa $x$, và $2^n$ hàm cực đại nhị phân kiểm soát mọi hình lập phương tại mỗi điểm. @exr:hmx-two-shifts cho thấy một lưới là không đủ.

## Một phía của một điểm

Trên đường thẳng ta cũng có thể chỉ nhìn sang phải. Cho $M_+ f(x)$ là cận trên đúng của các trung bình của $|f|$ trên các khoảng $(x, x + h)$ với $h > 0$, và cho $M_- f$ được định nghĩa tương tự với các khoảng $(x - h, x)$. F. Riesz phát hiện rằng cận yếu cho $M_+$ là một đẳng thức. Cho $F(x) = \int_0^x |f| \, dy - \alpha x$. Trung bình trên $(x, x + h)$ lớn hơn $\alpha$ khi và chỉ khi $F(x + h) > F(x)$. Hãy hình dung đồ thị của $F$ như một dãy núi, với mặt trời ở tận bên phải. Một điểm $x$ nằm trong bóng nếu có một điểm ở bên phải nó cao hơn. Vậy $\{M_+ f > \alpha\}$ là tập nằm trong bóng.

::: lemma lem:hmx-rising-sun (Bổ đề mặt trời mọc) {lean="none: Mathlib không có hàm cực đại một phía"}
Cho $f \in L^1(\mathbb{R})$ và $\alpha > 0$. Tập $E = \{M_+ f > \alpha\}$ là mở, và nó là một hợp đếm được các khoảng mở bị chặn rời nhau $(a_j, b_j)$ với
$$ \int_{a_j}^{b_j} |f| \, dy = \alpha (b_j - a_j) . $$ {#eq:hmx-rising-interval}
Nói riêng
$$ \alpha \, |\{M_+ f > \alpha\}| = \int_{\{M_+ f > \alpha\}} |f| \, dy . $$ {#eq:hmx-rising-sun}
:::

Đây là **bổ đề mặt trời mọc**, và chứng minh của nó là @exr:hmx-rising-sun. Tia sáng chạm một đỉnh núi tại $b_j$ đi qua phía trên một thung lũng và gặp lại đồ thị tại $a_j$, ở cùng độ cao. Vậy $F(a_j) = F(b_j)$, như trong @fig:hmx-rising-sun, và đây là @eq:hmx-rising-interval.

::: figure fig:hmx-rising-sun {fig=n13-hmx-rising-sun width=0.95}
Hàm $F(x) = \int_0^x f \, dy - 2x$ với hàm bậc thang $f$ có các giá trị $0, 0, 1, 4, 0, 0, 3, 0$ trên $[0, 8)$. Ánh sáng đến từ bên phải. Các bóng nằm trên $(1.5, 4)$ và $(5.5, 7)$, có tổng độ dài $4$, và tích phân của $f$ trên chúng là $8 = 2 \cdot 4$.
:::

Điểm $x$ cắt một khoảng mở chứa nó thành hai phần, và trung bình trên khoảng là một trung bình có trọng số của các trung bình trên hai phần. Theo chiều ngược lại, các khoảng $(x - \varepsilon, x + h)$ tiến gần tới $(x, x + h)$. Vậy trên đường thẳng
$$ \widetilde{M}f(x) = \max\big( M_+ f(x), M_- f(x) \big) , \qquad |\{\widetilde{M}f > \alpha\}| \le \frac2\alpha \lVert f \rVert_1 . $$ {#eq:hmx-uncentred-line}
Khối đã cho thấy $2$ là tốt nhất có thể. Do đó $C = 2$ cũng đủ cho hàm có tâm, và số này tốt hơn hằng số $3$ của N6. Hàm một phía cũng thỏa mãn $\lVert M_+ f \rVert_p \le p' \lVert f \rVert_p$ với $1 < p < \infty$, vì chứng minh phần 2 của @thm:hmx-dyadic chỉ dùng bất đẳng thức trong phần 1.

::: check chk:hmx-comparison
1. Cho $n = 1$, $f = 1_{[0, 1)}$ và $\alpha = \frac18$. Tìm $\{M_d f > \alpha\}$, và so sánh độ dài của nó với độ dài của $\{M_c f > 4\alpha\}$.
2. Tìm một khoảng của $\mathcal{D}^{1/3}$ có độ dài không quá $6 \cdot 0.02$ và chứa $[0.99, 1.01]$.
3. Tìm $M_+ f$ với $f = 1_{[0, 1]}$, và kiểm tra @eq:hmx-rising-sun với $0 < \alpha < 1$.
:::
