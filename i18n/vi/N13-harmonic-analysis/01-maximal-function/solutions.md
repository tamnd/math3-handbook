---
title: "Lời giải"
source: content/N13-harmonic-analysis/01-maximal-function/solutions.md
source_hash: "dc1542de"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hmx-opening
1. Ta có $Mf(5) = \frac{1}{2 \cdot 5} = \frac{1}{10}$ và $\widetilde{M}f(5) = \frac15$.
2. Đúng với $0 < x < 1$. Tại $x = 0$ và $x = 1$ ta có $f = 1$ và $Mf = \frac12$. Ngoài $[0, 1]$ ta có $f = 0 < Mf$.
3. Phép thế $y \mapsto ry$ biến trung bình của $|g|$ trên $B_s(x)$ thành trung bình của $|f|$ trên $B_{rs}(rx)$, nên $Mg(x) = Mf(rx)$. Do đó $|\{Mg > \alpha\}| = r^{-n} |\{Mf > \alpha\}|$, và $\lVert g \rVert_1 = r^{-n} \lVert f \rVert_1$. Cận cho $g$ là cận cho $f$, với cùng hằng số.
:::

::: answer chk:hmx-dyadic
1. Đó là $[\frac14, \frac12)$, $[0, \frac12)$, $[0, 1)$ và $[0, 2)$.
2. Khoảng $[0, \frac12)$ chứa khối lượng tại $0$ mà không chứa khối lượng tại $\frac12$, nên $M_d^\mu f(0) = 1$. Một khoảng chứa $\frac12$ và $0$ thì chứa cả hai khối lượng, nên $M_d^\mu f(\frac12) = \frac{1}{1 + 3} = \frac14$.
3. Tích phân bên trong $\int_0^{g_A} \alpha^{p-2} \, d\alpha$ chỉ hữu hạn với $p > 1$. Chứng minh rằng $\lVert g_A \rVert_p$ hữu hạn dùng cùng tích phân đó.
:::

::: answer chk:hmx-weak-spaces
1. Điều kiện $e^{-x} > \alpha$ nghĩa là $x < \log \frac1\alpha$. Vậy $d_f(\alpha) = \log \frac1\alpha$ với $0 < \alpha < 1$, và $d_f(\alpha) = 0$ với $\alpha \ge 1$. Cả $\int_0^1 \log \frac1\alpha \, d\alpha$ và $\int_0^\infty e^{-x} \, dx$ đều là $1$.
2. Cả hai là $c \, \mu(E)^{1/p}$, vì $d_f(\alpha) = \mu(E)$ với $\alpha < c$ và $d_f(\alpha) = 0$ với $\alpha \ge c$.
3. Trên $(0, \frac12)$ ta có $|\log x| \ge \log 2$, nên hàm này không quá $\frac{1}{x \log 2}$, và nó thuộc $L^1$ yếu. Nó không thuộc $L^1$, vì $-\log |\log x|$ là một nguyên hàm và tiến tới $-\infty$ khi $x \to 0$.
:::

::: answer chk:hmx-comparison
1. Hàm $M_d f$ là $2^{-k}$ trên $[2^{k-1}, 2^k)$ với $k \ge 1$. Vậy $\{M_d f > \frac18\} = [0, 4)$, có độ dài $4$. Trên đường thẳng $M_c = M$, và $\{Mf > \frac12\} = (0, 1)$, có độ dài $1$. Mệnh đề cho phép $2 \cdot 4 = 8$.
2. Các đầu mút của thế hệ $4$ là $\frac{j}{16} + \frac{1}{48} = \frac{3j + 1}{48}$. Khoảng $[\frac{46}{48}, \frac{49}{48})$ chứa $[0.99, 1.01]$, và độ dài $\frac{1}{16} = 0.0625$ của nó không quá $0.12$.
3. Với $x < 0$ khoảng tốt nhất kết thúc tại $1$, và $M_+ f(x) = \frac{1}{1 - x}$. Trên $[0, 1)$ giá trị là $1$, và với $x \ge 1$ nó là $0$. Vậy $\{M_+ f > \alpha\} = (1 - \frac1\alpha, 1)$ có độ dài $\frac1\alpha$, và tích phân của $f$ trên nó là $1 = \alpha \cdot \frac1\alpha$.
:::

::: answer chk:hmx-besicovitch
1. Các điểm của đường tròn lệch khỏi $x_1$ một góc không quá $60°$ là $x_1$ và hai điểm kề nó. Cùng với khối lượng tại $0$ có bốn khối lượng.
2. Có thể không có hình cầu lớn nhất: cận trên đúng của $r$ trên $A_k$ không nhất thiết là một giá trị của $r$. Thừa số $\frac34$ cho $r_k < \frac43 r_i$, và phép đếm dùng cận này.
3. Khẳng định dành cho $\mu$-hầu khắp $x$, và đó là $x = 0$. Phân tích Lebesgue có $f(0) = 0$ và $\nu_s = \nu$. Công thức nói rằng $\frac{2r}{1} \to 0$, và điều này đúng.
:::

