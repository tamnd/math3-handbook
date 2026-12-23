---
title: "Bổ đề Švarc-Milnor"
source: content/G17-geometric-group-theory/02-quasi-isometries/03-qiso-svarc-milnor.md
source_hash: "a633faba"
translator: agent
reviewed_by: ""
---

Nhóm $\mathbb{Z}^2$ di chuyển mặt phẳng bằng các phép tịnh tiến. Trong @ex:qiso-plane ta đã so sánh nó với mặt phẳng qua các ảnh của $(0, 0)$. Phép so sánh đó cũng dùng được cho mỗi nhóm tác động tốt lên một không gian. Trước hết ta nói rõ “tốt” nghĩa là gì.

::: definition def:qiso-proper-space (Không gian mêtric riêng)
Một **không gian mêtric riêng** là một không gian mêtric trong đó mỗi hình cầu đóng $B(x, r)$ đều compact.
:::

Các không gian $\mathbb{R}^n$ là riêng, và một đồ thị có mọi bậc hữu hạn và các cạnh có độ dài $1$ cũng vậy. Khoảng mở $(0, 1)$ không phải là không gian riêng, vì nó là một hình cầu đóng trong chính nó. Một không gian riêng thì đầy đủ, vì mỗi dãy Cauchy nằm trong một hình cầu.

::: definition def:qiso-geometric-action (Tác động hình học)
Một tác động của một nhóm $G$ lên một không gian mêtric $X$ là một **tác động hình học** nếu

1. mỗi $g \in G$ tác động như một phép đẳng cự;
2. với mỗi hình cầu $B$ chỉ có hữu hạn $g \in G$ với $gB \cap B \neq \emptyset$;
3. có một tập compact $K$ với $X = \bigcup_{g \in G} gK$.
:::

Tính chất 2 nói rằng tác động là riêng, và tính chất 3 nói rằng nó là cocompact. Nhóm con ổn định của một điểm là hữu hạn, nhưng không nhất thiết tầm thường. Một nhóm hữu hạn sinh tác động hình học lên đồ thị Cayley của nó. Một nhóm hữu hạn tác động hình học lên một điểm.

::: theorem thm:qiso-svarc-milnor (Bổ đề Švarc-Milnor)
Cho $X$ là một không gian mêtric trắc địa riêng, và cho nhóm $G$ tác động hình học lên $X$. Khi đó $G$ là hữu hạn sinh. Với mỗi $x_0 \in X$ và mỗi mêtric từ của $G$, ánh xạ $G \to X$, $g \mapsto g x_0$, là một tựa đẳng cự.
:::

Định lý này được gọi là **bổ đề Švarc-Milnor**. Chứng minh cắt một đường trắc địa thành các bước có độ dài $1$ và đặt một điểm của quỹ đạo bên cạnh mỗi chỗ cắt (@fig:qiso-lemma).

::: figure fig:qiso-lemma {fig=g17-qiso-lemma width=0.95}
Chứng minh cho $G = \mathbb{Z}^2$ trên mặt phẳng, với $x_0 = (0, 0)$ và $g = (6, 3)$. Hai điểm $p_i$ liên tiếp trên đoạn thẳng cách nhau $1$, trừ bước cuối. Bên cạnh mỗi $p_i$ là một điểm $g_i x_0$ cách nó không quá $D = \frac{\sqrt2}{2}$. Các mũi tên dài là các bước $s_i$.
:::

::: proof
Tập $K$ của tính chất 3 là compact, nên nó nằm trong một hình cầu $B(x_0, D)$. Khi đó mỗi điểm của $X$ cách quỹ đạo $G x_0$ không quá $D$. Đặt $S$ là tập gồm mọi $s \neq 1$ trong $G$ với $d(x_0, s x_0) \leq 2D + 1$. Với $s \in S$, hình cầu $B = B(x_0, 2D + 1)$ và ảnh $sB$ có điểm chung $s x_0$. Vậy $S$ là hữu hạn theo tính chất 2.

Cho $g \in G$ và đặt $d = d(x_0, g x_0)$. Nếu $d = 0$, thì $g \in S \cup \{ 1 \}$. Giả sử $d > 0$, và cho $n$ là số nguyên với $d \leq n < d + 1$. Trên một đường trắc địa từ $x_0$ đến $g x_0$ có các điểm $x_0 = p_0, p_1, \dots, p_n = g x_0$ với $d(p_{i-1}, p_i) \leq 1$. Chọn $g_i \in G$ với $d(p_i, g_i x_0) \leq D$, trong đó $g_0 = 1$ và $g_n = g$. Đặt $s_i = g_{i-1}^{-1} g_i$. Vì $g_{i-1}$ tác động như một phép đẳng cự, $d(x_0, s_i x_0) = d(g_{i-1} x_0, g_i x_0) \leq D + 1 + D$. Vậy $s_i \in S \cup \{ 1 \}$ và $g = s_1 s_2 \cdots s_n$. Do đó $S$ sinh ra $G$, và $|g|_S \leq d(x_0, g x_0) + 1$ trong cả hai trường hợp.

