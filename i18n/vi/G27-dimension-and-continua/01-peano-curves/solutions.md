---
title: "Lời giải"
source: content/G27-dimension-and-continua/01-peano-curves/solutions.md
source_hash: "f1c4cfb2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pean-opening
1. Ở đây $t_1 = 1$ và $t_2 = 2$. Số mũ của $k$ trong $a_1$ là một tổng rỗng, nên $a_1 = t_1 = 1$. Số mũ trong $b_1$ là $t_1 = 1$, nên $b_1 = k(2) = 0$. Vậy $P(t)$ nằm trong hình vuông $[\tfrac13, \tfrac23] \times [0, \tfrac13]$.
2. Không. Nếu $g \colon I^2 \to I$ là một song ánh liên tục, thì nó là một phép đồng phôi theo @thm:tcpt-homeomorphism, vì $I^2$ compact và $I$ Hausdorff. Khi đó $g^{-1}$ là một song ánh liên tục từ $I$ lên $I^2$, điều mà @prop:pean-no-bijection loại trừ.
:::

::: answer chk:pean-hilbert
1. Thời điểm $\tfrac34$ là điểm đầu của $J_3$, nên $H(\tfrac34) = w_3(H(0)) = w_3(0, 0) = (1, \tfrac12)$. Giá trị tại $0.111\dots$ là điểm bất động $(0, 1)$ của $w_1$, nên $H(\tfrac{1}{12}) = w_0(0, 1) = (\tfrac12, 0)$.
2. Ánh xạ $H$ liên tục và $I$ compact, nên $H(I)$ compact. Một tập con compact của không gian Hausdorff $I^2$ thì đóng.
3. Không. Chứng minh của @prop:pean-no-bijection dùng được cho đường tròn, vì đường tròn bỏ đi một điểm thì liên thông. Có với $[0, 1)$: ánh xạ $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ là một song ánh liên tục từ $[0, 1)$ lên đường tròn. Ở đây $[0, 1)$ không compact, nên không áp dụng được @thm:tcpt-homeomorphism.
:::

::: answer chk:pean-alexandroff-hausdorff
1. Các chữ số của $\tfrac14$ là $0$ ở các vị trí lẻ và $2$ ở các vị trí chẵn. Vậy $\lambda(\tfrac14) = (0, \sum_{k \ge 1} 2^{-k}) = (0, 1)$.
2. Mỗi khối kết thúc ở chữ số $0$ đầu tiên của nó, nên các chỗ cắt là vị trí của các chữ số $0$, và đường đi được đọc lại từ các khối.
3. Một điểm $x \in [0, \tfrac13] \cap C$ có chữ số đầu tiên là $0$, nên $\rho(x, 0) \le \tfrac14 < \tfrac12 = \rho(x, 1)$ khi $x \ne 0$, và $r(x) = 0$. Tương tự, $r(x) = 1$ với $x \in [\tfrac23, 1] \cap C$. Vậy $r$ bằng $0$ trên nửa trái của $C$ và bằng $1$ trên nửa phải.
:::

::: answer chk:pean-peano-continua
1. Hàm $f$ tăng từ $0$ lên $1$, giảm xuống $\tfrac12$ rồi tăng lên $2$. Một $K_0$ tối tiểu không có hai điểm $s < t$ với $f(s) = f(t)$ và một điểm của $K_0$ nằm giữa chúng, nên $f$ đơn ánh trên $K_0$, trừ tại các đầu mút của các khe hở. Một cách chọn là $K_0 = [0, \tfrac16] \cup [\tfrac23, 1]$, với $f(\tfrac16) = f(\tfrac23) = \tfrac12$. Khi đó $g = f$ trên $K_0$, và $g = \tfrac12$ trên $[\tfrac16, \tfrac23]$. Ánh xạ $g$ tăng từ $0$ lên $2$, các thớ của nó là các điểm hoặc đoạn $[\tfrac16, \tfrac23]$, và $g(I) = [0, 2]$. Tập $K_0$ không duy nhất: với mỗi $\sigma \in [\tfrac16, \tfrac13]$, tập $[0, \sigma] \cup [\tau, 1]$ với $\tau = \tfrac23 + \tfrac29 (3 \sigma - \tfrac12)$ cũng tối tiểu, vì $f(\sigma) = f(\tau) = 3 \sigma$.
2. Nếu $g(0) = g(1)$, thì thớ của $g(0)$ là một đoạn chứa $0$ và $1$, nên $g$ là hằng và $Y$ là một điểm. Một điểm không phải là một cung. Trong chứng minh, $Y \setminus \{ g(0) \}$ sẽ rỗng, và sẽ không có các điểm $z_k$.
3. Có, trong cả hai trường hợp. Ánh xạ $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ ánh xạ $I$ lên đường tròn. Với hai đường tròn giao nhau tại một điểm $p$, chạy một vòng quanh đường tròn thứ nhất từ $p$ trên $[0, \tfrac12]$ và một vòng quanh đường tròn thứ hai trên $[\tfrac12, 1]$. Cả hai không gian đều là ảnh Hausdorff của $I$, nên chúng là các continuum Peano theo @prop:pean-hausdorff-image, và liên thông cung theo @thm:pean-arcwise.
:::

