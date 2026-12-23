---
title: "Ba định nghĩa"
source: content/N16-ergodic-theory/12-amenable-groups/03-flr-means.md
source_hash: "b3132404"
translator: agent
reviewed_by: ""
---

Từ @eq:flr-average ta biết mình cần những tập hữu hạn nào.

::: definition def:flr-folner (Dãy Følner, nhóm amenable)
Một **dãy Følner** của $\Gamma$ là một dãy các tập hữu hạn khác rỗng $F_n \subseteq \Gamma$ với
$$ \frac{\lvert gF_n \triangle F_n \rvert}{\lvert F_n \rvert} \to 0 \qquad \text{với mỗi } g \in \Gamma . $$ {#eq:flr-folner}
Một **nhóm amenable** là một nhóm đếm được có một dãy Følner.
:::

Các tập này không nhất thiết phải tăng, và không nhất thiết phải phủ $\Gamma$. Chỉ cần thử với các phần tử sinh.

::: lemma lem:flr-generators (Thử trên các phần tử sinh)
Cho $S$ sinh ra $\Gamma$. Nếu @eq:flr-folner đúng với mỗi $g \in S$, thì $(F_n)$ là một dãy Følner.
:::

::: proof
Phép nhân với $s$ là một song ánh của $\Gamma$. Vậy $\lvert s^{-1}F \triangle F \rvert = \lvert F \triangle sF \rvert$, và $\lvert stF \triangle F \rvert \le \lvert stF \triangle sF \rvert + \lvert sF \triangle F \rvert = \lvert tF \triangle F \rvert + \lvert sF \triangle F \rvert$. Do đó các $g$ thỏa mãn @eq:flr-folner tạo thành một nhóm con.
:::

::: example ex:flr-cubes (Các hình lập phương)
Gọi $Q_n = [0, n)^d$ là hình lập phương với $n^d$ điểm của $\mathbb{Z}^d$. Bước theo một vectơ đơn vị đưa một lớp gồm $n^{d-1}$ điểm ra khỏi $Q_n$ và đưa một lớp vào. Tỉ lệ bị thay đổi là $\frac{2n^{d-1}}{n^d} = \frac2n$. Vậy các hình lập phương là một dãy Følner, và $\mathbb{Z}^d$ là amenable. Với $d = 2$ đó là các hình vuông của @sec:flr-opening.
:::

Định nghĩa thứ hai nói về mọi hàm bị chặn $\varphi : \Gamma \to \mathbb{R}$. Với $s \in \Gamma$ đặt $(L_s\varphi)(g) = \varphi(sg)$.

::: definition def:flr-mean (Trung bình bất biến)
Một **trung bình bất biến trên một nhóm** $\Gamma$ là một phiếm hàm tuyến tính $m$ trên không gian các hàm bị chặn $\varphi : \Gamma \to \mathbb{R}$. Phiếm hàm này phải thỏa mãn ba điều kiện: $m(1) = 1$, $m(\varphi) \ge 0$ với $\varphi \ge 0$, và $m(L_s\varphi) = m(\varphi)$ với mọi $s \in \Gamma$.
:::

Với $A \subseteq \Gamma$ ta viết $m(A) = m(1_A)$. Như vậy mỗi tập con của $\Gamma$ có một kích thước. Kích thước này cộng tính hữu hạn, $m(sA) = m(A)$ và $m(\Gamma) = 1$, nhưng nói chung $m$ không phải là một độ đo. Trên $\mathbb{Z}$ mỗi điểm có kích thước $0$. Một [[banach-limit|giới hạn Banach]] là một đối tượng như vậy cho $\{0, 1, 2, \dots\}$ (@def:hahn-banach-limit).

Định nghĩa thứ ba dùng các xác suất $p : \Gamma \to [0, \infty)$ với $\sum_g p(g) = 1$. Ta dịch $p$ bởi $s$ và được $(s \cdot p)(g) = p(s^{-1}g)$. Khoảng cách là $\lVert p - q \rVert_1 = \sum_g \lvert p(g) - q(g) \rvert$.

::: definition def:flr-reiter (Điều kiện Reiter)
Nhóm $\Gamma$ thỏa mãn **điều kiện Reiter** nếu với mỗi tập hữu hạn $K \subseteq \Gamma$ và mỗi $\varepsilon > 0$ có một xác suất $p$ trên $\Gamma$ với $\lVert s \cdot p - p \rVert_1 \le \varepsilon$ với mọi $s \in K$.
:::

Với xác suất đều $p$ trên một tập hữu hạn $F$ ta có $\lVert s \cdot p - p \rVert_1 = \lvert sF \triangle F \rvert / \lvert F \rvert$. Vậy một nhóm có dãy Følner thì thỏa mãn điều kiện này. Định lý sau nói rằng ta không mất gì.

::: theorem thm:flr-folner (Ba định nghĩa của cùng một tính chất)
Với một nhóm đếm được $\Gamma$, các khẳng định sau tương đương.

1. Nhóm $\Gamma$ là amenable, tức là nó có một dãy Følner.
2. Với mỗi tập hữu hạn $K \subseteq \Gamma$ và mỗi $\varepsilon > 0$ có một tập hữu hạn khác rỗng $F \subseteq \Gamma$ với $\lvert sF \triangle F \rvert \le \varepsilon \lvert F \rvert$ với mọi $s \in K$.
3. Có một trung bình bất biến trên $\Gamma$.
4. Nhóm $\Gamma$ thỏa mãn điều kiện Reiter.
:::

Sơ đồ của chứng minh nằm trong @fig:flr-definitions. Ta còn cần bổ đề tiếp theo một lần nữa trong @sec:flr-invariant.

::: figure fig:flr-definitions {fig=n16-flr-definitions width=0.95}
Bốn khẳng định của @thm:flr-folner, với công cụ cho mỗi bước.
:::

::: lemma lem:flr-separation (Nếu không có xác suất nào gần như bất biến)
Giả sử điều kiện Reiter sai với tập hữu hạn $K$ và một $\varepsilon > 0$ nào đó. Khi đó có các hàm bị chặn $\varphi_s : \Gamma \to \mathbb{R}$, mỗi $s \in K$ một hàm, và một $\delta > 0$ với
$$ \sum_{s \in K} \big( \varphi_s(sg) - \varphi_s(g) \big) \ge \delta \qquad \text{với mọi } g \in \Gamma . $$ {#eq:flr-separation}
:::

::: proof
Gọi $E$ là không gian định chuẩn gồm các họ $u = (u_s)_{s \in K}$ trong $\ell^1(\Gamma)$ với chuẩn $\sum_s \lVert u_s \rVert_1$. Gọi $C \subseteq E$ là tập các họ $(s \cdot p - p)_{s \in K}$ với mọi xác suất $p$ trên $\Gamma$. Tập này lồi. Theo giả thiết, mỗi phần tử của $C$ có chuẩn lớn hơn $\varepsilon$, nên $0$ không thuộc $\overline{C}$.

Ta tách ngặt $\overline{C}$ và $\{0\}$ (@thm:hahn-separation-strict). Có một phiếm hàm tuyến tính liên tục trên $E$ và một $\delta > 0$ sao cho phiếm hàm ít nhất là $\delta$ trên $C$. Phiếm hàm này là một tổng các phiếm hàm của các phần $u_s$. Theo @thm:bop-dual-ell1, các phiếm hàm đó được cho bởi các hàm bị chặn $\varphi_s$, nên giá trị của nó tại $u$ là $\sum_s \sum_h \varphi_s(h) u_s(h)$. Bây giờ cho $p$ là khối lượng điểm tại $g$. Khi đó $s \cdot p$ là khối lượng điểm tại $sg$, và giá trị là vế trái của @eq:flr-separation.
:::

::: proof
*Chứng minh của @thm:flr-folner. Từ 1 tới 3.* Cho $L$ là một giới hạn Banach (@thm:hahn-banach-limit-exists). Gọi $m(\varphi)$ là giá trị của $L$ tại dãy các trung bình của $\varphi$ trên $F_1, F_2, \dots$ Khi đó $m$ tuyến tính, $m(1) = 1$, và $m(\varphi) \ge 0$ với $\varphi \ge 0$. Tổng của $\varphi(sg)$ theo $g \in F_n$ là tổng của $\varphi$ trên $sF_n$. Vậy các trung bình của $L_s\varphi$ và của $\varphi$ trên $F_n$ hơn kém nhau không quá $\sup \lvert \varphi \rvert \cdot \lvert sF_n \triangle F_n \rvert / \lvert F_n \rvert \to 0$. Một giới hạn Banach bằng $0$ trên một dãy có giới hạn $0$, nên $m(L_s\varphi) = m(\varphi)$.

*Từ 3 tới 4.* Cho $m$ là một trung bình bất biến, và giả sử điều kiện Reiter sai. Áp dụng $m$ vào @eq:flr-separation. Vế trái cho $\sum_s \big( m(L_s\varphi_s) - m(\varphi_s) \big) = 0$, và vế phải cho $\delta > 0$. Đây là một mâu thuẫn.

*Từ 4 tới 2.* Cho $K$ khác rỗng, và cho $p$ là một xác suất với $\sum_{s \in K} \lVert s \cdot p - p \rVert_1 < \varepsilon$. Với $t > 0$ đặt $F_t = \{ g : p(g) > t \}$. Tập này hữu hạn. Số $p(g)$ là độ dài của tập các $t > 0$ với $g \in F_t$. Mọi số hạng đều không âm, nên ta có thể đổi thứ tự của tổng và tích phân, và $\int_0^\infty \lvert F_t \rvert \, dt = \sum_g p(g) = 1$. Tương tự, $\lvert p(s^{-1}g) - p(g) \rvert$ là độ dài của tập các $t$ mà $g$ thuộc đúng một trong hai tập $sF_t$ và $F_t$. Vậy
$$ \int_0^\infty \sum_{s \in K} \lvert sF_t \triangle F_t \rvert \, dt = \sum_{s \in K} \lVert s \cdot p - p \rVert_1 < \varepsilon = \int_0^\infty \varepsilon \lvert F_t \rvert \, dt . $$ {#eq:flr-layers}
Do đó $\sum_s \lvert sF_t \triangle F_t \rvert < \varepsilon \lvert F_t \rvert$ với một $t$ nào đó, và khi đó $F_t$ khác rỗng.

*Từ 2 tới 1.* Viết $\Gamma$ thành hợp của các tập hữu hạn $K_1 \subseteq K_2 \subseteq \cdots$. Gọi $F_n$ là tập của khẳng định 2 ứng với $K_n$ và $\varepsilon = \frac1n$. Mỗi $g$ thuộc $K_n$ với mọi $n$ lớn, nên @eq:flr-folner đúng.
:::

Nếu $(F_n)$ là một dãy Følner, thì các tập $F_n^{-1}$ có biên nhỏ đối với các bước ở bên phải.

::: check chk:flr-means
1. Cho $m$ là một trung bình bất biến trên $\mathbb{Z}$. Tính $m(\{0, 5\})$, và $m(A)$ với $A$ là tập các bội của $3$.
2. Tìm hai trung bình bất biến trên $\mathbb{Z}$ có giá trị khác nhau tại tập $\{0, 1, 2, \dots\}$. (Gợi ý: dùng hai dãy Følner.)
:::
