---
title: "Lời giải"
source: content/G17-geometric-group-theory/07-amenability/solutions.md
source_hash: "21611328"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:amen-opening
1. Ba. Theo @prop:amen-tree-boundary, $16 = 2 \cdot 5 + 2c$, nên $c = 3$.
2. Với $\pm 1$, có hai cạnh đi ra khỏi tập này. Với $\pm 1$ và $\pm 2$, có sáu cạnh đi ra khỏi nó. Ở bên phải, đó là các cạnh $n - 1 \to n$, $n - 1 \to n + 1$ và $n - 2 \to n$, và ở bên trái có thêm ba cạnh.
3. Giả sử mỗi điểm nhận ít nhất hai đồng xu. Khi đó hình vuông $F$ gồm $n^2$ điểm nhận $2n^2$ đồng xu, và chúng đến từ các điểm của hình vuông gồm $(n + 2k)^2$ điểm bao quanh nó. Với $n$ lớn, ta có $(n + 2k)^2 < 2n^2$, mâu thuẫn.
:::

::: answer chk:amen-isoperimetric
1. Hai số bằng nhau, vì $s = 1$ không cho cạnh nào đi ra khỏi một tập. Chỉ có số $|S|$ thay đổi, nên $h(G, S)/|S|$ trở nên nhỏ hơn.
2. Tập $F = \{ 0, 1, \dots, 2n - 1 \} \times \mathbb{Z}/2$ có $4n$ phần tử, và có bốn cạnh đi ra khỏi nó, hai cạnh ở mỗi đầu.
3. Tập $f^{-1}(F)$ có thể rỗng hoặc nhỏ, vì $f$ không nhất thiết đạt đến các điểm của $F$. Tập $E$ có ít nhất $|F| / b_H(C)$ phần tử.
:::

::: answer chk:amen-measures
1. Độ đo thứ nhất là $\frac13$, vì ba ảnh tịnh tiến của tập các bội của $3$ chia $\mathbb{Z}$ thành ba phần rời nhau. Các số dương và các số âm gộp lại là mọi số trừ $0$, và $\{ 0 \}$ có độ đo $0$. Vậy câu trả lời thứ hai là $1$.
2. Có đúng một. Mọi phần tử có cùng độ đo, nên $\mu(A) = |A| / |G|$.
3. Chứng minh cần $|\partial F| \leq \frac1n|F|$. Các hình cầu của $F_2$ có $|\partial B(n)| > 2|B(n)|$, nên giới hạn của các trung bình cộng không nhất thiết bất biến. Theo @ex:amen-first, không có tập nào khác giúp được.
:::

::: answer chk:amen-tarski
1. Giả sử mỗi giá trị được nhận ít nhất hai lần. Khi đó $n$ giá trị $0, \dots, n - 1$ được nhận tại ít nhất $2n$ điểm, và mọi điểm này nằm giữa $-k$ và $n - 1 + k$. Vậy $2n \leq n + 2k$, và điều này sai khi $n > 2k$.
2. Tập $N(1)$ không hữu hạn. Kết luận không đúng: các cặp $N(x)$ với $x \geq 2$ dùng hết mọi điểm của $Y$, nên không còn điểm nào cho $1$. Điều kiện $|N(K)| \geq 2|K|$ đúng với mỗi tập hữu hạn $K$.
3. Có một tập $A_w$ và một tập $B_w$ với mỗi $w \in B(k)$. Vậy có không quá $2b(k)$ mảnh.
:::

::: answer chk:amen-closure
1. Nhóm này là amenable. Nó là hợp của các nhóm hữu hạn gồm các hoán vị của $\{ 1, \dots, n \}$, nên phần 4 của @thm:amen-closure áp dụng được. Nó không hữu hạn sinh, vì hữu hạn phần tử của nó nằm trong một trong các nhóm hữu hạn này.
2. Có. Nếu $G$ là amenable, thì mọi nhóm con của nó sẽ là amenable theo phần 1.
3. Độ đo đó là $\frac14$. Đặt $A = 4\mathbb{Z}$. Với $g = 0$, tập $A \cap N$ là một nửa của $N$, nên $f_A = \frac12$. Với $g = 1$, tập $(A - 1) \cap N$ là rỗng, nên $f_A = 0$. Trung bình cộng trên hai lớp kề là $\frac14$.
:::