::: answer chk:pean-hahn-mazurkiewicz
1. Trong @lem:pean-small-paths, bước 1 lấy các tập mở liên thông $V_x$ nằm trong các quả cầu nhỏ. Chứng minh điều ngược lại dùng bổ đề này thông qua @lem:pean-small-arcs, và @thm:pean-arcwise dùng nó thông qua @cor:pean-locally-path-connected. Ánh xạ $\varphi$ từ tập Cantor chỉ cần tính compact.
2. Cận dưới đúng $\eta(a, b)$ không nhất thiết đạt được bởi một cung. Độ nới $b - a$ dương, nên có một cung với đường kính nhỏ hơn $\eta(a, b) + (b - a)$. Độ nới này dần tới $0$ cùng với độ dài của khe hở, nên các cung trên các khe hở ngắn vẫn nhỏ.
3. Có. Hàm $u(x) = x \sin(1/x)$ với $x > 0$, cùng $u(0) = 0$, liên tục trên $I$, vì $\lvert u(x) \rvert \le x$. Bao đóng $G$ là đồ thị của $u$ trên $I$, và $x \mapsto (x, u(x))$ ánh xạ $I$ lên nó. Vậy $G$ thậm chí là một cung.
:::

::: answer chk:pean-sperner
1. Bây giờ các nhãn là $0, 1, 2$ tại $e_0, e_1, e_2$, và $0, 2, 0, 2$ tại $m_{01}, m_{12}, m_{02}, c$. Tam giác $e_1 m_{01} c$ có các nhãn $1, 0, 2$, và nó là tam giác đủ nhãn duy nhất: các tam giác khác có tập nhãn $\{0, 2\}$, $\{1, 2\}$ hoặc $\{2\}$. Số đếm $1$ là số lẻ.
2. Giả sử có một đơn hình được đi vào hai lần, và cho $\sigma$ là đơn hình đầu tiên mà lần đi vào thứ hai của nó xảy ra. Ở lần thăm đầu tiên, cuộc đi đã đi vào $\sigma$ qua một cửa và rời nó qua cửa kia, và $\sigma$ không có cửa thứ ba. Cửa xuất phát nằm trên biên, không có đơn hình nào phía sau nó. Vậy lần đi vào thứ hai xảy ra qua một trong hai cửa này, từ đơn hình $\tau$ ở phía bên kia của cửa đó. Cuộc đi đã ở trong $\tau$ ngay trước hoặc ngay sau lần thăm đầu tiên của $\sigma$. Cuộc đi không bao giờ rời một đơn hình qua cửa mà nó đã đi vào, nên lúc này nó ở trong $\tau$ lần thứ hai. Điều này xảy ra trước lần đi vào thứ hai của $\sigma$, mâu thuẫn với cách chọn $\sigma$.
3. Ánh xạ $x \mapsto -x$ giữ cố định $0$, như định lý Brouwer đòi hỏi. Một phép quay của $S^1$ một góc không phải là bội của $2 \pi$ không có điểm bất động. Điều này không mâu thuẫn, vì $S^1$ không đồng phôi với một đĩa.
:::

::: answer chk:pean-domain
1. Tính đơn ánh làm cho $h \colon D^n \to K$ là một song ánh, nên nó có ánh xạ ngược liên tục $g$. Chứng minh dùng điều $g(y) = 0$ chỉ tại $y_0$, và dùng $g(h(x)) = x$ ở bước 5.
2. Ánh xạ $t \mapsto (t, 0)$ là một đơn ánh như vậy. Định lý nói về các ánh xạ từ một tập con mở của $\mathbb{R}^n$ vào $\mathbb{R}^n$ với cùng một $n$. Ở đây các chiều là $1$ và $2$, và ảnh không mở trong $\mathbb{R}^2$.
3. Đường cong Hilbert không Lipschitz. Nó chỉ thỏa $\lvert H(s) - H(t) \rvert \le 2 \sqrt{5} \lvert s - t \rvert^{1/2}$. Ảnh của một mảnh có độ dài $\tfrac1m$ nằm trong một hình vuông có cạnh khoảng $m^{-1/2}$, và hình vuông này gặp khoảng $m$ trong số $m^2$ hình vuông nhỏ cạnh $\tfrac{a}{m}$ trong $R$. Khi đó $m$ mảnh gặp khoảng $m^2$ hình vuông nhỏ, và phép đếm không cho mâu thuẫn nào.
:::

