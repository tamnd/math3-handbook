---
title: "Lời giải"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/solutions.md
source_hash: "5db2a793"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lipf-opening
1. Đó là ánh xạ không, vì độ dốc bằng $0$ theo các hướng $(1, 0)$ và $(0, 1)$. Điểm $(1, 1)$ cho thấy nó không phải là đạo hàm: $g(t, t) = \frac t2$.
2. Trên $[-1, 1]$ thì không: thương đối với $0$ và $h > 0$ là $h^{-1/2}$. Trên $[1, \infty)$ nó có hằng số $\frac12$, giá trị lớn nhất của đạo hàm của nó.
3. Mọi dấu đều là $-1$, nên $f'(x) = -\sum_j 2^{-j} = -1$.
:::

::: answer chk:lipf-extension
1. Với $A = \varnothing$, cận dưới đúng trong @eq:lipf-mcshane là $+\infty$. Chứng minh lấy một điểm $a_0 \in A$ để cho thấy cận dưới đúng là một số thực.
2. Với $x \in [0, 1]$, nơi $F^+(x) = F^-(x) = x$. Với $x > 1$ ta có $F^+(x) = \min(x, x) = x$ và $F^-(x) = \max(-x, 2 - x) = 2 - x < x$. Với $x < 0$ ta có $F^+(x) = |x|$ và $F^-(x) = x$.
3. Chính tâm chung $y_i$, vì mọi bán kính đều không nhỏ hơn $0$.
:::

::: answer chk:lipf-rademacher
1. Chỉ tại $0$. Với $F = \{0\}$, đó là hàm $d$. Mỗi $x \ne 0$ có điểm gần nhất duy nhất là $0$, và tại $0$ các độ dốc bằng $1$ theo mọi hướng.
2. Bất đẳng thức Morrey. Các lũy thừa của $r$ vẫn khớp khi $p = n$, nhưng theo @ex:lipf-poles không có bất đẳng thức nào như vậy khi $p = n \ge 2$.
3. Không. Theo @thm:lipf-rademacher, đạo hàm có chuẩn không quá $1$. Ma trận này đưa vectơ đơn vị $\frac{1}{\sqrt2}(1, 1)$ đến $(\sqrt2, 0)$, nên chuẩn của nó là $\sqrt2$.
:::

::: answer chk:lipf-stepanov
1. Ta có $S = \varnothing$. Ở gần mỗi điểm, $f$ nhận cả hai giá trị, nên $|f(y) - f(x)| = 1$ với những điểm $y$ gần $x$ tùy ý.
2. Với $\sqrt{|x|}$, thương $|y|^{-1/2}$ không bị chặn, nên $0 \notin S$. Với $x \sin \frac1x$, các thương không quá $1$, nên $0 \in S$. Trong cả hai trường hợp, $f$ không khả vi tại $0$: ở trường hợp thứ hai, thương $\sin \frac1y$ không có giới hạn. Vậy một điểm của $S$ có thể là điểm xấu.
3. Với mỗi cặp $(B, k)$ có một tập có độ đo không $Z_{B,k}$. Hợp của một số không đếm được các tập có độ đo không thì không nhất thiết có độ đo không.
:::

::: answer chk:lipf-whitney
1. Các đoạn $[2^j, 2^{j+1}]$ với $j \in \mathbb{Z}$. Một đoạn như vậy có độ dài $2^j$ và cách $0$ một khoảng $2^j$, nên @eq:lipf-whitney-size đúng với dấu bằng. Đoạn nhị phân lớn hơn kế tiếp $[0, 2^{j+1}]$ chứa $0$. Các đoạn này phủ $(0, \infty)$.
2. Trong Bước 2 và Bước 3: nếu $\varphi_Q(x) \ne 0$ hoặc $\nabla \varphi_Q(x) \ne 0$, thì $x \in Q^*$, và phần 3 của @lem:lipf-whitney-cubes cho $|x - p_Q| \le 6 \, d(x, F)$. Cận cho số các hạng tử cũng cần điều này.
3. Mọi dữ liệu. Nếu $t$ nhỏ hơn khoảng cách nhỏ nhất giữa hai điểm của $F$, thì không có cặp nào, và $\rho_K(t) = 0$.
:::

::: answer chk:lipf-lusin
1. Không gian $\mathbb{R}^n$ có độ đo vô hạn, còn định lý Egorov và @lem:lipf-lusin-measure cần độ đo hữu hạn. Không tập compact nào có phần bù có độ đo nhỏ trong $\mathbb{R}^n$.
2. Không. Nếu nó rỗng, thì $f = g$ ở mọi nơi, và $f$ thuộc lớp $C^1$.
3. Ở gần mỗi điểm thì có, vì $\nabla g$ bị chặn trong mỗi hình cầu. Định lý như đã phát biểu không cho cận nào của $\nabla g$ trên toàn bộ $\mathbb{R}^n$, nên nó không nói rằng $g$ Lipschitz trên $\mathbb{R}^n$.
:::

