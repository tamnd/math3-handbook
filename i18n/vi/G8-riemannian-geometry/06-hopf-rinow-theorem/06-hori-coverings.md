---
title: "Phép đẳng cự địa phương và phủ"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/06-hori-coverings.md
source_hash: "1c8491eb"
translator: agent
reviewed_by: ""
---

Cho $F \colon M \to N$ là một phép đẳng cự địa phương giữa hai đa tạp có cùng số chiều $n$. Nó biến đường trắc địa thành đường trắc địa. Nó không nhất thiết là toàn ánh, như phép nhúng đĩa đơn vị mở vào mặt phẳng cho thấy. Ở đó, một đường trắc địa của đĩa dừng lại trong khi ảnh của nó vẫn chạy tiếp. Nếu $M$ đầy đủ, điều này không thể xảy ra.

::: theorem thm:hori-covering (Phép đẳng cự địa phương từ các đa tạp đầy đủ)
Cho $M$ là một đa tạp Riemann đầy đủ và khác rỗng, $N$ là một đa tạp Riemann liên thông, và $F \colon M \to N$ là một phép đẳng cự địa phương. Khi đó $N$ đầy đủ, và $F$ là một ánh xạ phủ từ $M$ lên $N$.
:::

::: proof
*Nâng của các đường trắc địa.* Cho $x \in M$, và cho $\sigma$ là một đường trắc địa của $N$ với $\sigma(0) = F(x)$. Gọi $v \in T_xM$ là vectơ với $dF_x v = \sigma'(0)$. Đường trắc địa $\gamma_v$ xác định với mọi thời gian, và $F \circ \gamma_v$ là một đường trắc địa của $N$ có cùng điểm và cùng vận tốc với $\sigma$ tại $0$. Vậy $\sigma$ mở rộng được ra mọi thời gian, $\sigma = F \circ \gamma_v$, và $\gamma_v$ là nâng duy nhất của $\sigma$ thành một đường trắc địa từ $x$. Do đó $\exp_{F(x)}$ xác định trên cả $T_{F(x)}N$, và
$$ F(\exp_x v) = \exp_{F(x)}(dF_x v) \qquad (v \in T_xM) . $$ {#eq:hori-lift}

*$N$ đầy đủ, và $F$ là toàn ánh.* Cố định $x \in M$, và đặt $y = F(x)$. Vì $\exp_y$ xác định trên cả $T_yN$ và $N$ liên thông nên @thm:hori-hopf-rinow áp dụng được với một điểm $y$ này. Định lý nói rằng $N$ đầy đủ và mỗi điểm của $N$ là $\exp_y w$ với một $w$ nào đó. Theo @eq:hori-lift, điểm này là $F(\exp_x v)$ với $dF_x v = w$.

*Các lá.* Cho $q \in N$, và cho $B = \exp_q(B_\varepsilon(0))$ là một hình cầu chuẩn tắc. Với $\alpha \in F^{-1}(q)$, đặt $U_\alpha = \exp_\alpha(B_\varepsilon(0))$, với hình cầu $B_\varepsilon(0) \subset T_\alpha M$. Ta chứng minh rằng $B$ được phủ đều với các lá $U_\alpha$.

*Mỗi lá được ánh xạ lên $B$.* Theo @eq:hori-lift, $F \circ \exp_\alpha = \exp_q \circ \, dF_\alpha$. Trên $B_\varepsilon(0)$, vế phải là một vi phôi lên $B$, vì $dF_\alpha$ biến hình cầu trong $T_\alpha M$ thành hình cầu trong $T_qN$. Vậy $\exp_\alpha$ đơn ánh trên $B_\varepsilon(0)$, và đạo hàm của nó khả nghịch ở đó. Do đó $U_\alpha$ mở, $\exp_\alpha \colon B_\varepsilon(0) \to U_\alpha$ là một vi phôi, và $F \colon U_\alpha \to B$ cũng vậy.

*Các lá phủ $F^{-1}(B)$.* Cho $F(x) \in B$. Khi đó $F(x) = \exp_q w$ với $|w| < \varepsilon$. Đặt $\sigma(t) = \exp_q((1 - t)w)$, đường trắc địa từ $F(x)$ đến $q$. Nâng $\tilde{\sigma}$ của nó từ $x$ có điểm cuối $\alpha = \tilde{\sigma}(1) \in F^{-1}(q)$. Đường trắc địa $t \mapsto \tilde{\sigma}(1 - t)$ xuất phát tại $\alpha$, có tốc độ $|w| < \varepsilon$, và đến $x$ tại thời điểm $1$. Vậy $x \in U_\alpha$ (@fig:hori-covering).

*Các lá rời nhau.* Cho $x \in U_\alpha \cap U_\beta$, nên $x = \exp_\alpha v = \exp_\beta v'$ với $|v|, |v'| < \varepsilon$. Theo @eq:hori-lift, $\exp_q(dF_\alpha v) = \exp_q(dF_\beta v')$, nên $dF_\alpha v = dF_\beta v' = w$. Các đường trắc địa $\exp_\alpha((1 - t)v)$ và $\exp_\beta((1 - t)v')$ đều xuất phát tại $x$ và là các nâng của $\sigma(t) = \exp_q((1 - t)w)$. Chỉ có một nâng như vậy, nên các điểm cuối của chúng trùng nhau: $\alpha = \beta$.
:::

::: figure fig:hori-covering {fig=g8-hori-covering width=1.0}
Ánh xạ phủ từ mặt phẳng lên một xuyến phẳng, trong chứng minh của @thm:hori-covering. (a) Bốn lá trên hình cầu $B$. Nâng của $\sigma$ từ $x$ kết thúc tại $\alpha$, nên $x$ nằm trong lá $U_\alpha$. (b) Hình cầu $B$ quanh $q$, và đường trắc địa $\sigma$ từ $F(x)$ đến $q$.
:::

::: corollary cor:hori-covering-complete (Phủ của các đa tạp đầy đủ)
Cho $\pi \colon \tilde{M} \to M$ là một ánh xạ phủ và là một phép đẳng cự địa phương, với $M$ liên thông và $\tilde{M}$ khác rỗng. Khi đó $\tilde{M}$ đầy đủ khi và chỉ khi $M$ đầy đủ.
:::

::: proof
Nếu $\tilde{M}$ đầy đủ, thì $M$ cũng đầy đủ theo định lý. Cho $M$ đầy đủ, và cho $\tilde{\gamma}$ là một đường trắc địa của $\tilde{M}$ với $\tilde{\gamma}(0) = x$. Đường trắc địa $\gamma$ của $M$ chứa $\pi \circ \tilde{\gamma}$ xác định với mọi thời gian. Theo @cor:covr-path-lifting, nó có một nâng từ $x$ xác định trên $\mathbb{R}$. Nâng này là một đường trắc địa, vì $\pi$ là một phép đẳng cự địa phương, và nó mở rộng $\tilde{\gamma}$.
:::

Vậy phủ phổ dụng của một đa tạp Riemann compact là đầy đủ, với mêtric của @prop:rmet-covering-metric.

::: example ex:hori-hyperbolic-cylinder (Mặt trụ hyperbolic)
Với $\lambda > 1$, các ánh xạ $z \mapsto \lambda^k z$, $k \in \mathbb{Z}$, là các phép đẳng cự của nửa mặt phẳng $\mathbb{H}^2$ với mêtric $(dx^2 + dy^2)/y^2$. Thương $C_\lambda$ là một mặt theo @prop:rmet-covering-metric, và nó đầy đủ theo @cor:hori-covering-complete. Trong các tọa độ $z = e^{s + i\varphi}$ với $s \in \mathbb{R}$ và $0 < \varphi < \pi$, mêtric là
$$ \frac{ds^2 + d\varphi^2}{\sin^2\varphi} , $$ {#eq:hori-cylinder}
và ta được $C_\lambda$ khi đồng nhất $s$ với $s + \log\lambda$. Vậy nó vi phôi với $S^1 \times \mathbb{R}$. Mục 6.7 tìm đường trắc địa đóng của nó.
:::

Nếu $N$ đơn liên và $M$ liên thông, thì một ánh xạ phủ $M \to N$ là một phép đồng phôi (@cor:covr-simply-connected-lift). Trong trường hợp này, $F$ trong @thm:hori-covering là một phép đẳng cự. Chương 8 dùng điều này cho ánh xạ mũ của một đa tạp có độ cong $K \le 0$, và Chương 10 dùng nó cho các đa tạp đầy đủ có độ cong hằng.

::: check chk:hori-coverings
1. Vì sao chứng minh dùng @thm:hori-hopf-rinow ở dạng chỉ cần một điểm?
2. Cho $M$ có hai thành phần. Ánh xạ $F$ trong định lý có thể có số lá khác nhau trên hai thành phần này không?
3. Định lý có đúng không nếu $N$ đầy đủ còn $M$ thì không?
:::