::: answer chk:pean-more-curves
1. Không. Một ánh xạ Lipschitz thỏa điều kiện của @prop:pean-holder-limit với $\alpha = 1 > \tfrac12$, nên ảnh của nó không chứa tập mở nào. Hình vuông $I^2$ chứa một tập mở.
2. Có. Chứng minh phủ $\gamma(I)$ bởi $m$ hình vuông có tổng diện tích $M^2 m^{1 - 2 \alpha} = M^2 m^{-1/3}$, dần tới $0$. Vậy diện tích ngoài của $\gamma(I)$ bằng $0$.
:::

::: answer chk:pean-next
1. Cả hai tập đều chứa $\tfrac12$, nên điểm này nằm trong $2$ tập của $\mathcal{U}$.
2. Số chiều Hausdorff. Ba cách hiểu tôpô chỉ dùng các tập mở và biên của chúng, nên một phép đồng phôi giữ nguyên chúng. Tập các điểm của $I$ chỉ có các chữ số $0$ và $3$ trong cơ số $4$ đồng phôi với $C$. Phép đồng phôi thay mỗi chữ số $3$ bằng $2$ và đọc kết quả trong cơ số $3$. Số chiều Hausdorff của tập này là $\log 2 / \log 4 = \tfrac12$, trong khi số chiều Hausdorff của $C$ là $\log 2 / \log 3$.
:::

## Bài tập

::: solution exr:pean-hilbert-symmetry
Ta có $R w_0 R(x, y) = R w_0(1 - x, y) = R(\tfrac{y}{2}, \tfrac{1 - x}{2}) = (1 - \tfrac{y}{2}, \tfrac12 - \tfrac{x}{2}) = w_3(x, y)$, và $R w_1 R(x, y) = R(\tfrac{1 - x}{2}, \tfrac{y}{2} + \tfrac12) = (\tfrac{x}{2} + \tfrac12, \tfrac{y}{2} + \tfrac12) = w_2(x, y)$. Vì $R \circ R$ là ánh xạ đồng nhất, hai đẳng thức còn lại suy ra từ hai đẳng thức này.

Đặt $\gamma(t) = R(H(1 - t))$. Ánh xạ này liên tục, với $\gamma(0) = R(1, 0) = (0, 0)$ và $\gamma(1) = R(0, 0) = (1, 0)$, nên $\gamma \in \mathcal{P}$. Với $t \in [\tfrac{i}{4}, \tfrac{i+1}{4}]$, thời điểm $1 - t$ nằm trong phần tư số $3 - i$, và $4(1 - t) - (3 - i) = 1 - (4t - i)$. Cùng với $\Phi H = H$, điều này cho

$$ \gamma(t) = R \, w_{3-i} \big( H(1 - (4t - i)) \big) = w_i \big( R(H(1 - (4t - i))) \big) = w_i \big( \gamma(4t - i) \big) = (\Phi \gamma)(t) . $$

Vậy $\gamma$ là một điểm bất động của $\Phi$, và $\gamma = H$ theo tính duy nhất. Tại $t = \tfrac{1}{12}$: $\tfrac{11}{12} = 0.3222\dots$ trong cơ số $4$, nên $H(\tfrac{11}{12}) = w_3(1, 1) = (\tfrac12, 0) = R(\tfrac12, 0)$, đúng như đẳng thức nói.
:::

::: solution exr:pean-centre-polygon
Cho $t$ nằm trong $J_w$, đoạn thứ $k$ có độ dài $4^{-n}$, sao cho $H(t) \in Q_w$ theo @prop:pean-hilbert-onto. Trên $J_w$, đường đi $\gamma_n$ chạy từ trung điểm của $c_{k-1} c_k$ đến $c_k$ rồi đến trung điểm của $c_k c_{k+1}$, hoặc nó đứng yên tại $c_k$ ở gần các đầu mút của $I$. Ô của $c_{k-1}$ và ô của $c_k$ có chung một cạnh, nên trung điểm của $c_{k-1} c_k$ là trung điểm của cạnh này, và nó nằm trong $Q_w$. Điều tương tự đúng với $c_{k+1}$. Hình vuông $Q_w$ lồi, nên $\gamma_n(t) \in Q_w$. Cả hai điểm đều nằm trong $Q_w$, mà đường kính của $Q_w$ là $\sqrt{2} \cdot 2^{-n}$.
:::