::: answer chk:amen-kesten
1. Ở đây $h = 0$, vì $F = G$ không có biên. Vậy $\kappa = 0$, và $\|A\| = 1$ trong cả hai trường hợp. Mọi số trong @eq:amen-cheeger đều là $0$. Với $S = \{ s \}$, toán tử $A$ đổi chỗ hai giá trị của $f$, nên phổ của nó là $\{ 1, -1 \}$, và số $-1$ thuộc phổ. Với $S = \{ 1, s \}$, phổ là $\{ 1, 0 \}$.
2. Một tập hữu hạn có $c$ thành phần liên thông thì có $2m|F| - 2(|F| - c)$ cạnh đi ra khỏi nó, nên $h = 2m - 2$ và $\kappa = 1 - \frac1m$. Cận trên là $\sqrt{1 - \kappa^2} = \frac{\sqrt{2m - 1}}{m}$.
3. Hàm $1_G$ không thuộc $\ell^2(G)$. Các giá trị của nó thỏa mãn $A1_G = 1_G$ trong mỗi nhóm, dù amenable hay không.
:::

::: answer chk:amen-walks
1. Các từ $ss'$ với giá trị $1$ là các từ có $s' = s^{-1}$. Có $|S|$ từ như vậy, nên $p_2(1) = 1/|S|$.
2. Sau mỗi bước, vị trí có phân phối đều trên $G$, vì $x \mapsto xs$ với $s$ có phân phối đều cho mỗi phần tử đúng một lần. Vậy $p_n(1) = 1/|G|$ với $n \geq 1$. Các căn $|G|^{-1/2n}$ tiến đến $1$, và $\|A\| = 1$ với một nhóm hữu hạn.
3. Chúng là các cận dưới: $\|A\| \geq 0.6197$. Hữu hạn căn không thể chứng minh rằng $\|A\| < 1$, vì các căn sau có thể lớn hơn.
:::

::: answer chk:amen-beyond
1. Không. Một nhóm con của một nhóm amenable là amenable.
2. Trường hợp 1. Nhóm này giải được, vì các ma trận tam giác trên có đường chéo gồm toàn số một tạo thành một nhóm con chuẩn tắc với nhóm thương abel.
3. Với $4 \cdot 3^{n-1}$ từ $w$ có độ dài $n$, các điểm $w0$ đều khác nhau. Nếu mỗi phần tử sinh di chuyển mỗi điểm không quá $k$, thì các điểm này nằm giữa $-kn$ và $kn$. Vậy $4 \cdot 3^{n-1} \leq 2kn + 1$ với mọi $n$, và điều này sai.
:::

::: answer chk:amen-computing
1. Từ $\|A\| \leq \sqrt{1 - \kappa^2}$ ta được $\kappa \leq \sqrt{1 - 0.9604^2} = 0.2786\dots$, nên $h = 4\kappa \leq 1.115$. Hình hộp cho $h \leq 4810/10000 = 0.481$, và cận này tốt hơn.
2. Hàm $w_1$ bằng $1$ tại $1$ và tại $-1$, nên $c_2 = 2$. Hàm $w_2$ có các giá trị $1, 2, 1$ tại $-2, 0, 2$, nên $c_4 = 1 + 4 + 1 = 6$.
3. Có. Số này nói rằng $\|A\| \geq 0.97$, và chuẩn có thể là $0.98$.
:::

## Bài tập

::: solution exr:amen-cube
Mỗi mặt trong sáu mặt của hình lập phương bị $n^2$ cạnh cắt qua, mỗi điểm của mặt đó cho một cạnh. Vậy $|\partial F| = 6n^2$ và $|\partial F| / |F| = \frac6n$.
:::

::: solution exr:amen-product
Nhóm này có nhóm con $F_2 \times \{ 0 \}$, là một nhóm tự do hạng $2$. Theo @cor:amen-free-subgroup, nó không amenable. Trong phần 3 của @thm:amen-closure, nhóm thương cũng phải là amenable, còn ở đây nhóm thương là $F_2$.
:::