::: answer chk:lipf-linearization
1. Các số hữu tỉ dương. Trên $E_i$, tốc độ $|f'(x)|$ nằm giữa $\frac1t T_i$ và $t \, T_i$.
2. Ta cần $\frac1t + \delta < 1$ và $1 < t - \delta$ để có khoảng trống: với một $T$ hữu tỉ gần $S$, thương của $|Mv|$ và $|Tv|$ gần $1$ nhưng nói chung không bằng $1$. Nếu một trong hai phía không có khoảng trống, thì một $T$ hữu tỉ gần $S$ có thể không thỏa mãn điều kiện, và chính $S$ không nhất thiết hữu tỉ.
3. Khi $m > N$, không ma trận nào có $N$ hàng và $m$ cột là đơn ánh. Vậy $E = \varnothing$, và khẳng định đúng với các tập rỗng, nhưng nó không nói gì.
:::

::: answer chk:lipf-null-sets
1. Độ dốc trên $I_k$ chênh với $(-1)^k$ không quá $2 \cdot \frac14 = \frac12$, nên các độ dốc ứng với $k$ chẵn và lẻ luôn cách xa nhau. Với $\frac12$ thì cận là $1$, và nó cho phép độ dốc $0$ với mọi $k$. Khi đó chứng minh không dùng được. Bất kỳ nhân tử nào nhỏ hơn $\frac12$ đều đủ.
2. Ta có $h = 0$, nên $f = 0$. Không có điểm nào mà tại đó $f$ buộc phải không khả vi.
3. Với tổng có các điểm góc, các thương có hai giới hạn khác nhau tại một điểm hữu tỉ, mỗi phía một giới hạn. Với hàm của @prop:lipf-null-line, chúng không có giới hạn: các độ dốc không nhỏ hơn $\frac12$ và không lớn hơn $-\frac12$ xuất hiện luân phiên.
:::

::: answer chk:lipf-computing
1. Ta có $F^+(x) = f(a) + L|x - a|$ và $F^-(x) = f(a) - L|x - a|$, hai mặt nón có đỉnh tại điểm dữ liệu.
2. Lấy hai điểm mà thương của chúng bằng $2$. Tại điểm có giá trị lớn hơn, $F^+$ nhỏ hơn giá trị đã cho, và tại điểm kia, $F^-$ lớn hơn giá trị đã cho. Vậy các kết quả không phải là mở rộng.
3. Toàn bộ dữ liệu không có hằng số $L$. Nếu có, @lem:lipf-balls sẽ cho $\lambda \le 1$, không kể các sai số làm tròn.
:::

## Bài tập

::: solution exr:lipf-constants
*Hàm sin.* Theo định lý giá trị trung bình, hằng số không quá $\sup |\cos| = 1$. Thương $\frac{\sin h}{h}$ tiến tới $1$ khi $h \to 0$. Vậy $\operatorname{Lip}(f) = 1$.

*Hàm bình phương.* Ta có $\big| |x|^2 - |y|^2 \big| = |(x + y) \cdot (x - y)| \le 2|x - y|$ trên hình cầu đơn vị. Với $x = e_1$ và $y = (1 - t) e_1$, thương bằng $2 - t$, và nó tiến tới $2$ khi $t \to 0$. Vậy $\operatorname{Lip}(f) = 2$.

*Giá trị lớn nhất.* Cho $x_k$ là tọa độ lớn nhất của $x$. Khi đó $f(x) - f(y) \le x_k - y_k \le |x - y|$, và ta có thể đổi chỗ $x$ và $y$. Các điểm $e_1$ và $0$ có thương bằng $1$. Vậy $\operatorname{Lip}(f) = 1$.
:::

::: solution exr:lipf-opening-constant
Đặt $x = r \cos \theta$ và $y = r \sin \theta$ trong @eq:lipf-slopes-gradient. Khi đó $\partial_x g = 2 \cos \theta \sin^3 \theta$ và $\partial_y g = \cos^2 \theta \, (\cos^2 \theta - \sin^2 \theta)$. Với $u = \sin^2 \theta$, ta có
$$ |\nabla g|^2 = 4(1 - u) u^3 + (1 - u)^2 (1 - 2u)^2 = \big( 4u^3 - 4u^4 \big) + \big( 1 - 6u + 13u^2 - 12u^3 + 4u^4 \big) = 1 - 6u + 13u^2 - 8u^3 . $$
Vậy $1 - |\nabla g|^2 = u \, (6 - 13u + 8u^2)$. Biệt thức của nhân tử thứ hai là $169 - 192 < 0$, nên nhân tử này dương. Do đó $|\nabla g| \le 1$ ở ngoài điểm $0$, và dấu bằng chỉ xảy ra khi $u = 0$.

Theo định lý giá trị trung bình, $|g(p) - g(q)| \le |p - q|$ nếu đoạn thẳng từ $p$ đến $q$ không chứa $0$. Các cặp khác là giới hạn của những cặp như vậy, và $g$ liên tục. Vậy $g$ có hằng số $1$. Nó không có hằng số nào nhỏ hơn, vì $\partial_y g(1, 0) = 1$. Vậy $\operatorname{Lip}(g) = 1$.
:::