::: solution exr:pean-harmonic-comb
Tập $K$ đóng và bị chặn: một giới hạn của các điểm trên các đoạn thẳng $\{ \tfrac1n \} \times I$ với $n \to \infty$ nằm trên $\{ 0 \} \times I$. Vậy $K$ compact. Mỗi điểm của $K$ được nối với đáy $I \times \{ 0 \}$ bởi một đoạn thẳng đứng trong $K$, nên $K$ liên thông đường.

Cho $p = (0, y)$ với $y > 0$, và cho $0 < r < y$. Quả cầu $B(p, r)$ không gặp đáy. Cho $N \subseteq B(p, r)$ là một lân cận của $p$ trong $K$. Nó chứa $(\tfrac1n, y)$ với một $n$ lớn nào đó. Tập $K \cap B(p, r)$ là hợp của các đoạn thẳng đứng mở nằm trong nó, và các đoạn này nằm trên các đường thẳng đóng rời nhau $x = \tfrac1n$ và $x = 0$. Đoạn nằm trên $x = \tfrac1n$ vừa mở vừa đóng trong $K \cap B(p, r)$, vì các đường thẳng khác giữ một khoảng cách dương tới nó. Vậy $N$ không liên thông, và $K$ không liên thông địa phương tại $p$. Theo @prop:pean-hausdorff-image, $K$ không phải là một ảnh của $I$.
:::

::: solution exr:pean-warsaw-circle
Tập $W$ đóng và bị chặn, vì bao đóng của $G$ là $G \cup J$, như trong @prop:mcon-sine-curve. Các tập $G \cup J$ và $A$ liên thông và giao nhau tại $(0, -1)$, nên $W$ là một continuum.

Cung $A$ chỉ gặp $G \cup J$ tại các điểm đầu mút của nó: các phần thẳng đứng của nó chỉ gặp $J$ tại $(0, -1)$ và chỉ gặp $G$ tại $(\tfrac{1}{\pi}, 0)$, và phần nằm ngang của nó nằm dưới $G \cup J$. Vậy $J \cup A$ là một cung từ $(0, 1)$ đến $q = (\tfrac{1}{\pi}, 0)$. Tập $G$ là đồ thị của một hàm liên tục trên $(0, \tfrac1\pi]$. Nếu hai điểm cùng nằm trong $J \cup A$, hoặc cùng nằm trong $G$, thì một phần của $J \cup A$ hoặc của đồ thị nối chúng thành một cung. Nếu $u \in J \cup A$ và $v \in G$, nối $u$ với $q$ trong $J \cup A$ và nối $q$ với $v$ trong $G$. Hai cung này chỉ gặp nhau tại $q$, nên hợp của chúng là một cung: dán hai phép đồng phôi trên $[0, \tfrac12]$ và $[\tfrac12, 1]$ theo @thm:tmap-pasting, và dùng @thm:tcpt-homeomorphism.

Tại $(0, 0)$, một quả cầu bán kính $r < \tfrac{1}{4}$ không gặp $A$, và nó gặp $W$ theo một phần của $J$ và các mảnh của đồ thị. Như với đường cong sin trong @prop:mcon-sine-curve, không lân cận nào của $(0, 0)$ nằm trong quả cầu này là liên thông. Vậy $W$ là một continuum liên thông cung nhưng không liên thông địa phương, và nó không phải là một ảnh của $I$.
:::

::: solution exr:pean-peano-holder
Cho $s < t$, và lấy $n \ge 0$ với $9^{-n-1} < t - s \le 9^{-n}$. Thời điểm $s$ nằm trong một đoạn có độ dài $9^{-n}$ của lưới, và $t$ nằm trong cùng đoạn đó hoặc trong đoạn kế tiếp. Các hình vuông của hai đoạn có chung một cạnh, nên hợp của chúng là một hình chữ nhật có các cạnh $3^{-n}$ và $2 \cdot 3^{-n}$, với đường kính $\sqrt{5} \cdot 3^{-n}$. Cả hai giá trị đều nằm trong hình chữ nhật này, nên

$$ \lvert \gamma(s) - \gamma(t) \rvert \le \sqrt{5} \cdot 3^{-n} = 3 \sqrt{5} \, (9^{-n-1})^{1/2} < 3 \sqrt{5} \, (t - s)^{1/2} . $$

Chương trình `curves` tìm được giá trị lớn nhất $7.714\dots$ của $\lvert P(s) - P(t) \rvert^2 / \lvert s - t \rvert$ trên các thời điểm $k / 9^3$, nhỏ hơn $(3 \sqrt{5})^2 = 45$.
:::

