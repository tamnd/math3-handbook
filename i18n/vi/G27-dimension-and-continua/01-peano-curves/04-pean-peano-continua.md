---
title: "Continuum Peano và cung"
source: content/G27-dimension-and-continua/01-peano-curves/04-pean-peano-continua.md
source_hash: "38975b42"
translator: agent
reviewed_by: ""
---

Những không gian nào là ảnh liên tục của $I$? Mục này tìm các điều kiện cần và chứng minh công cụ chính cho chiều ngược lại: trong một không gian như vậy, hai điểm bất kỳ được nối bởi một cung.

::: definition def:pean-peano-continuum (Continuum Peano) {lean="none: Mathlib has no name for it; the tie waits for Math3/G27/Ch01Peano.lean"}
Một **continuum Peano** là một continuum liên thông địa phương, tức là một không gian mêtric khác rỗng, compact, liên thông và liên thông địa phương.
:::

::: definition def:pean-arc (Cung tôpô) {lean="none: Mathlib has no name for it; the tie waits for Math3/G27/Ch01Peano.lean"}
Một **cung tôpô** là một không gian $A$ đồng phôi với $I$. Nếu $h \colon I \to A$ là một phép đồng phôi, thì $h(0)$ và $h(1)$ là các điểm đầu mút của $A$. Một không gian $X$ là **liên thông cung** khi hai điểm phân biệt bất kỳ của $X$ là các điểm đầu mút của một cung tôpô trong $X$.
:::

Các điểm đầu mút không phụ thuộc vào $h$: chúng là các điểm $p$ của $A$ sao cho $A \setminus \{ p \}$ liên thông. Một cung tôpô là một đường đi có ánh xạ là đơn ánh, nên một không gian liên thông cung thì liên thông đường. Chiều ngược lại sai: đường thẳng có hai gốc (đường thẳng thực với điểm $0$ được nhân đôi) liên thông đường nhưng không liên thông cung, và nó không Hausdorff. Ta chỉ ra rằng chiều ngược lại đúng trong các continuum Peano.

## Ảnh của các không gian mêtric compact

::: proposition prop:pean-hausdorff-image (Ảnh Hausdorff của các compactum) {lean="none: this library has not stated it yet"}
Cho $X$ là một không gian mêtric compact, $Y$ là một không gian Hausdorff, và $f \colon X \to Y$ là một toàn ánh liên tục.

1. Không gian $Y$ mêtric hóa được.
2. Nếu $X$ liên thông địa phương, thì $Y$ cũng vậy.

Đặc biệt, một không gian Hausdorff là ảnh liên tục của $I$ thì là một continuum Peano.
:::

::: proof
Ánh xạ $f$ đóng theo @thm:tcpt-homeomorphism, nên nó là một ánh xạ thương theo @prop:spq-closed-surjection.

*Phần 1.* Không gian mêtric compact $X$ có một cơ sở đếm được $\mathcal{B}$. Với mỗi hợp hữu hạn $W$ của các phần tử của $\mathcal{B}$, tập $f(X \setminus W)$ compact, nên nó đóng trong $Y$, và $O_W = Y \setminus f(X \setminus W)$ mở. Các tập này đếm được và tạo thành một cơ sở của $Y$. Cho $y \in O$ với $O$ mở. Tập compact $f^{-1}(y)$ nằm trong tập mở $f^{-1}(O)$, nên có hữu hạn phần tử của $\mathcal{B}$ nằm trong $f^{-1}(O)$ phủ nó. Cho $W$ là hợp của chúng. Không điểm nào của $X \setminus W$ được ánh xạ tới $y$, nên $y \in O_W$. Một điểm $z \notin O$ có một tạo ảnh, và mọi tạo ảnh của nó nằm ngoài $f^{-1}(O) \supseteq W$, nên $z \notin O_W$. Do đó $y \in O_W \subseteq O$. Không gian $Y$ compact và Hausdorff, nên nó chuẩn tắc theo @thm:sax-compact-normal, do đó chính quy. Theo @thm:metz-urysohn, nó mêtric hóa được.

