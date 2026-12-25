---
title: "Miền Lipschitz"
source: content/N11-elliptic-equations/01-sobolev-spaces/06-esb-domains.md
source_hash: "764d99f5"
translator: agent
reviewed_by: ""
---

## Các biên là đồ thị

Với mọi thứ xảy ra tại biên, ta cần một điều kiện đối với $U$. Đòi hỏi biên trơn là quá mức cần thiết: hình lập phương và hình nón cũng cần được cho phép. Điều kiện là gần mỗi điểm biên, $U$ nằm ở một phía của một đồ thị.

::: definition def:esb-lipschitz-domain (Miền Lipschitz)
Một tập mở bị chặn $U \subset \mathbb{R}^n$, $n \ge 2$, là một **miền Lipschitz** nếu mỗi $x_0 \in \partial U$ có tính chất sau. Có một hình cầu $B = B_r(x_0)$, một phép quay các trục và một hàm Lipschitz $\psi \colon \mathbb{R}^{n-1} \to \mathbb{R}$, sao cho trong các tọa độ mới $y = (y', y_n)$
$$ U \cap B = \{ y \in B : y_n > \psi(y') \} . $$ {#eq:esb-graph}
Ta gọi $(B, \psi)$ là một *bản đồ*. Với $n = 1$, một miền Lipschitz là một hợp hữu hạn các khoảng mở bị chặn, đôi một cách nhau một khoảng dương. Khi đó một bản đồ tại một đầu mút là một nửa đường thẳng $y > \psi$ với $\psi$ là hằng số và $y = \pm x$. Các chứng minh dưới đây vẫn đúng, với một tổng theo các đầu mút thay cho tích phân trên $\mathbb{R}^{n-1}$.
:::

Trong một bản đồ, $\partial U \cap B$ là phần của đồ thị $\psi$ nằm trong $B$. Ta không đòi hỏi $U$ liên thông. Vì $\partial U$ compact nên có thể phủ nó bằng hữu hạn bản đồ.

::: example ex:esb-domains (Những tập nào là miền Lipschitz)
Mỗi tập mở bị chặn có biên lớp $C^1$ là một miền Lipschitz. Mỗi tập mở lồi bị chặn $U$ cũng vậy: nếu $B_\rho(z) \subset U$, hãy quay các trục tại $x_0 \in \partial U$ sao cho $e_n$ hướng từ $x_0$ tới $z$. Một đa giác không có khe, với các góc thuộc khoảng $(0, 2\pi)$, là một miền Lipschitz: tại một đỉnh, hãy quay các trục sao cho $y_2$ chạy dọc theo đường phân giác vào trong $U$. Một căn phòng hình chữ L và một hình vành khăn đều được phép.

Ba tập sau thì không. Đĩa có khe của @pit:esb-boundary-smooth nằm ở cả hai phía của biên của nó. Tập $0 < x < 1$, $0 < y < x^5$ có một điểm lùi tại $0$, và không có trục nào sau khi quay hướng vào trong tập từ mọi điểm biên gần $0$. Nếu hai hình vuông mở chạm nhau tại một đỉnh thì gần đỉnh đó, hợp của chúng không nằm ở một phía của một đồ thị (@fig:esb-lipschitz).
:::

::: figure fig:esb-lipschitz {fig=n11-esb-lipschitz width=0.95}
(a) Một biên có góc, là đồ thị trên một trục đã quay, với một hình cầu $B$. (b) Một điểm lùi, vẽ dưới dạng $0 < y < x^2$ để dễ nhìn: gần đỉnh, một đường thẳng xuất phát từ cạnh dưới theo bất kỳ hướng nào có hệ số góc dương sẽ ra khỏi tập sau một đoạn ngắn. (c) Một khe: tập nằm ở cả hai phía của biên của nó.
:::

Một phép địa phương hóa đưa mỗi phát biểu về một bản đồ. Cho $B_1, \dots, B_N$ là các hình cầu của các bản đồ phủ $\partial U$. Như trong chứng minh của @thm:esb-meyers-serrin, có $\zeta_0 \in C_c^\infty(U)$ và $\zeta_i \in C_c^\infty(B_i)$ với $i \ge 1$, nhận giá trị trong $[0, 1]$ và thỏa mãn
$$ \zeta_0 + \zeta_1 + \dots + \zeta_N = 1 \qquad \text{gần } \bar U . $$ {#eq:esb-partition}
Đặt $\Omega_i = \{ y_n > \psi_i(y') \}$ là toàn bộ tập nằm trên đồ thị. Với $u \in W^{k,p}(U)$, hàm $\zeta_i u$ bằng $0$ gần phần của $\partial B_i$ nằm trong $U$. Thác triển bằng $0$, nó thuộc $W^{k,p}(\Omega_i)$, với chuẩn không vượt quá $C \lVert u \rVert_{W^{k,p}(U)}$. Vậy ta có thể làm việc trên $\Omega = \Omega_i$ và di chuyển tự do theo hướng $e_n$.

## Định lý divergence

N9 đã dùng định lý divergence @eq:plp-divergence cho biên trơn mà không chứng minh. Bây giờ ta chứng minh một kết quả mạnh hơn. Với một bản đồ, đặt
$$ \nu = \frac{(\nabla \psi, -1)}{\sqrt{1 + |\nabla \psi|^2}} , \qquad dS = \sqrt{1 + |\nabla \psi(y')|^2} \, dy' $$ {#eq:esb-surface}
tại điểm $(y', \psi(y'))$. Theo định lý Rademacher, cả hai tồn tại với hầu hết mọi $y'$. Vectơ $\nu$ trực giao với đồ thị, có độ dài $1$ và hướng ra ngoài $U$.

::: lemma lem:esb-one-chart (Một bản đồ)
Cho $\Omega = \{ y_n > \psi(y') \}$ với $\psi$ là hàm Lipschitz, và cho $F \in C^1(\mathbb{R}^n; \mathbb{R}^n)$ có giá compact. Khi đó
$$ \int_\Omega \operatorname{div} F \, dy = \int_{\mathbb{R}^{n-1}} F(y', \psi(y')) \cdot (\nabla \psi(y'), -1) \, dy' . $$
:::

::: proof
Ta thay $y_n = \psi(y') + s$ với $s > 0$, khi $y'$ cố định. Với thành phần cuối
$$ \int_{\mathbb{R}^{n-1}} \int_0^\infty (\partial_n F_n)(y', \psi(y') + s) \, ds \, dy' = -\int_{\mathbb{R}^{n-1}} F_n(y', \psi(y')) \, dy' . $$
Cho $i < n$ và cố định $s > 0$. Hàm $G(y') = F_i(y', \psi(y') + s)$ là hàm Lipschitz có giá compact, nên $\int \partial_i G \, dy' = 0$, bằng cách lấy tích phân dọc theo các đường thẳng. Ở những điểm mà $\psi$ khả vi, $\partial_i G = \partial_i F_i + \partial_n F_i \, \partial_i \psi$ tại $(y', \psi(y') + s)$. Lấy tích phân cả theo $s$:
$$ \int_\Omega \partial_i F_i \, dy = -\int_{\mathbb{R}^{n-1}} \partial_i \psi(y') \int_0^\infty (\partial_n F_i)(y', \psi(y') + s) \, ds \, dy' = \int_{\mathbb{R}^{n-1}} F_i(y', \psi(y')) \, \partial_i \psi(y') \, dy' . $$
Tổng theo mọi thành phần là điều cần chứng minh.
:::

::: theorem thm:esb-divergence (Định lý divergence trên miền Lipschitz)
Cho $U$ là một miền Lipschitz. Có một độ đo Borel hữu hạn $S$ trên $\partial U$ và một trường vectơ đơn vị đo được $\nu$ trên $\partial U$, sao cho với mọi $F$ lớp $C^1$ trên $\bar U$
$$ \int_U \operatorname{div} F \, dx = \int_{\partial U} F \cdot \nu \, dS . $$ {#eq:esb-divergence}
Trong mỗi bản đồ, chúng được cho bởi @eq:esb-surface. Độ đo $S$ là duy nhất, và $\nu$ là duy nhất sai khác một tập có $S$-độ đo $0$.
:::

::: proof
*Tính duy nhất.* Cho cả $(S, \nu)$ và $(S', \nu')$ thỏa mãn @eq:esb-divergence. Khi đó $\int F \cdot \nu \, dS = \int F \cdot \nu' \, dS'$ với mọi $F$ có các thành phần là đa thức, và theo định lý Stone-Weierstrass (@thm:sw-stone-weierstrass), với mọi $F$ liên tục trên $\partial U$. Viết $dS = s \, d\mu$ và $dS' = s' \, d\mu$ với $\mu = S + S'$. Khi đó $s \nu = s' \nu'$ hầu khắp nơi theo $\mu$. Lấy độ dài, ta được $s = s'$. Vậy $S = S'$, và $\nu = \nu'$ hầu khắp nơi.

*Một độ đo từ mọi bản đồ.* Cho hai bản đồ chồng lên nhau trong tập mở $W = B \cap B'$. Với $F$ lớp $C^1$ có giá compact trong $W$, @lem:esb-one-chart cho $\int_U \operatorname{div} F \, dx$ dưới dạng một tích phân trên $\partial U \cap W$ theo hai cách. Như trong bước thứ nhất, hai cặp $(S, \nu)$ trùng nhau trên $\partial U \cap W$. Vậy các công thức @eq:esb-surface xác định một độ đo và một trường trên $\partial U$.

*Công thức.* Cho $F$ thuộc lớp $C^1$ trên $\bar U$. Sau khi nhân với một hàm cắt cho $\bar U$, nó được định nghĩa trên $\mathbb{R}^n$. Với @eq:esb-partition ta có $F = \sum_{i \ge 0} \zeta_i F$ gần $\bar U$. Trường $\zeta_0 F$ có giá compact trong $U$, nên tích phân của divergence của nó bằng $0$. Với $\zeta_i F$, $i \ge 1$, dùng @lem:esb-one-chart trong bản đồ $B_i$. Tổng của chúng là @eq:esb-divergence.
:::

Vậy độ đo mặt không phụ thuộc vào các bản đồ, và với biên trơn nó là độ đo của N9. Không gian $L^p(\partial U)$ được hiểu theo $S$. Với $n = 1$, độ đo này đếm các đầu mút của các khoảng, và $\nu = \pm 1$.

## Trơn tới tận biên

::: theorem thm:esb-density-boundary (Tính trù mật tới tận biên)
Cho $U$ là một miền Lipschitz và $1 \le p < \infty$. Các thu hẹp lên $U$ của các hàm trong $C_c^\infty(\mathbb{R}^n)$ trù mật trong $W^{k,p}(U)$. Nếu $u \in W^{k,p}(U)$ còn liên tục trên $\bar U$ thì có những hàm như vậy hội tụ tới $u$ trong $W^{k,p}(U)$ và hội tụ đều trên $\bar U$.
:::

::: proof
Kế hoạch: trong mỗi bản đồ, tịnh tiến hàm ra ngoài $U$ một chút, để có chỗ cho một hàm làm trơn.

Hàm $\zeta_0 u$ là một giới hạn của các hàm thử (@prop:esb-local-approximation). Cho $w = \zeta_i u$ trên $\Omega = \Omega_i$, và cho $L$ là hằng số Lipschitz của $\psi$. Với $t > 0$, hàm $w_t(y) = w(y + t e_n)$ xác định trên $\Omega_t = \Omega - t e_n$, tập này chứa $\Omega$. Các phép tịnh tiến liên tục trong $L^p$ (@prop:lsp-translation), nên $w_t \to w$ trong $W^{k,p}(\Omega)$ khi $t \to 0$.

Cho $y \in \Omega$ và $|z - y| < \varepsilon$ với $\varepsilon \le \frac{t}{1 + L}$. Khi đó
$$ z_n + t > y_n - \varepsilon + t > \psi(y') + L \varepsilon \ge \psi(z') . $$
Vậy $B_\varepsilon(y) \subset \Omega_t$ với mọi $y \in \Omega$. Đặt $w_t = 0$ ngoài $\Omega_t$. Khi đó $w_t * \rho_\varepsilon$ trơn trên $\mathbb{R}^n$ và có giá compact. Như trong @lem:esb-mollify, các đạo hàm của nó tại các điểm của $\Omega$ là $(\partial^\alpha w_t) * \rho_\varepsilon$, nên nó hội tụ tới $w_t$ trong $W^{k,p}(\Omega)$ khi $\varepsilon \to 0$.

Trước hết chọn $t$, sau đó chọn $\varepsilon$. Khi $t$ và $\varepsilon$ nhỏ, hàm $w_t * \rho_\varepsilon$ có giá trong $B_i$, nơi $\Omega_i$ và $U$ trùng nhau. Tổng theo $i$ xấp xỉ $\sum_{i \ge 0} \zeta_i u = u$.

Nếu $u$ liên tục trên $\bar U$ thì $w$ liên tục đều trên $\bar \Omega$. Vậy $w_t \to w$ và $w_t * \rho_\varepsilon \to w_t$ đều trên $\bar\Omega$, và $\zeta_0 u$ cũng là một giới hạn đều.
:::

## Thác triển

::: theorem thm:esb-extension (Thác triển)
Cho $U$ là một miền Lipschitz và $1 \le p < \infty$. Có một ánh xạ tuyến tính bị chặn $E \colon W^{1,p}(U) \to W^{1,p}(\mathbb{R}^n)$, gọi là một **toán tử thác triển**, với $Eu = u$ hầu khắp nơi trên $U$. Mọi hàm $Eu$ đều bằng $0$ ngoài cùng một tập bị chặn.
:::

::: proof
Kế hoạch: phản xạ qua đồ thị, trong mỗi bản đồ.

Cho $\Omega = \{ y_n > \psi(y') \}$ và $\sigma(y) = (y', 2\psi(y') - y_n)$. Ánh xạ này là nghịch đảo của chính nó, là ánh xạ song Lipschitz trên $\mathbb{R}^n$, và biến tập nằm dưới đồ thị thành $\Omega$. Với một hàm $w$ trên $\Omega$, đặt $Rw = w$ trên $\Omega$ và $Rw = w \circ \sigma$ ở dưới đồ thị.

Trước hết cho $w$ là thu hẹp của một hàm trong $C_c^\infty(\mathbb{R}^n)$. Khi đó $Rw$ liên tục qua đồ thị, và nó là hàm Lipschitz có giá compact. Theo @prop:esb-lipschitz, gradient cổ điển của nó là gradient yếu của nó. Áp dụng @prop:esb-change ở dưới đồ thị, ta được
$$ \lVert Rw \rVert_{W^{1,p}(\mathbb{R}^n)} \le C \lVert w \rVert_{W^{1,p}(\Omega)} . $$ {#eq:esb-reflect}
Bây giờ cho $w \in W^{1,p}(\Omega)$ bằng $0$ ngoài một tập bị chặn. Theo chứng minh của @thm:esb-density-boundary, $w$ là một giới hạn của các thu hẹp như vậy, nên @eq:esb-reflect cũng đúng cho $w$.

Cho $\chi_i \in C_c^\infty(B_i)$ bằng $1$ gần giá của $\zeta_i$, và cho $R_i$ là phép phản xạ qua đồ thị của $\psi_i$. Ta đặt
$$ Eu = \zeta_0 u + \sum_{i=1}^N \chi_i \, R_i(\zeta_i u) . $$
Trên $U$, số hạng với $i \ge 1$ là $\zeta_i u$, vì $U$ và $\Omega_i$ trùng nhau trong $B_i$. Vậy $Eu = u$ trên $U$. Ánh xạ $E$ tuyến tính, @lem:esb-leibniz và @eq:esb-reflect cho thấy nó bị chặn, và các giá nằm trong hợp của $\bar U$ và các hình cầu $B_i$.
:::

@fig:esb-reflection cho thấy phép phản xạ này. Toán tử không phụ thuộc vào $p$.

::: figure fig:esb-reflection {fig=n11-esb-reflection width=0.9}
(a) Ánh xạ $\sigma$ chuyển mỗi điểm nằm dưới đồ thị của $\psi$ tới một điểm nằm trên đồ thị, trên cùng đường thẳng đứng và với cùng độ chênh cao. (b) Các giá trị của $w$ và của thác triển của nó dọc theo một đường thẳng đứng. Thác triển này liên tục tại đồ thị và có một góc ở đó.
:::

::: example ex:esb-cusp (Một miền có điểm lùi không có toán tử thác triển)
Cho $U = \{ 0 < x < 1, \ 0 < y < x^5 \}$ trong mặt phẳng và $u(x, y) = x^{-3/2}$. Khi đó
$$ \int_U u^2 = \int_0^1 x^{-3} x^5 \, dx = \frac13 , \qquad \int_U |\nabla u|^2 = \frac94 \int_0^1 x^{-5} x^5 \, dx = \frac94 , \qquad \int_U u^4 = \int_0^1 x^{-6} x^5 \, dx = \infty . $$
Vậy $u \in H^1(U)$ và $u \notin L^4(U)$. Nhưng mọi hàm trong $H^1(\mathbb{R}^2)$ đều thuộc $L^4(\mathbb{R}^2)$. Với một hàm thử $v$ ta có $v(x, y)^2 \le \int |\partial_2 (v^2)| \, dy = 2 \int |v \, \partial_2 v| \, dy$, và tương tự với $\partial_1$ và $dx$. Lấy tích phân của tích hai cận này trên $\mathbb{R}^2$, ta được
$$ \int_{\mathbb{R}^2} v^4 \, dx \, dy \le 4 \int |v \, \partial_2 v| \, dx \, dy \int |v \, \partial_1 v| \, dx \, dy \le 4 \lVert v \rVert_{L^2}^2 \lVert \nabla v \rVert_{L^2}^2 , $$ {#eq:esb-ladyzhenskaya}
và bằng cách lấy giới hạn, điều này đúng với mọi $v \in H^1(\mathbb{R}^2)$. Vậy không hàm nào trong $H^1(\mathbb{R}^2)$ bằng $u$ trên $U$.
:::

::: check chk:esb-domains
1. Hãy viết hình vuông đơn vị $(0, 1)^2$ gần đỉnh $0$ dưới dạng một tập nằm trên một đồ thị. Hàm $\psi$ là gì?
2. Tìm pháp tuyến hướng ra ngoài và $dS$ với $\psi(y') = m |y'|$ trong mặt phẳng.
3. Cho $w(y) = y_n$ trên nửa không gian. Hàm $Rw$ là gì? Nó có thuộc lớp $C^1$ không?
:::
