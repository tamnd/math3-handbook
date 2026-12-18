---
title: "Liên kết: luật đều và mọi phân phối"
source: content/N6-measure/03-lebesgue-measure/08-omeas-link-p1.md
source_hash: "75de6190"
translator: agent
reviewed_by: ""
---

Mục này chứng minh hai sự kiện mà P1 đã dùng mà không chứng minh: xác suất đều trên $[0, 1]$ tồn tại và duy nhất, và mọi hàm phân phối đều thuộc về một xác suất trên đường thẳng. Các chương sau không phụ thuộc vào mục này.

## Xác suất đều

P1 đã phát biểu @thm:uniform-interval-exists: có đúng một xác suất $\mathbb{P}$ trên các tập Borel của $[0, 1]$ với $\mathbb{P}([c, d]) = d - c$ với $0 \le c \le d \le 1$. Đây là chứng minh.

*Sự tồn tại.* Các tập Borel của $[0, 1]$ là các tập Borel của $\mathbb{R}$ nằm trong $[0, 1]$. Cho $\mathbb{P}$ là độ đo Lebesgue trên chúng. Nó là một độ đo theo @prop:omeas-borel-measurable, $\mathbb{P}([c, d]) = d - c$ theo @thm:omeas-interval, và $\mathbb{P}([0, 1]) = 1$.

*Tính duy nhất.* Cho $\mathbb{Q}$ là một xác suất thứ hai như vậy. Khi đó $\mathbb{Q}(\{c\}) = \mathbb{Q}([c, c]) = 0$, nên cũng có $\mathbb{Q}((c, d]) = d - c$. Mở rộng $\mathbb{Q}$ lên các tập Borel của $\mathbb{R}$ bởi $\nu(B) = \mathbb{Q}(B \cap [0, 1])$. Khi đó $\nu((a, b]) = m((a, b] \cap [0, 1])$ với mọi $a < b$, nên $\nu$ và độ đo $B \mapsto m(B \cap [0, 1])$ trùng nhau trên đại số tập hợp $\mathcal{A}$ của @sec:omeas-extension. Cả hai đều hữu hạn, nên chúng bằng nhau theo @thm:omeas-extension, và $\mathbb{Q} = \mathbb{P}$.

Cùng lập luận đó cho xác suất đều trên mọi khoảng $[a, b]$, với $\mathbb{P}(B) = m(B)/(b - a)$, và trên hình vuông đơn vị, với $\mathbb{P}(B) = m_2(B)$.

## Mọi hàm phân phối

P1 đã chứng minh rằng một hàm phân phối $F$ thì tăng, liên tục phải, tiến tới $0$ tại $-\infty$ và tới $1$ tại $\infty$ (@thm:cdf-properties). Chiều ngược lại cần một độ đo.

::: corollary cor:omeas-cdf-exists
Cho $F : \mathbb{R} \to [0, 1]$ tăng và liên tục phải, với $F(x) \to 0$ khi $x \to -\infty$ và $F(x) \to 1$ khi $x \to \infty$. Khi đó có đúng một xác suất $\mu$ trên các tập Borel của $\mathbb{R}$ với $\mu((-\infty, x]) = F(x)$ với mọi $x$, cụ thể là $\mu = \mu_F$.
:::

::: proof
Theo @thm:omeas-stieltjes có một độ đo Borel duy nhất $\mu_F$ với $\mu_F((a, b]) = F(b) - F(a)$. Cho $a \to -\infty$: theo tính liên tục từ dưới, $\mu_F((-\infty, b]) = F(b) - 0 = F(b)$. Cho $b \to \infty$: $\mu_F(\mathbb{R}) = 1$. Một xác suất với $\mu((-\infty, x]) = F(x)$ có $\mu((a, b]) = F(b) - F(a)$, nên nó là $\mu_F$ theo tính duy nhất trong @thm:omeas-stieltjes.
:::

Cùng với @thm:cdf-determines-distribution của P1, một luật trên đường thẳng và hàm phân phối của nó mang cùng một thông tin.

## Phép biến đổi phân vị