*Phần 2.* Cho $U$ mở trong $Y$ và cho $E$ là một thành phần của $U$. Nếu $x \in f^{-1}(E)$ và $D$ là thành phần của $f^{-1}(U)$ chứa $x$, thì $f(D)$ liên thông, nằm trong $U$ và giao $E$, nên $f(D) \subseteq E$. Vậy $f^{-1}(E)$ là một hợp các thành phần của tập mở $f^{-1}(U)$, và các thành phần này mở theo @thm:tcon-open-path-connected. Vậy $f^{-1}(E)$ mở, $E$ mở vì $f$ là một ánh xạ thương, và $Y$ liên thông địa phương theo @thm:tcon-open-path-connected.

Đoạn $I$ là một continuum liên thông địa phương, nên khẳng định cuối suy ra.
:::

Vậy đường cong sin của nhà tôpô ở @prop:mcon-sine-curve không phải là một ảnh của $I$: nó không liên thông địa phương tại các điểm của $J$.

## Các đường đi nhỏ

::: lemma lem:pean-small-paths (Các đường đi nhỏ trong một continuum Peano) {lean="none: this library has not stated it yet"}
Cho $X$ là một continuum Peano và $\varepsilon > 0$. Có $\delta > 0$ sao cho hai điểm bất kỳ của $X$ cách nhau ít hơn $\delta$ được nối bởi một đường đi có đường kính nhỏ hơn $\varepsilon$.
:::

::: proof
*Bước 1.* Với mỗi $\eta > 0$, có $\lambda > 0$ sao cho hai điểm cách nhau ít hơn $\lambda$ nằm trong một tập liên thông có đường kính nhỏ hơn $\eta$. Thật vậy, theo tính liên thông địa phương, mỗi $x$ có một tập mở liên thông $V_x \ni x$ nằm trong quả cầu $B(x, \eta / 3)$. Cho $\lambda$ là một số Lebesgue của phủ $\{ V_x \}$ (@thm:cpt-lebesgue-number). Một cặp điểm cách nhau ít hơn $\lambda$ nằm trong một tập $V_x$.

*Bước 2.* Đặt $\eta_k = \varepsilon \, 2^{-k-3}$, và lấy $\lambda_k$ cho $\eta_k$ như ở bước 1, với $\lambda_k \le \eta_k$. Đặt $\delta = \lambda_0$, và cho $d(x, y) < \delta$. Ta dựng các tập hữu hạn $\{ 0, 1 \} = T_0 \subseteq T_1 \subseteq \dots$ các thời điểm cùng các giá trị $f(t)$ với $t \in T_k$, với $f(0) = x$ và $f(1) = y$, sao cho hai thời điểm liên tiếp $t < t'$ của $T_k$ có $d(f(t), f(t')) < \lambda_k$. Cho trước $T_k$, lấy hai thời điểm liên tiếp $t < t'$. Theo bước 1, $f(t)$ và $f(t')$ nằm trong một tập liên thông $A$ có đường kính nhỏ hơn $\eta_k$. Theo @prop:mcon-epsilon-chain, một $\lambda_{k+1}$-xích $p_0 = f(t), p_1, \dots, p_m = f(t')$ trong $A$ nối chúng. Ta lặp lại một điểm nếu cần, để có $m \ge 2$. Ta thêm các thời điểm $t + j (t' - t) / m$ với các giá trị $p_j$. @fig:pean-chains vẽ hai giai đoạn.

*Bước 3.* Mỗi giai đoạn cắt mọi khoảng thành ít nhất hai phần bằng nhau, nên hợp $T$ của các $T_k$ trù mật trong $I$. Một giá trị mới bên trong $[t, t']$ nằm trong $A$, cách $f(t)$ ít hơn $\eta_k$. Lặp lại điều này ở các giai đoạn sau, ta thấy mỗi $s \in T \cap [t, t']$ có $d(f(s), f(t)) < \eta_k + \eta_{k+1} + \dots = 2 \eta_k$. Cho $g_k$ là khoảng cách ngắn nhất giữa hai thời điểm của $T_k$. Hai thời điểm $s, s' \in T$ với $\lvert s - s' \rvert < g_k$ nằm trong cùng một khoảng của $T_k$ hoặc trong hai khoảng kề nhau, nên