::: answer chk:hmx-endpoint
1. Có. Ở đây $|f| \log^+ |f| = \frac12 |x|^{-1/2} \log \frac{1}{|x|}$ trên $[-1, 1]$, và hàm này khả tích.
2. Ta có $Mw = 1$. Khi đó @eq:hmx-weighted-weak là cận yếu của N6 với một hằng số khác, và @eq:hmx-weighted-strong là cận trong $L^p$.
3. Các $Q_j$ rời nhau, nên các tích phân trên chúng có tổng không quá tích phân trên $\mathbb{R}^n$. Tập $\{Mf > \alpha\}$ được phủ bởi các hình lập phương $2Q_j$ chứ không phải bởi các $Q_j$. Hàm trọng có thể là $0$ trên $Q_j$ và lớn trên phần còn lại của $2Q_j$.
:::

::: answer chk:hmx-strong
1. Ta có $M_s 1_{[0, 1]^2}(4, \frac12) = m(4) \, m(\frac12) = \frac14$. Một hình vuông có tâm tại điểm này với cạnh $\ell > 6$ gặp hình vuông đơn vị theo diện tích $\min(\frac\ell2 - 3, 1)$. Trung bình lớn nhất khi $\ell = 8$, và nó là $\frac{1}{64}$.
2. Ở đó $M_s = \frac25 \cdot \frac13 = \frac{2}{15} = 0.133\ldots$. Số này lớn hơn $\frac18$ và không lớn hơn $\frac14$. Vậy điểm này thuộc tập thứ nhất và không thuộc tập thứ hai.
3. Mỗi bước dùng cận của $M^{(i)}$ trên $L^p$, và cận này cần $p > 1$. Tại $p = 1$ bước thứ nhất dẫn ra ngoài $L^1$, và bước thứ hai không có đầu vào.
:::

::: answer chk:hmx-kernels
1. Ta có $c_2 = \frac{\Gamma(3/2)}{\pi^{3/2}} = \frac{1}{2\pi}$, nên $P_t(x) = \frac{t}{2\pi (t^2 + |x|^2)^{3/2}}$.
2. Hàm $k$ là hàm trội xuyên tâm của chính nó với tích phân $\pi$. Vậy $\sup_t |f * k_t| \le \pi Mf$.
3. Ta có $u(x, t) = \frac12 + \frac1\pi \arctan \frac{x}{t}$, nên $u(st, t) = \frac12 + \frac1\pi \arctan s$ với mỗi $t$. Giới hạn phụ thuộc vào $s$, nên không có giới hạn không tiếp tuyến tại $0$. Điều này phù hợp với định lý, vì $0$ không phải là điểm Lebesgue của $f$.
:::

::: answer chk:hmx-computing
1. Các trung bình trên các cặp là $1$ và $3$, và trung bình trên toàn bộ là $2$. Kết quả là $2, 2, 3, 6$.
2. Ta có $F_0 = 0$, $F_1 = 2$, nên lúc đầu $T = 2$. Độ dốc $3 - 1$ dương, nên cả bậc $(0, 1)$ nằm trong tập, và $T$ vẫn là $2$. Phần bên trái là $(-2, 0)$. Tập $(-2, 1)$ có độ dài $3$, và $1 \cdot 3 = \int f$.
3. Bước 3 có $N - 1$ phép cộng, mỗi phép kèm một phép chia đôi. Bước 4 có $2N - 2$ phép so sánh.
:::

## Lời giải

::: solution exr:hmx-two-blocks
*Có tâm.* Trung bình trên $(\frac74 - r, \frac74 + r)$ là $0$ với $r \le \frac14$. Với $\frac14 \le r \le \frac34$ chỉ có khối bên phải đóng góp, và trung bình $\frac{r - 1/4}{2r}$ tăng tới $\frac13$. Với $\frac34 \le r \le \frac54$ cả hai khối đóng góp, và trung bình $\frac{2r - 1}{2r} = 1 - \frac{1}{2r}$ tăng tới $\frac35$. Với $\frac54 \le r \le \frac74$ nó là $\frac{r + 1/4}{2r} = \frac12 + \frac{1}{8r}$, và với $r \ge \frac74$ nó là $\frac1r$. Cả hai đều giảm. Vậy trung bình lớn nhất là $\frac35$, tại $r = \frac54$.

*Không tâm.* Theo @eq:hmx-uncentred-line ta cần số lớn hơn trong hai giá trị một phía. Về bên phải, trung bình trên $(\frac74, \frac74 + h)$ là $1 - \frac{1}{4h}$ với $\frac14 \le h \le \frac54$ và sau đó là $\frac1h$. Vậy $M_+ f(\frac74) = \frac45$. Về bên trái, trung bình trên $(\frac74 - h, \frac74)$ là $1 - \frac{3}{4h}$ với $\frac34 \le h \le \frac74$ và sau đó là $\frac1h$. Vậy $M_- f(\frac74) = \frac47$. Số lớn hơn là $\frac45$.
:::

::: solution exr:hmx-root
Điều kiện $|x|^{-1/2} > \alpha$ nghĩa là $0 < |x| < \alpha^{-2}$, nên $d_f(\alpha) = 2 \alpha^{-2}$. Khi đó $\alpha \, d_f(\alpha)^{1/2} = \sqrt2$ với mỗi $\alpha$, và $\lVert f \rVert_{2,\infty} = \sqrt2$. Không có $p$ hữu hạn nào để $f$ thuộc $L^p(\mathbb{R})$: tích phân của $|x|^{-p/2}$ vô hạn ở gần $0$ với $p \ge 2$ và ở xa $0$ với $p \le 2$. Ngoài ra $f$ không bị chặn.
:::

