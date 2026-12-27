---
title: "Từ tính lồi địa phương đến tính lồi toàn cục"
source: content/G16-symplectic-geometry/07-convexity-toric/03-delz-local-global.md
source_hash: "2c048e4c"
translator: agent
reviewed_by: ""
---

Các nón địa phương mô tả các mảnh nhỏ của ảnh. Mục này ghép chúng với nhau. Lập luận không dùng hình học symplectic, nên ta phát biểu nó cho một ánh xạ bất kỳ có các nón địa phương.

::: definition def:delz-local-cones (Các nón địa phương) {lean="none: a hypothesis that only this chapter uses"}
Cho $M$ là một đa tạp và $f \colon M \to \mathbb{R}^k$ là một ánh xạ liên tục. Ta nói rằng $f$ *có các nón địa phương* nếu mỗi $x \in M$ có một nón lồi đóng $C_x \subseteq \mathbb{R}^k$ với tính chất sau. Mỗi lân cận của $x$ chứa một lân cận mở $U$ của $x$ sao cho $f$ là một ánh xạ mở từ $U$ đến $f(x) + C_x$, và mỗi thớ của $f$ trên $U$ là liên thông.
:::

Ta gọi một $U$ như vậy là một lân cận *tốt* của $x$. Theo @cor:delz-local-cone, một ánh xạ mômen của một xuyến có các nón địa phương. Nói riêng, $f(U)$ chứa mọi điểm của $f(x) + C_x$ ở gần $f(x)$.

Chỉ có các nón địa phương thì chưa đủ. Cho $R$ là một hình vành khăn trong mặt phẳng và $M = T^2 \times R$ với dạng $\sum_i dq_i \wedge da_i$. Xuyến tác động lên nhân tử thứ nhất với ánh xạ mômen $(q, a) \mapsto a$, có ảnh là hình vành khăn. Mỗi nón là cả mặt phẳng. Trong ví dụ tiếp theo, các thớ cũng không liên thông. Cho $R'$ là một dải quấn quanh gốc tọa độ hơn một vòng, và cho $M' = T^2 \times R'$ (@fig:delz-components). Các đa tạp này không compact.

::: figure fig:delz-components {fig=g16-delz-components width=0.95}
Ảnh của các ánh xạ mômen có các nón địa phương trên các đa tạp không compact. (a) Ảnh là một hình vành khăn. (b) Một dải quấn quanh gốc tọa độ và phủ một phần của mặt phẳng hai lần, và thớ phía trên điểm được đánh dấu gồm hai mặt xuyến.
:::

Từ đây cho $M$ compact và liên thông, và cho $f \colon M \to \mathbb{R}^k$ có các nón địa phương.

## Không gian các thành phần

Cho $Y$ là tập mọi thành phần liên thông của các thớ của $f$. Ánh xạ $\pi \colon M \to Y$ đưa một điểm đến thành phần của nó, và $\bar f \colon Y \to \mathbb{R}^k$ là giá trị của $f$. Ta cho $Y$ tôpô thương. Nếu định lý đúng, thì $\bar f$ đơn ánh, và $Y$ là ảnh.

::: lemma lem:delz-components (Các lân cận của một thành phần) {lean="none: used only for the theorem of this section"}
Cho $y$ là một thành phần của thớ phía trên $c$.

1. Thớ có hữu hạn thành phần, và mọi điểm của $y$ có cùng một nón $C_y$.
2. Mỗi tập mở $W \subseteq M$ chứa $y$ đều chứa một tập mở $O \supseteq y$, và có một $\varepsilon > 0$ sao cho $f(O) = \{ v \in c + C_y : \lvert v - c\rvert < \varepsilon \}$, và $O$ chứa đúng một thành phần của mỗi thớ phía trên $f(O)$ và không chứa điểm nào khác.
3. $Y$ là một không gian Hausdorff compact, và $\bar f$ là một phép đồng phôi từ $\pi(O)$, một lân cận mở của $y$, lên $f(O)$.
:::

