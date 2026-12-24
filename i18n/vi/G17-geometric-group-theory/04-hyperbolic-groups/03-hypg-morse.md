---
title: "Các đường tựa trắc địa luôn ở gần"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/03-hypg-morse.md
source_hash: "3d43c8d3"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, một đường tựa trắc địa có thể đi rất xa đoạn thẳng nối hai đầu của nó (@prop:qiso-spiral). Trong một không gian hyperbolic thì không thể như vậy, vì một đường vòng quanh một hình cầu lớn có độ dài tăng theo hàm mũ. Một nửa đường tròn bán kính $D$ trong $\mathbb{H}^2$ có độ dài $\pi \sinh D$ (@fig:hypg-morse).

::: figure fig:hypg-morse {fig=g17-hypg-morse width=1.0}
(a) Một đường tựa trắc địa trong đĩa và đường trắc địa giữa hai đầu của nó. Vùng tô màu là lân cận bán kính $1$ của đường trắc địa. (b) Các đường vòng quanh các đĩa bán kính $1$, $2$ và $3$ có tâm trên một đường trắc địa. Độ dài của chúng là $3.69$, $11.39$ và $31.47$, còn các đường kính có độ dài $2$, $4$ và $6$.
:::

## Bổ đề Morse

Ở đây một đường đi là liên tục và có độ dài hữu hạn.

::: lemma lem:hypg-exponential (Đường đi ngắn thì đến gần)
Cho $X$ là $\delta$-hyperbolic, và cho $c$ là một đường đi từ $p$ đến $q$ có độ dài không quá $2^N$ với một số nguyên $N \geq 0$. Khi đó mỗi $x \in [p, q]$ cách ảnh của $c$ không quá $N\delta + \frac12$.
:::

::: proof
Nếu độ dài không quá $1$, thì $d(p, q) \leq 1$, và $x$ cách $p$ hoặc $q$ không quá $\frac12$. Ta tiếp tục bằng quy nạp. Cho $m$ là điểm chia $c$ thành hai nửa. Tam giác $p, m, q$ là tam giác mỏng, nên $x$ cách một điểm $x'$ của $[p, m]$ hoặc $[m, q]$ không quá $\delta$. Mỗi nửa có độ dài không quá $2^{N-1}$, nên $x'$ cách ảnh của $c$ không quá $(N-1)\delta + \frac12$.
:::

Một đường tựa trắc địa có thể có bước nhảy, nên ta thay nó bằng một đường đi.

::: lemma lem:hypg-taming (Đường tựa trắc địa và đường đi)
Cho $\gamma \colon [a, b] \to X$ là một đường tựa trắc địa với các hằng số $(L, C)$ trong một không gian trắc địa. Có một đường đi $c$ từ $\gamma(a)$ đến $\gamma(b)$ với các tính chất sau.

1. Mỗi điểm của $c$ cách một điểm nào đó của $\gamma$ không quá $L + C$, và mỗi điểm của $\gamma$ cách một điểm nào đó của $c$ không quá $L + C$.
2. Phần của $c$ giữa hai điểm bất kỳ $x, y$ của nó có độ dài không quá $k_1 d(x, y) + k_2$, trong đó $k_1 = L(L + C)$ và $k_2 = (L + C)(3L(L + C) + 2)$.
:::

::: proof
Các nút là $a$, $b$ và các số nguyên nằm giữa chúng. Cho $c$ gồm các đường trắc địa giữa ảnh của các nút liên tiếp. Mỗi đường trắc địa này có độ dài không quá $L + C$. Điều này cho tính chất 1.

Cho $m$ và $n$ là các nút phía ngoài của các đoạn chứa $x$ và $y$, sao cho phần của $c$ từ $\gamma(m)$ đến $\gamma(n)$ chứa cả hai điểm. Phần này có không quá $|m - n| + 2$ đoạn. Ngoài ra $d(\gamma(m), \gamma(n)) \leq d(x, y) + 2(L + C)$, nên ta có
$$ |m - n| \leq L\bigl( d(x, y) + 2(L + C) + C \bigr) \leq L \, d(x, y) + 3L(L + C) . $$
Nhân $|m - n| + 2$ với $L + C$.
:::