::: solution exr:lipf-tent
Theo @eq:lipf-mcshane, $F^+(x) = \min(|x|, |x - l|)$ và $F^-(x) = -F^+(x)$. Trên $[0, l]$ đồ thị của $F^+$ là một cái lều có chiều cao $\frac l2$ tại $x = \frac l2$. Mọi mở rộng $F$ thỏa mãn $F \le F^+$, nên tích phân lớn nhất là tích phân của $F^+$, tức diện tích của một tam giác: $\frac12 \cdot l \cdot \frac l2 = \frac{l^2}{4}$.
:::

::: solution exr:lipf-square
*Hình vuông đặc.* Ở phần trong, $d = 0$, và $d$ khả vi. Một điểm ở ngoài có đúng một điểm gần nhất trong tập lồi $Q$, nên $d$ khả vi tại đó theo @ex:lipf-distance. Cho $x \in \partial Q$, chẳng hạn với $x_1 = 1$. Khi đó $d(x + te_1) = t$ với $t \ge 0$, và $d(x + te_1) = 0$ với $-2 \le t \le 0$. Hai độ dốc là $1$ và $0$. Vậy tập xấu là $\partial Q$, kể cả các đỉnh.

*Biên.* Ở ngoài $Q$ không có gì thay đổi. Tại $x \in \partial Q$, hàm $d \ge 0$ đạt giá trị nhỏ nhất, nên đạo hàm, nếu có, sẽ bằng $0$. Nhưng với $x_1 = 1$ ta có $d(x + te_1) = t$ khi $t \ge 0$, nên không có đạo hàm. Với $x$ ở phần trong, các khoảng cách đến bốn cạnh là $1 - x_1$, $1 + x_1$, $1 - x_2$, $1 + x_2$, và $d(x) = 1 - \max(|x_1|, |x_2|)$. Điểm gần nhất là duy nhất khi và chỉ khi có đúng một trong bốn số này là nhỏ nhất. Điều này sai khi và chỉ khi $|x_1| = |x_2|$. Vậy tập xấu gồm $\partial Q$ và hai đường chéo.
:::

::: solution exr:lipf-chain
*Phần 1.* Ta có thể làm $Z$ lớn hơn, nên giả sử $Z$ là một tập Borel. Cho $n = 1$, và cho $E$ là tập các điểm $x \in u^{-1}(Z)$ mà tại đó $u'(x)$ tồn tại và khác $0$. Với $k \in \mathbb{N}$, cho $A_k$ là tập các điểm $x \in E$ thỏa mãn $|u(y) - u(x)| \ge \frac1k |y - x|$ với mọi $y$ có $|y - x| < \frac1k$. Khi đó $E = \bigcup_k A_k$. Cho $J$ là một khoảng có độ dài nhỏ hơn $\frac1k$. Trên $A_k \cap J$, hàm $u$ là đơn ánh, và hàm ngược của nó có hằng số $k$. Tập $u(A_k \cap J) \subseteq Z$ có độ đo $0$. Theo @thm:cvar-lipschitz-null, ảnh $A_k \cap J$ của nó qua hàm ngược có độ đo $0$. Một số đếm được các khoảng $J$ phủ đường thẳng, nên $|E| = 0$.

Với $n \ge 2$, cho $E_i$ là tập các điểm của $u^{-1}(Z)$ mà tại đó $\partial_i u$ tồn tại và khác $0$. Nó là một tập Borel, như trong @lem:lipf-borel. Theo trường hợp thứ nhất, nó giao mỗi đường thẳng theo hướng $e_i$ theo một tập có độ đo $0$. Theo định lý Tonelli, $|E_i| = 0$. Vì $Du$ tồn tại hầu khắp nơi, $Du = 0$ tại hầu hết mọi điểm của $u^{-1}(Z)$.

*Phần 2.* Hàm $h \circ u$ là Lipschitz. Cho $Z$ là tập có độ đo không mà ở đó $h$ không khả vi. Giả sử $u$ khả vi tại $x$. Nếu $u(x) \notin Z$, đây là quy tắc dây chuyền. Nếu $u(x) \in Z$, thì theo phần 1 ta có thể giả sử $Du(x) = 0$. Với một hằng số $H$ của $h$, ta có
$$ |h(u(y)) - h(u(x))| \le H |u(y) - u(x)| , $$
và vế phải chia cho $|y - x|$ tiến tới $0$. Vậy $D(h \circ u)(x) = 0$.
:::

::: solution exr:lipf-limits
Bất đẳng thức $|f_j(x) - f_j(y)| \le L|x - y|$ được bảo toàn khi qua giới hạn. Vậy $f$ có hằng số $L$.

Cho $K$ compact và $\varepsilon > 0$. Có các điểm $z_1, \dots, z_k$ sao cho mỗi $x \in K$ cách một trong các điểm đó một khoảng không quá $\varepsilon$. Với $j$ lớn ta có $|f_j(z_i) - f(z_i)| \le \varepsilon$ với mọi $i$. Khi đó với $x \in K$ và một điểm $z_i$ gần nó, ta có
$$ |f_j(x) - f(x)| \le |f_j(x) - f_j(z_i)| + |f_j(z_i) - f(z_i)| + |f(z_i) - f(x)| \le (2L + 1) \varepsilon . $$