::: solution exr:pean-no-injection
1. Cho $f \colon I^2 \to \mathbb{R}$ là một đơn ánh liên tục. Ảnh của nó compact và liên thông, nên nó là một đoạn $[c, d]$, với $c < d$ vì $f$ đơn ánh. Theo @thm:tcpt-homeomorphism, $f$ là một phép đồng phôi lên $[c, d]$. Đặt $p = f^{-1}(\tfrac{c + d}{2})$. Khi đó $I^2 \setminus \{ p \}$ liên thông, như trong chứng minh của @prop:pean-no-bijection, trong khi $[c, d] \setminus \{ \tfrac{c + d}{2} \}$ không liên thông. Điều này mâu thuẫn với @prop:mcon-cut-points.
2. Giả sử $\gamma$ đơn ánh, và cho $B$ là một quả cầu mở trong $\gamma(I)$. Theo @thm:tcpt-homeomorphism, $\gamma$ là một phép đồng phôi từ $I$ lên $\gamma(I)$, nên nó ánh xạ $U = \gamma^{-1}(B)$ đồng phôi lên $B$. Tập $U$ mở trong $I$ và liên thông, nên nó là một khoảng có nhiều hơn một điểm. Cho $s$ là một điểm của $U$ không phải là điểm đầu mút của $U$. Khi đó $U \setminus \{ s \}$ không liên thông, trong khi $B \setminus \{ \gamma(s) \}$ liên thông với $n \ge 2$, theo lập luận với hai đoạn thẳng.
:::

::: solution exr:pean-polygonal-arcs
1. Không gian $\mathbb{R}^n$ liên thông đường địa phương, nên $U$ liên thông đường theo @thm:tcon-open-path-connected. Cho $f$ là một đường đi trong $U$ từ $x$ đến $y$, và cho $X$ là một khối lập phương đóng có phần trong chứa $f(I)$. Khối lập phương này là một continuum Peano. Cho $V$ là thành phần của $U \cap \operatorname{int} X$ chứa $x$. Theo @thm:tcon-open-path-connected, nó mở trong $X$. Nó liên thông, và nó chứa tập liên thông $f(I)$, do đó chứa $y$. Theo @thm:pean-arcwise, có một cung trong $V \subseteq U$ với các điểm đầu mút $x$ và $y$.
2. Cho $V$ là tập các điểm của $U$ được nối với $x$ bởi một đường đi gấp khúc trong $U$. Một quả cầu trong $U$ quanh một điểm $z$ là lồi, nên các điểm của quả cầu được nối với $z$ bởi các đoạn thẳng trong $U$. Vậy $V$ mở, và $U \setminus V$ cũng mở. Vì $U$ liên thông và $x \in V$, ta được $V = U$. Cho $[p_0, p_1], \dots, [p_{m-1}, p_m]$ là một đường đi gấp khúc trong $U$ từ $p_0 = x$ đến $p_m = y$ với số đoạn thẳng $m$ ít nhất. Không đoạn thẳng nào là một điểm. Nếu hai đoạn thẳng $[p_{i-1}, p_i]$ và $[p_{j-1}, p_j]$ với $j \ge i + 2$ gặp nhau tại một điểm $z$, thì $[p_{i-1}, z]$ và $[z, p_j]$ thay thế được $j - i + 1$ đoạn thẳng từ $p_{i-1}$ đến $p_j$. Đường đi khi đó bớt đi ít nhất một đoạn thẳng. Nếu hai đoạn thẳng liên tiếp gặp nhau tại một điểm khác $p_i$, thì $p_{i-1}, p_i, p_{i+1}$ nằm trên một đường thẳng. Đoạn thẳng $[p_{i-1}, p_{i+1}]$ nằm trong hợp của hai đoạn đó, và nó thay thế được chúng. Cả hai trường hợp đều mâu thuẫn với cách chọn $m$. Vậy đường đi, chạy với tốc độ không đổi trên mỗi đoạn thẳng, là đơn ánh, và ảnh của nó là một cung theo @thm:tcpt-homeomorphism.
:::

::: solution exr:pean-ah-padding
Nếu $v$ có $m$ con, chọn $j(v) \ge 1$ với $2^{j(v)} \ge m$ và lặp lại con cuối cùng $2^{j(v)} - m$ lần. Các con lặp lại mang cùng một tập, nên các tập vẫn phủ $A_v$ và có đường kính nhỏ. Cho $x \in C$ có các chữ số $a_1, a_2, \dots$. Gốc có $2^{j}$ con với $j = j(\text{gốc})$, nên $j$ chữ số đầu chọn một con $v^1$. Rồi $j(v^1)$ chữ số tiếp theo chọn một con của $v^1$, và cứ thế. Cách này đọc mọi $x$ thành một đường đi, và chỉ theo một cách. Cho $L_k$ là tổng, trên các tầng $1, \dots, k$, của $j(v)$ lớn nhất với $v$ ở tầng ngay trước đó. Các điểm trùng nhau ở $L_k$ chữ số đầu có cùng $k$ nút đầu. Phần còn lại của chứng minh của @thm:pean-alexandroff-hausdorff cho một ánh xạ liên tục $\varphi$ từ $C$ lên $X$. Vậy $K = C$, và không cần phép co rút.
:::

