---
title: "Mêtric Bergman"
source: content/N15-several-complex-variables/11-bergman-kernel/04-berg-metric.md
source_hash: "4445f51e"
translator: agent
reviewed_by: ""
---

Theo @thm:berg-transform, một ánh xạ song chỉnh hình $F \colon \Omega \to \Omega'$ chỉ làm thay đổi hàm $k_\Omega(z) = K_\Omega(z, z)$ bởi một thừa số:
$$ \log k_\Omega = \log k_{\Omega'} \circ F + \log \lvert \det F' \rvert^2 . $$ {#eq:berg-log}
Số hạng cuối cùng, xét ở gần mỗi điểm, là phần thực của một hàm chỉnh hình. Vậy mọi đạo hàm $\partial^2 / \partial z_j \partial \bar z_k$ của số hạng này bằng 0, và qua $F$, các đạo hàm hỗn hợp cấp hai của $\log k_\Omega$ chỉ thay đổi theo quy tắc dây chuyền, giống như một mêtric.

::: definition def:berg-metric (Mêtric Bergman) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subset \mathbb{C}^n$ là một tập mở bị chặn khác rỗng. **Mêtric Bergman** của $\Omega$ được cho bởi ma trận và độ dài
$$ g_{j\bar k}(z) = \frac{\partial^2 \log k_\Omega}{\partial z_j \, \partial \bar z_k}(z) , \qquad \lvert v \rvert_z = \Bigl( \sum_{j,k=1}^n g_{j\bar k}(z) \, v_j \bar v_k \Bigr)^{1/2} \quad (v \in \mathbb{C}^n) . $$ {#eq:berg-metric}
:::

Vậy $\lvert v \rvert_z^2$ là dạng Levi của $\log k_\Omega$ tại $z$. Vì $\Omega$ bị chặn nên $k_\Omega > 0$. Một mêtric Hermite có ma trận, ở gần mỗi điểm, bằng $\partial_j \bar\partial_k u$ với một hàm thực $u$ được gọi là một mêtric Kähler, nên mêtric Bergman là một mêtric Kähler.

::: theorem thm:berg-metric (Tính dương và tính bất biến) {lean="none: thư viện không có định lý này"}
Cho $\Omega, \Omega' \subset \mathbb{C}^n$ là các tập mở bị chặn khác rỗng.

1. Với $z \in \Omega$ và $v \in \mathbb{C}^n$,
$$ \lvert v \rvert_z^2 = \frac{1}{k_\Omega(z)} \, \max \Bigl\{ \Bigl\lvert \sum_{j=1}^n v_j \frac{\partial f}{\partial z_j}(z) \Bigr\rvert^2 : f \in A^2(\Omega), \ f(z) = 0, \ \lVert f \rVert \le 1 \Bigr\} , $$ {#eq:berg-metric-max}
và số này dương khi $v \ne 0$.
2. Nếu $F \colon \Omega \to \Omega'$ song chỉnh hình thì $\lvert F'(z) v \rvert_{F(z)} = \lvert v \rvert_z$ với mọi $z \in \Omega$ và $v \in \mathbb{C}^n$.
3. Hàm $G_\Omega = \det(g_{j\bar k}) / k_\Omega$ thỏa mãn $G_\Omega = G_{\Omega'} \circ F$ với mọi $F$ như vậy.
:::

::: proof
*Phần 1.* Viết $\partial_v f = \sum_j v_j \partial f / \partial z_j$. Theo @prop:hsev-estimates và @eq:berg-compact, phiếm hàm $f \mapsto \partial_v f(z)$ bị chặn trên $A^2(\Omega)$. Vậy tồn tại $D_v \in A^2(\Omega)$ sao cho
$$ \partial_v f(z) = (D_v, f) \qquad \text{với mọi } f \in A^2(\Omega) . $$ {#eq:berg-derivative}
Đặt $f = K_w$ rồi lấy liên hợp phức, ta được $D_v(w) = (K_w, D_v) = \overline{\partial_v K_w(z)}$. Vì $\overline{K_\Omega(z, w)} = K_\Omega(w, z)$, biểu thức này là
$$ D_v(w) = \sum_k \bar v_k \frac{\partial K_\Omega(w, z)}{\partial \bar z_k} . $$ {#eq:berg-dv}
Nhân chỉnh hình theo biến thứ nhất và phản chỉnh hình theo biến thứ hai. Vậy @eq:berg-dv tại $w = z$, và đạo hàm theo $w$ của công thức này, cho ta
$$ (K_z, D_v) = \sum_k \bar v_k \frac{\partial k_\Omega}{\partial \bar z_k}(z) , \qquad \lVert D_v \rVert^2 = \partial_v D_v(z) = \sum_{j,k} v_j \bar v_k \frac{\partial^2 k_\Omega}{\partial z_j \partial \bar z_k}(z) . $$
Dạng Levi của một lôgarit là $\sum v_j \bar v_k \bigl( \frac{\partial_j \bar\partial_k k_\Omega}{k_\Omega} - \frac{\partial_j k_\Omega \, \bar\partial_k k_\Omega}{k_\Omega^2} \bigr)$. Với $k_\Omega(z) = \lVert K_z \rVert^2$, ta được
$$ \lvert v \rvert_z^2 = \frac{1}{\lVert K_z \rVert^2} \Bigl( \lVert D_v \rVert^2 - \frac{\lvert (K_z, D_v) \rvert^2}{\lVert K_z \rVert^2} \Bigr) = \frac{\lVert D_v^\perp \rVert^2}{\lVert K_z \rVert^2} , $$ {#eq:berg-perp}
trong đó $D_v^\perp$ là phần của $D_v$ trực giao với $K_z$. Điều kiện $f(z) = 0$ có nghĩa là $f$ trực giao với $K_z$. Với các hàm $f$ như vậy, ta có $\partial_v f(z) = (D_v^\perp, f)$, và giá trị tuyệt đối lớn nhất khi $\lVert f \rVert \le 1$ là $\lVert D_v^\perp \rVert$.

Với $v \ne 0$, đa thức $f(\zeta) = \sum_j \bar v_j (\zeta_j - z_j)$ thuộc $A^2(\Omega)$. Đa thức này có $f(z) = 0$ và $\partial_v f(z) = \lvert v \rvert^2 > 0$. Vậy giá trị lớn nhất là số dương.

*Phần 2.* Ở gần mỗi điểm, $\log \lvert \det F' \rvert^2 = 2 \operatorname{Re} h$ với $h$ chỉnh hình, nên dạng Levi của hàm này bằng 0. Áp dụng @eq:plsh-levi-map cho @eq:berg-log.

*Phần 3.* Viết theo ma trận, phần 2 nói rằng $g_\Omega = {}^t F' \, (g_{\Omega'} \circ F) \, \overline{F'}$. Vậy $\det g_\Omega = \lvert \det F' \rvert^2 \det g_{\Omega'} \circ F$. Hàm $k_\Omega$ có cùng thừa số đó.
:::

::: example ex:berg-metric-ball (Hình cầu và đa đĩa)
Trên $B_n$, ta có $\log k = \text{hằng số} - (n+1) \log(1 - \lvert z \rvert^2)$, và @eq:plsh-ball cho ta
$$ \lvert v \rvert_z^2 = (n+1) \Bigl( \frac{\lvert v \rvert^2}{1 - \lvert z \rvert^2} + \frac{\lvert \langle v, z \rangle \rvert^2}{(1 - \lvert z \rvert^2)^2} \Bigr) . $$ {#eq:berg-metric-ball}
Hình cầu với mêtric này, sai khác một thừa số hằng, được gọi là không gian hyperbolic phức. Trên $\Delta^n$, ta được $\lvert v \rvert_z^2 = \sum_j \frac{2 \lvert v_j \rvert^2}{(1 - \lvert z_j \rvert^2)^2}$.

Với $z \ne 0$, một trị riêng của ma trận trong @eq:berg-metric-ball là $(n+1) (1 - \lvert z \rvert^2)^{-2}$, ứng với $v$ theo hướng của $z$, và $n - 1$ trị riêng còn lại là $(n+1) (1 - \lvert z \rvert^2)^{-1}$. Vậy định thức là $(n+1)^n (1 - \lvert z \rvert^2)^{-n-1}$, cả khi $z = 0$. Định thức này có cùng lũy thừa của $1 - \lvert z \rvert^2$ như $k$, nên $G_{B_n}$ là hàm hằng. Tương tự, $G_{\Delta^n}$ là hàm hằng:
$$ G_{B_n} = \frac{(n+1)^n \, \pi^n}{n!} , \qquad G_{\Delta^n} = 2^n \pi^n . $$ {#eq:berg-invariant}
Với $n = 2$, hai số này là $\frac92 \pi^2 = 44.4$ và $4 \pi^2 = 39.5$.
:::

Kết quả này cho ta một chứng minh thứ hai của @thm:hsev-poincare: với $n \ge 2$, hình cầu và đa đĩa không song chỉnh hình với nhau. Theo phần 3, chỉ cần chỉ ra rằng hai số này khác nhau. Trung bình cộng của các số $1, \ldots, n$ là $\frac{n+1}{2}$. Các số này không bằng nhau tất cả, nên trung bình nhân của chúng nhỏ hơn: $n! < \bigl( \frac{n+1}{2} \bigr)^n$. Do đó $G_{B_n} > G_{\Delta^n}$.

@fig:berg-metric minh họa mêtric của đĩa, $\lvert v \rvert_z = \sqrt2 \, \lvert v \rvert / (1 - \lvert z \rvert^2)$.

::: figure fig:berg-metric {fig=n15-berg-metric width=0.55}
Các đường tròn có cùng bán kính $\frac{\log 2}{\sqrt 2} = 0.490$ trong mêtric Bergman của đĩa, cùng với tâm của chúng. Đường tròn quanh $0$ có bán kính Euclid bằng $\frac13$.
:::

## Khoảng cách và tính đầy đủ

Cho $\Omega$ là một miền bị chặn. Độ dài của một đường cong $\gamma \colon [0, 1] \to \Omega$ thuộc lớp $C^1$ từng khúc là $\int_0^1 \lvert \gamma'(t) \rvert_{\gamma(t)} \, dt$. Khoảng cách $d_\Omega(z, w)$ là infimum của độ dài của tất cả các đường cong như vậy đi từ $z$ đến $w$. Trên một tập compact $Q \subset \Omega$, hàm $\lvert v \rvert_z$ với $\lvert v \rvert = 1$ có giá trị nhỏ nhất dương và giá trị lớn nhất hữu hạn. Vậy tồn tại $c, C > 0$ sao cho
$$ c \, \lvert v \rvert \le \lvert v \rvert_z \le C \, \lvert v \rvert \qquad \text{với } z \in Q , \ v \in \mathbb{C}^n . $$ {#eq:berg-comparable}
Giả sử hình cầu Euclid đóng $Q$ có tâm $a$ và bán kính $r$ là tập con của $\Omega$. Một đường cong từ $a$ đến $z$ hoặc ở lại trong $Q$, hoặc có một phần trong $Q$ với độ dài Euclid bằng $r$. Vậy $d_\Omega(a, z) \ge c \min(\lvert z - a \rvert, r)$, và $d_\Omega(a, z) \le C \lvert z - a \rvert$ với $z \in Q$. Do đó $d_\Omega$ là một khoảng cách, và khoảng cách này có cùng các dãy hội tụ trong $\Omega$ như khoảng cách Euclid. Ta gọi mêtric là đầy đủ nếu mỗi dãy Cauchy đối với $d_\Omega$ đều hội tụ đến một điểm của $\Omega$.

::: lemma lem:berg-line (Ánh xạ đến các vectơ đơn vị) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega$ là một miền bị chặn và đặt $e_z = K_z / \lVert K_z \rVert$. Với $z, w \in \Omega$, tồn tại một số $c$ sao cho $\lvert c \rvert = 1$ và $\lVert e_z - c \, e_w \rVert \le d_\Omega(z, w)$.
:::

::: proof
Cho $\gamma$ là một đường cong thuộc lớp $C^1$ trong $\Omega$ đi từ $z$ đến $w$, và đặt $y(t) = K_{\gamma(t)}$. Gọi $D_{v}$ tại điểm $\gamma(t)$ là vectơ trong @eq:berg-derivative. Với $f \in A^2(\Omega)$ thỏa mãn $\lVert f \rVert \le 1$, ta có
$$ (y(t), f) = f(\gamma(t)) , \qquad (D_{\gamma'(t)}, f) = \sum_j \gamma_j'(t) \frac{\partial f}{\partial z_j}(\gamma(t)) = \frac{d}{dt} f(\gamma(t)) . $$
Theo @prop:hsev-estimates và @eq:berg-compact, các đạo hàm cấp một và cấp hai của tất cả các $f$ này có một cận chung ở gần đường cong. Vậy $\frac{d}{dt} f(\gamma(t))$ liên tục theo $t$, đều theo $f$. Do đó $y$ là một đường cong thuộc lớp $C^1$ trong $A^2(\Omega)$ với $y'(t) = D_{\gamma'(t)}$.

Đặt $e(t) = y(t) / \lVert y(t) \rVert$. Lấy đạo hàm của $\lVert e \rVert^2 = 1$, ta được $(e, e') = i \kappa(t)$ với một hàm thực liên tục $\kappa$. Đặt $x(t) = \exp\bigl( -i \int_0^t \kappa \bigr) e(t)$. Khi đó $x'$, sai khác một thừa số có môđun 1, là vectơ $e' - i \kappa e$. Đây là phần của $e'$ trực giao với $e$, nên bằng $D_{\gamma'}^\perp / \lVert y \rVert$. Theo @eq:berg-perp, $\lVert x'(t) \rVert = \lvert \gamma'(t) \rvert_{\gamma(t)}$. Vậy $\lVert x(1) - x(0) \rVert$ không vượt quá độ dài của $\gamma$. Đối với một đường cong thuộc lớp $C^1$ từng khúc, ta nối các phần của $x$ với nhau, mỗi phần được nhân với một hằng số có môđun 1. Ở đây $x(0) = e_z$, và $x(1) = c' e_w$ với $\lvert c' \rvert = 1$. Vậy khoảng cách từ $e_z$ đến tập compact $\{ c \, e_w : \lvert c \rvert = 1 \}$ không vượt quá độ dài của mỗi đường cong, và do đó không vượt quá $d_\Omega(z, w)$. Có một $c$ đạt được khoảng cách này.
:::

::: proposition prop:berg-complete (Một tiêu chuẩn cho tính đầy đủ) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subset \mathbb{C}^n$ là một miền bị chặn sao cho với mỗi $f \in A^2(\Omega)$,
$$ \frac{\lvert f(z) \rvert^2}{K_\Omega(z, z)} \to 0 \qquad \text{khi } z \to \partial\Omega . $$ {#eq:berg-criterion}
Khi đó mêtric Bergman của $\Omega$ là đầy đủ. Điều kiện này được thỏa mãn nếu $K_\Omega(z, z) \to \infty$ khi $z \to \partial\Omega$ và các hàm bị chặn trong $A^2(\Omega)$ trù mật trong $A^2(\Omega)$.
:::

::: proof
Cho $(z_\nu)$ là một dãy Cauchy đối với $d_\Omega$ mà không hội tụ trong $\Omega$. Một dãy Cauchy có một dãy con hội tụ thì hội tụ, nên không có dãy con nào của $(z_\nu)$ hội tụ trong $\Omega$. Vì $\overline\Omega$ compact nên $z_\nu \to \partial\Omega$. Ta chuyển sang một dãy con thỏa mãn $d_\Omega(z_\nu, z_{\nu+1}) \le 2^{-\nu}$. Theo @lem:berg-line, ta có thể lần lượt chọn các số $c_\nu$ có môđun 1 sao cho $x_\nu = c_\nu e_{z_\nu}$ thỏa mãn $\lVert x_\nu - x_{\nu+1} \rVert \le 2^{-\nu}$. Vậy $(x_\nu)$ hội tụ trong $A^2(\Omega)$ đến một vectơ đơn vị $e$. Với mỗi $f \in A^2(\Omega)$,
$$ \frac{\lvert f(z_\nu) \rvert^2}{K_\Omega(z_\nu, z_\nu)} = \lvert (e_{z_\nu}, f) \rvert^2 = \lvert (x_\nu, f) \rvert^2 \to \lvert (e, f) \rvert^2 . $$
Theo giả thiết, giới hạn này bằng 0 với mỗi $f$. Nhưng với $f = e$, giới hạn này bằng 1.

Đối với câu cuối cùng của mệnh đề, cho $f \in A^2(\Omega)$ và $\varepsilon > 0$. Chọn một hàm bị chặn $h \in A^2(\Omega)$ thỏa mãn $\lVert f - h \rVert \le \varepsilon$. Khi đó $\lvert f(z) \rvert \le \varepsilon \sqrt{K_\Omega(z, z)} + \sup \lvert h \rvert$. Chia cho $\sqrt{K_\Omega(z, z)}$, rồi cho $z \to \partial\Omega$.
:::

Trên hình cầu, đa đĩa, ellipsoid $E$ và hình vành khăn $A$ của Mục 11.3, nhân dần tới vô cùng ở biên. Đối với $A$, ta thấy điều này từ @eq:berg-annulus. Với $t = \lvert z \rvert^2$, mọi số hạng đều dương, và một trong hai chuỗi phân kỳ tại $t = 1$, còn chuỗi kia phân kỳ tại $t = r^2$. Các tổng hữu hạn của các đơn thức trong $A^2(\Omega)$ bị chặn và trù mật. Vậy mêtric của bốn miền này đều đầy đủ.

Đĩa bỏ đi tâm có nhân của $\Delta$, nên cũng có mêtric của $\Delta$. Các điểm $\frac1\nu$ với $\nu \ge 2$ lập thành một dãy Cauchy không có giới hạn trong miền này, và mêtric không đầy đủ. Ở đây $K(z, z) \to \frac1\pi$ tại điểm biên $0$.

::: check chk:berg-metric
1. Tính khoảng cách từ $0$ đến $\frac12$ trong mêtric Bergman của $\Delta$. Bạn có thể dùng khẳng định rằng đoạn thẳng là đường cong ngắn nhất.
2. Trên $B_2$ tại điểm $(\frac12, 0)$, tính $\lvert v \rvert_z^2$ với $v = (1, 0)$ và với $v = (0, 1)$.
3. Hàm $f$ nào cho thấy @eq:berg-criterion không đúng đối với đĩa bỏ đi tâm?
:::