Các đạo hàm không nhất thiết hội tụ. Các hàm $f_j(x) = \frac1j \sin(jx)$ trên đường thẳng có hằng số $1$ và tiến tới $0$. Nếu $f_j'(x) = \cos(jx)$ tiến tới $0$ hầu khắp nơi, thì $\int_0^{2\pi} \cos^2(jx) \, dx \to 0$ theo @thm:mct-dominated. Nhưng tích phân này bằng $\pi$ với mỗi $j$.
:::

::: solution exr:lipf-modulus
Đặt $F(x) = \inf_{a \in A} \big( f(a) + \omega(d(x, a)) \big)$. Cố định $a_0 \in A$. Vì $\omega$ không giảm, $\omega(d(a, a_0)) \le \omega \big( d(a, x) + d(x, a_0) \big) \le \omega(d(a, x)) + \omega(d(x, a_0))$. Vậy
$$ f(a) + \omega(d(x, a)) \ge f(a_0) - \omega(d(a, a_0)) + \omega(d(x, a)) \ge f(a_0) - \omega(d(x, a_0)) , $$
và $F(x)$ là một số thực.

Với $x \in A$, cách chọn $a = x$ cho $F(x) \le f(x)$, vì $\omega(0) = 0$. Giả thiết về $f$ cho $f(a) + \omega(d(x, a)) \ge f(x)$, nên $F(x) = f(x)$. Với $x, y \in X$ ta có $\omega(d(x, a)) \le \omega(d(x, y)) + \omega(d(y, a))$. Cộng $f(a)$ rồi lấy cận dưới đúng, ta được $F(x) \le F(y) + \omega(d(x, y))$. Sau đó đổi chỗ $x$ và $y$.

Bây giờ cho $\omega(t) = t^2$, $A = \{0, 1\}$, $f(0) = 0$ và $f(1) = 1$. Dữ liệu thỏa mãn bất đẳng thức. Một mở rộng sẽ có $|F(\frac12) - 0| \le \frac14$ và $|1 - F(\frac12)| \le \frac14$, và do đó $1 \le \frac12$. Điều này sai.
:::

::: solution exr:lipf-maxnorm
Hai điểm khác nhau của $A$ có hiệu là $(2, -2)$, $(2, 0)$ hoặc $(0, 2)$, sai khác dấu. Theo chuẩn cực đại, mỗi hiệu có độ dài $2$. Các đỉnh $y_1, y_2, y_3$ của tam giác cũng cách nhau một khoảng $2$. Vậy $f$ bảo toàn mọi khoảng cách, và nó có hằng số $1$.

Mỗi điểm của $A$ cách $0$ một khoảng $1$. Một mở rộng có hằng số $c$ cần một điểm $y$ thỏa mãn $|y - y_i| \le c$ với mọi $i$. Cho $s$ là tâm của tam giác, với $|y_i - s| = \frac{2}{\sqrt3}$. Vì $\sum_i (y_i - s) = 0$, ta có
$$ 3c^2 \ge \sum_{i=1}^{3} |y - y_i|^2 = 3|y - s|^2 + \sum_{i=1}^{3} |y_i - s|^2 \ge 3 \cdot \tfrac43 = 4 . $$
Vậy $c \ge \frac{2}{\sqrt3} > 1$. Với $y = s$, hằng số $\frac{2}{\sqrt3} = 1.1547\ldots$ đạt được, nên đây là hằng số nhỏ nhất.
:::

::: solution exr:lipf-level
Đặt $Z = \{f = c\}$, một tập đóng. Theo @thm:lipf-rademacher và @thm:ldiff-density, hầu hết mọi $x \in Z$ là một điểm mật độ của $Z$ mà tại đó $f$ khả vi. Cho $x$ là một điểm như vậy, và giả sử $Df(x) v \ne 0$ với một vectơ đơn vị $v$ nào đó. Khi đó có $\eta > 0$ và một tập mở $V$ các vectơ đơn vị với $v \in V$ và $|Df(x) w| \ge \eta$ với mọi $w \in V$. Với $s > 0$ nhỏ và mọi $w \in V$, ta có
$$ |f(x + sw) - c| \ge s|Df(x) w| - \tfrac{\eta}{2} s \ge \tfrac{\eta}{2} s > 0 . $$
Vậy với $r$ nhỏ, các điểm $x + sw$ có $0 < s < r$ và $w \in V$ không thuộc $Z$. Chúng chiếm một phần dương cố định của $B(x, r)$. Điều này mâu thuẫn với mật độ. Vậy $Df(x) = 0$.

Với hai ánh xạ Lipschitz $f$ và $g$, hãy áp dụng điều này cho $f - g$ và $c = 0$: $Df = Dg$ tại hầu hết mọi điểm của $\{f = g\}$.
:::