::: solution exr:pean-three-sets
1. Ta kiểm tra điều kiện của @lem:pean-kkm. Cho $x \in \Delta^2$. Nếu $x_i = 0$, thì $x \in F_i$, nên $x \notin A_i$. Các tập phủ $\Delta^2$, nên $x \in A_i$ với một $i$ nào đó, và khi đó $x_i > 0$, tức là $i \in \chi(x)$. Theo bổ đề, ba tập có một điểm chung.
2. Đặt $A_0 = \Delta^2$, $A_1 = \{ e_1 \}$ và $A_2 = \{ e_2 \}$. Chúng đóng, chúng phủ $\Delta^2$, và $e_i \in A_i$. Giao của chúng rỗng. Tập $A_0$ gặp mặt tối đa $F_0$, nên điều kiện của phần 1 không thỏa.
:::

::: solution exr:pean-brouwer-sperner
Với $v \in \Delta^n$, các tọa độ của $f(v)$ không âm và có tổng bằng $1$, nên $\sum_{i \in \chi(v)} f(v)_i \le 1 = \sum_{i \in \chi(v)} v_i$. Vậy có một $i \in \chi(v)$ với $f(v)_i \le v_i$. Các nhãn nằm trong các giá, nên cách gán nhãn này là một cách gán nhãn Sperner. Với mỗi $k$, lấy một phép tam giác phân bởi các đơn hình có đường kính nhỏ hơn $1 / k$, như trong chứng minh của @lem:pean-kkm. Theo @thm:pean-sperner, nó có một đơn hình đủ nhãn, với các đỉnh $v^0_k, \dots, v^n_k$ sao cho $f(v^i_k)_i \le (v^i_k)_i$. Một dãy con của $v^0_k$ hội tụ về một điểm $x$ nào đó, và khi đó mọi $v^i_k$ hội tụ về $x$. Theo tính liên tục, $f(x)_i \le x_i$ với mọi $i$. Tổng của cả hai vế đều bằng $1$, nên $f(x) = x$.
:::

::: solution exr:pean-earring
1. Mỗi $E_n$ đi qua $0$ và nằm trong quả cầu đóng bán kính $\tfrac2n$ quanh $0$. Hai đường tròn bất kỳ chỉ gặp nhau tại $0$. Một giới hạn của các điểm của $E_{n_k}$ với $n_k \to \infty$ là $0$, nên $E$ đóng. Nó bị chặn, do đó compact. Nó liên thông, vì là hợp của các tập liên thông đi qua $0$. Tại một điểm $p \ne 0$ của $E_n$, chỉ có hữu hạn đường tròn đến gần $p$, và các đường tròn khác chỉ gặp $E_n$ tại $0$. Vậy một quả cầu nhỏ quanh $p$ gặp $E$ theo một cung mở của $E_n$. Tại $0$, quả cầu $B(0, r)$ gặp mỗi đường tròn $E_n$ theo một cung đi qua $0$, hoặc theo cả đường tròn, nên $E \cap B(0, r)$ là một lân cận mở liên thông của $0$. Vậy $E$ liên thông địa phương, và nó là một continuum Peano.
2. Đặt $\gamma(0) = 0$, và với $t \in [2^{-n}, 2^{1-n}]$, đặt $\theta = 2 \pi (2^n t - 1)$ và $\gamma(t) = \tfrac1n (1 - \cos \theta, \sin \theta)$. Trên đoạn này, $\gamma$ chạy một vòng quanh $E_n$ từ $0$ về $0$, nên các mảnh trùng nhau tại các thời điểm $2^{-n}$, và $\gamma$ liên tục trên $(0, 1]$ theo @thm:tmap-pasting. Với $0 < t \le 2^{1-n}$, giá trị nằm trên một $E_m$ nào đó với $m \ge n$, nên $\lvert \gamma(t) \rvert \le \tfrac2n$. Vậy $\gamma$ liên tục tại $0$, và nó ánh xạ $I$ lên $E$.
:::

::: solution exr:pean-hilbert-compute
Với $n = 3$, `HilbertCell(k, 3)` với $k = 0, \dots, 63$ cho các ô $(a, b)$, ứng với các hình vuông $[\tfrac{a}{8}, \tfrac{a+1}{8}] \times [\tfrac{b}{8}, \tfrac{b+1}{8}]$:

