---
title: "Đường cong Hilbert"
source: content/G27-dimension-and-continua/01-peano-curves/02-pean-hilbert.md
source_hash: "fcce3c5a"
translator: agent
reviewed_by: ""
---

Năm 1891 Hilbert làm đơn giản đường cong Peano [@hilbert1891]. Ông cắt hình vuông thành bốn hình vuông và cắt đoạn thành bốn đoạn. Đường cong chạy qua các hình vuông theo thứ tự của các đoạn, với cùng quy tắc ấy bên trong mỗi hình vuông. Mục này biến hình vẽ của ông thành điểm bất động của một ánh xạ co. Điểm bất động liên tục ngay từ cách dựng, và các tính chất của nó suy ra từ một đẳng thức.

## Bốn ánh xạ và một ánh xạ co

Hình vuông $I^2$ là hợp của bốn hình vuông cạnh $\tfrac12$. Ta đánh số chúng là $0$ (dưới bên trái), $1$ (trên bên trái), $2$ (trên bên phải) và $3$ (dưới bên phải). Cho $w_0, w_1, w_2, w_3 \colon \mathbb{R}^2 \to \mathbb{R}^2$ là các ánh xạ

$$ \begin{aligned} w_0(x, y) &= \big( \tfrac{y}{2}, \tfrac{x}{2} \big), & w_1(x, y) &= \big( \tfrac{x}{2}, \tfrac{y}{2} + \tfrac12 \big), \\ w_2(x, y) &= \big( \tfrac{x}{2} + \tfrac12, \tfrac{y}{2} + \tfrac12 \big), & w_3(x, y) &= \big( 1 - \tfrac{y}{2}, \tfrac12 - \tfrac{x}{2} \big). \end{aligned} $$

Mỗi $w_i$ là một phép đồng dạng tỉ số $\tfrac12$: nó nhân mọi khoảng cách với $\tfrac12$. Nó ánh xạ $I^2$ lên hình vuông số $i$. Với $a = (0, 0)$ và $b = (1, 0)$, ta có