::: solution exr:amen-tree-balls
Có $4 \cdot 3^{k-1}$ từ có độ dài $k \geq 1$. Vậy
$$ |B(r)| = 1 + 4 \cdot \frac{3^r - 1}{2} = 2 \cdot 3^r - 1 . $$
Hình cầu này liên thông, nên theo @prop:amen-tree-boundary, $|\partial B(r)| = 2|B(r)| + 2 = 4 \cdot 3^r$. Tỉ số là
$$ \frac{4 \cdot 3^r}{2 \cdot 3^r - 1} = 2 + \frac{2}{2 \cdot 3^r - 1} , $$
và nó tiến đến $2$. Các cạnh đi ra khỏi hình cầu đi từ $4 \cdot 3^{r-1}$ từ có độ dài $r$ đến các từ dài hơn, mỗi từ có ba cạnh. Với $r \geq 1$, điều này lại cho $4 \cdot 3^r$.
:::

::: solution exr:amen-squares
Cho $k \neq 0$. Nếu $x^2 = y^2 + k$ với $x, y \geq 0$, thì $(x - y)(x + y) = k$. Chỉ có hữu hạn cách viết $k$ thành một tích, nên $Q \cap (Q + k)$ là hữu hạn. Theo @ex:amen-integers, các tập hữu hạn có độ đo $0$.

Lấy $n$ ảnh tịnh tiến $Q, Q + 1, \dots, Q + n - 1$. Hai tập bất kỳ trong số đó có giao là một tập hữu hạn. Bỏ khỏi mỗi tập hữu hạn điểm nằm trong một tập khác. Các tập còn lại rời nhau và vẫn có độ đo $\mu(Q)$. Vậy $n\mu(Q) \leq 1$ với mỗi $n$, và $\mu(Q) = 0$.
:::

::: solution exr:amen-two-normal
Tích $MN$ là một nhóm con vì $N$ chuẩn tắc, và $N$ là chuẩn tắc trong đó. Ánh xạ $M \to MN/N$, $m \mapsto mN$, là toàn ánh với hạt nhân $M \cap N$. Vậy $MN/N \cong M/(M \cap N)$ là một nhóm thương của nhóm amenable $M$, và nó là amenable theo phần 2 của @thm:amen-closure. Vì $N$ là amenable, $MN$ là amenable theo phần 3. Ta chỉ dùng điều kiện $N$ chuẩn tắc.
:::

::: solution exr:amen-return-integers
Một từ độ dài $2n$ theo $1$ và $-1$ có giá trị $0$ khi và chỉ khi có đúng $n$ chữ cái là $1$. Vậy $p_{2n}(1) = \binom{2n}{n} 4^{-n}$. Theo @thm:stirling, thương của $n!$ và $\sqrt{2\pi n} \, (n/e)^n$ tiến đến $1$. Vậy số
$$ \binom{2n}{n} 4^{-n} = \frac{(2n)!}{(n!)^2 \, 4^n} \quad \text{chia cho} \quad \frac{\sqrt{4\pi n} \, (2n/e)^{2n}}{2\pi n \, (n/e)^{2n} \, 4^n} = \frac{1}{\sqrt{\pi n}} $$
cũng tiến đến $1$. Đó là điều cần chứng minh.

Theo @thm:amen-return, $\|A\| = \lim p_{2n}(1)^{1/2n}$. Căn bậc $2n$ của $1/\sqrt{\pi n}$ tiến đến $1$, nên $\|A\| = 1$. Điều này phù hợp với @thm:amen-kesten, vì $\mathbb{Z}$ là amenable.
:::

::: solution exr:amen-sl2
*Chứng minh thứ nhất.* Các ma trận trong @ex:hypg-sanov thuộc $SL(2, \mathbb{Z})$ và sinh ra một nhóm tự do hạng $2$. Dùng @cor:amen-free-subgroup.

