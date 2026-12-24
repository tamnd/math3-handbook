---
title: "Định lý Federer và công thức Gauss-Green"
source: content/N20-geometric-measure-theory/06-finite-perimeter/08-fper-gauss-green.md
source_hash: "d53bd5b9"
translator: agent
reviewed_by: ""
---

Biên rút gọn được định nghĩa bằng độ đo $D1_E$. Ta có thể tìm nó từ tập $E$ mà không cần đạo hàm không? Ta chỉ cần mật độ của $E$ tại mỗi điểm.

::: definition def:fper-essential (Các điểm mật độ $t$, biên cốt yếu)
Cho $E \subset \mathbb{R}^n$ là một tập đo được. Với $0 \le t \le 1$, đặt
$$ E^{(t)} = \Big\{ x \in \mathbb{R}^n : \lim_{r \to 0} \frac{|E \cap B(x, r)|}{|B(x, r)|} = t \Big\} . $$ {#eq:fper-density-set}
**Biên cốt yếu** của $E$ là $\partial^eE = \mathbb{R}^n \setminus (E^{(0)} \cup E^{(1)})$.
:::

Tập $E^{(1)}$ là một phần trong theo nghĩa độ đo, và $E^{(0)}$ là một phần ngoài. Các tập này không đổi nếu ta thay đổi $E$ trên một tập có độ đo không. Theo @thm:ldiff-density, hầu hết mọi điểm của $E$ nằm trong $E^{(1)}$, và hầu hết mọi điểm khác nằm trong $E^{(0)}$. Vậy $|\partial^eE| = 0$. Thương này liên tục theo $x$ và theo $r$, nên tất cả các tập này là tập Borel.

::: theorem thm:fper-federer (Federer)
Cho $E \subset \mathbb{R}^n$ là một tập đo được có chu vi hữu hạn địa phương trong tập mở $U$. Khi đó
$$ \partial^*E \subset U \cap E^{(1/2)} \subset U \cap \partial^eE \qquad \text{và} \qquad \mathcal{H}^{n-1} \big( (U \cap \partial^eE) \setminus \partial^*E \big) = 0 . $$ {#eq:fper-federer}
:::

::: proof
Với $n = 1$, cả ba tập đều gồm các đầu mút của @prop:fper-line. Cho $n \ge 2$. Với $x \in \partial^*E$, phần 1 của @thm:fper-degiorgi cho $|E_{x,r} \cap B(0, 1)| \to |H_\nu \cap B(0, 1)| = \frac{\omega_n}{2}$. Vậy $x \in E^{(1/2)}$. Bao hàm thứ hai là định nghĩa của $\partial^eE$.

*Tập có độ đo không.* Cho $V \Subset U$. Tập Borel $V \cap \partial^*E$ có độ đo hữu hạn $P(E; V)$ đối với $\mathcal{H}^{n-1}$. Theo @cor:hcov-density-bounds, mật độ $n - 1$ chiều của nó bằng $0$ tại $\mathcal{H}^{n-1}$-hầu hết mọi $x \in V \setminus \partial^*E$. Theo @thm:fper-degiorgi, điều này có nghĩa là $r^{1-n} P(E; B(x, r)) \to 0$. Cho $x$ là một điểm như vậy, và đặt $g(r) = \frac{|E \cap B(x, r)|}{|B(x, r)|}$. Bất đẳng thức đẳng chu tương đối (@thm:fper-relative) cho
$$ \min \big( g(r), 1 - g(r) \big)^{(n-1)/n} \le C(n) \, \frac{P(E; B(x, r))}{(\omega_n r^n)^{(n-1)/n}} \to 0 . $$ {#eq:fper-dichotomy}
Vậy với mọi $r$ nhỏ, hoặc $g(r) < \frac14$, hoặc $g(r) > \frac34$. Hàm $g$ liên tục, nên nó không thể nhảy từ khoảng này sang khoảng kia. Nó ở lại trong một trong hai khoảng với mọi $r$ nhỏ, và nó tiến đến $0$ hoặc đến $1$. Do đó $x \notin \partial^eE$. Một số đếm được các tập $V$ phủ $U$.
:::

Vậy ba biên này là như nhau đối với độ đo $\mathcal{H}^{n-1}$. Chúng có thể khác nhau khi xét như các tập hợp. Với hình vuông, $\partial^*Q$ và $Q^{(1/2)}$ là các cạnh không kể đầu mút. Một đỉnh có mật độ $\frac14$, nên nó nằm trong $\partial^eQ$ và không nằm trong tập nào trong hai tập còn lại. Điểm $0$ của điểm lùi trong @ex:fper-corner có mật độ $0$, nên nó không nằm trong tập nào trong cả ba tập.

::: corollary cor:fper-gauss-green (Công thức Gauss-Green)
Cho $E$ có chu vi hữu hạn địa phương trong $U$. Khi đó
$$ \int_E \operatorname{div} X \, dx = \int_{\partial^*E} X \cdot \nu_E \, d\mathcal{H}^{n-1} $$ {#eq:fper-gauss-green}
với mọi trường $X$ trên $U$ có giá compact và thuộc lớp $C^1$ hoặc Lipschitz. Nếu $E$ bị chặn với $P(E) < \infty$ thì công thức đúng với mọi $X \in C^1(\mathbb{R}^n; \mathbb{R}^n)$. Tích phân trên $\partial^*E$ cũng có thể được lấy trên $U \cap E^{(1/2)}$ hoặc $U \cap \partial^eE$.
:::

::: proof
Thay @eq:fper-structure vào @eq:fper-normal, đẳng thức này cũng đúng cho các trường Lipschitz. Với $E$ bị chặn, nhân $X$ với một hàm cắt bằng $1$ ở gần bao đóng của $E$. Câu cuối cùng là @thm:fper-federer.
:::

Đây là **công thức Gauss-Green** cho mọi tập có chu vi hữu hạn. Trường $X(x) = x$ cho $n |E| = \int_{\partial^*E} x \cdot \nu_E \, d\mathcal{H}^{n-1}$ với một tập bị chặn $E$.

Có một chiều đảo, được phát biểu ở đây mà không chứng minh: nếu $\mathcal{H}^{n-1}(K \cap \partial^eE) < \infty$ với mọi tập compact $K \subset U$ thì $E$ có chu vi hữu hạn địa phương trong $U$. Vậy mật độ của một tập quyết định chu vi của nó có hữu hạn hay không. Federer chứng minh điều này cho các tập trong $\mathbb{R}^n$ [@federer1969]. Dạng phát biểu trong $U$ được suy ra như sau. Với một hình cầu $B$ có bao đóng nằm trong $U$, dùng kết quả đó cho $E \cap B$, vì $\partial^e(E \cap B) \subset (\overline{B} \cap \partial^eE) \cup \partial B$.

## Hợp và giao

@fig:fper-union cho thấy hai tập cùng các phần của biên của chúng. Một phần của $\partial^*E$ nằm bên trong $F$ thuộc biên của $E \cap F$, và một phần nằm bên ngoài $F$ thuộc biên của $E \cup F$. Một phần chung với các pháp tuyến ngược nhau không thuộc biên nào trong hai biên này.

::: figure fig:fper-union {fig=n20-fper-union width=0.95}
(a) Một hình vuông $E$ và một hình tròn $F$. Đường ngoài là biên của $E \cup F$, và đường trong là biên của $E \cap F$. Cả hai có tổng độ dài $P(E) + P(F)$. (b) Hai hình vuông có một cạnh chung. Biên của hợp không có cạnh này, và $E \cap F$ là một tập có độ đo không.
:::

::: proposition prop:fper-union (Hợp và giao)
Với các tập đo được $E$ và $F$ và mỗi tập mở $U$, ta có
$$ P(E \cup F; U) + P(E \cap F; U) \le P(E; U) + P(F; U) . $$ {#eq:fper-union}
:::

::: proof
Ta có thể giả sử vế phải hữu hạn. Cho $u_h$ và $v_h$ xấp xỉ $1_E$ và $1_F$ trong $U$ như trong @thm:fper-approximation. Đặt $M_h = \max(u_h, v_h)$ và $m_h = \min(u_h, v_h)$. Các hàm này là Lipschitz trên các tập con compact của $U$. Trên các tập mở $\{u_h > v_h\}$ và $\{u_h < v_h\}$, các gradient của $M_h$ và $m_h$ là các gradient của $u_h$ và $v_h$ theo một thứ tự nào đó. Tại hầu hết mọi điểm của $\{u_h = v_h\}$, ta có $\nabla u_h = \nabla v_h$. Lý do là các điểm của tập này với $\nabla(u_h - v_h) \ne 0$ tạo thành một mặt thuộc lớp $C^\infty$, và mặt này có độ đo không. Vậy
$$ |\nabla M_h| + |\nabla m_h| = |\nabla u_h| + |\nabla v_h| \qquad \text{hầu khắp nơi trong } U . $$ {#eq:fper-max-min}
Hơn nữa, $M_h \to \max(1_E, 1_F) = 1_{E \cup F}$ và $m_h \to 1_{E \cap F}$ trong $L^1_{\mathrm{loc}}(U)$, vì $|\max(a, b) - \max(a', b')| \le |a - a'| + |b - b'|$, và điều tương tự đúng cho giá trị nhỏ nhất. Cùng với @prop:fper-semicontinuous, ta được
$$ P(E \cup F; U) + P(E \cap F; U) \le \liminf_{h \to \infty} \int_U \big( |\nabla M_h| + |\nabla m_h| \big) \, dx = P(E; U) + P(F; U) . $$
:::

Khi lấy phần bù, ta thấy cận này cũng đúng cho $E \setminus F = E \cap (\mathbb{R}^n \setminus F)$. Bằng quy nạp, $P(E_1 \cup \dots \cup E_k) \le P(E_1) + \dots + P(E_k)$.

::: example ex:fper-dense (Một tập trù mật có chu vi nhỏ)
Gọi $q_1, q_2, \dots$ là các điểm của $\mathbb{R}^2$ có tọa độ hữu tỉ, và đặt
$$ E = \bigcup_{j \ge 1} B(q_j, 2^{-j}) . $$ {#eq:fper-dense}
Với các hợp hữu hạn $E_m = \bigcup_{j \le m} B(q_j, 2^{-j})$, ta có $P(E_m) \le \sum_{j \le m} 2\pi 2^{-j} < 2\pi$. Phần còn lại thỏa mãn $|E \setminus E_m| \le \sum_{j > m} \pi 4^{-j} \to 0$. Vậy $E_m \to E$, và theo @prop:fper-semicontinuous, ta có
$$ P(E) \le \liminf_{m \to \infty} P(E_m) \le 2\pi , \qquad |E| \le \sum_{j \ge 1} \pi 4^{-j} = \tfrac\pi3 . $$
Nhưng $E$ là một tập mở và trù mật. Vậy biên tôpô của nó là $\mathbb{R}^2 \setminus E$, một tập có diện tích vô hạn. Biên rút gọn có độ dài không quá $2\pi$, và đó là độ dài mà công thức Gauss-Green nhìn thấy. @fig:fper-dense cho thấy những hình tròn đầu tiên của một tập như vậy trong một hình vuông.
:::

::: figure fig:fper-dense {fig=n20-fper-dense width=0.85}
Các hình tròn có bán kính $2^{-j}$, $j \ge 3$, quanh các điểm của một tập trù mật trong một hình vuông. Mười hình đầu tiên được vẽ, và các chấm nhạt là tâm của những hình tròn tiếp theo. Tất cả các hình tròn tiếp theo cộng lại có diện tích nhỏ hơn $10^{-7}$. Bao đóng của hợp tất cả các hình tròn chứa toàn bộ hình vuông.
:::

::: check chk:fper-gauss-green
1. Biên nào trong ba biên chứa đỉnh của một tam giác?
2. Cho $E$ và $F$ là phần bù của nhau trong $\mathbb{R}^n$. Hai vế của @eq:fper-union là gì?
3. Hãy cho một điểm thuộc biên tôpô của tập $E$ trong @ex:fper-dense mà nằm trong $E^{(0)}$. Có nhiều điểm như vậy không?
:::
