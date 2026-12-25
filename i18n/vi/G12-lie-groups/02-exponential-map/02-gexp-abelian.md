---
title: "Các nhóm abel"
source: content/G12-lie-groups/02-exponential-map/02-gexp-abelian.md
source_hash: "ddaad7a0"
translator: agent
reviewed_by: ""
---

Trước hết giả sử rằng các móc bằng không. Hai sự kiện của Chương 1 được dùng trong cả chương (@thm:gliea-ad, @eq:gliea-ad-exp). Với $g \in G$ và $X \in \mathfrak{g}$, ta có $g \exp(X) g^{-1} = \exp(\operatorname{Ad}(g) X)$, và
$$ \operatorname{Ad}(\exp X) = e^{\operatorname{ad} X} , \qquad \operatorname{ad} X(Y) = [X, Y] . $$ {#eq:gexp-ad}

::: lemma lem:gexp-commuting (Các phần tử giao hoán) {lean="none: Mathlib chỉ có ánh xạ mũ cho các ma trận và các đại số định chuẩn, không có cho một nhóm Lie"}
Cho $X, Y \in \mathfrak{g}$ với $[X, Y] = 0$. Khi đó $\exp X \exp Y = \exp(X + Y) = \exp Y \exp X$.
:::

::: proof
Theo @eq:gexp-ad, $\operatorname{Ad}(\exp sX) Y = e^{s \operatorname{ad} X} Y = Y$ với mỗi $s$. Vậy $\exp(sX) \exp(tY) \exp(-sX) = \exp(tY)$, và $\exp(sX)$ giao hoán với $\exp(tY)$ với mọi $s$ và $t$. Khi đó $\gamma(t) = \exp(tX) \exp(tY)$ là một đồng cấu từ $\mathbb{R}$ đến $G$. Nó trơn và vận tốc của nó tại $0$ là $X + Y$. Theo @thm:lgp-exponential, $\gamma(t) = \exp(t(X + Y))$. Đặt $t = 1$.
:::

Trong một nhóm abel, bổ đề đúng với mọi $X$ và $Y$, nên $\exp$ là một đồng cấu từ không gian vectơ $\mathfrak{g}$ đến $G$. Hạt nhân của nó là một nhóm con của $\mathfrak{g}$, và $\exp$ là đơn ánh ở gần $0$, nên hạt nhân rời rạc. Ta cần các nhóm con này.

## Các nhóm con rời rạc của một không gian vectơ

Một nhóm con $\Gamma$ của một nhóm Lie là rời rạc nếu một lân cận nào đó của $e$ không chứa phần tử nào của $\Gamma$ ngoài $e$. Cho $\Gamma$ là một nhóm con rời rạc của $\mathbb{R}^n$. Mỗi quả cầu chỉ chứa hữu hạn phần tử của $\Gamma$. Nếu có vô hạn phần tử thì hai phần tử trong chúng sẽ gần nhau tùy ý, và hiệu của chúng sẽ là một phần tử ngắn của $\Gamma$.

::: lemma lem:gexp-discrete (Các nhóm con rời rạc của một không gian vectơ)
Cho $\Gamma$ là một nhóm con rời rạc của $\mathbb{R}^n$. Khi đó có các vectơ độc lập tuyến tính $v_1, \dots, v_k$ với $\Gamma = \mathbb{Z} v_1 + \dots + \mathbb{Z} v_k$.
:::

::: proof
Ta dùng quy nạp theo số chiều $n$ của không gian Euclid. Nếu $\Gamma = \{0\}$, lấy $k = 0$. Nếu không, cho $v_1$ là một vectơ ngắn nhất của $\Gamma$ khác $0$. Nó tồn tại, vì mỗi quả cầu chứa hữu hạn phần tử của $\Gamma$. Cho $p$ là [[orthogonal-projection|phép chiếu trực giao]] lên không gian $W$ trực giao với $v_1$.

*Nhóm $p(\Gamma)$ rời rạc trong $W$.* Cho $\gamma \in \Gamma$ với $p(\gamma) \ne 0$. Trừ khỏi $\gamma$ một bội $m v_1$ với $m \in \mathbb{Z}$, sao cho phần của $\gamma$ dọc theo $v_1$ có độ dài nhiều nhất là $\frac{1}{2} |v_1|$. Điều này không đổi $p(\gamma)$, và $\gamma$ vẫn khác $0$. Vì $v_1$ là một vectơ ngắn nhất, $|v_1|^2 \le |\gamma|^2 \le |p(\gamma)|^2 + \frac{1}{4} |v_1|^2$. Vậy $|p(\gamma)| \ge \frac{\sqrt{3}}{2} |v_1|$.

*Một cơ sở.* Theo quy nạp có $v_2, \dots, v_k \in \Gamma$ sao cho $p(v_2), \dots, p(v_k)$ độc lập và sinh ra $p(\Gamma)$ trên $\mathbb{Z}$. Khi đó $v_1, \dots, v_k$ độc lập. Với $\gamma \in \Gamma$ có các số nguyên $m_i$ với $p(\gamma) = \sum_{i \ge 2} m_i p(v_i)$, nên $\delta = \gamma - \sum_{i \ge 2} m_i v_i$ nằm trong $\Gamma \cap \mathbb{R} v_1$. Trừ đi một bội $m_1 v_1$ của $v_1$, sao cho còn lại một vectơ có độ dài nhiều nhất là $\frac{1}{2} |v_1|$. Nó nằm trong $\Gamma$, nên nó bằng $0$. Vậy $\gamma = \sum_{i \ge 1} m_i v_i$.
:::

::: lean lem:gexp-discrete
:::

@fig:gexp-discrete cho thấy bước đi từ $v_1$ đến $v_2$. Bổ đề cần giả thiết $\Gamma$ rời rạc. Nhóm con $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ của $\mathbb{R}$ chứa $(\sqrt{2} - 1)^m$ với mỗi $m \ge 1$, và các phần tử này tiến đến $0$. A4 chứng minh rằng mỗi nhóm con của $\mathbb{Z}^n$ tự do với hạng nhiều nhất là $n$ (@thm:snf-submodule-free). Ở đây $\Gamma$ không được cho bên trong một nhóm $\mathbb{Z}^n$.

::: figure fig:gexp-discrete {fig=g12-gexp-discrete width=0.8}
Một nhóm con rời rạc của $\mathbb{R}^2$. Không phần tử nào ngoài $0$ nằm bên trong đường tròn đi qua một vectơ ngắn nhất $v_1$. Các phần tử nằm trên các đường thẳng song song, và khoảng cách giữa các đường thẳng ít nhất là $\frac{\sqrt{3}}{2} |v_1|$. Bất kỳ phần tử $v_2$ nào trên đường thẳng kế tiếp cũng bổ sung thành một cơ sở.
:::

## Các nhóm abel liên thông

::: theorem thm:gexp-abelian (Các nhóm Lie abel liên thông) {lean="none: Mathlib không có ánh xạ mũ của một nhóm Lie"}
Cho $G$ là một nhóm Lie abel liên thông có số chiều $n$.

1. Ánh xạ $\exp \colon \mathfrak{g} \to G$ là một đồng cấu toàn ánh lên $G$, là một vi phôi địa phương tại mỗi điểm, và hạt nhân $\Gamma$ của nó rời rạc.
2. $G$ đẳng cấu với $T^k \times \mathbb{R}^{n - k}$, ở đó $k$ là số vectơ trong một cơ sở của $\Gamma$.
3. Số $k$ là số $l$ lớn nhất sao cho có một đồng cấu đơn ánh giữa các nhóm Lie $T^l \to G$. Vậy các nhóm $T^k \times \mathbb{R}^{n - k}$ với $0 \le k \le n$ không đẳng cấu với nhau.
:::

::: proof
1. Đại số Lie của một nhóm abel có móc bằng $0$ (@cor:gliea-center), nên $\exp$ là một đồng cấu theo @lem:gexp-commuting. Ảnh của nó là một nhóm con chứa một lân cận của $e$ (@prop:lgp-exp-local). Theo @lem:lgp-generated, ảnh là $G$. Ở gần $0$, ánh xạ $\exp$ là một vi phôi. Vì $\exp(X_0 + X) = \exp(X_0) \exp(X)$, nó cũng là một vi phôi ở gần mỗi $X_0$. Nói riêng, nó là đơn ánh ở gần $0$, nên $\Gamma$ rời rạc.
2. Cho $v_1, \dots, v_k$ là các vectơ của @lem:gexp-discrete ứng với $\Gamma$, và bổ sung chúng thành một cơ sở $v_1, \dots, v_n$ của $\mathfrak{g}$. Ánh xạ
$$ (e^{2\pi i t_1}, \dots, e^{2\pi i t_k}, t_{k + 1}, \dots, t_n) \longmapsto \exp(t_1 v_1 + \dots + t_n v_n) $$
được định nghĩa tốt, vì $\exp v_i = e$ với $i \le k$. Nó là một đồng cấu toàn ánh lên $G$. Nó là đơn ánh, vì $\sum t_i v_i \in \Gamma$ có nghĩa là $t_i \in \mathbb{Z}$ với $i \le k$ và $t_i = 0$ với $i > k$. Cả $(t_i) \mapsto (e^{2\pi i t_1}, \dots, t_n)$ và $\exp$ đều là các vi phôi địa phương, nên ánh xạ này cũng vậy. Một vi phôi địa phương song ánh là một vi phôi.
3. Cho $F \colon T^l \to T^k \times \mathbb{R}^{n - k}$ là một đồng cấu đơn ánh giữa các nhóm Lie. Hình chiếu của ảnh của nó lên $\mathbb{R}^{n - k}$ là một nhóm con compact. Nó là $\{0\}$, vì các bội $mv$ của một vectơ $v \ne 0$ không bị chặn. Vậy $F$ đi vào $T^k$. Theo $F \circ \exp = \exp \circ \, dF_e$ (@thm:lgp-homomorphism) và vì $\exp$ là đơn ánh ở gần $0$, ánh xạ $dF_e$ là đơn ánh, nên $l \le k$. Phép bao hàm của $T^k$ cho $l = k$.
:::

Cùng với điểm và đường thẳng, @fig:gexp-abelian là danh sách đầy đủ đến số chiều $2$. Nhóm $\mathbb{C}^\times$ là mặt trụ: ánh xạ mũ của nó là $e^z$, với hạt nhân $2\pi i \mathbb{Z}$, nên $\mathbb{C}^\times \cong S^1 \times \mathbb{R}$.

::: figure fig:gexp-abelian {fig=g12-gexp-abelian width=1.0}
Các nhóm Lie abel liên thông có số chiều $1$ và $2$, không kể đường thẳng $\mathbb{R}$: đường tròn $S^1$, mặt phẳng $\mathbb{R}^2$, mặt trụ $S^1 \times \mathbb{R}$ và mặt xuyến $T^2$. Trên ba hình cuối, ảnh của các đường tọa độ của $\mathfrak{g}$ được vẽ ra.
:::

Theo cùng cách, mỗi thương $\mathbb{C}/\Lambda$ cho một nhóm con rời rạc với hai phần tử sinh độc lập là xuyến $T^2$, xem như một nhóm Lie thực.

Định lý cần một nhóm liên thông: $\mathbb{R}^\times \cong \{\pm 1\} \times \mathbb{R}$ có hai thành phần.

::: check chk:gexp-abelian
1. Các vectơ $(2, 0)$, $(1, 1)$ và $(0, 2)$ sinh ra một nhóm con của $\mathbb{Z}^2$. Tìm một vectơ ngắn nhất và một cơ sở như trong chứng minh của @lem:gexp-discrete.
2. Nhóm nào trong các nhóm của @thm:gexp-abelian là nhóm các ma trận đường chéo $2 \times 2$ khả nghịch với các phần tử dương?
3. Mệnh đề đảo của @lem:gexp-commuting có đúng không? Giả sử rằng $\exp(sX)$ và $\exp(tY)$ giao hoán với mọi $s, t \in \mathbb{R}$. $[X, Y]$ là gì?
:::