*Chứng minh thứ hai.* Đặt $G = SL(2, \mathbb{Z})$, và giả sử $\mu$ là một độ đo bất biến trên $G$. Đặt $v = (1, 0)$, và gọi $X = Gv$ là quỹ đạo của nó. Với $E \subseteq X$, đặt
$$ \nu(E) = \mu(\{ g \in G : gv \in E \}) . $$
Đây là một độ đo cộng tính hữu hạn trên $X$ với $\nu(X) = 1$. Với $u \in G$, tập $\{ g : gv \in uE \}$ là $u\{ g : gv \in E \}$, nên $\nu(uE) = \nu(E)$.

Gọi $U$ là tập các điểm $(x, y) \in X$ với $|x| > |y|$, và $V$ là tập các điểm với $|x| < |y|$. Đặt $a^n(x, y) = (x + 2ny, y)$ và $b^n(x, y) = (x, y + 2nx)$. Với $(x, y) \in V$ và $n \neq 0$, ta có $|x + 2ny| \geq 2|y| - |x| > |y|$, nên $a^nV \subseteq U$. Nói riêng, $a^nV$ và $V$ rời nhau. Vậy các tập $a^nV$ với $n \in \mathbb{Z}$ đôi một rời nhau: một điểm chung của $a^mV$ và $a^nV$ cho một điểm chung của $V$ và $a^{n-m}V$. Mọi tập này có độ đo $\nu(V)$. Do đó $n\nu(V) \leq 1$ với mỗi $n$, và $\nu(V) = 0$. Theo cùng một cách, các tập $b^nU$ cho thấy $\nu(U) = 0$.

Các điểm còn lại của $X$ có $|x| = |y|$. Một vectơ trong $X$ là cột thứ nhất của một ma trận có định thức $1$, nên $x$ và $y$ nguyên tố cùng nhau. Vậy có không quá bốn điểm như vậy, là $(\pm 1, \pm 1)$. Quỹ đạo $X$ là vô hạn, vì nó chứa mọi $(1, 2n)$. Nhóm $G$ đưa mỗi điểm của $X$ đến mỗi điểm khác, nên mọi điểm có cùng độ đo, và độ đo đó là $0$. Tổng cộng, ta được $\nu(X) = 0$, mâu thuẫn.
:::

::: solution exr:amen-finite-normal
Nếu $G$ là amenable, thì $G/N$ cũng vậy, theo phần 2 của @thm:amen-closure. Một nhóm hữu hạn $N$ là amenable, với độ đo $|A| / |N|$. Vậy nếu $G/N$ là amenable, thì $G$ cũng vậy, theo phần 3.
:::

::: solution exr:amen-solvable-sets
Cho $g(u) = 2^ku + d$. Khi đó $ga(u) = 2^ku + d + 2^k$ và $gt(u) = 2^{k+1}u + d$. Vậy phép nhân bên phải với $a^{\pm 1}$ thay đổi $d$ một lượng $\pm 2^k$, và phép nhân bên phải với $t^{\pm 1}$ thay đổi $k$ một lượng $\pm 1$. Gọi $F_n$ là tập các cặp
$$ (k, d) , \qquad 0 \leq k < n , \qquad d \in \mathbb{Z} , \ 0 \leq d < 2^n . $$
Tập này có $n2^n$ phần tử. Phần tử sinh $t$ chỉ đi ra khỏi $F_n$ từ $k = n - 1$, và $t^{-1}$ chỉ đi ra từ $k = 0$. Đó là $2 \cdot 2^n$ cạnh. Với một $k$ cố định, phần tử sinh $a$ đi ra khỏi $F_n$ đúng từ $2^k$ số $d$ với $2^n - 2^k \leq d < 2^n$, và $a^{-1}$ đi ra đúng từ $2^k$ số với $0 \leq d < 2^k$. Đó là $2 \sum_{k=0}^{n-1} 2^k = 2(2^n - 1)$ cạnh. Vậy
$$ \frac{|\partial F_n|}{|F_n|} = \frac{4 \cdot 2^n - 2}{n2^n} = \frac{4 - 2^{1-n}}{n} \leq \frac4n . $$
:::