Độ đo Lebesgue trên $(0, 1)$ đủ để dựng mọi luật trên đường thẳng, như P1 đã chỉ ra bằng biến ngẫu nhiên trong @thm:inverse-transform. Cho $G(u) = \inf \{ x : F(x) \ge u \}$ là hàm phân vị của $F$ (@def:quantile-function), với $0 < u < 1$. @fig:omeas-quantile minh họa cách $G$ hoạt động với một luật gồm hai phần trơn và một bước nhảy.

::: figure fig:omeas-quantile {fig=n6-omeas-quantile width=0.75}
Hàm phân phối $F$ có mật độ $\frac12$ trên $[0, 1)$, một bước nhảy $\frac14$ tại $1$, và mật độ $\frac14$ trên $[2, 3)$. Từ các độ cao $u = 0.1, 0.3, 0.6, 0.7, 0.85, 0.95$, các mũi tên đi ngang tới đồ thị rồi đi xuống $G(u) = 0.2, 0.6, 1, 1, 2.4, 2.8$. Mọi $u \in (\frac12, \frac34]$ đều đi tới bước nhảy tại $1$, và không $u$ nào đi vào phần phẳng $(1, 2)$.
:::

Vậy $G$ chuyển độ dài trên $(0, 1)$ thành khối lượng của $\mu_F$.

::: proposition prop:omeas-quantile
Cho $F$ như trong @cor:omeas-cdf-exists và cho $G$ là hàm phân vị của nó. Với $u \in (0, 1)$ và $x \in \mathbb{R}$,
$$ G(u) \le x \iff u \le F(x). $$ {#eq:omeas-switch}
Với mọi tập Borel $B \subseteq \mathbb{R}$, tập $G^{-1}(B) = \{ u \in (0, 1) : G(u) \in B \}$ là một tập Borel, và
$$ m(G^{-1}(B)) = \mu_F(B). $$ {#eq:omeas-quantile}
:::

::: proof
Nếu $u \le F(x)$ thì $x$ thuộc tập $\{ y : F(y) \ge u \}$, nên cận dưới đúng $G(u)$ của tập đó không vượt quá $x$. Ngược lại, tập $\{ y : F(y) \ge u \}$ là một nửa đường thẳng, vì $F$ tăng, và nó chứa đầu mút trái của nó, vì $F$ liên tục phải; nó không rỗng và không phải toàn bộ $\mathbb{R}$, vì $0 < u < 1$. Vậy $F(G(u)) \ge u$, và nếu $G(u) \le x$ thì $F(x) \ge F(G(u)) \ge u$.

Theo @eq:omeas-switch, $G^{-1}((-\infty, x]) = (0, F(x)] \cap (0, 1)$, một khoảng có độ dài $F(x)$ khi $F(x) < 1$, và có độ dài $1$ khi $F(x) = 1$. Họ các tập $B$ mà $G^{-1}(B)$ là tập Borel là một $\sigma$-đại số, vì ảnh ngược giao hoán với phần bù và với hợp đếm được, và nó chứa các nửa đường thẳng $(-\infty, x]$. Vậy nó chứa mọi tập Borel. Khi đó $\nu(B) = m(G^{-1}(B))$ là một xác suất trên các tập Borel với $\nu((-\infty, x]) = F(x)$, và $\nu = \mu_F$ theo @cor:omeas-cdf-exists.
:::

Với hàm $F$ của @fig:omeas-quantile và $B = \{1\}$, điều này cho $m((\frac12, \frac34]) = \frac14 = \mu_F(\{1\})$, chính là bước nhảy. Theo cách nói của P1, $G(U)$ có hàm phân phối $F$ khi $U$ có phân phối đều trên $(0, 1)$.

::: check chk:omeas-link-p1
1. Với xác suất đều trên $[0, 1]$, tìm $\mathbb{P}(\mathbb{Q} \cap [0, 1])$ và xác suất của tập Cantor.
2. Tìm hàm phân vị của $F(x) = 1 - e^{-x}$ với $x \ge 0$, $F = 0$ với $x < 0$, và kiểm tra @eq:omeas-switch tại $u = \frac12$.
3. Với hàm $F$ của @fig:omeas-quantile, tìm $m(G^{-1}((1, 2)))$ và giải thích kết quả từ đồ thị.
:::