Theo chiều ngược lại, cho $g = s_1 \cdots s_m$ với $m = |g|_S$ và $s_i \in S \cup S^{-1}$. Các điểm $x_0, s_1 x_0, s_1 s_2 x_0, \dots$ có các bước dài không quá $2D + 1$, nên $d(x_0, g x_0) \leq (2D + 1) |g|_S$. Vậy
$$ |g^{-1}h|_S - 1 \leq d(g x_0, h x_0) \leq (2D + 1) \, |g^{-1}h|_S \qquad \text{với mọi } g, h \in G , $$ {#eq:qiso-orbit}
vì $d(g x_0, h x_0) = d(x_0, g^{-1}h x_0)$. Vậy ánh xạ quỹ đạo là một tựa đẳng cự với các hằng số $L = 2D + 1$ và $C = \max(1, D)$ đối với mêtric của $S$. Với một tập phần tử sinh hữu hạn khác, hãy dùng phần 1 của @prop:qiso-first.
:::

Hãy xem mỗi giả thiết được dùng ở đâu. Đường trắc địa cho các bước, nên tính hữu hạn sinh là một kết quả chứ không phải một giả thiết. Tính chất 2 làm cho $S$ hữu hạn, và tính chất 3 đặt quỹ đạo ở gần mỗi điểm. Ta không dùng việc $X$ là riêng, vì tính chất 2 của ta nói về các hình cầu.

::: example ex:qiso-hypotheses (Điều gì có thể sai)
Nhóm $\mathbb{Z}$ tác động lên mặt phẳng bởi $n \cdot (x, y) = (x + n, y)$. Các tính chất 1 và 2 đúng, nhưng không có tập compact nào gặp mọi quỹ đạo, và quỹ đạo của $(0, 0)$ không ở gần $(0, y)$ khi $y$ lớn. Nhóm $\mathbb{R}$ tác động lên đường thẳng bằng các phép tịnh tiến. Các tính chất 1 và 3 đúng, còn tính chất 2 thì không. Nhóm này không đếm được, nên nó không hữu hạn sinh.
:::

## Phủ phổ dụng của một không gian compact

Nhóm cơ bản tác động lên phủ phổ dụng, và ta cần một mêtric ở đó. Độ dài của một đường $c \colon [0, 1] \to Y$ trong một không gian mêtric là cận trên đúng của các tổng $\sum_i d(c(t_{i-1}), c(t_i))$ với $0 = t_0 < t_1 < \dots < t_n = 1$. Độ dài này có thể vô hạn.

::: corollary cor:qiso-universal-cover (Phủ phổ dụng của các không gian compact)
Cho $Y$ là một không gian trắc địa compact có một phủ phổ dụng $q \colon X \to Y$. Ta định nghĩa độ dài của một đường $c$ trong $X$ là độ dài của $q \circ c$, và cho $d(x, x')$ là cận dưới đúng của các độ dài của mọi đường từ $x$ đến $x'$. Khi đó

1. hàm $d$ là một mêtric cho tôpô của $X$, và $q$ là một phép đẳng cự trên mỗi hình cầu có một bán kính cố định;
2. không gian $X$ là một không gian trắc địa riêng;
3. nhóm các phép biến đổi phủ, đẳng cấu với $\pi_1(Y)$, tác động hình học lên $X$.

Vậy $\pi_1(Y)$ là hữu hạn sinh và tựa đẳng cự với $X$.
:::

::: proof
*Một thang độ dài.* Ta viết $B^\circ$ cho các hình cầu mở. Trong $Y$ chúng liên thông đường, vì chúng chứa một đường trắc địa từ tâm đến mỗi điểm. Vì $Y$ compact, có $\epsilon > 0$ sao cho mỗi hình cầu $B^\circ(y, \epsilon)$ được phủ đều. Với $x \in X$ và $y = q(x)$, có đúng một lát cắt $\sigma_x \colon B^\circ(y, \epsilon) \to X$ của $q$ với $\sigma_x(y) = x$, và ảnh của nó là một tập mở trong $X$.

Cho $c$ là một đường từ $x$ đến $x'$ có độ dài nhỏ hơn $\epsilon$. Khi đó $q \circ c$ nằm trong $B^\circ(y, \epsilon)$, nên $c = \sigma_x \circ q \circ c$ theo tính duy nhất của phép nâng các đường, và $x' = \sigma_x(q(x'))$. Theo chiều ngược lại, giả sử $d(y, y') < \epsilon$. Đường trắc địa từ $y$ đến $y'$ có một phép nâng là một đường từ $x$ đến $\sigma_x(y')$ có cùng độ dài. Vì các đường trong $Y$ không bao giờ ngắn hơn khoảng cách giữa hai đầu của chúng, ta được
$$ d(x, x') < \epsilon \implies x' = \sigma_x(q(x')) \text{ và } d(x, x') = d(q(x), q(x')) , $$ {#eq:qiso-sheet}
và $\sigma_x$ ánh xạ $B^\circ(y, r)$ lên $B^\circ(x, r)$ với $r \leq \epsilon$.

*1.* Tập các điểm có khoảng cách hữu hạn đến $x$ là tập mở và có phần bù mở, nhờ các hình cầu mà ta vừa tìm được. Vì $X$ liên thông, $d$ là hữu hạn. Nếu $d(x, x') = 0$, thì $x' = \sigma_x(q(x)) = x$ theo @eq:qiso-sheet. Các hình cầu $\sigma_x(B^\circ(y, r))$ là một cơ sở lân cận của $x$, nên $d$ cho tôpô của $X$. Hai điểm của $B^\circ(x, \frac{\epsilon}{2})$ cách nhau ít hơn $\epsilon$, nên $q$ bảo toàn khoảng cách đó.

*2.* Hình cầu $B(x, \frac{\epsilon}{2})$ là ảnh qua $\sigma_x$ của một hình cầu đóng trong $Y$, nên nó compact. Giả sử $B(x, R)$ là compact. Ta phủ nó bằng hữu hạn hình cầu $B(z_i, \frac{\epsilon}{8})$ với $z_i \in B(x, R)$. Cho $w$ là một điểm với $R < d(x, w) \leq R + \frac{\epsilon}{4}$. Lấy một đường từ $x$ đến $w$ có độ dài không quá $R + \frac{3\epsilon}{8}$, và trên đó một điểm $z$ với $d(x, z) = R$. Phần từ $z$ đến $w$ có độ dài không quá $\frac{3\epsilon}{8}$. Nếu $z \in B(z_i, \frac{\epsilon}{8})$, thì $w \in B(z_i, \frac{\epsilon}{2})$. Vậy $B(x, R + \frac{\epsilon}{4})$ là một tập con đóng của một hợp hữu hạn các tập compact, nên nó compact. Bằng quy nạp, mọi hình cầu đều compact.

Đặt $d = d(x, x')$. Với mỗi $n$, lấy một đường từ $x$ đến $x'$ có độ dài nhỏ hơn $d + \frac1n$, và trên đó một điểm $m_n$ với $d(x, m_n) = \frac{d}{2}$. Khi đó $d(m_n, x') \leq \frac{d}{2} + \frac1n$. Một dãy con hội tụ đến một điểm $m$ cách mỗi đầu một khoảng $\frac{d}{2}$. Lặp lại điều này với hai nửa, rồi cứ thế tiếp tục. Ta được các điểm $\gamma(t)$ cho mọi số hữu tỉ nhị phân $t \in [0, 1]$, với $d(\gamma(s), \gamma(t)) = |s - t| \, d$. Vì $X$ đầy đủ, $\gamma$ mở rộng được thành một đường trắc địa.

*3.* Các hình cầu mở của $Y$ liên thông đường, nên $Y$ liên thông đường địa phương. Nhóm $G$ các phép biến đổi phủ đẳng cấu với $\pi_1(Y)$ và bắc cầu trên mỗi thớ (@thm:covr-deck-group). Nó bảo toàn $q$, nên nó bảo toàn các độ dài và $d$. Cho $D$ là đường kính của $Y$ và $x_0 \in X$. Với $x \in X$, phép nâng từ $x$ của một đường trắc địa từ $q(x)$ đến $q(x_0)$ kết thúc tại một điểm $g x_0$ với $d(x, g x_0) \leq D$. Vậy hình cầu compact $B(x_0, D)$ gặp mỗi quỹ đạo. Cho $B = B(x, R)$ và giả sử $gB \cap B \neq \emptyset$. Khi đó $d(x, gx) \leq 2R$. Các $g$ khác nhau cho các điểm $gx$ khác nhau trong cùng một thớ, vì một phép biến đổi phủ có một điểm bất động là ánh xạ đồng nhất. Theo @eq:qiso-sheet, hai điểm khác nhau của một thớ cách nhau ít nhất $\epsilon$. Một hình cầu compact chỉ chứa hữu hạn điểm như vậy, nên tính chất 2 đúng. Phần còn lại là @thm:qiso-svarc-milnor.
:::

Một đa tạp Riemann liên thông compact, với khoảng cách của nó, là một không gian trắc địa compact; G8 chứng minh điều này. Vậy nhóm cơ bản của nó tựa đẳng cự với phủ phổ dụng của nó. Với mặt xuyến phẳng $\mathbb{R}^2/\mathbb{Z}^2$, đây là @ex:qiso-plane. Mục tiếp theo xét trực tiếp các mặt đóng định hướng được khác, không dùng hệ quả này.

::: check chk:qiso-svarc-milnor
1. Chứng minh của @thm:qiso-svarc-milnor cho $D$, $S$ và $L$ nào với $\mathbb{Z}$ trên $\mathbb{R}$ và $x_0 = 0$, khi $D$ nhỏ nhất?
2. Đường tròn có đường kính $\pi$ đối với độ dài cung. Hãy tìm $\epsilon$ lớn nhất dùng được trong chứng minh của @cor:qiso-universal-cover.
3. Nhóm cyclic vô hạn có tựa đẳng cự với phủ phổ dụng của một hình vành khăn compact, với mêtric độ dài của nó, không?
:::
