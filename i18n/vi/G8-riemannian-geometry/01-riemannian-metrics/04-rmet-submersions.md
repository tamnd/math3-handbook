---
title: "Phép ngập Riemann"
source: content/G8-riemannian-geometry/01-riemannian-metrics/04-rmet-submersions.md
source_hash: "d055356d"
translator: agent
reviewed_by: ""
---

Hãy quay $\mathbb{R}^3$ quanh trục $z$, và biến mỗi đường tròn thành một điểm. Các điểm ở ngoài trục được biến vào nửa mặt phẳng gồm các cặp $(r, z)$ với $r > 0$. Mêtric phẳng $dr^2 + r^2 d\theta^2 + dz^2$ mất hạng tử chứa $d\theta$, và còn lại $dr^2 + dz^2$.

Cho $\pi \colon M \to N$ là một phép ngập giữa các đa tạp, và cho $M$ có một mêtric. Thớ qua $p$ là một đa tạp con với không gian tiếp xúc $V_p = \ker d\pi_p$, gọi là không gian thẳng đứng. Không gian ngang là $H_p = V_p^\perp$. Vậy $T_pM = V_p \oplus H_p$, và $d\pi_p$ ánh xạ đẳng cấu $H_p$ lên $T_{\pi(p)}N$.

::: definition def:rmet-submersion (Phép ngập Riemann)
Cho $(M, g)$ và $(N, h)$ là các đa tạp Riemann. Một phép ngập $\pi \colon M \to N$ là một **phép ngập Riemann** nếu với mỗi $p \in M$
$$ \langle d\pi_p v, d\pi_p w \rangle_h = \langle v, w \rangle_g \qquad \text{với mọi } v, w \in H_p . $$ {#eq:rmet-submersion}
Với $w \in T_qN$ và $p \in \pi^{-1}(q)$, **nâng ngang của một vectơ** $w$ lên $p$ là vectơ $\bar{w} \in H_p$ với $d\pi_p \bar{w} = w$.
:::

@fig:rmet-submersion cho thấy ví dụ đầu tiên. Phép chiếu $B \times F \to B$ là một phép ngập Riemann với mỗi tích cong $B \times_f F$, vì không gian ngang là $T_bB$.

::: figure fig:rmet-submersion {fig=g8-rmet-submersion width=0.95}
Phép ngập Riemann $(x, y, z) \mapsto (r, z)$. (a) Một thớ, tức là một đường tròn quanh trục, và các mặt phẳng ngang tại hai điểm của nó. Trong mỗi mặt phẳng có nâng ngang của vectơ $w$. (b) Ảnh của thớ là một điểm $q$, vẽ cùng với $w$ và đường tròn bán kính $|w|$ của nó.
:::

## Phép nâng và khoảng cách

Một trường vectơ trơn $X$ trên $N$ có nâng ngang $\bar{X}$, với $\bar{X}(p)$ là nâng ngang của $X(\pi(p))$. Trường này trơn. Để thấy điều đó, hãy dùng một bản đồ trong đó $\pi$ là $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^n)$ (@cor:sie-local-forms). Trường có các thành phần $X^1, \dots, X^n, 0, \dots, 0$ trơn và được biến thành $X$. Áp dụng @prop:rmet-frames cho $\partial_{n+1}, \dots, \partial_m, \partial_1, \dots, \partial_n$. Khi đó $m - n$ trường đầu tiên của khung sinh ra $V$. Hãy lấy trường ban đầu trừ đi phần của nó dọc theo các trường này.

Gọi $v = v^V + v^H$ là các phần của $v \in T_pM$ trong $V_p$ và $H_p$. Khi đó $|d\pi_p v| = |v^H| \le |v|$. Vậy $\pi$ không làm đường cong nào dài ra, và $d(\pi(p), \pi(q)) \le d(p, q)$. Một đường cong $\gamma$ và ảnh của nó có cùng độ dài khi và chỉ khi vận tốc của $\gamma$ là ngang tại mỗi thời điểm.

## Một mêtric trên đáy

Bây giờ chỉ $M$ có mêtric. Một mêtric trên $N$ chỉ biến $\pi$ thành một phép ngập Riemann nếu các nâng của $w$ lên mọi điểm trên thớ của nó có cùng độ dài. Một nhóm di chuyển dọc theo các thớ bảo đảm điều này.