::: solution exr:amen-compact
*Độ đo.* Cho $\mu$ là một độ đo cộng tính hữu hạn bất biến trên $G$, và chọn $x_0 \in X$. Với một hàm liên tục $f \colon X \to \mathbb{R}$, hàm $g \mapsto f(gx_0)$ bị chặn, vì $X$ là compact. Đặt
$$ \Lambda(f) = \int_G f(gx_0) \, d\mu(g) , $$
là tích phân của @lem:amen-integral. Khi đó $\Lambda$ là tuyến tính, $\Lambda(1) = 1$, và $\Lambda(f) \geq 0$ nếu $f \geq 0$, vì $\Lambda(-f) \leq \sup(-f) \leq 0$. Theo @thm:rmk-riesz, có đúng một độ đo Radon $\nu$ trên $X$ với $\Lambda(f) = \int f \, d\nu$ với mọi hàm liên tục $f$, và $\nu(X) = \Lambda(1) = 1$.

Với $u \in G$, đặt $f_u(x) = f(ux)$. Hàm $g \mapsto f_u(gx_0) = f(ugx_0)$ có cùng tích phân với $g \mapsto f(gx_0)$ theo @lem:amen-integral. Vậy $\Lambda(f_u) = \Lambda(f)$. Đặt $\nu_u(E) = \nu(u^{-1}E)$. Đây cũng là một độ đo Radon, vì $u$ là một phép đồng phôi, và $\int f \, d\nu_u = \int f_u \, d\nu = \Lambda(f)$. Do tính duy nhất, $\nu_u = \nu$ với mọi $u$. Vậy $\nu(u^{-1}E) = \nu(E)$ với mọi $u \in G$ và mọi tập Borel $E$.

*Nhóm tự do.* Gọi $X$ là tập các từ rút gọn vô hạn $x = s_1s_2s_3 \cdots$ theo $a^{\pm 1}, b^{\pm 1}$. Đó là một tập con đóng của không gian compact gồm mọi dãy chữ cái, và không gian này có một mêtric. Một từ rút gọn tác động bằng phép nhân từ bên trái và phép giản ước. Một phần tử sinh thay đổi hữu hạn chữ cái đầu tiên, nên nó tác động liên tục, và nghịch đảo của nó cũng vậy. Gọi $C(s)$ là tập các từ bắt đầu bằng $s$. Các tập này vừa mở vừa đóng, và bốn tập đó chia $X$ thành bốn phần rời nhau.

Giả sử $\nu$ là một độ đo xác suất trên $X$ mà $F_2$ bảo toàn. Tập $aC(a^{-1})$ chứa đúng các từ không bắt đầu bằng $a$. Vậy $\nu(C(a^{-1})) = 1 - \nu(C(a))$. Theo cùng một cách, $\nu(C(b^{-1})) = 1 - \nu(C(b))$. Khi đó tổng của cả bốn số là $2$, nhưng nó phải là $1$. Đây là một mâu thuẫn.
:::

::: solution exr:amen-four-pieces
*Ít nhất bốn.* Cho $G = g_1A_1 \cup \dots \cup g_mA_m = h_1B_1 \cup \dots \cup h_nB_n$ với các mảnh rời nhau. Nếu $m = 1$, thì $A_1 = g_1^{-1}G = G$, nên mọi $B_j$ đều rỗng và không thể phủ $G$. Vậy $m \geq 2$, và theo cùng một cách, $n \geq 2$.

*Đúng bốn.* Bây giờ $m = n = 2$. Nhân đẳng thức thứ nhất từ bên trái với $g_1^{-1}$ và đẳng thức thứ hai với $h_1^{-1}$. Với $a = g_1^{-1}g_2$ và $b = h_1^{-1}h_2$, ta được
$$ G = A_1 \cup aA_2 = B_1 \cup bB_2 . $$
Cho $x \notin A_1$. Khi đó $x \in aA_2$, nên $a^{-1}x \in A_2$. Cho $x \notin A_2$. Khi đó $ax \notin aA_2$, nên $ax \in A_1$. Vậy
$$ a(G \setminus A_2) \subseteq A_1 , \qquad a^{-1}(G \setminus A_1) \subseteq A_2 . $$
Đặt $A = A_1 \cup A_2$ và $B = B_1 \cup B_2$. Hai tập này rời nhau và khác rỗng. Ta có $B \subseteq G \setminus A_2$, nên $a(B) \subseteq A_1$. Tập $A_1$ cũng nằm trong $G \setminus A_2$, nên $a(A_1) \subseteq A_1$. Theo quy nạp, $a^n(B) \subseteq A_1$ với mọi $n \geq 1$. Theo cùng một cách, $a^{-n}(B) \subseteq A_2$ với $n \geq 1$. Vậy $a^n(B) \subseteq A$ với mọi $n \neq 0$. Với $b$, $B_1$ và $B_2$, ta được $b^n(A) \subseteq B$ với mọi $n \neq 0$. Theo @lem:hypg-ping-pong, áp dụng cho tác động của $G$ lên chính nó từ bên trái, $a$ và $b$ là một cơ sở của một nhóm tự do hạng $2$.
:::

