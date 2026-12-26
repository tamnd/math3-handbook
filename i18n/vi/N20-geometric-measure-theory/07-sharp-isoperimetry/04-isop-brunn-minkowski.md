---
title: "Tổng của các tập"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/04-isop-brunn-minkowski.md
source_hash: "2fd7fdd5"
translator: agent
reviewed_by: ""
---

Với các tập $A$ và $B$ trong $\mathbb{R}^n$, đặt $A + B = \{ a + b : a \in A, \ b \in B \}$. Tập $E + B(0, r)$ là tập mọi điểm có khoảng cách đến $E$ nhỏ hơn $r$. Với $r$ nhỏ, nó thêm vào $E$ một lớp có độ dày $r$, nên thể tích của nó cho biết chu vi.

::: example ex:isop-sum (Một hình vuông và một hình tròn)
Cho $Q$ là hình vuông đơn vị đóng và $B$ là hình tròn đóng bán kính $r$. Khi đó $Q + B$ gồm $Q$, bốn hình chữ nhật có các cạnh $1$ và $r$, và bốn phần tư hình tròn, xem @fig:isop-sum. Vậy
$$ |Q + B| = 1 + 4r + \pi r^2 . $$ {#eq:isop-square-disc}
Số hạng thứ nhất là diện tích của $Q$, hệ số của $r$ là chu vi của nó, và số hạng cuối là diện tích của $B$. Mặt khác, $(|Q|^{1/2} + |B|^{1/2})^2 = 1 + 2 \sqrt\pi \, r + \pi r^2$. Vì $2 \sqrt\pi = 3.545 < 4$, tổng này lớn hơn số đó. Hai số $4$ và $3.545$ là chu vi của hình vuông và của hình tròn có diện tích $1$.
:::

::: figure fig:isop-sum {fig=n20-isop-sum width=0.95}
Tổng của hình vuông đơn vị và một hình tròn bán kính $r = 0.4$. Các hình chữ nhật có tổng diện tích $4r$, và bốn góc ghép thành một hình tròn diện tích $\pi r^2$.
:::

## Bất đẳng thức Brunn-Minkowski

Tổng của hai tập compact là compact, và tổng của hai tập mở là mở. Với các tập đo được, tổng không nhất thiết đo được. Vậy ta nói về một tập đo được chứa tổng này.

::: theorem thm:isop-brunn-minkowski (Brunn và Minkowski)
Cho $n \ge 1$, cho $A, B \subset \mathbb{R}^n$ đo được và khác rỗng, và cho $C$ đo được với $A + B \subset C$. Khi đó
$$ |C|^{1/n} \ge |A|^{1/n} + |B|^{1/n} . $$ {#eq:isop-brunn-minkowski}
:::

Đây là **bất đẳng thức Brunn-Minkowski**. Trong số chiều $1$, nó nói rằng $|C| \ge |A| + |B|$.

::: proof
*Bước 1: các hình hộp.* Cho $A$ và $B$ là các hình hộp mở có các cạnh $a_i$ và $b_i$ song song với các trục. Khi đó $A + B$ là một hình hộp có các cạnh $a_i + b_i$. Theo @prop:lag-am-gm, ta có
$$ \frac{|A|^{1/n} + |B|^{1/n}}{|A + B|^{1/n}} = \prod_i \Big( \frac{a_i}{a_i + b_i} \Big)^{1/n} + \prod_i \Big( \frac{b_i}{a_i + b_i} \Big)^{1/n} \le \frac1n \sum_i \frac{a_i + b_i}{a_i + b_i} = 1 . $$

*Bước 2: hợp hữu hạn của các hình hộp mở rời nhau.* Ta dùng quy nạp theo tổng số hình hộp trong $A$ và $B$. Ta có thể giả sử $A$ có ít nhất hai hình hộp. Hai hình hộp mở rời nhau có các khoảng rời nhau ở một tọa độ $i$ nào đó. Vậy có một số $c$ sao cho $A^+ = A \cap \{x_i > c\}$ và $A^- = A \cap \{x_i < c\}$ khác rỗng, và mỗi tập có ít hình hộp hơn $A$. Đặt $\theta^\pm = \frac{|A^\pm|}{|A|}$, nên $\theta^+ + \theta^- = 1$. Ta tịnh tiến $B$ sao cho các tập $B^+$ và $B^-$ ở hai phía của cùng siêu phẳng $\{x_i = c\}$ có $|B^\pm| = \theta^\pm |B|$. Chúng có không nhiều hình hộp hơn $B$. Các tập $A^+ + B^+$ và $A^- + B^-$ nằm ở hai phía khác nhau của $\{x_i = 2c\}$. Vậy theo giả thiết quy nạp
$$ |A + B| \ge \sum_\pm \big( |A^\pm|^{1/n} + |B^\pm|^{1/n} \big)^n = \sum_\pm \theta^\pm \big( |A|^{1/n} + |B|^{1/n} \big)^n = \big( |A|^{1/n} + |B|^{1/n} \big)^n . $$

*Bước 3: các tập compact.* Cho $A_j$ là hợp của các hình lập phương nhị phân mở cạnh $2^{-j}$ có bao đóng gặp $A$, và định nghĩa $B_j$ theo cùng cách đó. Khi đó $|A_j| \ge |A|$ và $|B_j| \ge |B|$. Với mỗi điểm của $A_j + B_j$, có một điểm của $A + B$ mà ở mỗi tọa độ khoảng cách không quá $2^{1-j}$. Các lân cận này của tập compact $A + B$ giảm dần đến nó, nên $\limsup_j |A_j + B_j| \le |A + B|$. Bây giờ dùng Bước 2.

*Bước 4: các tập đo được.* Lấy các tập compact khác rỗng $A' \subset A$ và $B' \subset B$. Khi đó $|C|^{1/n} \ge |A'|^{1/n} + |B'|^{1/n}$ theo Bước 3. Lấy cận trên đúng theo $A'$ và $B'$, ta được khẳng định.
:::

## Bất đẳng thức đẳng chu dưới dạng một đạo hàm

Ta được một chứng minh thứ hai của @thm:isop-inequality. Cho $E$ là một tập mở bị chặn, khác rỗng, có biên thuộc lớp $C^\infty$. Theo @eq:isop-brunn-minkowski, ta có
$$ |E + B(0, r)| \ge \big( |E|^{1/n} + r \omega_n^{1/n} \big)^n \ge |E| + n r \, \omega_n^{1/n} |E|^{(n-1)/n} . $$ {#eq:isop-minkowski-lower}
Để có một cận trên, đặt $F = \overline{E}$ và $d(x) = d(x, F)$. Pháp tuyến ngoài $\nu$ là Lipschitz trên tập compact $\partial E$, với một hằng số $C$. Một điểm $x$ với $d(x) = t > 0$ có một điểm gần nhất $y \in \partial E$. Vectơ $x - y$ trực giao với $\partial E$ tại $y$ và hướng ra ngoài $E$, nên $x = y + t \nu(y)$. Do đó $\{d = t\}$ nằm trong ảnh của $\partial E$ qua một ánh xạ có hằng số Lipschitz $1 + Ct$. Vậy $\mathcal{H}^{n-1}(\{d = t\}) \le (1 + Ct)^{n-1} P(E)$. Theo @prop:arco-tubes, ta có
$$ |E + B(0, r)| \le |F| + \int_0^r \mathcal{H}^{n-1}(\{d = t\}) \, dt \le |E| + r (1 + Cr)^{n-1} P(E) . $$
Trừ $|E|$ trong cả hai cận, chia cho $r$ và cho $r \to 0$. Điều này cho $P(E) \ge n \omega_n^{1/n} |E|^{(n-1)/n}$. Với một tập đo được $E$ có $|E|$ và $P(E)$ hữu hạn, hãy dùng các tập của @cor:fper-smooth-sets.

Chứng minh này ngắn. Nó cho biết ít về các tập có dấu bằng.

## Một dạng cho các hàm

Với $0 < \lambda < 1$, các tập $(1 - \lambda) A$ và $\lambda B$ có thể tích $(1 - \lambda)^n |A|$ và $\lambda^n |B|$. Vậy @eq:isop-brunn-minkowski cho $|C|^{1/n} \ge (1 - \lambda) |A|^{1/n} + \lambda |B|^{1/n}$ với một tập đo được $C$ chứa $(1 - \lambda) A + \lambda B$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân có trọng số, vế phải ít nhất là $|A|^{(1 - \lambda)/n} |B|^{\lambda/n}$. Trong dạng yếu hơn $|C| \ge |A|^{1 - \lambda} |B|^\lambda$, số chiều đã biến mất. Dạng này có một phiên bản cho các hàm.

::: theorem thm:isop-prekopa-leindler (Prékopa và Leindler)
Cho $n \ge 1$ và $0 < \lambda < 1$. Cho $f, g, h \colon \mathbb{R}^n \to [0, \infty]$ đo được với
$$ h \big( (1 - \lambda) x + \lambda y \big) \ge f(x)^{1 - \lambda} g(y)^\lambda \qquad \text{với mọi } x, y \in \mathbb{R}^n , $$ {#eq:isop-pl-condition}
trong đó $0 \cdot \infty = 0$. Khi đó
$$ \int h \, dx \ge \Big( \int f \, dx \Big)^{1 - \lambda} \Big( \int g \, dx \Big)^\lambda . $$ {#eq:isop-prekopa-leindler}
:::

Đây là **bất đẳng thức Prékopa-Leindler**. Các hàm $1_A$, $1_B$ và $1_C$ cho lại $|C| \ge |A|^{1 - \lambda} |B|^\lambda$.

::: proof
*Số chiều 1.* Nếu $f = 0$ hoặc $g = 0$ khắp nơi thì vế phải bằng $0$. Trong trường hợp khác, thay $f$ và $g$ bằng $\min(f, m)$ và $\min(g, m)$. Điều kiện vẫn đúng, và theo sự hội tụ đơn điệu, chỉ cần xét các hàm này. Bây giờ chia $f$ và $g$ cho các cận trên đúng $\alpha$ và $\beta$ của chúng, và chia $h$ cho $\alpha^{1 - \lambda} \beta^\lambda$. Điều kiện và khẳng định không đổi. Vậy cho $\sup f = \sup g = 1$. Với $0 < t < 1$, các tập $\{f > t\}$ và $\{g > t\}$ khác rỗng, và theo @eq:isop-pl-condition ta có
$$ (1 - \lambda) \{f > t\} + \lambda \{g > t\} \subset \{h > t\} . $$
Ta dùng @thm:isop-brunn-minkowski trong số chiều $1$ và lấy tích phân theo $t$. Công thức bánh nhiều tầng cho
$$ \int h \ge \int_0^1 |\{h > t\}| \, dt \ge (1 - \lambda) \int f + \lambda \int g \ge \Big( \int f \Big)^{1 - \lambda} \Big( \int g \Big)^\lambda . $$

*Số chiều $n \ge 2$.* Ta đổi $f$ và $g$ trên các tập có độ đo không thành các hàm Borel nhỏ hơn, và đổi $h$ thành một hàm Borel lớn hơn. Điều kiện vẫn đúng. Viết $x = (y, s)$ với $y \in \mathbb{R}^{n-1}$ và $s \in \mathbb{R}$. Đặt $f_1(y) = \int f(y, s) \, ds$, và định nghĩa $g_1$ và $h_1$ theo cùng cách đó. Chúng là các hàm Borel theo định lý Tonelli. Cho $y = (1 - \lambda) y_0 + \lambda y_1$. Các hàm $f(y_0, \cdot)$, $g(y_1, \cdot)$ và $h(y, \cdot)$ thỏa mãn điều kiện trong số chiều $1$, nên $h_1(y) \ge f_1(y_0)^{1 - \lambda} g_1(y_1)^\lambda$. Đây là điều kiện cho $f_1, g_1, h_1$ trong số chiều $n - 1$, và quy nạp cho khẳng định.
:::

Một hàm $f \ge 0$ với $f((1 - \lambda) x + \lambda y) \ge f(x)^{1 - \lambda} f(y)^\lambda$ với mọi $\lambda$ được gọi là *log-lõm* (log-concave). Bước quy nạp chứng tỏ rằng tích phân của một hàm log-lõm theo một số biến là một hàm log-lõm của các biến còn lại.

::: check chk:isop-brunn-minkowski
1. Tìm $|A + B|$ với $A$ là hình vuông đơn vị và $B$ là hình vuông cạnh $b$ được đặt cùng một kiểu. So sánh với @eq:isop-brunn-minkowski.
2. Vì sao $A$ và $B$ phải khác rỗng trong @thm:isop-brunn-minkowski?
3. Bước 2 của chứng minh dùng ở đâu việc thể tích của $B \cap \{x_i > c\}$ phụ thuộc liên tục vào vị trí của $B$?
:::
