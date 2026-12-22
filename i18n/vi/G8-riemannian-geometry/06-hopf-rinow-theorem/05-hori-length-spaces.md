---
title: "Không gian độ dài"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/05-hori-length-spaces.md
source_hash: "2f89df70"
translator: agent
reviewed_by: ""
---

Bước từ (c) đến (b) trong @thm:hori-hopf-rinow chỉ nói về khoảng cách và tập compact. Trong mục này, $(X, d)$ là một không gian mêtric, và một đường cong là một ánh xạ liên tục $c \colon [a, b] \to X$.

::: definition def:hori-length-space (Không gian độ dài)
Độ dài của một đường cong $c \colon [a, b] \to X$ là
$$ L(c) = \sup \sum_{i = 1}^{m} d(c(t_{i-1}), c(t_i)) \in [0, \infty] , $$ {#eq:hori-length}
lấy theo mọi phân hoạch $a = t_0 \le t_1 \le \dots \le t_m = b$. Một **không gian độ dài** là một không gian mêtric $X$ sao cho với mọi $x, y \in X$, khoảng cách $d(x, y)$ là infimum của độ dài các đường cong từ $x$ đến $y$.
:::

Trong mỗi không gian mêtric ta có $L(c) \ge d(c(a), c(b))$, nhờ phân hoạch chỉ có một bước. Đường tròn trong $\mathbb{R}^2$ với khoảng cách của $\mathbb{R}^2$ không phải là một không gian độ dài. Hai điểm đối tâm có khoảng cách $2$, nhưng các đường cong giữa chúng có độ dài ít nhất là $\pi$. Mặt của một hình lập phương, với khoảng cách là infimum của các độ dài, là một không gian độ dài.

Một đa tạp Riemann liên thông $M$ là một không gian độ dài, và với một đường cong trơn từng khúc, độ dài mới bằng độ dài cũ. Thật vậy, gọi $\ell(t)$ là độ dài mới của $c$ trên $[a, t]$. Với $h > 0$, ta có $d(c(t), c(t + h)) \le \ell(t + h) - \ell(t) \le \int_t^{t + h} |c'|$. Chia cho $h$ và cho $h \to 0$. Cả hai vế ngoài cùng tiến đến $|c'(t)|$, theo @exr:rgeo-distance. Vậy $\ell' = |c'|$, trừ tại hữu hạn chỗ gãy.

::: lemma lem:hori-semicontinuous (Độ dài khi qua giới hạn)
Cho các đường cong $c_k \colon [a, b] \to X$ hội tụ đến đường cong $c$ tại mỗi điểm của $[a, b]$. Khi đó $L(c) \le \liminf_k L(c_k)$.
:::

::: proof
Với một phân hoạch, tổng trong @eq:hori-length ứng với $c$ là giới hạn của các tổng ứng với $c_k$, nên nó không quá $\liminf_k L(c_k)$. Lấy supremum theo mọi phân hoạch.
:::

Độ dài có thể giảm khi qua giới hạn. Các đường răng cưa với $k$ răng có hệ số góc $\pm 1$ trên $[0, 1]$ có độ dài $\sqrt{2}$, và chúng hội tụ đến một đoạn thẳng có độ dài $1$.

::: theorem thm:hori-cohn-vossen (Cohn-Vossen)
Cho $X$ là một không gian độ dài, đầy đủ với tư cách là không gian mêtric và compact địa phương.

1. Mỗi tập con đóng và bị chặn của $X$ là compact.
2. Với mọi $x, y \in X$ có một đường cong $c \colon [0, 1] \to X$ từ $x$ đến $y$ với $d(c(s), c(t)) = |s - t| \, d(x, y)$ với mọi $s, t$. Nói riêng, $L(c) = d(x, y)$.
:::

::: proof
Ta dùng nhiều lần bước sau đây. (*) Cho $d(p, x) > r > 0$ và $\eta > 0$. Khi đó có một $y$ với $d(p, y) = r$ và $d(y, x) < d(p, x) - r + \eta$. Để thấy điều này, lấy một đường cong từ $p$ đến $x$ có độ dài nhỏ hơn $d(p, x) + \eta$. Khoảng cách đến $p$ nhận giá trị $r$ trên đường cong này tại một điểm $y$ nào đó. Phần trước $y$ có độ dài ít nhất là $r$, nên phần còn lại ngắn hơn $d(p, x) - r + \eta$.

*Phần 1.* Cố định $p \in X$. Chỉ cần chứng minh rằng mọi $\bar{B}_r(p)$ đều compact. Gọi $R$ là supremum của các $r > 0$ mà điều này đúng. Vì $X$ compact địa phương nên $R > 0$. Giả sử $R < \infty$.

*Hình cầu bán kính $R$ là compact.* Nó là một tập con đóng của một không gian đầy đủ, nên nó đầy đủ. Ta chứng minh rằng với mỗi $\varepsilon$ với $0 < \varepsilon < R$, nó được phủ bởi hữu hạn hình cầu bán kính $2\varepsilon$. Hình cầu $\bar{B}_{R - \varepsilon/2}(p)$ compact. Vậy nó có hữu hạn điểm $y_1, \dots, y_m$ sao cho mỗi điểm của nó cách một trong các điểm này một khoảng nhỏ hơn $\varepsilon$. Cho $x \in \bar{B}_R(p)$. Theo (*) với $r = R - \frac{\varepsilon}{2}$ và $\eta = \frac{\varepsilon}{2}$, có một điểm $y$ của hình cầu nhỏ hơn với $d(y, x) < \varepsilon$, hoặc chính $x$ nằm trong hình cầu nhỏ hơn. Vậy $d(x, y_i) < 2\varepsilon$ với một $i$ nào đó. Một không gian mêtric đầy đủ có các phủ hữu hạn như vậy với mỗi $\varepsilon$ thì compact.

*Một hình cầu lớn hơn là compact.* Mỗi điểm của $\bar{B}_R(p)$ có một lân cận compact. Hữu hạn phần trong của các lân cận này phủ $\bar{B}_R(p)$. Gọi $V$ là hợp của các phần trong đó. Nó mở, và nó nằm trong một tập compact $U$. Khoảng cách từ các điểm của tập compact $\bar{B}_R(p)$ đến $X \setminus V$ có một cận dưới dương $2\eta$. (Lấy $\eta = 1$ nếu $V = X$.) Cho $d(p, x) \le R + \eta$. Theo (*) với $r = R$, có một điểm $y \in \bar{B}_R(p)$ với $d(y, x) < 2\eta$, nên $x \in V$. Vậy $\bar{B}_{R + \eta}(p)$ là một tập con đóng của $U$, nên nó compact. Điều này mâu thuẫn với cách chọn $R$.

*Phần 2.* Cho $x \ne y$ và $\ell = d(x, y)$. Trước hết, ta tìm một *trung điểm*, tức là một điểm $z$ với $d(x, z) = d(z, y) = \frac{\ell}{2}$. Theo (*) với $p = x$, có các điểm $z_k$ với $d(x, z_k) = \frac{\ell}{2}$ và $d(z_k, y) < \frac{\ell}{2} + \frac1k$. Theo phần 1, một dãy con có một giới hạn $z$. Khi đó $d(x, z) = \frac{\ell}{2}$ và $d(z, y) \le \frac{\ell}{2}$, và bất đẳng thức tam giác cho dấu bằng.

Bây giờ đặt $c(0) = x$, $c(1) = y$, lấy $c(\frac12)$ là một trung điểm của $x$ và $y$. Tiếp tục với $c(\frac14)$ và $c(\frac34)$ ở giữa các điểm kề với chúng, và cứ như vậy (@fig:hori-length-space). Cách này định nghĩa $c$ trên tập $D$ gồm mọi số $j/2^n$ trong $[0, 1]$. Hai điểm kề nhau ở mức $n$ có khoảng cách $\ell/2^n$. Vậy $d(c(s), c(t)) \le |s - t| \, \ell$ với $s, t \in D$. Nếu dấu bằng không xảy ra với một cặp $s < t$ nào đó, thì $d(x, y)$ sẽ nhỏ hơn $s\ell + (t - s)\ell + (1 - t)\ell = \ell$. Vậy dấu bằng xảy ra. Vì $X$ đầy đủ và $D$ trù mật trong $[0, 1]$, ánh xạ $c$ mở rộng được thành một ánh xạ liên tục trên $[0, 1]$ với cùng đẳng thức đó. Mỗi tổng trong @eq:hori-length bằng $\ell$, nên $L(c) = \ell$.
:::

::: figure fig:hori-length-space {fig=g8-hori-length-space width=1.0}
Các trung điểm dựng một đường đi ngắn nhất trên mặt của một hình lập phương cạnh $1$, từ tâm $x$ của một mặt đến một đỉnh $y$ của mặt đối diện. Khoảng cách là $\frac{\sqrt{10}}{2} = 1.581$. (a) Một trung điểm. (b) Ba điểm. (c) Bảy điểm và đường đi giới hạn.
:::

Không thể bỏ tính compact địa phương, cũng không thể bỏ tính đầy đủ. Mặt phẳng bỏ đi một điểm là compact địa phương và không đầy đủ. Trong một không gian Hilbert vô hạn chiều, vốn là một không gian độ dài đầy đủ, các hình cầu đóng không compact.

Với một đa tạp Riemann, định lý này lại cho bước từ (c) đến (b) và các đường cong ngắn nhất. Nó không chứa (a) và (d), vốn nói về các đường trắc địa xác định với mọi thời gian. Với các không gian độ dài compact địa phương, cũng có một dạng với một điều kiện trên các đường cong ngắn nhất từ một điểm [@bishop2013, Section 8].

Trên một đa tạp, các đường cong bảo toàn khoảng cách theo nghĩa này là đường trắc địa, mặc dù ta không giả thiết là có đạo hàm.

::: lemma lem:hori-metric-geodesic (Đường cong bảo toàn khoảng cách)
Cho $M$ là một đa tạp Riemann liên thông, $I$ là một khoảng và $\sigma \ge 0$. Cho $c \colon I \to M$ là một ánh xạ sao cho mỗi $t_0 \in I$ có một lân cận trong $I$ với $d(c(s), c(t)) = \sigma |s - t|$ với mọi $s, t$ trong đó. Khi đó $c$ là một đường trắc địa có tốc độ $\sigma$.
:::

::: proof
Với $\sigma = 0$, ánh xạ $c$ là hằng. Cho $\sigma > 0$ và $t_0 \in I$, và lấy $W \ni c(t_0)$ và $\varepsilon$ từ @lem:rgeo-uniformly-normal. Cho $s < u$ gần $t_0$, với $c([s, u]) \subset W$. Gọi $\gamma \colon [s, u] \to M$ là đường trắc địa ngắn nhất từ $c(s)$ đến $c(u)$. Theo @thm:rgeo-locally-shortest, nó là đường cong ngắn nhất duy nhất giữa hai điểm này trong số các đường cong trơn từng khúc có tốc độ không đổi. Với $s < t < u$, ghép các đường trắc địa ngắn nhất từ $c(s)$ đến $c(t)$ và từ $c(t)$ đến $c(u)$. Tổng độ dài là $\sigma(t - s) + \sigma(u - t) = d(c(s), c(u))$. Vậy đường cong này là $\gamma$, sai khác tham số, và $c(t)$ là điểm của $\gamma$ ở khoảng cách $\sigma(t - s)$ đến $c(s)$. Do đó $c(t) = \gamma(t)$. Điều này đúng với mọi $t \in [s, u]$, và $[s, u]$ có thể là một khoảng nhỏ bất kỳ quanh $t_0$ trong $I$.
:::

::: check chk:hori-length-spaces
1. Không gian $\mathbb{R}^2$ với khoảng cách $|x_1 - y_1| + |x_2 - y_2|$ có phải là một không gian độ dài không? Đường cong ngắn nhất giữa hai điểm có duy nhất không?
2. Tập $\mathbb{Q}$ với khoảng cách thông thường có phải là một không gian độ dài không?
3. Chứng minh của phần 1 dùng ở đâu việc $X$ đầy đủ?
:::