::: solution exr:hmx-dyadic-block
Với $x < 0$ không có khoảng nhị phân nào chứa $x$ và gặp khối, nên $M_d f(x) = 0$. Trên $[0, \frac18)$ giá trị là $1$. Với $2^{k-1} \le x < 2^k$ và $k \ge -2$, khoảng nhị phân nhỏ nhất chứa $x$ và gặp khối là $[0, 2^k)$, nên $M_d f(x) = 2^{-3-k}$. Các giá trị là $\frac12$ trên $[\frac18, \frac14)$, $\frac14$ trên $[\frac14, \frac12)$, và cứ thế tiếp tục.

Vậy $\{M_d f > \frac14\} = [0, \frac14)$, có độ dài $\frac14$. Khoảng nhị phân lớn nhất có trung bình lớn hơn $\frac14$ là $[0, \frac14)$, với trung bình $\frac12$. Nó là hình lập phương dừng duy nhất, và trung bình của nó lớn đúng bằng mức @eq:hmx-stopping cho phép. Cận yếu là $4 \lVert f \rVert_1 = \frac12$, gấp đôi độ dài.
:::

::: solution exr:hmx-half-line
Số $0$ là một đầu mút của mỗi thế hệ. Vậy không có khoảng nhị phân nào chứa các điểm của cả hai nửa đường thẳng $(-\infty, 0)$ và $[0, \infty)$. Với $x < 0$ mỗi khoảng nhị phân chứa $x$ nằm trong $(-\infty, 0)$, ở đó $f = 0$. Do đó $M_d f(x) = 0$.

Trong $\mathbb{R}^n$ một hình lập phương nhị phân là một tích của các khoảng nhị phân. Nếu một tọa độ của $x$ âm, thì không có hình lập phương nhị phân nào chứa $x$ và gặp tập mà trên đó mọi tọa độ đều $\ge 0$. Nếu mọi tọa độ của $x$ đều $\ge 0$, thì mỗi hình lập phương nhị phân chứa $x$ nằm trong tập này. Vậy lưới nhị phân cắt $\mathbb{R}^n$ thành $2^n$ phần không nhìn thấy nhau.
:::

::: solution exr:hmx-holder
Với $r > 0$ và $z \in B_r(0)$ ta có $|f(x + z)| \le |f(y + z)| + L |x - y|^\gamma$. Lấy trung bình trên $z \in B_r(0)$. Trung bình của $|f|$ trên $B_r(x)$ không quá trung bình trên $B_r(y)$ cộng với $L |x - y|^\gamma$, và vì thế nó không quá $Mf(y) + L |x - y|^\gamma$. Cận trên đúng theo $r$ cho $Mf(x) \le Mf(y) + L|x - y|^\gamma$. Vì $f$ bị chặn, $Mf$ hữu hạn, và ta có thể trừ $Mf(y)$. Đổi chỗ $x$ và $y$ để có dấu còn lại.
:::

::: solution exr:hmx-kolmogorov
Viết $K = \lVert f \rVert_{p,\infty}$. Nếu $\mu(E) = 0$ hoặc $K = 0$, thì cả hai vế là $0$. Trong trường hợp còn lại, cho $A = K \mu(E)^{-1/p}$. Độ đo của $E \cap \{|f| > \alpha\}$ không quá $\mu(E)$ và không quá $K^p \alpha^{-p}$. Ta dùng @eq:hmx-power cho $f$ trên không gian độ đo hữu hạn $E$, dùng cận thứ nhất ở dưới $A$ và cận thứ hai ở trên $A$:
$$ \begin{aligned} \int_E |f|^q \, d\mu &\le q \int_0^A \alpha^{q-1} \mu(E) \, d\alpha + q \int_A^\infty \alpha^{q-1-p} K^p \, d\alpha \\ &= A^q \mu(E) + \frac{q}{p - q} A^{q-p} K^p = \Big( 1 + \frac{q}{p - q} \Big) K^q \mu(E)^{1 - q/p} . \end{aligned} $$
Tích phân thứ hai hữu hạn vì $q < p$. Thừa số là $\frac{p}{p - q}$.
:::

::: solution exr:hmx-weak-complete
Viết $K(f) = \lVert f \rVert_{p,\infty}$.

*Hai bất đẳng thức.* @prop:hmx-kolmogorov với $q = 1$ nói rằng $\int_E |f| \, d\mu \le p' \mu(E)^{1/p'} K(f)$, nên $N(f) \le p' K(f)$. Với bất đẳng thức kia, cho $\alpha > 0$, và cho $E \subseteq \{|f| > \alpha\}$ có độ đo hữu hạn. Nếu $\mu(E) > 0$, thì $\alpha \mu(E) \le \int_E |f| \, d\mu \le N(f) \mu(E)^{1/p'}$, nên $\alpha \mu(E)^{1/p} \le N(f)$. Vì $\mu$ là σ-hữu hạn, các tập $E$ như vậy tăng tới $\{|f| > \alpha\}$. Do đó $K(f) \le N(f)$. Phần này của chứng minh dùng được cho mỗi hàm đo được $f$ với $N(f) < \infty$, nên một $f$ như vậy thuộc $L^{p,\infty}$.

*Chuẩn.* Với $E$ cố định, số $\int_E |f| \, d\mu$ thỏa mãn bất đẳng thức tam giác, và một thừa số $c$ được đưa ra ngoài thành $|c|$. Cả hai sự kiện này chuyển sang cận trên đúng. Nếu $N(f) = 0$, thì $K(f) = 0$, và $f = 0$ hầu khắp nơi.

