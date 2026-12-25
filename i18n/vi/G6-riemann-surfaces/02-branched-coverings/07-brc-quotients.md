---
title: Thương theo các nhóm hữu hạn
source: content/G6-riemann-surfaces/02-branched-coverings/07-brc-quotients.md
source_hash: "e13aa94b"
translator: agent
reviewed_by: ""
---

Mục này chia một mặt Riemann compact $X$ cho một nhóm hữu hạn các tự đẳng cấu. Thương lại là một mặt Riemann compact, và công thức Riemann-Hurwitz chặn cỡ của nhóm theo giống của $X$.

## Các nhóm con ổn định là cyclic

Cho $G$ là một nhóm hữu hạn các tự đẳng cấu của một mặt Riemann compact $X$, và với $p \in X$, cho $G_p$ là nhóm con ổn định của $p$. Ta viết $hk$ thay cho $h \circ k$.

::: lemma lem:brc-stabilizer-cyclic (Các nhóm con ổn định là cyclic) {lean="none: chứng minh cần một bản đồ mà nhóm con ổn định giữ nguyên, tạo bằng cách lấy trung bình trên nhóm con ổn định, và Mathlib không có cách dựng như vậy"}
Cho $p \in X$ và $m = |G_p|$. Tồn tại một bản đồ $w$ tại $p$, với $w(p) = 0$, có miền xác định là một đĩa $|w| < \varepsilon$ được $G_p$ biến lên chính nó, và một phần tử sinh $h_0$ của $G_p$ với $w \circ h_0 = e^{2 \pi i / m} w$. Đặc biệt, $G_p$ là cyclic, và một điểm $p$ với $G_p \ne 1$ là một điểm bất động cô lập của mỗi $h \in G_p$, $h \ne 1$.
:::