::: theorem thm:hypg-morse (Bổ đề Morse)
Với mọi $\delta \geq 0$, $L \geq 1$ và $C \geq 0$, có một số $R$ sao cho điều sau đây đúng. Cho $X$ là $\delta$-hyperbolic, cho $\gamma \colon [a, b] \to X$ là một đường tựa trắc địa với các hằng số $(L, C)$, và cho $[p, q]$ là một đường trắc địa từ $p = \gamma(a)$ đến $q = \gamma(b)$. Khi đó mỗi điểm của $[p, q]$ cách một điểm nào đó của $\gamma$ không quá $R$, và mỗi điểm của $\gamma$ cách một điểm nào đó của $[p, q]$ không quá $R$. Đây là **bổ đề Morse cho các đường tựa trắc địa**.
:::

::: proof
Lấy đường đi $c$ của @lem:hypg-taming. Cho $D$ là khoảng cách lớn nhất từ một điểm của $[p, q]$ đến ảnh của $c$, và cho $x$ là một điểm có khoảng cách này.

*Một cận cho $D$.* Cho $y \in [p, x]$ cách $x$ một khoảng $2D$, hoặc đặt $y = p$ nếu $d(p, x) < 2D$. Cho $y'$ là một điểm của $c$ với $d(y, y') \leq D$, và $y' = p$ nếu $y = p$. Lấy $z \in [x, q]$ và $z'$ theo cách tương tự. Ta đi từ $y$ trên một đường trắc địa đến $y'$, rồi dọc theo $c$ đến $z'$, rồi trên một đường trắc địa đến $z$. Đường đi này nằm ngoài hình cầu mở bán kính $D$ quanh $x$. Với $c$, điều này do cách chọn $D$, và với $y \neq p$, các điểm của $[y, y']$ cách $x$ ít nhất $2D - D$. Vì $d(y', z') \leq 6D$, độ dài của đường đi không quá $\Lambda = 2D + 6k_1D + k_2$. Cho $N$ là số nguyên nhỏ nhất với $N \geq 0$ và $2^N \geq \Lambda$. Vì $\Lambda \geq k_2 \geq 1$, ta có $N \leq \log_2 \Lambda + 1$. Theo @lem:hypg-exponential, ta có
$$ D \leq \delta \bigl( \log_2( (6k_1 + 2)D + k_2 ) + 1 \bigr) + \tfrac12 . $$ {#eq:hypg-morse-bound}
Vế phải tăng chậm hơn $D$. Vậy $D$ bị chặn bởi một số $D_0$ chỉ phụ thuộc vào $\delta, L, C$.

*Đường đi luôn ở gần $[p, q]$.* Cho $u$ là một điểm của $c$. Nó chia $c$ thành hai phần. Mỗi điểm của $[p, q]$ cách một trong hai phần không quá $D_0$, các điểm ứng với mỗi phần tạo thành một tập đóng, và hai tập này chứa $p$ và $q$. Vì $[p, q]$ liên thông, có một $w \in [p, q]$ cách một điểm $v_1$ của phần thứ nhất và một điểm $v_2$ của phần thứ hai không quá $D_0$. Khi đó $d(v_1, v_2) \leq 2D_0$, và $u$ nằm giữa chúng trên $c$. Vậy $u$ cách $v_1$ hoặc $v_2$ không quá $\frac12(2k_1D_0 + k_2)$, và cách $w$ không quá $D_0(1 + k_1) + \frac12 k_2$. Số $R = D_0(1 + k_1) + \frac12 k_2 + L + C$ có cả hai tính chất.
:::

::: corollary cor:hypg-invariant (Không gian hyperbolic và tựa đẳng cự)
Cho $f \colon X \to Y$ là một phép nhúng tựa đẳng cự giữa các không gian trắc địa với các hằng số $(L, C)$. Nếu $Y$ là $\delta$-hyperbolic, thì $X$ là hyperbolic với hằng số $L(2R + \delta + C)$, trong đó $R$ là số trong @thm:hypg-morse. Vậy nếu hai không gian trắc địa tựa đẳng cự với nhau, thì cả hai đều hyperbolic hoặc cả hai đều không hyperbolic.
:::

::: proof
Cho $p$ nằm trên cạnh $[x, y]$ của một tam giác $x, y, z$ trong $X$. Ánh xạ $f$ chuyển mỗi cạnh thành một đường tựa trắc địa với các hằng số $(L, C)$. Vậy $f(p)$ cách một điểm của $[f(x), f(y)]$ không quá $R$. Điểm này cách một điểm của $[f(y), f(z)]$ hoặc $[f(x), f(z)]$ không quá $\delta$. Điểm sau lại cách $f(q)$ không quá $R$, với một điểm $q$ của $[y, z]$ hoặc $[x, z]$. Vậy $d(f(p), f(q)) \leq 2R + \delta$ và $d(p, q) \leq L(2R + \delta + C)$. Câu cuối suy ra từ @prop:qiso-inverse.
:::

Vậy $\mathbb{R}^2$ không có phép nhúng tựa đẳng cự nào vào $\mathbb{H}^2$ hay vào một cây.

## Tia và đường trắc địa hai phía

Một tia là một đường trắc địa $[0, \infty) \to X$, và một đường trắc địa hai phía là một đường trắc địa $\mathbb{R} \to X$.

::: lemma lem:hypg-limit (Giới hạn của các đường trắc địa)
Cho $X$ là một không gian mêtric riêng, và cho $I$ là $[0, \infty)$ hoặc $\mathbb{R}$. Cho $c_n \colon I_n \to X$ là các đường trắc địa trên các khoảng $I_n \subseteq I$ sao cho mỗi phần compact của $I$ nằm trong $I_n$ với mọi $n$ đủ lớn. Nếu các điểm $c_n(0)$ nằm trong một hình cầu, thì có một dãy con hội tụ đến một đường trắc địa $c \colon I \to X$, và sự hội tụ là đều trên mỗi phần compact của $I$.
:::

::: proof
Với mỗi số hữu tỉ $t \in I$, các điểm $c_n(t)$ nằm trong một hình cầu compact. Theo một lập luận đường chéo, có một dãy con hội tụ với mọi số hữu tỉ $t$. Cho $J \subseteq I$ compact và $\epsilon > 0$. Có hữu hạn số hữu tỉ của $I$ sao cho mỗi điểm của $J$ cách một trong các số đó không quá $\epsilon$. Các $c_n$ không làm tăng khoảng cách, nên với $m, n$ đủ lớn, ta có $d(c_m(t), c_n(t)) \leq 3\epsilon$ với mọi $t \in J$. Một không gian riêng là đầy đủ, nên dãy này hội tụ đều trên $J$. Giới hạn bảo toàn khoảng cách.
:::

::: corollary cor:hypg-rays (Bổ đề Morse cho tia và đường trắc địa hai phía)
Cho $X$ là không gian riêng và $\delta$-hyperbolic, và cho $\gamma \colon I \to X$ là một đường tựa trắc địa với các hằng số $(L, C)$, trong đó $I$ là $[0, \infty)$ hoặc $\mathbb{R}$. Khi đó có một đường trắc địa $c \colon I \to X$ với hai tính chất sau. Mỗi điểm của $c$ cách một điểm nào đó của $\gamma$ không quá $R + 1$, và mỗi điểm của $\gamma$ cách một điểm nào đó của $c$ không quá $R + 1$. Với $I = [0, \infty)$, ta có thể lấy $c(0) = \gamma(0)$.
:::

::: proof
Cho $c_n$ là một đường trắc địa từ $\gamma(0)$ đến $\gamma(n)$. Với $I = \mathbb{R}$, cho nó đi từ $\gamma(-n)$ đến $\gamma(n)$, với tham số được chọn sao cho $d(c_n(0), \gamma(0)) \leq R$. Các khoảng cách $d(\gamma(0), \gamma(\pm n))$ dần tới $\infty$, nên ta áp dụng được @lem:hypg-limit và nhận được $c$ là giới hạn của một dãy con. Mỗi $c_n(t)$ cách một điểm của $\gamma$ không quá $R$, nên $c(t)$ cách một điểm như thế không quá $R + 1$. Cho $t \in I$. Với $n \geq |t|$, điểm $\gamma(t)$ cách một điểm $c_n(s_n)$ nào đó không quá $R$. Các $s_n$ bị chặn, nên theo tính hội tụ đều, $\gamma(t)$ cách $c(s_n)$ không quá $R + 1$ với một $n$ đủ lớn.
:::

## Các nhóm hyperbolic

::: definition def:hypg-group (Nhóm hyperbolic)
Một **nhóm hyperbolic** là một nhóm hữu hạn sinh $G$ sao cho đồ thị Cayley $\mathrm{Cay}(G, S)$ là hyperbolic với một tập phần tử sinh hữu hạn $S$ nào đó.
:::

Các đồ thị Cayley ứng với hai tập phần tử sinh hữu hạn tựa đẳng cự với nhau (@prop:qiso-first). Theo @cor:hypg-invariant, đồ thị này là hyperbolic khi và chỉ khi đồ thị kia là hyperbolic, nhưng $\delta$ có thể thay đổi. Khi ta nói $G$ là $\delta$-hyperbolic, một tập hữu hạn $S$ đã được cố định. Một nhóm hữu hạn sinh tựa đẳng cự với một nhóm hyperbolic là nhóm hyperbolic.

::: example ex:hypg-groups (Các ví dụ đầu tiên)
1. Các nhóm hữu hạn là hyperbolic, vì đồ thị Cayley của chúng bị chặn. Các nhóm tự do có hạng hữu hạn có đồ thị Cayley là một cây, nên chúng là hyperbolic.
2. Một nhóm tác động hình học lên một không gian trắc địa riêng và hyperbolic là nhóm hyperbolic, theo @thm:qiso-svarc-milnor. Vậy $\pi_1(M_g)$ là hyperbolic với $g \geq 2$ (@thm:qiso-octagon).
3. Một nhóm con chỉ số hữu hạn trong $G$ là hyperbolic khi và chỉ khi $G$ là hyperbolic (@exr:hypg-finite-index).
4. Nhóm $\mathbb{Z}^2$ không hyperbolic, theo @ex:hypg-lattice.
5. Cho $G = \mathbb{Z}/2 * \mathbb{Z}/3$ với các phần tử sinh $c, u$ có cấp $2$ và $3$. Đồ thị Cayley đơn của nó trở thành một cây $T$ nếu mỗi tam giác ứng với $u$ co lại thành một điểm (@exr:wmet-triangle-tree). Cho $x, y$ là hai đỉnh có ảnh cách nhau một khoảng $n$ trong $T$. Một đường đi ngắn nhất giữa chúng có $n$ cạnh ứng với $c$ và không quá một cạnh trong mỗi tam giác của $n + 1$ tam giác. Vậy $n \leq d(x, y) \leq 2n + 1$, đồ thị tựa đẳng cự với một cây, và $G$ là hyperbolic.
:::

## Các đường đi là trắc địa trên những đoạn ngắn

Trong một không gian hyperbolic, các đoạn ngắn của một đường đi cho biết điều gì đó về cả đường đi. Trong mặt phẳng điều này không đúng: một đường tròn lớn gần như thẳng ở gần mỗi điểm. Cho $k > 0$. Một đường trắc địa $k$-địa phương là một ánh xạ $c \colon [a, b] \to X$ với $d(c(s), c(t)) = |s - t|$ với mọi $s, t$ thỏa mãn $|s - t| \leq k$.

::: theorem thm:hypg-local-geodesic (Đường trắc địa địa phương)
Cho $X$ là $\delta$-hyperbolic, $k > 8\delta$, và cho $c \colon [a, b] \to X$ là một đường trắc địa $k$-địa phương. Cho $\sigma$ là một đường trắc địa từ $c(a)$ đến $c(b)$.

1. Mỗi điểm của $c$ cách $\sigma$ không quá $2\delta$.
2. Mỗi điểm của $\sigma$ cách $c$ không quá $3\delta$.
3. Với mọi $s, t \in [a, b]$, ta có $\bigl( 1 - \frac{4\delta}{k} \bigr) |s - t| - 2\delta \leq d(c(s), c(t)) \leq |s - t|$. Vậy $c$ là một đường tựa trắc địa với các hằng số $(2, 2\delta)$.
4. Nếu $a < b$, thì $c(a) \neq c(b)$.
:::

::: proof
Nếu $b - a \leq k$, thì $c$ là một đường trắc địa. Khi đó phần 3 và phần 4 đúng. Phần 1 và phần 2 đúng ngay cả với $\delta$, vì $c$ và $\sigma$ là hai cạnh của một tam giác có cạnh thứ ba dài $0$. Vậy giả sử $b - a > k$.

1. Cho $x = c(t)$ có khoảng cách lớn nhất đến $\sigma$. Ta chọn hai điểm $y = c(t_1)$ và $z = c(t_2)$ với $t_1 \leq t \leq t_2$ và $t_2 - t_1 \leq k$, sao cho $t - t_1 > 4\delta$ hoặc $t_1 = a$, và $t_2 - t > 4\delta$ hoặc $t_2 = b$. Điều này làm được vì $k > 8\delta$. Cho $y'$ và $z'$ là các điểm của $\sigma$ gần $y$ và $z$ nhất. Phần của $c$ từ $y$ đến $z$ là một đường trắc địa. Trong tứ giác $y, z, z', y'$, nó là một cạnh, nên $x$ cách một điểm $w$ trên một trong ba cạnh còn lại không quá $2\delta$. Giả sử $w \in [y, y']$ và $t_1 > a$. Khi đó ta có
$$ d(x, y') - d(y, y') \leq d(x, w) - d(w, y) \leq 2d(x, w) - d(x, y) < 4\delta - 4\delta = 0 . $$
Vậy $x$ gần $\sigma$ hơn $y$, mâu thuẫn. Trường hợp $w \in [z, z']$ với $t_2 < b$ cũng như vậy. Nếu $t_1 = a$ hoặc $t_2 = b$, thì $y = y'$ hoặc $z = z'$ nằm trên $\sigma$. Vậy $w \in \sigma$ trong mọi trường hợp.

2. Cho $p \in \sigma$. Các điểm của $[a, b]$ có ảnh cách phần của $\sigma$ đứng trước $p$ không quá $2\delta$ tạo thành một tập đóng chứa $a$. Phần đứng sau $p$ cho một tập đóng chứa $b$. Theo phần 1, hai tập này phủ $[a, b]$. Vậy có một $x = c(t)$ cách một điểm $u$ đứng trước $p$ và một điểm $v$ đứng sau $p$ không quá $2\delta$. Trong tam giác $x, u, v$, điểm $p \in [u, v]$ cách $[x, u]$ hoặc $[x, v]$ không quá $\delta$, nên cách $x$ không quá $3\delta$.

3. Cận trên đúng vì mỗi khoảng là một hợp của các khoảng có độ dài không quá $k$. Mỗi thu hẹp của $c$ cũng là một đường trắc địa $k$-địa phương, nên với cận dưới, ta có thể giả sử $s = a$ và $t = b$. Với $t \in [a, b]$, cho $h(t)$ là khoảng cách từ $c(a)$ đến một điểm của $\sigma$ cách $c(t)$ không quá $2\delta$, với $h(a) = 0$ và $h(b) = d(c(a), c(b))$. Với $|s - t| \leq k$, hai số $|h(s) - h(t)|$ và $|s - t|$ khác nhau không quá $4\delta$. Đặt $g(t) = h(t + k) - h(t)$ với $a \leq t \leq b - k$. Khi đó $|g(t)| \geq k - 4\delta$. Nếu $|s - t| \leq \epsilon$, thì $|g(s) - g(t)| \leq 2\epsilon + 8\delta$, và với $\epsilon$ nhỏ, số này nhỏ hơn $2(k - 4\delta)$. Vậy $g(s)$ và $g(t)$ cùng dấu. Do đó mọi $g(t)$ cùng dấu với $g(a) = h(a + k) \geq 0$, và $g(t) \geq k - 4\delta$. Viết $b - a = mk + r$ với một số nguyên $m$ và $0 \leq r < k$. Vì $h(a + r) \geq r - 2\delta$, ta có
$$ d(c(a), c(b)) = h(b) \geq r - 2\delta + m(k - 4\delta) \geq \bigl( 1 - \tfrac{4\delta}{k} \bigr)(b - a) - 2\delta . $$

4. Nếu $c(a) = c(b)$, thì $\sigma$ là một điểm, và theo phần 1 mỗi $c(t)$ cách $c(a)$ không quá $2\delta$. Nhưng $d(c(a), c(a + k)) = k > 2\delta$.
:::

::: check chk:hypg-morse
1. Cho $\delta = 0$. Khi đó @eq:hypg-morse-bound nói gì về một đường tựa trắc địa liên tục trong một cây?
2. Trong một cây, @thm:hypg-local-geodesic nói gì với $k$ nhỏ?
3. Đường đi chạy $n$ lần quanh một đường tròn có độ dài $1$ là một đường trắc địa $\frac12$-địa phương, và đường tròn là hyperbolic. Vì sao không áp dụng được @thm:hypg-local-geodesic?
:::