$$ d(f(s), f(s')) < 2 \eta_k + \lambda_k + 2 \eta_k \le 5 \eta_k . $$

Vậy $f$ liên tục đều trên $T$. Vì $X$ đầy đủ, $f$ mở rộng được thành một ánh xạ $f \colon I \to X$ theo @thm:cmpl-extension. Mọi giá trị nằm cách $x$ không quá $2 \eta_0 = \varepsilon / 4$, nên đường đi $f$ có đường kính không quá $\varepsilon / 2$.
:::

::: figure fig:pean-chains {fig=g27-pean-chains width=0.9}
Ba giai đoạn đầu của chứng minh của @lem:pean-small-paths. Giai đoạn 0 nối $x$ với $y$. Giai đoạn 1 đặt một xích các điểm gần nhau giữa chúng, bên trong một tập liên thông có đường kính nhỏ (màu xám), và giai đoạn 2 làm như vậy giữa mỗi cặp điểm liên tiếp. Giới hạn của các đường gấp khúc là một đường đi.
:::

::: corollary cor:pean-locally-path-connected (Continuum Peano liên thông đường địa phương) {lean="none: this library has not stated it yet"}
Một continuum Peano liên thông đường địa phương, và mỗi tập con mở liên thông của nó liên thông đường.
:::

::: proof
Cho $N$ là một lân cận của $x$, với $B(x, r) \subseteq N$. Cho $V$ là tập các điểm được nối với $x$ bởi một đường đi trong $B(x, r)$. Tập này liên thông đường và chứa $x$. Cho $y \in V$, lấy $r' > 0$ với $B(y, r') \subseteq B(x, r)$, và lấy $\delta$ cho $r'$ theo @lem:pean-small-paths. Một điểm $z$ với $d(y, z) < \delta$ được nối với $y$ bởi một đường đi có đường kính nhỏ hơn $r'$, và đường đi này nằm trong $B(y, r')$. Vậy $z \in V$, và $V$ mở. Do đó không gian liên thông đường địa phương (@def:tcon-locally-path-connected), và khẳng định thứ hai là @thm:tcon-open-path-connected.
:::

## Từ đường đi đến cung

::: lemma lem:pean-arc-in-path (Cắt bỏ các vòng của một đường đi) {lean="none: this library has not stated it yet"}
Cho $X$ là một không gian mêtric và $f \colon I \to X$ là một đường đi. Có một ánh xạ $g \colon I \to X$ với $g(0) = f(0)$, $g(1) = f(1)$ và $g(I) \subseteq f(I)$, sao cho mỗi thớ khác rỗng $g^{-1}(z)$ là một đoạn đóng hoặc một điểm.
:::

::: proof
Cho $\mathcal{K}$ là họ các tập đóng $K \subseteq I$ với $0, 1 \in K$ sao cho $f(a) = f(b)$ với mỗi thành phần $(a, b)$ của $I \setminus K$. Ta gọi các thành phần này là các khe hở của $K$. Họ này chứa $I$, và ta sắp thứ tự nó theo quan hệ bao hàm.

Cho $\mathcal{C}$ là một xích trong $\mathcal{K}$ và $K^* = \bigcap \mathcal{C}$. Tập này đóng và chứa $0$ và $1$. Cho $(a, b)$ là một khe hở của $K^*$ và $a < a' < b' < b$. Các tập mở $I \setminus K$ với $K \in \mathcal{C}$ tạo thành một họ tăng phủ tập compact $[a', b']$, nên một trong số chúng chứa $[a', b']$. Khi đó $[a', b']$ nằm trong một khe hở $(\alpha, \beta)$ của tập $K$ này, và $a \le \alpha \le a'$, $b' \le \beta \le b$, vì $a, b \in K$. Vì $f(\alpha) = f(\beta)$, cho $a' \to a$ và $b' \to b$, ta được $f(a) = f(b)$. Vậy $K^* \in \mathcal{K}$. Ta dùng bổ đề Zorn ở đây: theo bổ đề này, $\mathcal{K}$ có một phần tử tối tiểu $K_0$.

Nếu $s < t$ nằm trong $K_0$ và $f(s) = f(t)$, thì $(s, t)$ không chứa điểm nào của $K_0$. Nếu không, $K_0 \setminus (s, t)$ sẽ là một phần tử nhỏ hơn của $\mathcal{K}$: khe hở mới của nó là $(s, t)$, và các khe hở khác là các khe hở của $K_0$.

Đặt $g = f$ trên $K_0$, và cho $g$ nhận giá trị hằng $f(a) = f(b)$ trên mỗi khe hở $(a, b)$ của $K_0$. Khi đó $g(I) = f(K_0)$. Để có tính liên tục tại $t$, chỉ cần mỗi dãy $t_n \to t$ có một dãy con với $g(t_n) \to g(t)$. Điều này rõ ràng nếu có vô hạn $t_n$ nằm trong $K_0$ hoặc trong cùng một khe hở. Nếu không, ta chuyển sang một dãy con có các $t_n$ nằm trong các khe hở phân biệt $(a_n, b_n)$. Độ dài của các khe hở này dần tới $0$, vì chúng rời nhau, nên $a_n \to t$ và $g(t_n) = f(a_n) \to f(t) = g(t)$, với $t \in K_0$.

Cho $z \in g(I)$. Tập $g^{-1}(z) \cap K_0$ đóng và khác rỗng, vì một giá trị trên một khe hở là giá trị tại các đầu mút của khe hở đó. Cho $s$ và $t$ là điểm nhỏ nhất và điểm lớn nhất của tập này. Nếu $s < t$, thì $(s, t)$ là một khe hở và $g = z$ trên $[s, t]$. Một khe hở mà trên đó $g = z$ có các đầu mút nằm trong $[s, t]$. Vậy $g^{-1}(z) = [s, t]$.
:::

::: lemma lem:pean-monotone-arc (Các ánh xạ có thớ là đoạn) {lean="none: this library has not stated it yet"}
Cho $X$ là một không gian mêtric và $g \colon I \to X$ là một ánh xạ có các thớ khác rỗng là các đoạn đóng hoặc các điểm, với $g(0) \ne g(1)$. Khi đó $g(I)$ là một cung tôpô có các điểm đầu mút $g(0)$ và $g(1)$.
:::

::: proof
Đặt $Y = g(I)$. Vì các thớ là các đoạn, nếu $u \le s \le s'$ và $g(u) = g(s')$, thì $g(s) = g(s')$. Cho $z_1, z_2, \dots$ là một dãy trù mật trong $Y \setminus \{ g(0) \}$. Tập này khác rỗng và khả li, vì nó là một không gian con của không gian mêtric compact $Y$. Với $z \in Y$ và $s \in I$, đặt $l_z(s) = \min \{ d(g(u), z) : 0 \le u \le s \}$, và đặt

$$ \psi(s) = \sum_{k \ge 1} 2^{-k} \Big( 1 - \frac{l_{z_k}(s)}{l_{z_k}(0)} \Big) . $$

Mỗi $l_z$ liên tục và không tăng, nên $\psi$ liên tục và không giảm, với $\psi(0) = 0$. Cho $s < s'$. Nếu $g(s) = g(s')$, thì $g$ là hằng trên $[s, s']$, nên $g([0, s']) = g([0, s])$ và $\psi(s') = \psi(s)$. Nếu $g(s) \ne g(s')$, thì $x = g(s')$ không nằm trong $g([0, s])$, theo nhận xét đầu tiên. Cho $r > 0$ là khoảng cách từ $x$ đến tập compact này, và lấy $z_k$ với $d(z_k, x) < r / 2$. Khi đó $l_{z_k}(s') < r / 2 < l_{z_k}(s)$, nên $\psi(s') > \psi(s)$.

Vậy $\psi(s) = \psi(s')$ khi và chỉ khi $g(s) = g(s')$. Đặt $\varphi = \psi / \psi(1)$. Theo định lý giá trị trung gian, $\varphi$ ánh xạ $I$ lên $I$. Định nghĩa $h \colon I \to Y$ bởi $h(\varphi(s)) = g(s)$. Theo điều vừa chỉ ra, $h$ được định nghĩa tốt và là song ánh. Ánh xạ $\varphi$ là một toàn ánh đóng, do đó là một ánh xạ thương theo @prop:spq-closed-surjection, và $h \circ \varphi = g$ liên tục, nên $h$ liên tục. Theo @thm:tcpt-homeomorphism, $h$ là một phép đồng phôi, với $h(0) = g(0)$ và $h(1) = g(1)$.
:::

::: theorem thm:pean-arcwise (Continuum Peano liên thông cung) {lean="none: this library has not stated it yet"}
Cho $X$ là một continuum Peano. Mọi tập con mở liên thông $U$ của $X$ đều liên thông cung. Đặc biệt, $X$ liên thông cung.
:::

::: proof
Cho $x \ne y$ trong $U$. Theo @cor:pean-locally-path-connected, một đường đi $f$ trong $U$ nối $x$ với $y$. Cho $g$ là ánh xạ của @lem:pean-arc-in-path ứng với $f$. Theo @lem:pean-monotone-arc, $g(I) \subseteq f(I) \subseteq U$ là một cung tôpô có các điểm đầu mút $x$ và $y$.
:::

Với dạng đều của định lý, ta kết hợp các bổ đề theo cùng cách đó.

::: lemma lem:pean-small-arcs (Các cung nhỏ trong một continuum Peano) {lean="none: this library has not stated it yet"}
Cho $X$ là một continuum Peano và $\varepsilon > 0$. Có $\delta > 0$ sao cho hai điểm phân biệt bất kỳ của $X$ cách nhau ít hơn $\delta$ là các điểm đầu mút của một cung tôpô có đường kính nhỏ hơn $\varepsilon$.
:::

::: proof
Lấy $\delta$ cho $\varepsilon$ như trong @lem:pean-small-paths. Cho $x \ne y$ với $d(x, y) < \delta$, và cho $f$ là một đường đi từ $x$ đến $y$ có đường kính nhỏ hơn $\varepsilon$. Cho $g$ là ánh xạ của @lem:pean-arc-in-path ứng với $f$. Theo @lem:pean-monotone-arc, $g(I)$ là một cung tôpô có các điểm đầu mút $x$ và $y$. Cung này nằm trong $f(I)$, nên đường kính của nó nhỏ hơn $\varepsilon$.
:::

Ta đi theo con đường của Dudák và Vejnar [@dudak2023, Section 5]: một tập đóng tối tiểu các thời điểm, rồi một ánh xạ có các thớ là đoạn, rồi một cung. Bài báo của họ dẫn một cuốn sách cho bước cuối. @lem:pean-monotone-arc cho một chứng minh trực tiếp. Định lý sai nếu không có tính liên thông địa phương, theo cả hai hướng. Đường cong sin của nhà tôpô thậm chí không liên thông đường, và @exr:pean-warsaw-circle cho một continuum liên thông cung nhưng không liên thông địa phương.

::: check chk:pean-peano-continua
1. Cho $f \colon I \to \mathbb{R}$ tuyến tính trên $[0, \tfrac13]$, $[\tfrac13, \tfrac23]$ và $[\tfrac23, 1]$, với $f(0) = 0$, $f(\tfrac13) = 1$, $f(\tfrac23) = \tfrac12$ và $f(1) = 2$. Tìm một $K_0$ tối tiểu như trong @lem:pean-arc-in-path, và tìm ánh xạ $g$. $K_0$ có duy nhất không?
2. Vì sao chứng minh của @lem:pean-monotone-arc cần $g(0) \ne g(1)$?
3. Đường tròn có liên thông cung không? Hợp của hai đường tròn giao nhau tại một điểm thì sao?
:::