Phần tư thứ nhất là `(0,0) (0,1) (1,1) (1,0) (2,0) (3,0) (3,1) (2,1) (2,2) (3,2) (3,3) (2,3) (1,3) (1,2) (0,2) (0,3)`. Phần tư thứ hai là `(0,4) (1,4) (1,5) (0,5) (0,6) (0,7) (1,7) (1,6) (2,6) (2,7) (3,7) (3,6) (3,5) (2,5) (2,4) (3,4)`. Phần tư thứ ba là `(4,4) (5,4) (5,5) (4,5) (4,6) (4,7) (5,7) (5,6) (6,6) (6,7) (7,7) (7,6) (7,5) (6,5) (6,4) (7,4)`. Phần tư cuối cùng là `(7,3) (7,2) (6,2) (6,3) (5,3) (4,3) (4,2) (5,2) (5,1) (4,1) (4,0) (5,0) (6,0) (6,1) (7,1) (7,0)`.

Các ô liên tiếp có chung một cạnh, như @prop:pean-hilbert-onto nói. Phép thử `TestHilbertCells` kiểm tra với $n \le 6$ rằng mỗi hình vuông lưới xuất hiện một lần và các ô liên tiếp có chung một cạnh. Nó cũng kiểm tra rằng `HilbertIndex(n, a, b)` trả về $k$ với ô $(a, b)$ của $k$. Một vòng lặp trên mọi cặp thời điểm $k / 4^5$ với `HilbertValue(k, 5)` cho giá trị lớn nhất $\tfrac{14}{3} \approx 4.667$ của $\lvert H(s) - H(t) \rvert^2 / \lvert s - t \rvert$. Mệnh đề cho cận $(2 \sqrt{5})^2 = 20$. Với đường cong Peano, `PeanoCell(k, 1)` cho các hình vuông `(0,0) (0,1) (0,2) (1,2) (1,1) (1,0) (2,0) (2,1) (2,2)`: đi lên cột thứ nhất, đi xuống cột thứ hai và đi lên cột thứ ba.
:::

::: solution exr:pean-cube-not-holder
Giả sử $\gamma$ là một ánh xạ như vậy. Cho $k \ge 1$, và cho $P_k$ là tập các điểm đã cho. Tập này có $(2^k + 1)^k > 2^{k^2}$ điểm. Hai điểm phân biệt của $P_k$ khác nhau ít nhất $2^{-k}$ ở một vị trí $n \le k$ nào đó, nên khoảng cách giữa chúng ít nhất là $2^{-n} 2^{-k} \ge 4^{-k}$. Cắt $I$ thành $N$ đoạn có độ dài $\tfrac1N$, với $N$ là số nguyên nhỏ nhất sao cho $M N^{-\alpha} < 4^{-k}$. Khi đó $N \le (M 4^k)^{1/\alpha} + 1$. Ảnh của mỗi đoạn có đường kính không quá $M N^{-\alpha} < 4^{-k}$, nên nó chứa nhiều nhất một điểm của $P_k$. Vì $\gamma$ là toàn ánh, $N$ ảnh này phủ $P_k$, nên

$$ 2^{k^2} < N \le M^{1/\alpha} \, 2^{2k/\alpha} + 1 . $$

Vế trái tăng nhanh hơn vế phải khi $k \to \infty$, đây là một mâu thuẫn. Vậy $Q$ là một ảnh của $I$ theo @cor:pean-images-of-interval, nhưng không phải qua một ánh xạ Hölder. Trong $I^n$, cùng phép đếm đó, với khoảng $2^{kn}$ điểm cách nhau $2^{-k}$, chỉ cho $\alpha \le \tfrac1n$, và với $n = 2$, đường cong Hilbert đạt tới cận này.
:::

::: solution exr:pean-dendrite
Theo @thm:pean-arcwise, có một cung. Cho $A$ và $B$ là các cung có các điểm đầu mút $x$ và $y$. Nếu $A \subseteq B$, thì $A$ là một cung con của $B$ chứa cả hai điểm đầu mút của $B$, nên $A = B$. Nếu không, cho $h \colon I \to A$ là một phép đồng phôi với $h(0) = x$ và $h(1) = y$, và cho $z = h(t_0) \in A \setminus B$. Tập $h^{-1}(B)$ đóng và chứa $0$ và $1$. Cho $s$ là điểm lớn nhất của nó nhỏ hơn $t_0$ và $u$ là điểm nhỏ nhất của nó lớn hơn $t_0$. Khi đó $h(s)$ và $h(u)$ là hai điểm phân biệt của $B$, và $h((s, u))$ không gặp $B$. Cho $B'$ là cung con của $B$ giữa $h(s)$ và $h(u)$. Các cung $h([s, u])$ và $B'$ chỉ gặp nhau tại các điểm đầu mút chung của chúng. Hợp của chúng là một đường cong đóng đơn. Ánh xạ nửa trên của đường tròn lên cung thứ nhất và nửa dưới lên cung thứ hai. Dán các ánh xạ theo @thm:tmap-pasting, và dùng @thm:tcpt-homeomorphism. Điều này mâu thuẫn với định nghĩa của một đenđrit.
:::