::: theorem thm:rmet-quotient-metric (Mêtric trên đáy)
Cho $\pi \colon M \to N$ là một phép ngập toàn ánh giữa các đa tạp trơn, liên thông hay không, và cho $M$ có một mêtric Riemann $g$. Cho $G$ là một nhóm các phép đẳng cự của $(M, g)$, biến mỗi thớ của $\pi$ thành chính nó và tác động bắc cầu trên mỗi thớ. Khi đó $N$ có đúng một mêtric Riemann $h$ mà với nó $\pi$ là một phép ngập Riemann.
:::

::: proof
Với $q \in N$ và $w_1, w_2 \in T_qN$, phương trình @eq:rmet-submersion buộc
$$ h_q(w_1, w_2) = \langle \bar{w}_1, \bar{w}_2 \rangle_g , $$ {#eq:rmet-quotient-metric}
trong đó các nâng được lấy tại một điểm $p$ bất kỳ của thớ trên $q$, và thớ này khác rỗng. Vậy $h$ là duy nhất. Ta định nghĩa $h$ bằng @eq:rmet-quotient-metric và chứng minh rằng kết quả không phụ thuộc vào cách chọn $p$.

Cho $p, p' \in \pi^{-1}(q)$. Có $\varphi \in G$ với $\varphi(p) = p'$. Vì $\varphi$ biến mỗi thớ thành chính nó nên $\pi \circ \varphi = \pi$, và do đó $d\pi_{p'} \circ d\varphi_p = d\pi_p$. Vậy $d\varphi_p$ biến $V_p$ vào $V_{p'}$, và lên cả không gian đó, vì hai số chiều bằng nhau. Nó là một phép đẳng cự của các không gian có tích trong, nên nó biến $H_p = V_p^\perp$ lên $H_{p'}$. Nếu $\bar{w}$ là nâng ngang của $w$ lên $p$, thì $d\varphi_p \bar{w}$ là ngang và được biến thành $w$. Vậy nó là nâng ngang của $w$ lên $p'$. Vì $d\varphi_p$ bảo toàn tích trong nên các nâng lên $p$ và lên $p'$ cho cùng một số trong @eq:rmet-quotient-metric.

Dạng $h_q$ song tuyến tính, đối xứng và xác định dương, vì $w \mapsto \bar{w}$ tuyến tính và đơn ánh. Còn phải chứng minh rằng $h$ trơn. Cho $X, Y$ là các trường trơn trên một tập mở của $N$, và cho $\sigma \colon U \to M$ là một lát cắt địa phương trơn của $\pi$ trong tập này. Các tập $U$ như vậy phủ $N$ (@thm:sie-submersion-sections). Trên $U$ ta có $h(X, Y) = \langle \bar{X}, \bar{Y} \rangle_g \circ \sigma$. Các nâng $\bar{X}, \bar{Y}$ trơn, nên $h(X, Y)$ trơn.
:::

Chứng minh này không dùng tôpô nào trên $G$, và tác động không cần tự do. Chương 11 áp dụng định lý này cho $\pi \colon G \to G/K$ với một nhóm compact $K$ tác động bằng các phép tịnh tiến phải. Các quỹ đạo của nó là các thớ $gK$, nên chỉ cần các phép tịnh tiến này là các phép đẳng cự của $G$.

## Mêtric Fubini-Study

Viết $\langle z, w \rangle = \sum_j \bar{z}_j w_j$ cho tích trong phức của $\mathbb{C}^{n+1}$. Phần thực của nó là tích vô hướng của $\mathbb{R}^{2n+2}$. Ánh xạ $\pi \colon S^{2n+1} \to \mathbb{C}P^n$, $\pi(z) = [z]$, là một phép ngập toàn ánh có các thớ là các đường tròn $\{ \lambda z : |\lambda| = 1 \}$ (@exr:sie-hopf-cpn). Các ánh xạ $z \mapsto \lambda z$ với $|\lambda| = 1$ là các phép đẳng cự của mặt cầu, nên chúng thỏa mãn giả thiết của @thm:rmet-quotient-metric.

::: definition def:rmet-fubini-study (Mêtric Fubini-Study)
**Mêtric Fubini-Study** trên $\mathbb{C}P^n$ là mêtric làm cho $\pi \colon S^{2n+1} \to \mathbb{C}P^n$ trở thành một phép ngập Riemann, trong đó $S^{2n+1}$ là mặt cầu đơn vị trong $\mathbb{C}^{n+1}$.
:::

Tại $z \in S^{2n+1}$, không gian thẳng đứng là $\mathbb{R} \, iz$, và không gian ngang là $\{ v \in \mathbb{C}^{n+1} : \langle z, v \rangle = 0 \}$. Cùng công thức đó định nghĩa $\pi$ với mọi $z \ne 0$ trong $\mathbb{C}^{n+1}$. Một vectơ $u$ tại $z$ được nhân với $\frac{1}{|z|}$ trên đường đến mặt cầu, và phần của nó dọc theo $\mathbb{C}z$ được biến thành $0$. Vậy ảnh của nó có độ dài
$$ |d\pi_z u|^2 = \frac{|u|^2 |z|^2 - |\langle z, u \rangle|^2}{|z|^4} . $$ {#eq:rmet-fubini-study}

::: example ex:rmet-fs-chart (Mêtric trong một bản đồ afin)
Trong bản đồ $w \mapsto [1 : w_1 : \dots : w_n]$, lấy $z = (1, w)$ và $u = (0, v)$ với $v \in \mathbb{C}^n$. Khi đó @eq:rmet-fubini-study cho
$$ |v|_{w}^2 = \frac{(1 + |w|^2) |v|^2 - |\langle w, v \rangle|^2}{(1 + |w|^2)^2} . $$ {#eq:rmet-fs-chart}
Với $n = 1$ ta có $|\langle w, v \rangle|^2 = |w|^2 |v|^2$, nên mêtric là $\frac{|dw|^2}{(1 + |w|^2)^2}$. Đây là $\frac14$ của mêtric tròn @eq:tlie-round-metric. Vậy $\mathbb{C}P^1$ đẳng cự với mặt cầu $S^2(\frac12)$ bán kính $\frac12$, và độ cong của nó là $4$.
:::

Theo @eq:sie-hopf-chart, ánh xạ Hopf $H \colon S^3 \to S^2$, $H(z_1, z_2) = (2z_1\bar{z}_2, |z_1|^2 - |z_2|^2)$, là $z_1/z_2$ trong bản đồ chiếu nổi. Vậy $\frac12 H$ là một phép ngập Riemann từ $S^3$ lên $S^2(\frac12)$. @fig:rmet-hopf cho thấy một số thớ và một đường cong ngang.

::: figure fig:rmet-hopf {fig=g8-rmet-hopf width=1.0}
Phép ngập Riemann $\frac12 H \colon S^3 \to S^2(\frac12)$. (a) Đường tròn vĩ độ $30$ độ trên đáy, với tám điểm. (b) Các thớ trên các điểm này, vẽ trong $\mathbb{R}^3$ bằng phép chiếu nổi. Đường tròn mảnh sẫm màu là thớ trên điểm sẫm màu. Đường cong đậm từ chấm này đến chấm kia là một nâng ngang của đường tròn. Nó cắt mỗi thớ theo góc vuông, và nó không khép kín.
:::

::: example ex:rmet-hopf-lift (Một nâng không khép kín)
Đặt $c = \frac{\sqrt3}{2}$, $s = \frac12$ và $z(t) = (c \, e^{i s^2 t}, s \, e^{-i c^2 t})$ với $0 \le t \le 2\pi$. Khi đó $H(z(t)) = (2cs \, e^{it}, \frac12)$ chạy một vòng quanh đường tròn vĩ độ $30$ độ. Vì $\langle z, z' \rangle = i(s^2c^2 - c^2s^2) = 0$ nên đường cong $z$ là một nâng ngang. Nhưng $z(2\pi) = i \, z(0)$, tức là điểm cuối đi thêm một phần tư vòng trên cùng một thớ. Chương 2 gọi một phép quay như vậy là holonomy.
:::

::: check chk:rmet-submersions
1. Cho $\pi \colon \mathbb{R}^2 \to \mathbb{R}$ là $\pi(x, y) = x + y$. Mêtric $c \, dt^2$ nào trên $\mathbb{R}$ làm cho $\pi$ trở thành một phép ngập Riemann?
2. Các thớ của $S^{2n+1} \to \mathbb{C}P^n$ có độ dài bằng bao nhiêu?
3. Phép chiếu $(x, y) \mapsto x$ từ nửa mặt phẳng với $\frac{dx^2 + dy^2}{y^2}$ đến $\mathbb{R}$ là một phép ngập. Có một mêtric trên $\mathbb{R}$ mà với nó phép chiếu này là một phép ngập Riemann không?
:::