$$ \begin{aligned} w_0(a) &= a, & w_0(b) &= w_1(a) = (0, \tfrac12), & w_1(b) &= w_2(a) = (\tfrac12, \tfrac12), \\ w_3(b) &= b, & w_2(b) &= w_3(a) = (1, \tfrac12). \end{aligned} $$ {#eq:pean-joins}

Vậy một đường đi từ $a$ đến $b$, được chép vào bốn hình vuông bởi bốn ánh xạ, cho bốn đường đi nối tiếp nhau, điểm cuối của đường này là điểm đầu của đường sau.

Cho $\mathcal{P}$ là tập các ánh xạ $\gamma \colon I \to I^2$ với $\gamma(0) = a$ và $\gamma(1) = b$, với mêtric $d_\infty(\gamma, \gamma') = \sup_t \lvert \gamma(t) - \gamma'(t) \rvert$. Không gian này đầy đủ: một dãy Cauchy hội tụ theo từng tọa độ nhờ @thm:nsp-ck-banach, và giới hạn vẫn nằm trong $\mathcal{P}$. Với $\gamma \in \mathcal{P}$, định nghĩa $\Phi \gamma \colon I \to I^2$ bởi

$$ (\Phi \gamma)(t) = w_i \big( \gamma(4t - i) \big) \qquad \text{với } t \in \big[ \tfrac{i}{4}, \tfrac{i+1}{4} \big], \ i = 0, 1, 2, 3 . $$ {#eq:pean-phi}

Tại $t = \tfrac{i+1}{4}$, hai quy tắc cho $w_i(b)$ và $w_{i+1}(a)$, và hai giá trị này bằng nhau theo @eq:pean-joins. Vậy $\Phi \gamma$ được định nghĩa tốt, và nó liên tục theo bổ đề dán (@thm:tmap-pasting). Nó bắt đầu tại $w_0(a) = a$ và kết thúc tại $w_3(b) = b$, nên $\Phi \gamma \in \mathcal{P}$. Với $t$ trong phần tư thứ $i$, $\lvert (\Phi \gamma)(t) - (\Phi \gamma')(t) \rvert = \tfrac12 \lvert \gamma(4t - i) - \gamma'(4t - i) \rvert$, nên

$$ d_\infty(\Phi \gamma, \Phi \gamma') \le \tfrac12 \, d_\infty(\gamma, \gamma') . $$

Theo định lý điểm bất động Banach (@thm:cmap-banach), $\Phi$ có đúng một điểm bất động, và các ảnh lặp $\Phi^n \gamma$ của mỗi $\gamma \in \mathcal{P}$ hội tụ đều tới điểm đó.

::: definition def:pean-hilbert-curve (Đường cong Hilbert) {lean="none: Mathlib has no Hilbert curve; the tie waits for Math3/G27/Ch01Peano.lean"}
**Đường cong Hilbert** là ánh xạ duy nhất $H \colon I \to I^2$ với $H(0) = (0, 0)$, $H(1) = (1, 0)$ và $\Phi H = H$.
:::

## Các ô

Một từ là một chuỗi hữu hạn $w = i_1 i_2 \dots i_n$ các chữ số trong $\{0, 1, 2, 3\}$, có độ dài $n$. Đặt $S_w = w_{i_1} \circ w_{i_2} \circ \dots \circ w_{i_n}$, với $S_w$ là ánh xạ đồng nhất khi từ rỗng. Ô của $w$ là $Q_w = S_w(I^2)$, và khoảng thời gian của nó là

$$ J_w = \big[ \, 0.i_1 i_2 \dots i_n, \ 0.i_1 i_2 \dots i_n + 4^{-n} \big] \qquad \text{trong cơ số } 4 . $$

Các khoảng $J_w$ của các từ có độ dài $n$ cắt $I$ thành $4^n$ khoảng có độ dài $4^{-n}$, theo thứ tự của các từ khi xem chúng là các số trong cơ số $4$. Đẳng thức $\Phi H = H$ có nghĩa là $H(\tfrac{i + s}{4}) = w_i(H(s))$ với $s \in I$. Áp dụng nó $n$ lần, ta được

$$ H \big( 0.i_1 \dots i_n + 4^{-n} s \big) = S_w \big( H(s) \big) \qquad \text{với } s \in I . $$ {#eq:pean-self-similar}

Vậy $H$ chạy qua ô $Q_w$ trong khoảng thời gian $J_w$, và trên $J_w$ nó là một bản sao của toàn bộ đường cong, thu nhỏ theo tỉ số $2^{-n}$.

::: proposition prop:pean-hilbert-onto (Đường cong Hilbert lấp đầy hình vuông) {lean="none: Mathlib has no Hilbert curve; the tie waits for Math3/G27/Ch01Peano.lean"}
Cho $n \ge 0$.

1. Các ô $Q_w$ của các từ có độ dài $n$ là $4^n$ hình vuông $[\tfrac{p}{2^n}, \tfrac{p+1}{2^n}] \times [\tfrac{q}{2^n}, \tfrac{q+1}{2^n}]$, mỗi hình vuông đúng một lần, và $H(J_w) \subseteq Q_w$.
2. Các ô của hai khoảng thời gian liên tiếp có chung một cạnh.
3. $H$ ánh xạ $I$ lên $I^2$.
4. Với mọi $s, t \in I$,
$$ \lvert H(s) - H(t) \rvert \le 2 \sqrt{5} \, \lvert s - t \rvert^{1/2} . $$
Không có cận nào như vậy với số mũ lớn hơn $\tfrac12$.
:::

::: proof
*Phần 1.* Ánh xạ $w_i$ là một phép đồng dạng tỉ số $\tfrac12$ từ $I^2$ lên hình vuông $i$. Nó ánh xạ các đường của lưới bước $2^{1-n}$ thành các đường của lưới bước $2^{-n}$. Vậy nó ánh xạ một đối một các hình vuông lưới cạnh $2^{1-n}$ trong $I^2$ lên các hình vuông lưới cạnh $2^{-n}$ trong hình vuông $i$. Bằng quy nạp theo $n$, các ô $Q_{i u} = w_i(Q_u)$ với $u$ có độ dài $n - 1$ là các hình vuông lưới cạnh $2^{-n}$ trong hình vuông $i$, mỗi hình vuông đúng một lần. Bốn giá trị của $i$ cho tất cả $4^n$ hình vuông lưới. Vì $H(I) \subseteq I^2$, @eq:pean-self-similar cho $H(J_w) = S_w(H(I)) \subseteq S_w(I^2) = Q_w$.

*Phần 2.* Ta dùng quy nạp theo $n$. Với $n = 1$, bốn hình vuông đến theo thứ tự dưới bên trái, trên bên trái, trên bên phải, dưới bên phải, và hai hình vuông liên tiếp có chung một cạnh. Cho $n \ge 2$, và cho $w$ và $w'$ là hai từ liên tiếp có độ dài $n$. Nếu chúng bắt đầu bằng cùng một chữ số, tức là $w = i u$ và $w' = i u'$ với $u, u'$ liên tiếp, thì $Q_w = w_i(Q_u)$ và $Q_{w'} = w_i(Q_{u'})$ có chung một cạnh, vì $Q_u$ và $Q_{u'}$ có chung một cạnh và $w_i$ là một phép đồng dạng. Nếu không, $w = i 3 \dots 3$ và $w' = (i+1) 0 \dots 0$. Theo phần 1, $Q_{3 \dots 3}$ là hình vuông lưới chứa $H(1) = b$, tức là hình vuông ở góc $b$ của $I^2$. Vậy $Q_w = w_i(Q_{3 \dots 3})$ là ô cạnh $2^{-n}$ ở góc $p = w_i(b)$ của hình vuông $i$. Tương tự, $Q_{w'}$ là ô ở góc $w_{i+1}(a) = p$ của hình vuông $i + 1$. Theo @eq:pean-joins, $p$ là một góc chung của các hình vuông $i$ và $i + 1$, ở một đầu của cạnh chung của chúng. Hai ô là ảnh gương của nhau qua đường thẳng chứa cạnh này, nên chúng có chung một cạnh.

*Phần 3.* Tập $H(I)$ compact, nên nó đóng. Theo phần 1, nó giao mọi hình vuông lưới cạnh $2^{-n}$, với mọi $n$, nên mọi điểm của $I^2$ cách $H(I)$ không quá $\sqrt{2} \cdot 2^{-n}$. Vậy $H(I)$ trù mật trong $I^2$ và đóng, nên $H(I) = I^2$.

*Phần 4.* Cho $s < t$, và lấy $n \ge 0$ với $4^{-n-1} < t - s \le 4^{-n}$. Thời điểm $s$ nằm trong một khoảng $J_w$ có độ dài $4^{-n}$, và $t \le s + 4^{-n}$, nên $t$ nằm trong $J_w$ hoặc trong khoảng kế tiếp $J_{w'}$. Theo phần 2, hợp $Q_w \cup Q_{w'}$ là một hình chữ nhật có các cạnh $2^{-n}$ và $2^{1-n}$, với đường kính $\sqrt{5} \cdot 2^{-n}$. Theo phần 1, $H(s)$ và $H(t)$ nằm trong hợp này. Vậy

$$ \lvert H(s) - H(t) \rvert \le \sqrt{5} \cdot 2^{-n} = 2 \sqrt{5} \cdot (4^{-n-1})^{1/2} < 2 \sqrt{5} \, (t - s)^{1/2} . $$

Với khẳng định cuối, theo @eq:pean-self-similar hai đầu của $J_w$ được ánh xạ tới $S_w(a)$ và $S_w(b)$, hai điểm cách nhau $2^{-n}$, trong khi hai thời điểm cách nhau $4^{-n}$. Một cận $C \lvert s - t \rvert^{\alpha}$ với $\alpha > \tfrac12$ sẽ cho $2^{-n} \le C \, 4^{-n \alpha}$ với mọi $n$, điều này sai khi $n$ lớn.
:::

Chương trình `curves` kiểm tra cận của phần 4 trên mọi cặp thời điểm $k / 4^5$. Giá trị lớn nhất của $\lvert H(s) - H(t) \rvert^2 / \lvert s - t \rvert$ ở đó là $\tfrac{14}{3}$, thấp hơn nhiều so với $20$, nên hằng số của ta không phải là hằng số tốt nhất.

::: example ex:pean-hilbert-steps (Bốn bước của đường cong Hilbert)
Nối tâm của các ô của các từ có độ dài $n$ theo thứ tự của các từ. Ta được đường gấp khúc các tâm thứ $n$. @fig:pean-hilbert vẽ các đường gấp khúc này với $n = 1, 2, 3, 4$. Viết $(i, j)$ cho ô $[i 2^{-n}, (i+1) 2^{-n}] \times [j 2^{-n}, (j+1) 2^{-n}]$. Với $n = 1$, thứ tự là $(0,0), (0,1), (1,1), (1,0)$. Với $n = 2$, thứ tự là $(0,0), (1,0), (1,1), (0,1)$, rồi $(0,2), (0,3), (1,3), (1,2)$, rồi $(2,2), (2,3), (3,3), (3,2)$, rồi $(3,1), (2,1), (2,0), (3,0)$. Khối đầu tiên là thứ tự của $n = 1$ với $x$ và $y$ đổi chỗ cho nhau, như $w_0$ quy định. Theo @eq:pean-self-similar, giá trị tại đầu của $J_w$ là $H(0.i_1 \dots i_n) = S_w(a)$. Vậy $H(\tfrac{k}{16})$ với $k = 0, 1, 2, 3, 4$ là $(0, 0)$, $(\tfrac14, 0)$, $(\tfrac14, \tfrac14)$, $(\tfrac14, \tfrac12)$ và $(0, \tfrac12)$. Với một thời điểm có các chữ số lặp lại, giá trị tại phần lặp là một điểm bất động. Chẳng hạn, $\tfrac13 = 0.111\dots$ trong cơ số $4$, và $H(\tfrac13)$ là điểm bất động $(0, 1)$ của $w_1$. Tương tự, $H(\tfrac23) = (1, 1)$, điểm bất động của $w_2$. Khi đó $H(\tfrac16) = w_0(H(\tfrac23)) = (\tfrac12, \tfrac12)$, và cũng có $H(\tfrac12) = w_2(a) = (\tfrac12, \tfrac12)$ và $H(\tfrac56) = w_3(H(\tfrac13)) = (\tfrac12, \tfrac12)$. Tâm của hình vuông là giá trị tại ba thời điểm.
:::

::: figure fig:pean-hilbert {fig=g27-pean-hilbert width=0.95}
Các đường gấp khúc các tâm của đường cong Hilbert với $n = 1, 2, 3, 4$. Lưới xám cho thấy các ô cạnh $2^{-n}$. Mỗi đường gấp khúc bắt đầu trong ô ở góc dưới bên trái và kết thúc trong ô ở góc dưới bên phải, và hai ô liên tiếp có chung một cạnh.
:::

## Không có song ánh liên tục

Đường cong Hilbert nhận một số giá trị nhiều hơn một lần. Điều này không tránh được.

::: proposition prop:pean-no-bijection (Không có song ánh liên tục từ đoạn lên hình vuông) {lean="none: this library has not stated it yet"}
Không tồn tại song ánh liên tục $f \colon I \to I^2$.
:::

::: proof
Giả sử $f$ là một song ánh như vậy. Đoạn là compact và $I^2$ là Hausdorff, nên $f$ là một phép đồng phôi theo @thm:tcpt-homeomorphism. Đặt $p = f(\tfrac12)$. Không gian $I \setminus \{ \tfrac12 \}$ có hai thành phần, $[0, \tfrac12)$ và $(\tfrac12, 1]$. Không gian $I^2 \setminus \{ p \}$ liên thông. Hai điểm $u, v$ của nó được nối bởi đoạn thẳng $[u, v]$ nếu đoạn này không đi qua $p$. Nếu không, chúng được nối bởi hai đoạn thẳng $[u, z]$ và $[z, v]$, với $z$ là một điểm của $I^2$ nằm ngoài đường thẳng qua $u$ và $v$. Điều này mâu thuẫn với @prop:mcon-cut-points.
:::

Mục 1.5 chỉ ra những không gian mêtric compact nào là ảnh của $I$: đó là các không gian liên thông và liên thông địa phương.

::: check chk:pean-hilbert
1. Tìm $H(\tfrac34)$ và $H(\tfrac{1}{12})$. Dùng $\tfrac{1}{12} = 0.0111\dots$ trong cơ số $4$.
2. Chứng minh của phần 3 dùng việc $H(I)$ đóng. Điều đó đến từ đâu?
3. Có song ánh liên tục nào từ $I$ lên một đường tròn không? Từ $[0, 1)$ lên một đường tròn thì sao?
:::