::: solution exr:pean-four-values
1. Trong cơ số $4$, các thời điểm là $\tfrac{5}{48} = 0.01222\dots$, $\tfrac{7}{48} = 0.02111\dots$, $\tfrac{41}{48} = 0.31222\dots$ và $\tfrac{43}{48} = 0.32111\dots$. Chẳng hạn, $4 \cdot \tfrac{5}{48} = \tfrac{20}{48}$ cho chữ số $0$, rồi $4 \cdot \tfrac{20}{48} = 1 + \tfrac{32}{48}$ cho chữ số $1$, và $\tfrac{32}{48} = \tfrac23 = 0.222\dots$ trong cơ số $4$. Giá trị tại $0.222\dots$ là điểm bất động $(1, 1)$ của $w_2$, và giá trị tại $0.111\dots$ là điểm bất động $(0, 1)$ của $w_1$. Theo @eq:pean-self-similar,
$$ \begin{aligned} H(\tfrac{5}{48}) &= w_0 w_1 (1, 1) = w_0(\tfrac12, 1) = (\tfrac12, \tfrac14), & H(\tfrac{7}{48}) &= w_0 w_2 (0, 1) = w_0(\tfrac12, 1) = (\tfrac12, \tfrac14), \\ H(\tfrac{41}{48}) &= w_3 w_1 (1, 1) = w_3(\tfrac12, 1) = (\tfrac12, \tfrac14), & H(\tfrac{43}{48}) &= w_3 w_2 (0, 1) = w_3(\tfrac12, 1) = (\tfrac12, \tfrac14). \end{aligned} $$
Phép thử `TestHilbertValues` của `curves` kiểm tra các giá trị này bằng số học chính xác.
2. Giả sử $H(t_1) = \dots = H(t_5) = p$ với $t_1 < \dots < t_5$. Lấy $n$ sao cho $4^{-n}$ nhỏ hơn mỗi khoảng cách $t_{j+1} - t_j$, và cho $J_{u_j}$ là một đoạn có độ dài $4^{-n}$ chứa $t_j$. Hai thời điểm bất kỳ cách nhau hơn $4^{-n}$, nên năm từ $u_j$ phân biệt. Theo @prop:pean-hilbert-onto, các ô $Q_{u_j}$ là năm hình vuông lưới phân biệt cạnh $2^{-n}$, và mỗi ô chứa $p = H(t_j)$. Nhưng mỗi tọa độ của $p$ nằm trong nhiều nhất hai đoạn $[\tfrac{i}{2^n}, \tfrac{i+1}{2^n}]$, nên $p$ nằm trong nhiều nhất bốn hình vuông lưới. Đây là một mâu thuẫn.
:::

::: solution exr:pean-binary-lean
Mỗi số hạng là một hàm của một tọa độ, hợp với phép chiếu `continuous_apply n`, và một hàm trên không gian rời rạc `Bool` thì liên tục. Các số hạng bị chặn bởi $2^{-n}$, một dãy khả tổng.

```lean
import Mathlib

noncomputable def binaryMap (b : ℕ → Bool) : ℝ :=
  ∑' n, (if b n then (1 / 2 : ℝ) ^ (n + 1) else 0)

theorem continuous_binaryMap : Continuous binaryMap := by
  have hc : ∀ n : ℕ, Continuous fun b : ℕ → Bool =>
      if b n then (1 / 2 : ℝ) ^ (n + 1) else 0 := fun n =>
    (continuous_of_discreteTopology (f := fun x : Bool =>
      if x then (1 / 2 : ℝ) ^ (n + 1) else 0)).comp (continuous_apply n)
  show Continuous fun b : ℕ → Bool => ∑' n, (if b n then (1 / 2 : ℝ) ^ (n + 1) else 0)
  refine continuous_tsum hc summable_geometric_two (fun n b => ?_)
  have h1 : (0 : ℝ) ≤ (1 / 2) ^ (n + 1) := by positivity
  have h2 : ((1 : ℝ) / 2) ^ (n + 1) ≤ (1 / 2) ^ n :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.le_succ n)
  split_ifs
  · rw [Real.norm_eq_abs, abs_of_nonneg h1]; exact h2
  · rw [norm_zero]; positivity
```

Mathlib có cùng ánh xạ này với giá trị trong $I$ dưới tên `Real.fromBinary`, và tính liên tục của nó dưới tên `Real.fromBinary_continuous`.
:::
