---
title: "Các mặt phẳng tiếp xúc kéo theo tính khả trường"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/05-rcfb-cones.md
source_hash: "5d3b7ad7"
translator: agent
reviewed_by: ""
---

Một tập khả trường có các mặt phẳng tiếp xúc. Mục này chứng minh điều ngược lại. Một tập trông phẳng tại hầu hết mọi điểm, ở các tỉ lệ phụ thuộc vào điểm, nằm trên một số đếm được các đồ thị Lipschitz. Ta không đòi hỏi sự kiểm soát nào giữa các điểm khác nhau.

Với $T \in \mathbf{G}(n, m)$, gọi $P_T$ là phép chiếu trực giao lên $T$. Với $a > 0$, đặt
$$ X(x, T, a) = \{ y \in \mathbb{R}^n : |P_{T^\perp}(y - x)| \le a \, |P_T(y - x)| \} , $$ {#eq:rcfb-cone}
một hình nón đóng quanh mặt phẳng $x + T$ với độ mở $a$. Nếu $E$ là đồ thị của một hàm $\varphi \colon T \to T^\perp$ với hằng số Lipschitz $a$ thì $E \subset X(x, T, a)$ với mọi $x \in E$. Bây giờ ta đi theo chiều ngược lại.

::: lemma lem:rcfb-cone (Hình nón và đồ thị)
Cho $E \subset \mathbb{R}^n$ là một tập bất kỳ. Giả sử với mỗi $x \in E$ có $T_x \in \mathbf{G}(n, m)$, $a_x > 0$ và $r_x > 0$ với
$$ E \cap B(x, r_x) \subset X(x, T_x, a_x) . $$
Khi đó $E$ nằm trong hợp của một số đếm được các đồ thị của các hàm Lipschitz $\varphi_i \colon S_i \to S_i^\perp$ với $S_i \in \mathbf{G}(n, m)$.
:::

::: proof
Cố định một số nguyên $k \ge 1$ và đặt $\delta = \frac{1}{2(1 + k)}$. Tập mọi phép chiếu $P_T$ bị chặn trong không gian các ma trận. Vậy có hữu hạn mặt phẳng $S_1, \dots, S_N$ sao cho mỗi $T$ thỏa mãn $\|P_T - P_{S_j}\| \le \delta$ với một $j$ nào đó. Xét các điểm $x \in E$ với $a_x \le k$, $r_x \ge \frac1k$ và $\|P_{T_x} - P_{S_j}\| \le \delta$ cho một $j$ cố định. Cắt tập các điểm này thành một số đếm được các phần có đường kính nhỏ hơn $\frac1k$. Lấy mọi $k$ và $j$ gộp lại, ta được một số đếm được các phần, và chúng phủ $E$.

Cho $x, y$ là hai điểm của cùng một phần $A$, và đặt $w = y - x$. Khi đó $y \in E \cap B(x, r_x)$, nên $w$ thỏa mãn bất đẳng thức của hình nón, và ta có
$$ |w| \le |P_{T_x} w| + |P_{T_x^\perp} w| \le (1 + k) |P_{T_x} w| \le (1 + k) \big( |P_{S_j} w| + \delta |w| \big) = (1 + k) |P_{S_j} w| + \tfrac12 |w| . $$
Vậy $|w| \le 2(1 + k) |P_{S_j} w|$. Do đó $P_{S_j}$ là đơn ánh trên $A$, và ánh xạ ngược $P_{S_j}(A) \to A$ của nó là Lipschitz. Phần của ánh xạ ngược trong $S_j^\perp$ mở rộng được thành một hàm Lipschitz $\varphi \colon S_j \to S_j^\perp$ theo @thm:lipf-kirszbraun. Đồ thị của hàm này chứa $A$.
:::

Chứng minh cắt $E$ thành các phần có cùng một mặt phẳng, một độ mở và một bán kính. Đồ thị của một phần không nhất thiết ở gần các phần khác, như @fig:rcfb-cone cho thấy.

::: figure fig:rcfb-cone {fig=n20-rcfb-cone width=0.85}
Một tập $E$ trong mặt phẳng với hình nón $X(x, T, a)$ tại một điểm $x$. Bên trong hình tròn $B(x, r_x)$, tập này nằm trong hình nón. Một đồ thị Lipschitz chứa phần của $E$ trong hình tròn, và nó bỏ sót một phần khác.
:::

::: theorem thm:rcfb-measure (Các độ đo có phép phóng to phẳng)
Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$. Giả sử với $\mu$-hầu hết mọi $x$ có $T_x \in \mathbf{G}(n, m)$ và $\Theta(x) \in (0, \infty)$ sao cho
$$ \lim_{r \to 0} \ r^{-m} \int \varphi \Big( \frac{y - x}{r} \Big) d\mu(y) = \Theta(x) \int_{T_x} \varphi \, d\mathcal{H}^m \qquad \text{với mọi } \varphi \in C_c(\mathbb{R}^n) . $$ {#eq:rcfb-flat-blow-up}
Khi đó có một tập Borel $m$-khả trường $E$ và một hàm Borel $\theta \colon E \to (0, \infty)$ với $\mu = \theta \, \mathcal{H}^m \llcorner E$. Hơn nữa $\theta(x) = \Theta(x) = \Theta^m(\mu, x)$ với $\mathcal{H}^m$-hầu hết mọi $x \in E$.
:::

::: proof
*Bước 1: mật độ.* Tại một điểm $x$ như trong giả thiết, @prop:hcov-weak-limits cho $r^{-m} \mu(\overline{B}(x, r)) \to \Theta(x) \omega_m$, vì mặt cầu là một tập có độ đo không đối với $\mathcal{H}^m \llcorner T_x$. Vậy $\Theta^m(\mu, x) = \Theta(x)$. Gọi $E$ là tập mọi $x$ mà tại đó mật độ $\Theta^m(\mu, x)$ tồn tại và nằm trong $(0, \infty)$. Đây là một tập Borel, và $\mu(\mathbb{R}^n \setminus E) = 0$. Với $j \in \mathbb{Z}$, đặt $E_j = \{ x \in E : 2^j \le \Theta^m(\mu, x) < 2^{j+1} \}$. Theo @thm:hcov-density-comparison, mọi tập Borel $A \subset E_j$ thỏa mãn
$$ 2^j \mathcal{H}^m(A) \le \mu(A) \le 2^m 2^{j+1} \mathcal{H}^m(A) . $$ {#eq:rcfb-same-null-sets}
Vậy mỗi $E_j$ có độ đo $\mathcal{H}^m$ hữu hạn trên các tập compact, và trên $E$ các độ đo $\mu$ và $\mathcal{H}^m$ có cùng các tập có độ đo không.

*Bước 2: các hình nón.* Gọi $E' \subset E$ là tập các điểm thỏa mãn giả thiết. Tập $E \setminus E'$ có độ đo không đối với $\mu$, và do đó đối với $\mathcal{H}^m$. Với $j \ge 1$, đặt
$$ C_j = \big\{ x \in E' : \mu(\overline{B}(x, r)) \ge \tfrac1j r^m \text{ với mọi } r \in (0, \tfrac1j] \big\} . $$
Mọi $x \in E'$ nằm trong một $C_j$ nào đó. Ta khẳng định rằng mỗi $x \in C_j$ có một bán kính $r_x$ với $C_j \cap B(x, r_x) \subset X(x, T_x, 1)$.

Giả sử điều này sai. Khi đó có các điểm $y_i \in C_j$ với $y_i \to x$ nằm ngoài hình nón. Đặt $\rho_i = |y_i - x|$ và $w_i = (y_i - x)/\rho_i$. Vectơ đơn vị $w_i$ có $|P_{T_x^\perp} w_i| \ge \frac{1}{\sqrt2}$. Vậy hình cầu $\overline{B}(w_i, \frac14)$ nằm trong tập compact
$$ K = \big\{ w : |w| \le \tfrac54, \ |P_{T_x^\perp} w| \ge 0.45 \big\} , $$
vì $\frac{1}{\sqrt2} - \frac14 > 0.457$. Với $i$ lớn, ta được
$$ \rho_i^{-m} \mu(x + \rho_i K) \ge \rho_i^{-m} \mu \big( \overline{B}(y_i, \tfrac{\rho_i}{4}) \big) \ge \frac{1}{4^m j} . $$
Nhưng $K$ là compact và không gặp $T_x$. Vậy theo @prop:hcov-weak-limits, giới hạn trên của vế trái không quá $\Theta(x) \mathcal{H}^m(T_x \cap K) = 0$. Mâu thuẫn này chứng minh khẳng định.

Theo @lem:rcfb-cone, mỗi $C_j$ nằm trên một số đếm được các đồ thị Lipschitz. Vậy $E'$ cũng thế, và $E$ là $m$-khả trường.

*Bước 3: hàm số.* Theo bước 1, độ đo $\mu$ liên tục tuyệt đối đối với độ đo σ-hữu hạn $\mathcal{H}^m \llcorner E$. Định lý Radon-Nikodym (@thm:radn-radon-nikodym) cho một hàm Borel $\theta \ge 0$ với $\mu = \theta \mathcal{H}^m \llcorner E$. Hai độ đo có cùng các tập có độ đo không và $\mu$ hữu hạn trên các tập compact. Vậy $0 < \theta < \infty$ hầu khắp nơi, và ta được phép thay đổi $\theta$ trên một tập có độ đo không. Theo @thm:hcov-differentiation, với hầu hết mọi $x \in E_j$ ta có
$$ \theta(x) = \lim_{r \to 0} \frac{\mu(\overline{B}(x, r))}{\mathcal{H}^m(E_j \cap \overline{B}(x, r))} . $$
Chia cả tử số và mẫu số cho $\omega_m r^m$. Tử số tiến tới $\Theta^m(\mu, x)$. Mẫu số tiến tới $1$ theo @thm:rcfb-tangent, vì $E_j$ là khả trường có độ đo hữu hạn trên các tập compact.
:::

::: corollary cor:rcfb-tangent-converse (Khả trường nghĩa là có mặt phẳng tiếp xúc hầu khắp nơi)
Cho $E \subset \mathbb{R}^n$ là tập đo được có $\mathcal{H}^m(E \cap K) < \infty$ với mọi tập compact $K$. Khi đó $E$ là $m$-khả trường khi và chỉ khi $E$ có một mặt phẳng tiếp xúc xấp xỉ tại $\mathcal{H}^m$-hầu hết mọi $x \in E$.
:::

::: proof
Một chiều là @thm:rcfb-tangent. Với chiều kia, áp dụng @thm:rcfb-measure cho độ đo Radon $\mu = \mathcal{H}^m \llcorner E$ với $\Theta = 1$. Ta được một tập $m$-khả trường $E_0$ với $\mathcal{H}^m(E \setminus E_0) = \mu(\mathbb{R}^n \setminus E_0) = 0$. Vậy $E$ là khả trường.
:::

::: pitfall pit:rcfb-factor (Nhân tử $r^{-m}$ là một phần của giả thiết)
Trong @eq:rcfb-flat-blow-up, độ đo của một hình cầu được so sánh với $r^m$. Một giả thiết yếu hơn sẽ cho phép các nhân tử $c(r) > 0$ bất kỳ thay cho $r^{-m}$, và chỉ đòi hỏi giới hạn là một bội của $\mathcal{H}^m \llcorner T_x$. Khi đó định lý sai, ngay cả với $m = n = 1$. Có một độ đo kỳ dị $\mu$ trên $[0, 1]$ mà các phép phóng to với nhân tử tự do tiến tới độ đo Lebesgue tại hầu hết mọi điểm. Mục 5.3 nghiên cứu các giới hạn với nhân tử tự do.

Để xây dựng $\mu$, chọn các chữ số nhị phân $x_k$ của $x$ một cách độc lập, với $x_k = 1$ có xác suất $\frac12 + \varepsilon_k$, trong đó $\varepsilon_k = \frac{1}{4 \sqrt k}$. Các chữ số như vậy tồn tại trên một không gian xác suất (@prop:fub-independent-sequences), và $\mu$ là phân phối của $\sum_k x_k 2^{-k}$. Chỉ có một số đếm được các số có hai khai triển, và mỗi số như vậy có độ đo $0$ đối với $\mu$ và đối với độ đo Lebesgue. Vậy hầu chắc chắn các $x_k$ là các chữ số của số đó. Đặt $s_N = \sum_{k \le N} \varepsilon_k^2$, dãy này tiến tới $\infty$. Tổng $\sum_{k \le N} \varepsilon_k (2x_k - 1)$ có trung bình $2 s_N$ đối với $\mu$ và $0$ đối với độ đo Lebesgue. Các phương sai của các số hạng độc lập cộng lại, nên phương sai của tổng không quá $s_N$ trong cả hai trường hợp. Áp dụng bất đẳng thức Markov (@prop:lint-markov) cho bình phương của hiệu giữa tổng và trung bình. Ta thấy tổng nằm ở phía sai của $s_N$ với xác suất không quá $\frac{1}{s_N}$. Với các $N_j$ có $s_{N_j} \ge j^2$, các số này có tổng hữu hạn. Theo @prop:mct-borel-cantelli, hầu hết mọi điểm chỉ nằm ở phía sai với hữu hạn $j$. Vậy $\mu$ và độ đo Lebesgue tập trung trên hai tập rời nhau.

Với $\mu$-hầu hết mọi $x$ và mọi $k$ lớn, các chữ số của $x$ có số thứ tự từ $k - 5 \log k$ đến $k$ không cùng bằng nhau. Điều này lại theo @prop:mct-borel-cantelli, vì các xác suất có tổng hữu hạn. Vậy đoạn nhị phân mức $k$ chứa $x$ và hai đoạn kề với nó chỉ khác nhau ở các chữ số này. Thương của các độ đo của chúng tiến tới $1$, vì $\varepsilon_k \log k \to 0$. Điều này cũng đúng với các phần mức $k + i$ của chúng, với mỗi $i$ cố định. Vậy các phép phóng to tại $x$ trở nên đều.
:::

::: check chk:rcfb-cones
1. Tập $X(x, T, a)$ là tập nào khi $m = n$, và khi đó @lem:rcfb-cone nói gì?
2. Một tập $E \subset \mathbb{R}^2$ nằm trong $X(x, T, 1)$ với mỗi $x \in E$, với cùng một đường thẳng $T$ cho mọi $x$. Tập này nằm trên bao nhiêu đồ thị?
3. Bước 2 dùng ở đâu việc $y_i$ là một điểm của $C_j$, chứ không chỉ của $E'$?
:::