::: solution exr:lipf-monotone
Cho $E$ là tập các điểm $x \in (a, b)$ mà ở gần đó các thương $\frac{|f(y) - f(x)|}{|y - x|}$ không bị chặn, và cho $M > 0$. Với mỗi $x \in E$ có $y \in (a, b)$, $y \ne x$, thỏa mãn $|f(y) - f(x)| > M|y - x|$. Cho $I_x$ là khoảng mở có hai đầu mút $x$ và $y$. Theo phần 2 của @thm:ldiff-vitali-lemma, trong số chúng có một số đếm được các khoảng rời nhau $I_1, I_2, \dots$ sao cho các khoảng $5I_j$ phủ hợp của mọi $I_x$. Với mỗi $x$, khoảng $I_x$ nằm trong một trong các khoảng $5I_j$. Vậy đầu mút $x$ của nó nằm trong bao đóng của $5I_j$.

Hàm $f$ không giảm, và nó tăng thêm nhiều hơn $M|I_j|$ trên $I_j$. Trên hữu hạn khoảng rời nhau, tổng độ tăng không quá $f(b) - f(a)$. Do đó
$$ |E| \le \sum_j 5|I_j| \le \frac5M \sum_j M |I_j| \le \frac5M \big( f(b) - f(a) \big) . $$
Điều này đúng với mọi $M > 0$, nên $|E| = 0$. Hầu hết mọi điểm của $(a, b)$ nằm trong tập $S$ của @eq:lipf-stepanov-set với $U = (a, b)$. Theo @thm:lipf-stepanov, $f$ khả vi hầu khắp nơi.
:::

::: solution exr:lipf-convex
*Bị chặn.* Cho $a \in \mathbb{R}^n$ và $R > 0$. Hình cầu $B(a, R)$ nằm trong một hình lập phương đóng có tâm $a$. Mỗi điểm của hình lập phương là một tổ hợp lồi của $2^n$ đỉnh của nó. Vậy $f \le m$ trên hình lập phương, trong đó $m$ là giá trị lớn nhất tại các đỉnh. Với $x \in B(a, R)$, điểm $2a - x$ cũng nằm trong hình cầu, và $f(a) \le \frac12 f(x) + \frac12 f(2a - x)$. Vậy $f(x) \ge 2f(a) - m$.