*Tính đầy đủ.* Cho $(f_i)$ là một dãy Cauchy đối với $N$. Cho $X_1 \subseteq X_2 \subseteq \dots$ là các tập có độ đo hữu hạn với hợp $X$. Trên $X_m$ ta có $\int_{X_m} |f_i - f_j| \, d\mu \le \mu(X_m)^{1/p'} N(f_i - f_j)$. Vậy $(f_i)$ là một dãy Cauchy trong $L^1(X_m)$, và nó hội tụ ở đó (@thm:lsp-riesz-fischer). Các giới hạn với những $m$ khác nhau trùng nhau hầu khắp nơi, và chúng cho một hàm $f$ trên $X$. Một dãy con hội tụ tới $f$ hầu khắp nơi trên $X_1$, một dãy con của nó hội tụ trên $X_2$, và cứ thế tiếp tục. Dãy đường chéo $(f_{i_l})$ hội tụ tới $f$ hầu khắp nơi trên $X$.

Cho $\varepsilon > 0$ và cho $i_0$ thỏa mãn $N(f_i - f_j) \le \varepsilon$ với $i, j \ge i_0$. Với $i \ge i_0$ và mỗi $E$ với $0 < \mu(E) < \infty$, bổ đề Fatou cho
$$ \mu(E)^{-1/p'} \int_E |f_i - f| \, d\mu \le \liminf_{l \to \infty} \mu(E)^{-1/p'} \int_E |f_i - f_{i_l}| \, d\mu \le \varepsilon . $$
Vậy $N(f_i - f) \le \varepsilon$. Do đó $f_i - f$ thuộc $L^{p,\infty}$, $f$ cũng vậy, và $N(f_i - f) \to 0$.
:::

::: solution exr:hmx-log
*Hàm $f$.* Cho $r > 1 + |x|$ và xét $(x - r, x + r)$. Các điểm $y$ với $|y| < \sqrt r$ có độ đo không quá $2\sqrt r$. Tại các điểm khác $|f(y)| \ge \frac12 \log r$. Vậy trung bình ít nhất là $\big( 1 - \frac{1}{\sqrt r} \big) \frac12 \log r$, và số này tiến tới $\infty$ cùng với $r$.

*Hàm $g$.* Ta có $\lVert g \rVert_1 = 2 \int_0^1 |\log y| \, dy = 2$. Cho $x \ne 0$. Với $r \le \frac{|x|}{2}$ mọi điểm $y$ của $(x - r, x + r)$ có $|y| \ge \frac{|x|}{2}$, nên $|g(y)| \le \log^+ \frac{2}{|x|}$, và trung bình không quá số này. Với $r > \frac{|x|}{2}$ trung bình không quá $\frac{2}{2r} < \frac{2}{|x|}$. Vậy $Mg(x) < \infty$. Tại $x = 0$ và với $r < 1$ trung bình là $\frac1r \int_0^r |\log y| \, dy = 1 + \log \frac1r$, tiến tới $\infty$ khi $r \to 0$. Điều này phù hợp với cận yếu: hàm $Mg$ hữu hạn hầu khắp nơi, và với $f \notin L^1$ cận đó không nói gì.
:::

::: solution exr:hmx-two-shifts
1. Cho $I$ là một khoảng mở bị chặn với $x \in I$. Theo @lem:hmx-shifted-grids có một khoảng $I' \supseteq I$ của $\mathcal{D}$ hoặc của $\mathcal{D}^{1/3}$ với $|I'| \le 6|I|$. Vậy
$$ \frac{1}{|I|} \int_I |f| \, dy \le \frac{6}{|I'|} \int_{I'} |f| \, dy \le 6 \max(M_d f(x), M^{1/3} f(x)) . $$
Lấy cận trên đúng theo $I$.

2. Trong cả hai lưới, một đầu mút $a$ của thế hệ $0$ là một đầu mút của mỗi thế hệ $k \ge 0$. Với $\mathcal{D}$ lấy $a = 0$, và với $\mathcal{D}^{1/3}$ lấy $a = \frac13$. Khoảng $(a - \varepsilon, a + \varepsilon)$ chứa $a$ ở bên trong, nên không có khoảng nào của thế hệ $k \ge 0$ chứa trọn nó. Một khoảng của lưới chứa nó có độ dài ít nhất $2$. Khi $\varepsilon \to 0$ thương $\frac{2}{2\varepsilon}$ của các độ dài không bị chặn.
:::

::: solution exr:hmx-dyadic-constant
Hàm $M_d f$ là $1$ trên $[0, 1)$, là $2^{-k}$ trên $[2^{k-1}, 2^k)$ với $k \ge 1$, và là $0$ trên $(-\infty, 0)$. Vậy
$$ \lVert M_d f \rVert_p^p = 1 + \sum_{k=1}^\infty 2^{k-1} 2^{-kp} = 1 + \frac12 \sum_{k=1}^\infty 2^{-k(p-1)} = 1 + \frac{1}{2(2^{p-1} - 1)} . $$
Vì $\lVert f \rVert_p = 1$, số này không quá $C^p$. Đặt $t = p - 1$, nên $0 < t \le 1$. Hàm $2^t - 1$ lồi và bằng $t$ tại $t = 0$ và $t = 1$, nên $2^t - 1 \le t$. Do đó $C^p \ge 1 + \frac{1}{2t} = \frac{1 + 2t}{2t}$. Ta so sánh số này với $(3t)^{-p}$:
$$ (3t)^{1 + t} \cdot \frac{1 + 2t}{2t} = \frac{3^{1+t} (1 + 2t)}{2} \, t^t \ge \frac32 \, t^t \ge \frac32 e^{-1/e} > 1.03 . $$
Ở đây $t^t = e^{t \log t}$, và $t \log t$ có giá trị nhỏ nhất $-\frac1e$. Vậy $C^p \ge (3t)^{-p}$, và $C \ge \frac{1}{3(p - 1)}$.
:::

::: solution exr:hmx-rising-sun
Ta có $x \in E$ khi và chỉ khi có $y > x$ với $F(y) > F(x)$. Hàm $F$ liên tục. Vậy nếu $y$ dùng được cho $x$, thì nó dùng được cho mọi điểm gần $x$, và $E$ là tập mở. Do đó $E$ là một hợp đếm được các khoảng mở rời nhau, là các thành phần của nó. Vì $f \in L^1$, ta có $F(x) \to -\infty$ khi $x \to \infty$ và $F(x) \to \infty$ khi $x \to -\infty$. Cho $(a, b)$ là một thành phần.

*$b$ hữu hạn.* Giả sử $b = \infty$, và cho $x \in (a, \infty)$. Vì $F \to -\infty$, hàm $F$ có một giá trị lớn nhất trên $[x, \infty)$, tại một điểm $c$ nào đó. Không có điểm nào ở bên phải nó cao hơn, nên $c \notin E$. Nhưng $c \ge x > a$, mâu thuẫn.

*$F(x) \le F(b)$ với $a < x < b$.* Cho $c$ là điểm cuối cùng của $[x, b]$ mà tại đó $F$ lớn nhất trên $[x, b]$. Giả sử $c < b$. Khi đó $c \in E$, nên có $y > c$ với $F(y) > F(c)$. Điểm $y$ này không nằm trong $[x, b]$, nên $y > b$ và $F(y) > F(c) \ge F(b)$. Khi đó $b \in E$, và điều này sai với đầu mút của một thành phần. Vậy $c = b$.

*$a$ hữu hạn.* Nếu không, $F \le F(b)$ trên $(-\infty, b)$, trái với $F(x) \to \infty$ khi $x \to -\infty$.

*Đẳng thức.* Theo tính liên tục $F(a) \le F(b)$. Vì $a \notin E$ và $b > a$, ta cũng có $F(b) \le F(a)$. Vậy $F(a) = F(b)$, và đây là $\int_a^b |f| \, dy = \alpha (b - a)$. Tổng trên mọi thành phần là @eq:hmx-rising-sun. Vế phải của nó không quá $\lVert f \rVert_1$, nên $E$ có độ đo hữu hạn.
:::

::: solution exr:hmx-line-constant
1. Trong các họ con có cùng hợp, chọn một họ có ít khoảng nhất. Giả sử một điểm $x$ nằm trong ba khoảng của nó. Lấy khoảng có đầu mút trái nhỏ nhất và khoảng có đầu mút phải lớn nhất. Cả hai chứa $x$, nên hợp của chúng là một khoảng, và nó chứa khoảng thứ ba. Ta có thể bỏ khoảng thứ ba mà hợp không đổi. Điều này trái với cách chọn.

2. Cho $E = \{\widetilde{M}_\mu f > \alpha\}$. Nó là hợp của các khoảng mở bị chặn $I$ với $\int_I |f| \, d\mu > \alpha \mu(I) > 0$, nên nó là tập mở. Cho $K \subseteq E$ là compact. Hữu hạn khoảng trong số này phủ $K$. Theo phần 1 ta có thể giả sử không điểm nào nằm trong ba khoảng trong số chúng. Vậy tổng các hàm chỉ thị của chúng không quá $2$, và
$$ \mu(K) \le \sum_I \mu(I) \le \frac1\alpha \sum_I \int_I |f| \, d\mu = \frac1\alpha \int |f| \sum_I 1_I \, d\mu \le \frac2\alpha \lVert f \rVert_{L^1(\mu)} . $$
Tập mở $E$ là hợp của một dãy tăng các tập compact. Do đó cùng cận này đúng với $\mu(E)$. Chứng minh dùng thứ tự của đường thẳng, và ví dụ của Mục 1.5 cho thấy trong mặt phẳng không có điều gì tương tự.
:::

::: solution exr:hmx-plane-measure
Ta đặt các bản sao của ví dụ trong Mục 1.5 với ngày càng nhiều điểm ở xa nhau. Với $m \ge 1$ cho $c_m = (4m, 0)$, và cho $S_m$ là một tập $2^m$ điểm cách đều trên đường tròn có tâm $c_m$ và bán kính $1$. Cho $\mu$ có khối lượng $4^{-m}$ tại $c_m$ và tại mỗi điểm của $S_m$, với mọi $m$. Khi đó $\mu(\mathbb{R}^2) = \sum_m 4^{-m}(1 + 2^m) < \infty$.

Cho $x \in S_m$. Như trong ví dụ, xét hình tròn đóng có đường kính nối $c_m$ với $x$. Một hình tròn lớn hơn nó một chút chứa các khối lượng tại $c_m$ và $x$ và không chứa khối lượng nào khác. Các đường tròn khác ở quá xa. Vậy một hàm $f \ge 0$ thỏa mãn $\widetilde{M}_\mu f \ge \frac12 f(c_m)$ trên $S_m \cup \{c_m\}$.

*Không có hằng số.* Với $f = 1_{\{c_m\}}$ chuẩn là $4^{-m}$. Với $\alpha < \frac12$ tập $\{\widetilde{M}_\mu f > \alpha\}$ có độ đo ít nhất $4^{-m}(1 + 2^m)$. Một cận yếu cho $C \ge \alpha (1 + 2^m)$, với mỗi $m$.

*Một hàm.* Cho $f(c_m) = \frac{4^m}{m^2}$ với mỗi $m$, và $f = 0$ ở chỗ khác. Khi đó $\lVert f \rVert_{L^1(\mu)} = \sum_m \frac{1}{m^2} < \infty$. Với $\alpha = \frac{4^m}{4m^2}$ tập $\{\widetilde{M}_\mu f > \alpha\}$ chứa $S_m \cup \{c_m\}$. Vậy $\alpha \, \mu\{\widetilde{M}_\mu f > \alpha\} \ge \frac{1 + 2^m}{4m^2}$, và số này tiến tới $\infty$ cùng với $m$.
:::

::: solution exr:hmx-llogl-converse
1. Cho $Q_1, Q_2, \dots$ là các hình lập phương dừng của $f$ ở độ cao $\alpha$. Hợp của chúng là $\{M_d f > \alpha\}$. Theo @eq:hmx-stopping-outside hầu hết mọi điểm với $|f| > \alpha$ nằm trong một trong các hình này. Theo @eq:hmx-stopping tích phân của $|f|$ trên $Q_j$ không quá $2^n \alpha |Q_j|$. Vậy
$$ \int_{\{|f| > \alpha\}} |f| \, dx \le \sum_j \int_{Q_j} |f| \, dx \le 2^n \alpha \sum_j |Q_j| = 2^n \alpha \, |\{M_d f > \alpha\}| . $$

2. Cho $\alpha \ge 1$ và $x \notin Q$. Một hình lập phương nhị phân chứa $x$ và gặp $Q$ thì lớn hơn $Q$, nên độ đo của nó ít nhất là $2^n$. Trung bình của $|f|$ trên nó không quá $2^{-n} < \alpha$. Do đó $\{M_d f > \alpha\} \subseteq Q$ với $\alpha \ge 1$. Theo định lý Tonelli, phần 1 và @prop:fub-layer-cake,
$$ \int_Q |f| \log^+ |f| \, dx = \int_1^\infty \frac1\alpha \int_{\{|f| > \alpha\}} |f| \, dx \, d\alpha \le 2^n \int_1^\infty |\{M_d f > \alpha\}| \, d\alpha \le 2^n \int_Q M_d f \, dx . $$
:::

::: solution exr:hmx-melas
*Cận trên.* Ta có $Mf \le \widetilde{M}f$, nên $C \le 2$ theo @eq:hmx-uncentred-line.

*Cận dưới.* Cho $N \ge 2$ và $0 < \varepsilon < \frac18$. Cho $f = \frac{1}{2\varepsilon}$ trên các khoảng $(j - \varepsilon, j + \varepsilon)$ với $j = 0, \dots, N - 1$, và $f = 0$ ở chỗ khác. Mỗi khối có tích phân $1$, nên $\lVert f \rVert_1 = N$.

Cho $x \in [0, N - 1]$, và cho $s \le \frac12$ là khoảng cách từ $x$ đến số nguyên gần nhất. Khoảng có tâm $x$ và bán kính $s + \varepsilon$ chứa ít nhất một khối. Khoảng có bán kính $1 - s + \varepsilon$ chứa hai khối ở cạnh $x$. Nếu $x$ là số nguyên, nó cũng chứa ít nhất hai khối. Vậy
$$ Mf(x) \ge \max\Big( \frac{1}{2(s + \varepsilon)} , \; \frac{1}{1 - s + \varepsilon} \Big) . $$
Số thứ nhất giảm theo $s$ và số thứ hai tăng. Chúng bằng nhau khi $s = \frac{1 - \varepsilon}{3}$, với giá trị $\alpha_\varepsilon = \frac{3}{2(1 + 2\varepsilon)}$. Vậy $Mf \ge \alpha_\varepsilon$ trên $[0, N - 1]$. Với $0 < s < \frac{1 - \varepsilon}{3}$ cận thứ nhất cũng đúng tại $x = -s$ và tại $x = N - 1 + s$, và ở đó nó lớn hơn $\alpha_\varepsilon$. Vậy với mỗi $\alpha < \alpha_\varepsilon$ tập $\{Mf > \alpha\}$ có độ dài ít nhất $N - 1 + \frac23 (1 - \varepsilon)$, và
$$ C \ge \frac{\alpha}{N} \Big( N - \frac13 - \frac{2\varepsilon}{3} \Big) . $$
Cho $\alpha \to \alpha_\varepsilon$ rồi $\varepsilon \to 0$. Điều này cho $C \ge \frac32 \big( 1 - \frac{1}{3N} \big) = \frac32 - \frac{1}{2N}$ với mỗi $N$, nên $C \ge \frac32$.

*Điều ta trích dẫn.* Melas đã chứng minh rằng $C$ là nghiệm lớn hơn của $12 C^2 - 22 C + 5 = 0$, tức là $\frac{11 + \sqrt{61}}{12}$ [@melas2003]. Chứng minh của ông cho cận trên dài, và ta không trình bày nó.
:::

::: solution exr:hmx-dimension
Với $p = \infty$ hằng số $1$ dùng được. Cho $p < \infty$. Ta có thể giả sử $f \ge 0$ là một hàm Borel. Cố định một số nguyên $m \ge 3$ với $\frac{m}{m-1} < p$. Số $m$ chỉ phụ thuộc vào $p$. Với $n < m$ các cận của N6 cho hữu hạn hằng số, và ta lấy số lớn nhất. Cho $n \ge m$.

*Hình cầu như một trung bình của các mặt phẳng.* Cho $\sigma_k$ là độ đo mặt của mặt cầu đơn vị trong $\mathbb{R}^k$, và $|\sigma_k|$ là khối lượng toàn phần của nó. Nhóm trực giao $O(n)$ là compact, nên nó có một độ đo Haar $d\rho$ với khối lượng toàn phần $1$ (@thm:rmk-haar), trước hết là một độ đo trái. Nó cũng là một độ đo phải: dịch nó từ bên phải cho một độ đo Haar trái có khối lượng $1$, và đó là cùng một độ đo. Ta nhúng $\mathbb{R}^m$ vào $\mathbb{R}^n$ thành tập các điểm $(y, 0)$. Với $y \in \mathbb{R}^n$ có $|y| = s$, tích phân $\int f(x - \rho y) \, d\rho$ chỉ phụ thuộc vào $s$. Thật vậy, nếu $|y'| = s$, thì $y' = \rho_0 y$ với một $\rho_0 \in O(n)$ nào đó, và độ đo là bất biến. Bây giờ ta lấy thêm tích phân trên mọi điểm $y$ của mặt cầu bán kính $s$ trong $\mathbb{R}^n$ và đổi thứ tự hai tích phân. Độ đo $\sigma_n$ bất biến dưới các phép quay (@thm:cvar-polar). Vậy số này là trung bình $A_s f(x)$ của $f$ trên mặt cầu có tâm $x$ và bán kính $s$ trong $\mathbb{R}^n$. Với tọa độ cực trong $\mathbb{R}^m$ và trong $\mathbb{R}^n$
$$ \int_{O(n)} \int_{\{|y| < r\}} f(x - \rho y) \, |y|^{n-m} \, dy \, d\rho = |\sigma_m| \int_0^r A_s f(x) \, s^{n-1} \, ds = \frac{|\sigma_m|}{|\sigma_n|} \int_{B_r(x)} f \, dz . $$
Ở đây $y$ chạy qua $\mathbb{R}^m$. Trọng số $|y|^{n-m}$ là phần mà thể tích của $\mathbb{R}^n$ có nhiều hơn thể tích của $\mathbb{R}^m$. Chia cho cùng đẳng thức đó với $f = 1$. Vậy trung bình của $f$ trên $B_r(x)$ là $\int_{O(n)} T_\rho^r f(x) \, d\rho$, ở đó $T_\rho^r f(x)$ là trung bình của $f(x - \rho y)$ trên $|y| < r$ trong $\mathbb{R}^m$ với trọng số $|y|^{n-m}$.

*Một mặt phẳng.* Cho $T_\rho f = \sup_{r > 0} T_\rho^r f$. Các tích phân liên tục trái theo $r$, nên các $r$ hữu tỉ là đủ, và $T_\rho f(x)$ là một hàm Borel của $(\rho, x)$. Trong tọa độ cực của $\mathbb{R}^m$, $T_\rho^r f(x)$ là một trung bình theo $s < r$ của các trung bình của $f(x - \rho y)$ trên các mặt cầu $|y| = s$ của $\mathbb{R}^m$. Vậy nó không quá cận trên đúng của các trung bình này theo $s$. Viết $x = \rho(v, w)$ với $v \in \mathbb{R}^m$ và $w \in \mathbb{R}^{n-m}$. Khi đó $f(x - \rho y) = (f \circ \rho)(v - y, w)$. Với $w$ cố định, cận trên đúng này là hàm cực đại cầu trên $\mathbb{R}^m$ của $v \mapsto (f \circ \rho)(v, w)$. Cho $C$ là hằng số của định lý Stein với $m$ và $p$. Lấy tích phân các lũy thừa bậc $p$ theo $v$ rồi theo $w$. Các phép quay bảo toàn độ đo Lebesgue (@prop:cvar-rotation), nên $\lVert T_\rho f \rVert_p \le C \lVert f \rVert_p$ với mỗi $\rho$.

*Mọi mặt phẳng.* Ta có $Mf \le \int_{O(n)} T_\rho f \, d\rho$. Theo bất đẳng thức Hölder cho độ đo $d\rho$ có khối lượng $1$, $(Mf)^p \le \int_{O(n)} (T_\rho f)^p \, d\rho$. Lấy tích phân theo $x$ và dùng định lý Tonelli. Điều này cho $\lVert Mf \rVert_p \le C \lVert f \rVert_p$, và $C$ chỉ phụ thuộc vào $m$ và $p$, nên chỉ phụ thuộc vào $p$.

*Điều ta trích dẫn.* Định lý cực đại cầu là của Stein [@stein1976], và Chương 10 chứng minh nó. Ý tưởng xoay một mặt phẳng có số chiều cố định lấy từ [@stein1982].
:::

::: solution exr:hmx-compute
Cho $f = 0$ ngoài $[-R, R]$. Với mỗi $x$ khoảng có tâm $x$ và bán kính $|x| + R$ chứa $(-R, R)$, nên $Mf(x) \ge \frac{\lVert f \rVert_1}{2(|x| + R)}$. Số này lớn hơn $\alpha$ với $|x| < \frac{\lVert f \rVert_1}{2\alpha} - R$. Vậy $\alpha \, |\{Mf > \alpha\}| \ge \lVert f \rVert_1 - 2R\alpha$ với $\alpha$ nhỏ, và $\alpha \to 0$ cho $c(f) \ge 1$. Trong trường hợp không tâm, với $|x| > R$ một khoảng có độ dài gần $|x| + R$ là đủ, và với $|x| \le R$ một khoảng có độ dài gần $2R$ là đủ. Vậy với $\alpha$ nhỏ tập này có độ dài ít nhất $\frac{2 \lVert f \rVert_1}{\alpha} - 2R$, và $\tilde{c}(f) \ge 2$. Theo @eq:hmx-uncentred-line nó là $2$.

Hàm `WeakCentered` của gói tính $c(f)$ từ các giá trị của $Mf$ trên một lưới mịn. Với $200$ bảng ngẫu nhiên gồm $16$ số, phân bố đều trong $[0, 1]$, giá trị lớn nhất là $1.00$. Với $200$ bảng có độ dài $64$ mà khoảng một phần tám số ô khác $0$, nó là $1.19$. Vậy các bảng ngẫu nhiên không đến gần hằng số tốt nhất. Các bảng có $m$ ô bằng nhau cho kết quả tốt hơn:

| $m$ | 2 | 5 | 10 | 20 | 40 |
| --- | --- | --- | --- | --- | --- |
| $c(f)$ tính được | 1.24 | 1.39 | 1.44 | 1.46 | 1.47 |
| $\frac32 - \frac{1}{2m}$ | 1.25 | 1.40 | 1.45 | 1.475 | 1.4875 |

Dòng thứ hai là cận cho các khối lượng điểm từ @exr:hmx-melas. Các ô có bề rộng bằng $\frac{1}{100}$ khoảng cách giữa chúng, và vì thế các số tính được ở dưới cận này một chút. Chúng đến gần $\frac32$, chứ không đến gần hằng số $1.5675$ của Melas.
:::

::: solution exr:hmx-lean
Lean viết $2^{-i}$ thành một lũy thừa với số mũ nguyên. Trước hết ta xét $i \le j$. Khi đó $j = i + m$ với một số tự nhiên $m$, và các đầu mút của thế hệ $i$ là các bội của $2^m$ trong tỉ lệ của thế hệ $j$. Nếu $k 2^m \le l$ và $l + 1 \le (k + 1) 2^m$, thì khoảng nhỏ hơn nằm trong khoảng lớn hơn. Nếu không, một điểm chung sẽ cho $k 2^m < l + 1$ và $l < (k + 1) 2^m$, và với các số nguyên, đây là hai bất đẳng thức vừa bị sai.

```lean
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Order.Field.Power
import Mathlib.Data.Int.Lemmas
import Mathlib.Order.Interval.Set.Basic
import Mathlib.Tactic

/-- The dyadic interval `[k 2^(-i), (k + 1) 2^(-i))` of generation `i`. -/
noncomputable def dy (i k : ℤ) : Set ℝ := Set.Ico (k * (2 : ℝ) ^ (-i)) ((k + 1) * (2 : ℝ) ^ (-i))

theorem dy_nested {i j : ℤ} (hij : i ≤ j) (k l : ℤ) :
    dy j l ⊆ dy i k ∨ Disjoint (dy j l) (dy i k) := by
  obtain ⟨m, rfl⟩ := Int.le.dest hij
  have hp : (0 : ℝ) < 2 ^ (-(i + m) : ℤ) := by positivity
  have h2 : (2 : ℝ) ^ (-i) = 2 ^ m * 2 ^ (-(i + m) : ℤ) := by
    rw [← zpow_natCast, ← zpow_add₀ two_ne_zero]; congr 1; ring
  by_cases h : k * 2 ^ m ≤ l ∧ l + 1 ≤ (k + 1) * 2 ^ m
  · left
    have h1 : (k : ℝ) * 2 ^ m ≤ l := by exact_mod_cast h.1
    have h3 : (l : ℝ) + 1 ≤ (k + 1) * 2 ^ m := by exact_mod_cast h.2
    apply Set.Ico_subset_Ico <;> rw [h2, ← mul_assoc] <;> gcongr
  · right
    rw [Set.disjoint_left]
    rintro x ⟨hx1, hx2⟩ ⟨hy1, hy2⟩
    rw [h2, ← mul_assoc] at hy1 hy2
    have h1 : (k : ℝ) * 2 ^ m < l + 1 := lt_of_mul_lt_mul_right (hy1.trans_lt hx2) hp.le
    have h3 : (l : ℝ) < (k + 1) * 2 ^ m := lt_of_mul_lt_mul_right (hx1.trans_lt hy2) hp.le
    exact h ⟨Int.lt_add_one_iff.mp (by exact_mod_cast h1), by exact_mod_cast h3⟩

theorem dy_nested_or_disjoint (i j k l : ℤ) :
    dy i k ⊆ dy j l ∨ dy j l ⊆ dy i k ∨ Disjoint (dy i k) (dy j l) := by
  rcases le_total i j with h | h
  · exact Or.inr ((dy_nested h k l).imp_right fun d => d.symm)
  · exact (dy_nested h l k).imp_right Or.inr
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