::: solution exr:amen-chou
Một *thương con* của một nhóm $G$ là một nhóm thương $K/L$ của một nhóm con $K$ của $G$. Một thương con của một thương con của $G$ đẳng cấu với một thương con của $G$. Gọi $\mathcal{C}$ là lớp mọi nhóm $G$ có tính chất sau: mỗi thương con hữu hạn sinh của $G$ mà mỗi phần tử có cấp hữu hạn đều là hữu hạn. Ta chứng tỏ rằng $\mathcal{C}$ đóng theo nghĩa của @def:amen-elementary và chứa các nhóm hữu hạn và các nhóm abel. Khi đó mọi nhóm amenable sơ cấp đều thuộc $\mathcal{C}$. Nhóm $G$ của bài tập là một thương con của chính nó, nên nó hữu hạn.

*Các nhóm hữu hạn và các nhóm abel.* Một thương con của một nhóm hữu hạn là hữu hạn. Một thương con của một nhóm abel là abel. Nếu nó có hữu hạn phần tử sinh và chúng có cấp hữu hạn, thì nó hữu hạn.

*Các nhóm con và các nhóm thương.* Các thương con của chúng là các thương con của nhóm ban đầu.

*Các hợp.* Cho $G$ là hợp của các nhóm trong $\mathcal{C}$ sao cho hai nhóm bất kỳ trong số đó nằm trong một nhóm thứ ba. Cho $K/L$ là một thương con hữu hạn sinh mà mỗi phần tử có cấp hữu hạn. Chọn hữu hạn phần tử của $K$ mà các lớp của chúng sinh ra $K/L$, và gọi $K_0$ là nhóm con mà chúng sinh ra. Khi đó $K_0$ nằm trong một nhóm của hợp, và $K_0/(K_0 \cap L) \cong K_0L/L = K/L$. Vậy $K/L$ đẳng cấu với một thương con của một nhóm trong $\mathcal{C}$, và nó hữu hạn.

*Các mở rộng.* Cho $N$ là một nhóm con chuẩn tắc của $G$ sao cho $N$ và $G/N$ thuộc $\mathcal{C}$. Cho $Q = K/L$ là một thương con hữu hạn sinh của $G$ mà mỗi phần tử có cấp hữu hạn. Gọi $M$ là ảnh của $K \cap N$ trong $Q$. Đó là một nhóm con chuẩn tắc của $Q$.

- Nhóm thương $Q/M$ là $K/((K \cap N)L)$. Nó là một nhóm thương của $K/(K \cap N) \cong KN/N$, là một nhóm con của $G/N$. Vậy $Q/M$ là một thương con của $G/N$. Nó hữu hạn sinh, và mỗi phần tử có cấp hữu hạn. Vậy nó hữu hạn.
- Do đó $M$ có chỉ số hữu hạn trong nhóm hữu hạn sinh $Q$. Theo @prop:qiso-first, một nhóm con có chỉ số hữu hạn là hữu hạn sinh, nên $M$ cũng vậy.
- Nhóm $M \cong (K \cap N)/(L \cap N)$ là một thương con của $N$, và mỗi phần tử có cấp hữu hạn. Vậy nó hữu hạn.

Do đó $Q$ hữu hạn, và $G$ thuộc $\mathcal{C}$.