*Lipschitz.* Cho $|f| \le m'$ trên $B(a, 2r)$. Cho $x \ne y$ là các điểm của $B(a, r)$, và đặt $\delta = |y - x|$ và $z = y + \frac{r}{\delta}(y - x)$. Khi đó $z \in B(a, 2r)$ và $y = \frac{r}{r + \delta} x + \frac{\delta}{r + \delta} z$. Do tính lồi, ta có
$$ f(y) - f(x) \le \frac{\delta}{r + \delta} \big( f(z) - f(x) \big) \le \frac{2m'}{r} |y - x| . $$
Đổi chỗ $x$ và $y$. Vậy $f$ có hằng số $\frac{2m'}{r}$ trên $B(a, r)$.

*Khả vi.* Vậy $f$ Lipschitz trên các tập compact, và @thm:lipf-rademacher áp dụng được với $U = \mathbb{R}^n$.
:::

::: solution exr:lipf-touching
Cho $s$ là cạnh của $Q$. Cho $Q' \ne Q$ là một hình lập phương Whitney có một điểm chung $z \in Q \cap Q'$. Theo phần 2 của @lem:lipf-whitney-cubes, cạnh của $Q'$ không nhỏ hơn $\frac s4$. Vậy $Q'$ là hợp của các hình lập phương nhị phân cạnh $\frac s4$, và một trong số đó, gọi là $P$, chứa $z$. Phần trong của $P$ và $Q$ rời nhau, vì phần trong của $Q'$ và $Q$ rời nhau.

Vậy $P$ là một trong các hình lập phương nhị phân cạnh $\frac s4$ chạm $Q$ từ bên ngoài. Cùng với $4^n$ hình lập phương có cạnh này nằm trong $Q$, chúng lấp đầy một hình lập phương cạnh $\frac{6s}{4}$, gồm $6^n$ hình lập phương. Vậy có $6^n - 4^n$ hình như thế. Hai hình lập phương Whitney khác nhau có phần trong rời nhau, nên chúng chứa các hình lập phương $P$ khác nhau. Điều này cho cận cần tìm. Trong mặt phẳng, số này là $36 - 16 = 20$.
:::

::: solution exr:lipf-random
*Cận.* Cho $a \in A$. Khi đó $F^+(x) \le f(a) + L|x - a|$ và $F^-(x) \ge f(a) - L|x - a|$. Vậy $F^+(x) - F^-(x) \le 2L|x - a|$ với mọi $a \in A$. Với tập hữu hạn $A$, giá trị nhỏ nhất của $|x - a|$ là $d(x, A)$.

Hàm $f$ có hằng số $1$, vì nó là một khoảng cách. Phép thử của gói chương trình dùng một danh sách cố định các điểm ngẫu nhiên. Nó cho các số sau đây, làm tròn đến ba chữ số sau dấu chấm.

| $k$ | hằng số của dữ liệu | $F^+ - F^-$ lớn nhất | sai số lớn nhất của trung bình cộng |
| --- | --- | --- | --- |
| $10$ | $0.840$ | $0.732$ | $0.285$ |
| $40$ | $1.000$ | $0.429$ | $0.213$ |
| $160$ | $1.000$ | $0.192$ | $0.095$ |
| $640$ | $1.000$ | $0.120$ | $0.060$ |

Sai số không bao giờ lớn hơn một nửa của khoảng chênh, như @sec:lipf-computing cho thấy, và trong ba hàng cuối nó ở gần cận này. Từ hàng đầu đến hàng cuối, số điểm tăng lên $64$ lần, nên khoảng cách điển hình từ một điểm đến dữ liệu giảm khoảng $8$ lần. Khoảng chênh giảm $6.1$ lần. Hàng đầu cho thấy một nguy cơ. Nếu bạn lấy hằng số $0.840$ của dữ liệu làm $L$, thì chính hàm $f$ không phải là một mở rộng có hằng số này. Các điểm ngẫu nhiên khác cho các số khác.
:::

::: solution exr:lipf-dense-poles
*Một cực.* Hàm $\varphi$ bằng $0$ với $|x| \ge 1$ và liên tục ở ngoài điểm $0$, và $\int |\varphi|^2$ hữu hạn, vì $\varphi$ tăng chậm hơn mọi lũy thừa của $\frac{1}{|x|}$. Theo @eq:lipf-pole-energy với $n = 2$, ta có $\int |\nabla \varphi|^2 = 2\pi$. Hàm $\nabla \varphi$ là gradient yếu. Với một hàm thử $\psi$, hãy lấy tích phân từng phần trên $\{\varepsilon < |x| < 1\}$. Hạng tử biên trên $|x| = 1$ bằng $0$, vì $\varphi = 0$ ở đó. Hạng tử biên trên $|x| = \varepsilon$ không quá $2\pi\varepsilon \, \varphi(\varepsilon) \sup |\psi|$, và số này tiến tới $0$. Hãy so sánh với @ex:esb-loglog. Vậy $\varphi \in W^{1,2}(\mathbb{R}^2)$.

*Tổng.* Mọi hàm $\varphi(\cdot - q_j)$ có cùng chuẩn $c$ trong $W^{1,2}(\mathbb{R}^2)$. Với $k < l$, các tổng riêng thỏa mãn $\lVert u_l - u_k \rVert \le \sum_{j > k} 2^{-j} c = 2^{-k} c$. Không gian này đầy đủ (@thm:esb-complete), nên $u_k$ tiến tới một hàm $u$ trong $W^{1,2}(\mathbb{R}^2)$.

*Không bị chặn.* Mọi hạng tử đều không nhỏ hơn $0$. Một dãy con của $u_k$ tiến tới $u$ hầu khắp nơi, nên $u \ge 2^{-j} \varphi(\cdot - q_j)$ hầu khắp nơi, với mỗi $j$. Cho $v = u$ hầu khắp nơi. Cho $B$ là một hình cầu mở và $T > 0$. Hình cầu này chứa một điểm $q_j$ nào đó. Vì $\varphi(x) \to \infty$ khi $x \to 0$, có $\delta > 0$ với $B(q_j, \delta) \subset B$ và $2^{-j} \varphi(x - q_j) > T$ khi $0 < |x - q_j| < \delta$. Vậy $v > T$ tại hầu hết mọi điểm của $B(q_j, \delta)$. Do đó $v$ không bị chặn trong $B$.
:::

::: solution exr:lipf-sequence
*Phần 1, điều kiện cần.* Nếu $g$ như trong đề bài, thì $c_j = g(a_j) \to g(0)$. Theo định lý giá trị trung bình, $s_j = g'(\xi_j)$ với $a_{j+1} < \xi_j < a_j$. Vậy $s_j \to g'(0)$.

*Phần 1, điều kiện đủ.* Cho $c_j \to c$ và $s_j \to s$. Đặt $F = \{0\} \cup \{a_1, a_2, \dots\}$, một tập compact, với $f(a_j) = c_j$, $f(0) = c$, $L(a_j) = s_j$ và $L(0) = s$. Điểm giới hạn duy nhất của $F$ là $0$, nên $f$ và $L$ liên tục. Với $i < j$, hệ số góc của $f$ giữa $a_i$ và $a_j$ là một trung bình của các số $s_i, \dots, s_{j-1}$ với các trọng số $a_l - a_{l+1}$. Khi $j \to \infty$, hệ số góc giữa $a_i$ và $0$ là giới hạn của các trung bình như vậy.

Cho $\varepsilon > 0$. Chọn $k$ sao cho $|s_j - s| \le \varepsilon$ với $j \ge k$. Với hai điểm của $F \cap [0, a_k]$, hệ số góc chênh với $s$ không quá $\varepsilon$, và các giá trị của $L$ cũng vậy. Vậy thương trong @eq:lipf-whitney-condition không quá $2\varepsilon$ với một cặp như vậy. Nếu một cặp có một điểm $a_i$ với $i < k$, thì khoảng cách của nó không nhỏ hơn số nhỏ nhất trong các số $a_l - a_{l+1}$ có $l < k$. Với $t$ nhỏ hơn số đó, không có cặp nào như vậy, và $\rho_F(t) \le 2\varepsilon$. Theo @thm:lipf-whitney có một hàm $g \in C^1(\mathbb{R})$ với $g = f$ trên $F$.

*Phần 2.* Theo thứ tự giảm dần, các điểm là $a_{2i-1} = 2^{-i} + 8^{-i}$ và $a_{2i} = 2^{-i}$, vì $2^{-i-1} + 8^{-i-1} < 2^{-i}$. Ta có $\frac{c_j}{a_j} = 0$ với $j$ chẵn và $\frac{c_j}{a_j} \le \frac{8^{-i}}{2^{-i}} = 4^{-i}$ với $j = 2i - 1$. Vậy $\frac{c_j}{a_j} \to 0$, và dữ liệu có đạo hàm $0$ tại điểm $0$. Nhưng $s_{2i-1} = \frac{8^{-i}}{8^{-i}} = 1$, và $s_{2i} < 0$, vì giá trị tăng từ $0$ lên $8^{-i-1}$ khi điểm giảm từ $a_{2i}$ xuống $a_{2i+1}$. Vậy các hệ số góc không hội tụ, và không có hàm $g$ nào như vậy.
:::

::: solution exr:lipf-mixed
*Một tập đóng không có điểm trong.* Trong mỗi khoảng mở $J$ có một tập compact có độ đo dương không chứa khoảng nào. Lấy một đoạn $J' \subset J$ có độ dài $l > 0$, và với mỗi $j$, bỏ khỏi $J'$ một khoảng mở có độ dài $2^{-j-1} l$ quanh số hữu tỉ $q_j$. Tập bị bỏ đi có độ đo không quá $\frac l2$.

*Các tập.* Cho $I_1, I_2, \dots$ là các khoảng mở có hai đầu mút hữu tỉ. Ta lần lượt chọn các tập compact $A_1, B_1, A_2, B_2, \dots$, tất cả đều có độ đo dương, không có điểm trong và rời nhau, với $A_j, B_j \subset I_j$. Điều này làm được. Hợp của hữu hạn tập đã chọn trước đó là đóng và không chứa khoảng nào. Vậy phần bù của nó trong $I_j$ mở và khác rỗng, và chứa một khoảng mở, trong đó ta tìm được tập tiếp theo.

*Hàm số.* Đặt $E = \bigcup_j A_j$, đặt $h = 1$ trên $E$ và $h = -1$ trên $\mathbb{R} \setminus E$, và đặt $f(x) = \int_0^x h(s) \, ds$. Khi đó $f$ có hằng số $1$, và $f' = h$ hầu khắp nơi theo @thm:ldiff-ftc. Mọi khoảng mở chứa một khoảng $I_j$ nào đó. Vậy nó chứa $A_j$, nơi $h = 1$, và chứa $B_j$, nơi $h = -1$, vì $B_j$ rời với mọi tập $A_i$.
:::

::: solution exr:lipf-lean
Chứng minh đi theo @thm:lipf-mcshane. Bước đầu tiên là bất đẳng thức $F(x) \le F(y) + L \, d(x, y)$, được gọi là `one`. Từ `IsGLB` cho hai điều: `(hF x).1` nói rằng `F x` là một cận dưới, và `(hF x).2` nói rằng nó là cận dưới lớn nhất.

```lean
import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Tactic.Linarith

variable {X : Type*} [PseudoMetricSpace X]

/-- The largest extension, from a greatest lower bound. -/
theorem largest_extension {A : Set X} {f F : X → ℝ} {L : ℝ} (hL : 0 ≤ L)
    (hf : ∀ a ∈ A, ∀ b ∈ A, |f a - f b| ≤ L * dist a b)
    (hF : ∀ x, IsGLB ((fun a => f a + L * dist x a) '' A) (F x)) :
    (∀ a ∈ A, F a = f a) ∧ (∀ x y, |F x - F y| ≤ L * dist x y) ∧
      ∀ G : X → ℝ, (∀ a ∈ A, G a = f a) → (∀ x y, |G x - G y| ≤ L * dist x y) →
        ∀ x, G x ≤ F x := by
  have one : ∀ x y, F x ≤ F y + L * dist x y := by
    intro x y
    have h : F x - L * dist x y ≤ F y := by
      apply (hF y).2
      rintro _ ⟨a, ha, rfl⟩
      have h1 : F x ≤ f a + L * dist x a := (hF x).1 ⟨a, ha, rfl⟩
      have h2 := mul_le_mul_of_nonneg_left (dist_triangle x y a) hL
      rw [mul_add] at h2
      change F x - L * dist x y ≤ f a + L * dist y a
      linarith
    linarith
  refine ⟨?_, ?_, ?_⟩
  · intro a ha
    apply le_antisymm
    · have h : F a ≤ f a + L * dist a a := (hF a).1 ⟨a, ha, rfl⟩
      simpa using h
    · apply (hF a).2
      rintro _ ⟨b, hb, rfl⟩
      have h := (abs_le.1 (hf a ha b hb)).2
      change f a ≤ f b + L * dist a b
      linarith
  · intro x y
    have h1 := one x y
    have h2 := one y x
    rw [dist_comm y x] at h2
    exact abs_le.2 ⟨by linarith, by linarith⟩
  · intro G hG hGL x
    apply (hF x).2
    rintro _ ⟨a, ha, rfl⟩
    have h := (abs_le.1 (hGL x a)).2
    rw [hG a ha] at h
    change G x ≤ f a + L * dist x a
    linarith
```

Giả thiết `hF` thay cho cận dưới đúng. Trong Mathlib, cận dưới đúng của một tập không có cận dưới là $0$, nên với `sInf` trước hết bạn sẽ phải chứng minh rằng các số này có một cận dưới. Với một tập rỗng $A$, không số thực `F x` nào là cận dưới lớn nhất, và giả thiết loại trừ trường hợp này.
:::

::: solution exr:lipf-c11
*Hàm số.* Với dữ liệu này $\rho_K(t) \le Mt$, và $L$ liên tục. Hàm $f$ cũng liên tục, theo bất đẳng thức thứ nhất. Vậy @thm:lipf-whitney cho $g \in C^1(\mathbb{R}^n)$ với $g = f$ và $\nabla g = L$ trên $F$. Nếu $F = \mathbb{R}^n$, thì $\nabla g = L$ có hằng số $M$. Trong trường hợp còn lại, ta dùng hàm trong @eq:lipf-whitney-extension. Trong phần sau đây, $C_1, C_2, \dots$ chỉ phụ thuộc vào $n$.

*Các đa thức.* Với $b, c \in F$, công thức của Bước 1 cho
$$ |P_b(x) - P_c(x)| \le M|b - c| \, \big( |b - c| + |x - b| \big) , \qquad |\nabla P_b - \nabla P_c| \le M|b - c| . $$
Cho $x \in U$, đặt $d = d(x, F)$, và cho $b$ là một điểm của $F$ gần $x$ nhất. Nếu $x \in Q^*$, thì $|x - p_Q| \le 6d$ và $|p_Q - b| \le 7d$. Vậy
$$ |P_{p_Q}(x) - P_b(x)| \le 7Md \cdot 13d = 91 Md^2 , \qquad |L(p_Q) - L(b)| \le 7Md . $$

*Các đạo hàm cấp hai trong $U$.* Các hàm $P_{p_Q} - P_b$ là affine, và các đạo hàm của $\sum_Q \varphi_Q = 1$ bằng $0$. Vậy ta có
$$ \partial_i \partial_k g = \sum_Q \Big( \partial_i \partial_k \varphi_Q \, (P_{p_Q} - P_b) + \partial_i \varphi_Q \, \partial_k (P_{p_Q} - P_b) + \partial_k \varphi_Q \, \partial_i (P_{p_Q} - P_b) \Big) $$
tại $x$. Không quá $3 \cdot 2^n$ hạng tử khác $0$. Theo @eq:lipf-partition-bound, tổng không quá $C_1 \big( d^{-2} \cdot Md^2 + d^{-1} \cdot Md \big) = 2C_1 M$. Vậy $|D^2 g| \le C_2 M$ trong $U$.

*Các điểm của $F$.* Từ @eq:lipf-whitney-gradient, trừ $L(b)$ trong tổng thứ nhất, ta được $|\nabla g(x) - L(b)| \le 7Md + C_3 \, d^{-1} \cdot Md^2 = C_4 Md$. Cho $a \in F$. Khi đó $d \le |x - a|$ và $|b - a| \le |b - x| + |x - a| \le 2|x - a|$. Vậy
$$ |\nabla g(x) - \nabla g(a)| \le C_4 Md + M|b - a| \le (C_4 + 2) M|x - a| . $$
Với $x \in F$, điều này đúng theo giả thiết.

*Hai điểm.* Cho $x, y \in \mathbb{R}^n$. Nếu đoạn thẳng từ $x$ đến $y$ nằm trong $U$, thì $|\nabla g(x) - \nabla g(y)| \le C_2 M|x - y|$ theo định lý giá trị trung bình. Trong trường hợp còn lại, đoạn thẳng chứa một điểm $a \in F$, và
$$ |\nabla g(x) - \nabla g(y)| \le (C_4 + 2) M \big( |x - a| + |a - y| \big) = (C_4 + 2) M|x - y| . $$
Vậy $\nabla g$ có hằng số $CM$ với $C = \max(C_2, C_4 + 2)$.

*Điều kiện cần.* Cho $g \in C^1(\mathbb{R}^n)$, và cho $\nabla g$ có hằng số $M'$. Đặt $f = g$ và $L = \nabla g$ trên $F$. Khi đó $|L(b) - L(a)| \le M'|b - a|$, và
$$ |g(b) - g(a) - \nabla g(a) \cdot (b - a)| = \Big| \int_0^1 \big( \nabla g(a + t(b - a)) - \nabla g(a) \big) \cdot (b - a) \, dt \Big| \le M'|b - a|^2 \int_0^1 t \, dt = \tfrac{M'}{2} |b - a|^2 . $$
Vậy @eq:lipf-c11 đúng với $M = M'$.
:::