::: proof
*Phần 1.* Mỗi điểm của thớ $f^{-1}(c)$ có một lân cận tốt, và lân cận này gặp thớ theo một tập liên thông. Vậy các thành phần là mở trong thớ. Thớ compact, do đó có hữu hạn thành phần. Cho $U$ là lân cận tốt của $x$, và cho $x' \in U$ với $f(x') = c$. Lấy một lân cận tốt $U' \subseteq U$ của $x'$. Khi đó $f(U')$ là một lân cận của $c$ trong $c + C_{x'}$. Nó cũng là một lân cận của $c$ trong $c + C_x$, vì $U'$ mở trong $U$. Vậy hai nón trùng nhau ở gần $0$, và chúng bằng nhau. Do đó $x \mapsto C_x$ là hằng địa phương trên $f^{-1}(c)$, và là hằng trên $y$.

*Phần 2.* Các thành phần khác của $f^{-1}(c)$ là compact. Thu nhỏ $W$ để $W \cap f^{-1}(c) = y$. Phủ $y$ bởi hữu hạn lân cận tốt $U_1, \dots, U_N \subseteq W$ của các điểm của $y$, và cho $G$ là hợp của chúng. Chọn một tập mở $V$ với $y \subseteq V$ và có bao đóng $\bar V \subseteq G$. Biên $\partial V$ không gặp $f^{-1}(c)$. Vậy có một $\varepsilon > 0$ với $\lvert f - c\rvert \ge \varepsilon$ trên $\partial V$. Lấy $\varepsilon$ nhỏ đến mức các tập $f(U_i)$, $f(U_1 \cap V)$ và $f(U_i \cap U_j)$ với $U_i \cap U_j \cap y \ne \emptyset$ chứa mọi $v \in c + C_y$ với $\lvert v - c\rvert < \varepsilon$. Điều này làm được vì chúng là ảnh của các tập mở gặp $y$, và vì $y$ gặp $U_1$.

Cố định một $v$ như vậy. Các tập $f^{-1}(v) \cap U_i$ khác rỗng và liên thông. Nối $i$ và $j$ nếu $U_i \cap U_j \cap y \ne \emptyset$. Đồ thị là liên thông, nếu không thì $y$ sẽ là hợp của hai tập mở rời nhau khác rỗng. Các thớ của $i$ và $j$ được nối với nhau thì gặp nhau. Vậy $A = f^{-1}(v) \cap G$ là liên thông. Nó không gặp $\partial V$, nhưng nó gặp $V$. Vậy $A \subseteq V$. Cho $A'$ là thành phần của $f^{-1}(v)$ chứa $A$. Nó gặp $V$ và không gặp $\partial V$, nên $A' \subseteq V \subseteq G$ và $A' = A$. Bây giờ đặt $O = \{ x \in G : \lvert f(x) - c\rvert < \varepsilon \}$. Vì $f(U_i) \subseteq c + C_y$, tập $O$ là hợp của các tập $A$.

*Phần 3.* Tập $O$ là mở và là một hợp của các thành phần, nên $\pi(O)$ mở. Ánh xạ $\bar f \colon \pi(O) \to f(O)$ là liên tục và song ánh. Nó là ánh xạ mở, vì $f$ là ánh xạ mở từ mỗi $U_i$ đến $c + C_y$. Không gian $Y = \pi(M)$ là compact. Hai thành phần của cùng một thớ có các lân cận mở rời nhau $W$ và $W'$, và phần 2 cho các lân cận mở rời nhau trong $Y$. Các thành phần của các thớ khác nhau được tách bởi $\bar f$.
:::

Ta viết $O_y(\varepsilon)$ cho tập mở $\pi(O) \subseteq Y$ của bổ đề. Nếu nó tồn tại với $\varepsilon$, thì nó tồn tại với mỗi số dương nhỏ hơn.

## Các độ dài