*Nhóm Grigorchuk.* Theo @thm:grow-grigorchuk, $\mathfrak{G}$ là vô hạn, và mỗi phần tử có cấp hữu hạn. Nhóm này được sinh bởi $a, b, c, d$. Vậy nó không amenable sơ cấp. Theo @thm:grow-intermediate, sự tăng trưởng của nó là dưới hàm mũ, nên nó là amenable theo @prop:amen-growth.
:::

::: solution exr:amen-ball-norms
Hàm `BallNorm` của gói `examples/G17/amenable` lập danh sách các phần tử của $B(R)$ và lặp $f \mapsto \frac12(f + Af)$ trên hình cầu, bắt đầu từ một hàm hằng. Ma trận của ánh xạ này là đối xứng với các trị riêng thuộc $[0, 1]$. Mọi phần tử của ma trận ít nhất là $0$, và hình cầu liên thông. Vậy trị riêng lớn nhất là trị riêng đơn và có một vectơ riêng dương, và thương $\langle Af, f \rangle / \langle f, f \rangle$ tiến đến $\lambda_R$. Ở mỗi bước, thương này là một cận dưới của $\lambda_R$.

Với $F_2$, mọi phép quay của cây cố định $1$ đều bảo toàn $A$ và hình cầu. Vectơ riêng dương là duy nhất, sai khác một nhân tử, nên nó chỉ phụ thuộc vào $|x|$. Đặt $f(x) = \phi_j$ khi $|x| = j$. Khi đó
$$ (Af)_0 = \phi_1 , \qquad (Af)_j = \tfrac14 \phi_{j-1} + \tfrac34 \phi_{j+1} \quad (1 \leq j < R) , \qquad (Af)_R = \tfrac14 \phi_{R-1} . $$
Đây là một ma trận có $R + 1$ hàng. Các kết quả như sau.

| $R$ | Heisenberg | $F_2$ |
| --- | --- | --- |
| 1 | 0.5000 | 0.5000 |
| 2 | 0.6614 | 0.6614 |
| 3 | 0.7334 | 0.7334 |
| 4 | 0.8197 | 0.7722 |
| 5 | 0.8623 | 0.7958 |
| 6 | 0.9001 | 0.8114 |
| 7 | 0.9219 | 0.8222 |
| 8 | 0.9405 | 0.8300 |
| 9 | 0.9511 | 0.8359 |
| 10 | 0.9604 | 0.8404 |

Với $R \leq 3$, hai cột bằng nhau, vì quan hệ ngắn nhất của nhóm Heisenberg có độ dài $8$. Các số $R^2(\|A\| - \lambda_R)$ với $R = 5$ và $R = 10$ là $3.44$ và $3.96$ đối với nhóm Heisenberg, và là $1.76$ và $2.56$ đối với $F_2$. Vậy trong cả hai nhóm, khoảng cách đến $\|A\|$ giảm gần như $1/R^2$. Với nhóm Heisenberg, ta thấy điều này từ các số trên, và với $F_2$, từ các dòng tiếp theo. Chỉ có giới hạn là khác nhau. Với $F_2$, đặt $\phi_j = 3^{-j/2}\psi_j$. Phương trình với $1 \leq j < R$ trở thành $\frac{\sqrt3}{4}(\psi_{j-1} + \psi_{j+1}) = \lambda\psi_j$. Hàng cuối là chính phương trình đó cho $j = R$ với $\psi_{R+1} = 0$. Khi đó các nghiệm với $\lambda = \frac{\sqrt3}{2}\cos\theta$ là $\psi_j = \sin(\theta(R + 1 - j))$, sai khác một nhân tử. Số $\lambda$ lớn nhất có $\theta$ cỡ $\pi/R$, và $\frac{\sqrt3}{2}(1 - \cos\theta)$ có cỡ $1/R^2$.
:::

::: solution exr:amen-lean-gap
Bất đẳng thức này tương đương với $\sqrt3 \leq \frac74$, và điều này đúng vì $(\frac74)^2 = \frac{49}{16} > 3$.

```lean
theorem free_group_gap : (1 : ℝ) / 8 ≤ 1 - √3 / 2 := by
  have h : √3 ≤ 7 / 4 := Real.sqrt_le_iff.mpr ⟨by norm_num, by norm_num⟩
  linarith
```
:::