::: proof
Cho $z$ là một bản đồ tại $p$ với $z(p) = 0$. Mỗi $h \in G_p$ giữ cố định $p$, nên gần $p$ ta có thể viết $z \circ h = a_h z + O(z^2)$, với $a_h \ne 0$ vì $h$ có nghịch đảo chỉnh hình. Theo quy tắc dây chuyền, $a_{hk} = a_h a_k$. Gần $p$, đặt
$$ w = \frac{1}{m} \sum_{k \in G_p} a_k^{-1} \, (z \circ k) . $$ {#eq:brc-average-chart}
Khi đó $w = z + O(z^2)$, nên $w$ là một bản đồ trên một lân cận của $p$. Với $h \in G_p$, thay $k$ bằng $kh$ trong tổng, ta được $w \circ h = a_h w$. Vậy $h \mapsto a_h$ là một đồng cấu từ $G_p$ vào $\mathbb{C}^\ast$, và $|a_h| = 1$ vì $a_h^m = a_{h^m} = 1$. Nếu $a_h = 1$ thì $h$ là ánh xạ đồng nhất gần $p$, nên $h = 1$ theo @prop:rsurf-identity. Ảnh là một nhóm con cấp $m$ của $\mathbb{C}^\ast$, và mỗi phần tử của nó là một nghiệm của $u^m = 1$. Đa thức này có $m$ nghiệm, nên ảnh là nhóm các căn bậc $m$ của đơn vị, sinh bởi $e^{2 \pi i / m}$. Cho $h_0$ là phần tử với $a_{h_0} = e^{2 \pi i / m}$. Với $\varepsilon$ nhỏ, đĩa $|w| < \varepsilon$ được mỗi $h \in G_p$ biến vào chính nó, vì $w \circ h = a_h w$ với $|a_h| = 1$. Với $h \ne 1$, ánh xạ $w \mapsto a_h w$ chỉ giữ cố định $0$.
:::

Vậy các điểm có nhóm con ổn định không tầm thường tạo thành một tập con rời rạc của tập compact $X$, và chúng có hữu hạn.

## Mặt thương

::: theorem thm:brc-quotient (Thương theo một nhóm hữu hạn) {lean="none: Mathlib không có cấu trúc phức trên thương của một mặt theo một nhóm hữu hạn có điểm bất động, cũng không có công thức Riemann-Hurwitz"}
Cho $X$ là một mặt Riemann compact giống $g$, cho $G$ là một nhóm hữu hạn các tự đẳng cấu của $X$, và cho $q \colon X \to Y = X / G$ là ánh xạ vào không gian quỹ đạo (@def:spq-orbit-space). Khi đó $Y$ là một mặt Riemann compact, $q$ chỉnh hình bậc $|G|$, và $e_p = |G_p|$ với mỗi $p \in X$. Nếu $Y$ có giống $h$, và $y_1, \dots, y_r$ là các điểm rẽ nhánh của $q$, với $m_i = |G_p|$ cho $p$ phía trên $y_i$, thì
$$ 2g - 2 = |G| \Big( 2h - 2 + \sum_{i=1}^{r} \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$ {#eq:brc-quotient-rh}
:::

::: proof
*Không gian.* Ánh xạ $q$ liên tục và mở (@prop:spq-orbit-open), nên $Y$ compact và liên thông, và ảnh của một cơ sở đếm được của $X$ tạo thành một cơ sở đếm được của $Y$. Cho $Gp \ne Gp'$ là hai quỹ đạo. Chúng hữu hạn, nên chúng có các lân cận mở rời nhau $W$ và $W'$. Các tập $\bigcap_{h \in G} h W$ và $\bigcap_{h \in G} h W'$ mở, rời nhau, được $G$ bảo toàn, và chúng chứa hai quỹ đạo đó. Ảnh của chúng là các tập mở rời nhau trong $Y$, nên $Y$ là Hausdorff.

*Các bản đồ.* Cho $p \in X$, $m = |G_p|$, và cho $w$ là bản đồ của @lem:brc-stabilizer-cyclic. Thu nhỏ $\varepsilon$ để đĩa $\Delta = \{ |w| < \varepsilon \}$ không gặp $h \Delta$ với $h \notin G_p$. Khi đó hai điểm của $\Delta$ nằm trong cùng một quỹ đạo khi và chỉ khi chúng nằm trong cùng một quỹ đạo của $G_p$. Điều đó có nghĩa là các giá trị $w$ của chúng sai khác nhau một căn bậc $m$ của đơn vị. Điều này xảy ra khi và chỉ khi chúng có cùng giá trị của $u = w^m$. Vậy $u$ cảm sinh một đồng phôi từ tập mở $q(\Delta)$ lên đĩa $|u| < \varepsilon^m$. Lấy các ánh xạ này làm bản đồ trên $Y$. Cho $u'$ là một bản đồ thứ hai như vậy, từ một đĩa $\Delta'$ với bản đồ $w'$. Một điểm $x \in \Delta$ khác $p$ có nhóm con ổn định tầm thường, nên $q$ biến một đĩa nhỏ quanh $x$ đồng phôi lên một lân cận của $q(x)$. Ở đó ánh xạ chuyển là $w'^{m'} \circ h \circ v$, trong đó $v$ là một nghịch đảo địa phương của $w^m$ với giá trị trên mặt ban đầu, và $h \in G$ mang $x$ vào $\Delta'$, nên nó chỉnh hình. Nó liên tục tại tâm của các bản đồ, nên nó cũng chỉnh hình tại đó (@thm:laur-riemann-removable).

*Ánh xạ.* Trong các bản đồ $w$ và $u$, ánh xạ $q$ là $w \mapsto w^m$. Vậy $q$ chỉnh hình, với $e_p = m = |G_p|$. Thớ phía trên $q(p)$ là quỹ đạo $Gp$, có $|G| / m$ điểm theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer), và mọi điểm của nó có nhóm con ổn định cùng cấp $m$, vì $G_{hp} = h G_p h^{-1}$. Vậy tổng các bội phía trên $q(p)$ bằng $|G|$, và $\deg q = |G|$ theo @thm:brc-degree. Phía trên $y_i$ có $|G| / m_i$ điểm, mỗi điểm có $e_p - 1 = m_i - 1$. Chúng đóng góp $|G| (1 - 1/m_i)$ vào tổng trong @eq:brc-riemann-hurwitz, và điều này cho @eq:brc-quotient-rh.
:::

Danh sách $(h; m_1, \dots, m_r)$ là ký hiệu của tác động. Phía trên $Y$ bỏ đi các điểm rẽ nhánh, $G$ tác động tự do, và $q$ là phủ chuẩn tắc của @thm:covr-orbit với nhóm biến đổi phủ $G$. Các phép phủ dựng từ một nhóm ở Mục 2.6 thuộc loại này, với $Y = \mathbb{P}^1$.

::: example ex:brc-quotient-examples (Hai phép đối hợp)
Trên hình xuyến $E = \mathbb{C} / \Lambda$, ánh xạ $z \mapsto -z$ là một tự đẳng cấu cấp $2$. Các điểm bất động của nó là các nghiệm của $2z \in \Lambda$, gồm điểm $0$ và ba nửa chu kỳ của @eq:brc-half-periods. Vậy @eq:brc-quotient-rh trở thành $0 = 2 (2h - 2 + 4 \cdot \frac{1}{2})$, và $h = 0$ (@fig:brc-quotient). Hàm $\wp$ là hàm chẵn, nên nó là hằng trên các quỹ đạo và cảm sinh một ánh xạ $E / \{ \pm 1 \} \to \mathbb{P}^1$ bậc $1$, tức là một ánh xạ song chỉnh hình.

Trên một mặt siêu eliptic giống $g$, với $y^2 = h(x)$, ánh xạ $\iota(x, y) = (x, -y)$ là một tự đẳng cấu cấp $2$, gọi là phép đối hợp siêu eliptic. Các quỹ đạo của nó là các thớ của $x$, nên $X / \langle \iota \rangle$ là $\mathbb{P}^1$, và các điểm bất động của nó là $2g + 2$ điểm phân nhánh của $x$ (@prop:brc-hyperelliptic-genus). Công thức trở thành $2g - 2 = 2 (-2 + (2g + 2) \cdot \frac{1}{2})$.
:::

::: figure fig:brc-quotient {fig=g6-brc-quotient width=0.8}
Thương của một hình xuyến theo $z \mapsto -z$. Bên trái là hình bình hành chu kỳ với bốn điểm bất động, gồm $0$ và ba nửa chu kỳ; ánh xạ ghép cặp $z$ với $-z$, nên một nửa hình bình hành là một miền cơ bản. Bên phải là mặt cầu thương, với bốn ảnh của các điểm bất động là các điểm rẽ nhánh của nó.
:::

## Cận Hurwitz

::: theorem thm:brc-hurwitz-bound (Định lý tự đẳng cấu Hurwitz) {lean="none: chứng minh cần thương của các mặt theo nhóm hữu hạn và công thức Riemann-Hurwitz, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g \ge 2$, và $G$ là một nhóm hữu hạn các tự đẳng cấu của $X$. Khi đó $|G| \le 84 (g - 1)$. Đẳng thức xảy ra khi và chỉ khi $X / G$ có giống $0$ và ký hiệu là $(0; 2, 3, 7)$.
:::

::: proof
Cho $A = 2h - 2 + \sum_i (1 - 1/m_i)$. Theo @eq:brc-quotient-rh, $|G| A = 2g - 2 > 0$, nên $A > 0$ và $|G| = (2g - 2) / A$. Ta chứng tỏ rằng $A \ge 1/42$, với dấu bằng chỉ tại $(0; 2, 3, 7)$. Mỗi $m_i \ge 2$, nên mỗi số hạng $1 - 1/m_i$ ít nhất là $1/2$.

Nếu $h \ge 2$ thì $A \ge 2$. Nếu $h = 1$ thì $A = \sum_i (1 - 1/m_i) > 0$, nên $r \ge 1$ và $A \ge 1/2$. Cho $h = 0$, khi đó $A = -2 + \sum_i (1 - 1/m_i)$. Mỗi số hạng nhỏ hơn $1$, nên $r \ge 3$. Nếu $r \ge 5$ thì $A \ge -2 + 5/2 = 1/2$. Nếu $r = 4$, các $m_i$ không thể đều bằng $2$, vì khi đó $A = 0$, nên $A \ge -2 + 3/2 + 2/3 = 1/6$.

Cho $r = 3$, với $m_1 \le m_2 \le m_3$, khi đó $A = 1 - (1/m_1 + 1/m_2 + 1/m_3)$. Nếu $m_1 \ge 3$, bộ ba không phải là $(3, 3, 3)$, nên $m_3 \ge 4$ và $A \ge 1 - (1/3 + 1/3 + 1/4) = 1/12$. Nếu $m_1 = 2$ thì $1/m_2 + 1/m_3 < 1/2$, nên $m_2 \ge 3$. Với $m_2 \ge 5$, ta có $A \ge 1 - (1/2 + 1/5 + 1/5) = 1/10$. Với $m_2 = 4$, ta có $m_3 \ge 5$ và $A \ge 1 - (1/2 + 1/4 + 1/5) = 1/20$. Với $m_2 = 3$, ta có $m_3 \ge 7$ và $A \ge 1 - (1/2 + 1/3 + 1/7) = 1/42$, với dấu bằng chỉ khi $m_3 = 7$. Vậy $A \ge 1/42$, và $|G| \le 42 (2g - 2) = 84 (g - 1)$.
:::

Đây là **định lý tự đẳng cấu Hurwitz** [@hurwitz1893], và $84 (g - 1)$ là cận Hurwitz. @fig:brc-hurwitz-values cho thấy các giá trị của $A$ với $h = 0$ và $r = 3$. Một chương sau chứng tỏ rằng toàn bộ nhóm tự đẳng cấu của một mặt giống $g \ge 2$ là hữu hạn, nên định lý chặn được nhóm đó.

::: figure fig:brc-hurwitz-values {fig=g6-brc-hurwitz-values width=0.8}
Các giá trị $0 < A \le 1/6$ của $A = 1 - (1/m_1 + 1/m_2 + 1/m_3)$ với các bộ ba $2 \le m_1 \le m_2 \le m_3$, vẽ thành các vạch trên một đoạn thẳng từ $0$ đến $1/6$ với $m_3 \le 36$. Các giá trị $1/6 - 1/m_3$ của $(2, 3, m_3)$ dồn lại gần $1/6$, và các giá trị với $m_3 > 36$ lấp đầy dải tô bóng. Ba giá trị nhỏ nhất là $1/42$ tại $(2, 3, 7)$, $1/24$ tại $(2, 3, 8)$ và $1/20$ tại $(2, 4, 5)$, và giá trị nhỏ nhất với $m_1 = 3$ là $1/12$ tại $(3, 3, 4)$, nên $|G| = (2g - 2)/A$ lớn nhất với $(2, 3, 7)$.
:::

## Đường bậc bốn Klein

Đường bậc bốn Klein là đường cong phẳng
$$ K \colon \; x^3 y + y^3 z + z^3 x = 0 $$ {#eq:brc-klein}
trong $\mathbb{P}^2$ [@klein1879]. Cho $\zeta = e^{2 \pi i / 7}$.

::: proposition prop:brc-klein-automorphisms (Các tự đẳng cấu của đường bậc bốn Klein)
Đường cong $K$ trơn và có giống $3$. Các ánh xạ
$$ \alpha (x : y : z) = (\zeta x : \zeta^4 y : \zeta^2 z) , \qquad \beta (x : y : z) = (y : z : x) $$ {#eq:brc-klein-maps}
là các tự đẳng cấu của $K$ cấp $7$ và $3$, với $\beta \alpha \beta^{-1} = \alpha^4$, và chúng sinh ra một nhóm cấp $21$. Ánh xạ $\alpha$ giữ cố định ba điểm của $K$ và $K / \langle \alpha \rangle$ có giống $0$. Ánh xạ $\beta$ giữ cố định hai điểm và $K / \langle \beta \rangle$ có giống $1$.
:::

::: proof
Đường cong $K$ trơn theo @prop:rsurf-fermat-klein-smooth, nên nó có giống $(4 - 1)(4 - 2)/2 = 3$ theo @prop:brc-plane-curve-genus. Cho $F = x^3 y + y^3 z + z^3 x$.

Qua $\alpha$, ba đơn thức của $F$ được nhân với $\zeta^{3 + 4}$, $\zeta^{12 + 2}$ và $\zeta^{6 + 1}$, tất cả đều bằng $1$. Qua $\beta$, chúng được hoán vị vòng quanh. Vậy cả hai ánh xạ đều bảo toàn $K$, và chúng là các tự đẳng cấu của $\mathbb{P}^2$ có thu hẹp là các tự đẳng cấu của $K$. Lũy thừa $\alpha^k$ nhân các tọa độ với $\zeta^k$, $\zeta^{4k}$ và $\zeta^{2k}$. Với $k \not\equiv 0 \pmod 7$, đây là ba số phân biệt, nên $\alpha^k \ne 1$, và các điểm bất động của nó trong $\mathbb{P}^2$ là các đường thẳng riêng $(1 : 0 : 0)$, $(0 : 1 : 0)$ và $(0 : 0 : 1)$, đều nằm trên $K$. Tiếp theo, $\beta \alpha \beta^{-1} (x : y : z) = \beta (\zeta z : \zeta^4 x : \zeta^2 y) = (\zeta^4 x : \zeta^2 y : \zeta z)$, và đây là $\alpha^4$, vì $\zeta^{16} = \zeta^2$ và $\zeta^8 = \zeta$. Vậy $\langle \alpha \rangle$ là nhóm con chuẩn tắc trong $\langle \alpha, \beta \rangle$, nhóm này có cấp $7 \cdot 3 = 21$.

Ba điểm bất động của $\alpha$ có nhóm con ổn định $\langle \alpha \rangle$, cấp $7$, và các điểm khác có nhóm con ổn định tầm thường. Vậy @eq:brc-quotient-rh trở thành $4 = 7 (2h - 2 + 3 \cdot \frac{6}{7}) = 14 h + 4$, và $h = 0$. Các điểm bất động của $\beta$ là các điểm với $(y, z, x) = \lambda (x, y, z)$, tức là $(1 : \lambda : \lambda^2)$ với $\lambda^3 = 1$. Vì $F(1, \lambda, \lambda^2) = \lambda + \lambda^5 + \lambda^6$, bằng $3$ khi $\lambda = 1$ và bằng $0$ khi $\lambda = e^{\pm 2 \pi i / 3}$, có hai điểm trong số đó nằm trên $K$. Vậy $4 = 3 (2h - 2 + 2 \cdot \frac{2}{3}) = 6 h - 2$, và $h = 1$.
:::

::: lean prop:brc-klein-automorphisms
:::

Nhóm cấp $21$ là một nhóm con của toàn bộ nhóm tự đẳng cấu của $K$. Klein đã chứng tỏ rằng nhóm này có cấp $168$ và đẳng cấu với $\operatorname{PSL}(2, \mathbb{F}_7)$ [@klein1879; @elkies1999], điều mà ta phát biểu không chứng minh. Vì $168 = 84 (3 - 1)$, đường bậc bốn Klein đạt cận Hurwitz, và theo @thm:brc-hurwitz-bound, thương của nó là $\mathbb{P}^1$ với ký hiệu $(0; 2, 3, 7)$.

::: check chk:brc-quotients
1. Chứng tỏ rằng $z \mapsto i z$ là một tự đẳng cấu của $\mathbb{C} / (\mathbb{Z} + i \mathbb{Z})$, tìm các điểm bất động của nó và các nhóm con ổn định, và ký hiệu của thương.
2. Tìm ký hiệu của tác động của $\langle \iota \rangle$ trên mặt của $y^2 = x^5 - 1$, và của ánh xạ $(x, y) \mapsto (\zeta_5 x, y)$ với $\zeta_5 = e^{2 \pi i / 5}$.
3. Một nhóm $G$ tác động trên một mặt giống $g \ge 2$ với $h = 0$ và $r = 4$. Chứng tỏ rằng $|G| \le 12 (g - 1)$.
:::