Với một đường $\gamma \colon [0, 1] \to Y$, cho độ dài của nó là độ dài Euclid của $\bar f \circ \gamma$. Cho $d(y, z)$ là infimum của các độ dài của các đường từ $y$ đến $z$. Một đường có độ dài ít nhất bằng độ dài của đoạn thẳng giữa hai đầu của nó, nên
$$ d(y, z) \ge \lvert\bar f(y) - \bar f(z)\rvert . $$ {#eq:delz-length-bound}

::: lemma lem:delz-length-metric (Mêtric độ dài) {lean="none: used only for the theorem of this section"}
1. Với $z, z' \in O_y(\varepsilon)$ ta có $d(z, z') = \lvert\bar f(z) - \bar f(z')\rvert$.
2. $d$ là một mêtric, và nó xác định tôpô của $Y$. Với $0 < \delta \le \varepsilon$, hình cầu bán kính $\delta$ quanh $y$ là $O_y(\delta)$.
3. Hai điểm $y$, $z$ với $d(y, z) = \ell$ được nối bởi một ánh xạ $\gamma \colon [0, \ell] \to Y$ với $d(\gamma(s), \gamma(s')) = \lvert s - s'\rvert$ với mọi $s, s'$.
:::

::: proof
1. Tập $f(O)$ là giao của một nón lồi và một hình cầu, nên nó chứa đoạn thẳng từ $\bar f(z)$ đến $\bar f(z')$. Nâng đoạn thẳng lên $O_y(\varepsilon)$. Điều này cho $\le$, và @eq:delz-length-bound là $\ge$.
2. Theo phần 1, các điểm mà một đường có độ dài hữu hạn nối với $y$ lập thành một tập mở, và các điểm khác cũng vậy. Vì $Y$ liên thông, $d$ hữu hạn. Bất đẳng thức tam giác đúng vì có thể nối các đường với nhau. Cho $\gamma$ bắt đầu tại $y$, và giả sử $\lvert\bar f\gamma - \bar f(y)\rvert \le \varepsilon'$ trên cả đường, với $\varepsilon' < \varepsilon$. Các điểm $v \in \bar f(y) + C_y$ với $\lvert v - \bar f(y)\rvert \le \varepsilon'$ lập thành một tập compact. Nghịch ảnh của nó trong $O_y(\varepsilon)$ là compact, nên nó đóng trong $Y$. Vậy các thời điểm với $\gamma(t) \in O_y(\varepsilon)$ lập thành một tập đóng, và tập này cũng mở. Do đó $\gamma$ ở lại trong $O_y(\varepsilon)$. Vì thế một đường từ $y$ rời khỏi $O_y(\varepsilon)$ có độ dài ít nhất là $\varepsilon$. Vậy $d(y, z) \ge \varepsilon$ với $z \notin O_y(\varepsilon)$, và cùng với phần 1, hình cầu bán kính $\delta$ là $O_y(\delta)$. Nói riêng, $d(y, z) = 0$ chỉ khi $y = z$. Theo @lem:delz-components, các tập $O_y(\delta)$ là một cơ sở lân cận của $y$.
3. Với $i \ge 1$, lấy một đường từ $y$ đến $z$ có độ dài nhỏ hơn $\ell + \frac1i$, và cho $m_i$ là điểm chia đôi độ dài của nó. Khi đó $d(y, m_i)$ và $d(m_i, z)$ nhỏ hơn $\frac\ell2 + \frac1i$. Vì $Y$ compact, một dãy con của các $m_i$ hội tụ đến một điểm $m$ với $d(y, m) \le \frac\ell2$ và $d(m, z) \le \frac\ell2$. Theo bất đẳng thức tam giác, cả hai bằng $\frac\ell2$. Đặt $\gamma(\frac\ell2) = m$, rồi cứ tiếp tục chia đôi như vậy. Điều này xác định $\gamma$ tại các số $\ell p/2^q$. Các điểm kề nhau ở bậc $q$ có khoảng cách $\ell/2^q$, nên $d(\gamma(s), \gamma(s')) \le \lvert s - s'\rvert$. Các phần của $[0, \ell]$ cộng lại thành $\ell = d(y, z)$, nên đẳng thức xảy ra. Một không gian mêtric compact là đầy đủ, do đó $\gamma$ mở rộng được lên $[0, \ell]$.
:::

## Các đường ngắn nhất là thẳng

::: theorem thm:delz-local-global (Tính lồi địa phương và tính lồi toàn cục) {lean="none: planned for a later Lean file of this chapter"}
Cho $M$ là một đa tạp compact liên thông, và cho $f \colon M \to \mathbb{R}^k$ có các nón địa phương. Khi đó $f(M)$ là lồi và mỗi thớ của $f$ là liên thông. Ở gần $f(x)$, tập $f(M)$ bằng $f(x) + C_x$, với mỗi $x \in M$. Ánh xạ $f \colon M \to f(M)$ là ánh xạ mở.
:::

::: proof
Cho $y, z \in Y$ với $\ell = d(y, z) > 0$, và cho $\gamma$ là ánh xạ của @lem:delz-length-metric. Với mỗi $s_0 \in [0, \ell]$, tập $O_{\gamma(s_0)}(\varepsilon)$ chứa $\gamma(s)$ với mọi $s$ ở gần $s_0$. Vậy với $s$ và $s'$ ở gần $s_0$
$$ \lvert\bar f(\gamma(s)) - \bar f(\gamma(s'))\rvert = d(\gamma(s), \gamma(s')) = \lvert s - s'\rvert . $$
Một ánh xạ từ một khoảng đến $\mathbb{R}^k$ giữ nguyên các khoảng cách là afin, vì đẳng thức trong bất đẳng thức tam giác đặt điểm ở giữa trong ba điểm lên đoạn thẳng. Vậy $\bar f \circ \gamma$ là afin ở gần mỗi $s_0$. Khi đó đạo hàm của nó là hằng địa phương, do đó là hằng, và $\bar f \circ \gamma$ là một đoạn thẳng được đi qua với tốc độ $1$. Hai đầu của nó có khoảng cách $\ell$. Điều này cho hai kết luận. Đoạn thẳng từ $\bar f(y)$ đến $\bar f(z)$ nằm trong $f(M)$, và $\lvert\bar f(y) - \bar f(z)\rvert = \ell > 0$.

Vậy $f(M)$ là lồi, và $\bar f$ đơn ánh. Mỗi thớ có một thành phần. Song ánh liên tục $\bar f \colon Y \to f(M)$ từ một không gian compact đến một không gian Hausdorff là một phép đồng phôi. Vì $O_y(\varepsilon)$ mở trong $Y$, ảnh của nó mở trong $f(M)$. Ảnh này gồm các điểm của $\bar f(y) + C_y$ có khoảng cách đến $\bar f(y)$ nhỏ hơn $\varepsilon$. Vậy $f(M)$ và $\bar f(y) + C_y$ trùng nhau ở gần $\bar f(y)$. Trên một lân cận tốt $U$ của $x$, ánh xạ đã cho là ánh xạ mở đến $f(x) + C_x$, và do đó đến $f(M)$. Các $U$ lập thành một cơ sở của tôpô, và $f$ là ánh xạ mở.
:::

@fig:delz-geodesic cho thấy điều gì xảy ra trong một tập có một chỗ lõm. Một đường ngắn nhất gấp khúc tại góc của chỗ lõm, và ở đó tập không phải là một nón lồi.

::: figure fig:delz-geodesic {fig=g16-delz-geodesic width=0.95}
(a) Trong một nón lồi, một đường có một chỗ gấp khúc, vẽ nét đứt, dài hơn đoạn thẳng. (b) Trong một tập có một chỗ lõm, một đường ngắn nhất gấp khúc tại góc $e$. Ở gần $e$, tập không có dạng $e + C$ với một nón lồi $C$.
:::

Một tập đóng liên thông trong $\mathbb{R}^k$ mà lồi ở gần mỗi điểm của nó thì lồi. Tietze và Nakajima đã chứng minh điều này năm 1928. Với các ánh xạ mômen, bước từ tính lồi địa phương đến tính lồi toàn cục đã được Condevaux, Dazord và Molino dùng, và được Hilgert, Neeb và Plank dùng [@hilgertneebplank1993]. Bjorndahl và Karshon kể lại lịch sử này và chứng minh một định lý cho các ánh xạ tổng quát hơn [@bjorndahlkarshon2010].

::: check chk:delz-local-global
1. Chứng minh dùng tính compact của $M$ ở đâu? Hãy nêu bước không còn đúng với hình vành khăn.
2. Hàm độ cao của một mặt xuyến dựng đứng có các thớ với hai thành phần. Phần nào của định nghĩa các nón địa phương không đúng, và tại những điểm nào?
3. Cho $f$ có các nón địa phương, và cho mọi nón là cả không gian $\mathbb{R}^k$, $k \ge 1$. $M$ có thể compact không?
:::
