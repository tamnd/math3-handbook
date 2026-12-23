---
title: Lưới phẳng và giới hạn tinh thể học
source: content/G2-classical-geometry/04-wallpaper-groups/03-wpg-lattices.md
source_hash: "0e08d95a"
translator: agent
reviewed_by: ""
---

Các vectơ của các phép tịnh tiến của bàn cờ trong @ex:wpg-chessboard là các điểm $(m, n)$ với $m + n$ chẵn. Các vectơ $(2, 0)$ và $(0, 2)$ nằm trong tập này, nhưng chúng không cho toàn bộ tập: $(1, 1)$ không phải là tổng của các bội của chúng. Các vectơ $(1, 1)$ và $(1, -1)$ thì cho toàn bộ tập. Trong mục này ta nghiên cứu các tập vectơ như vậy, cách chọn một cơ sở tốt, và những phép quay nào có thể biến chúng thành chính chúng.

::: definition def:wpg-lattice (Lưới phẳng)
Một **lưới phẳng** là một tập vectơ $\Lambda = \mathbb{Z}\mathbf{u} + \mathbb{Z}\mathbf{v}$, trong đó $\mathbf{u}$ và $\mathbf{v}$ độc lập tuyến tính. Cặp $\mathbf{u}, \mathbf{v}$ là một cơ sở của $\Lambda$, và hình bình hành có các đỉnh $0$, $\mathbf{u}$, $\mathbf{u} + \mathbf{v}$ và $\mathbf{v}$ là một [ô]{.idx} của $\Lambda$.
:::

::: lean def:wpg-lattice
:::

Vậy $\mathbb{Z}^2$ là một lưới phẳng, và theo @lem:wpg-discrete-translations, tập $\Lambda$ của mỗi nhóm rời rạc có hai phép tịnh tiến độc lập cũng vậy. Tập $\mathbb{Z}(1, 0) + \mathbb{Z}(\sqrt{2}, 0)$ không phải là một lưới phẳng: các vectơ của nó nằm trên một đường thẳng và đến gần $0$ tùy ý. Là một nhóm trừu tượng, một lưới phẳng là nhóm abel tự do hạng $2$ (@def:fab-free-abelian).

Nếu $\mathbf{u}', \mathbf{v}'$ là một cơ sở khác thì $\mathbf{u}' = a\mathbf{u} + b\mathbf{v}$ và $\mathbf{v}' = c\mathbf{u} + d\mathbf{v}$ với các số nguyên $a, b, c, d$, và chiều ngược lại cũng thế. Hai ma trận số nguyên này là nghịch đảo của nhau, nên định thức của chúng là các số nguyên có tích bằng $1$, tức là $ad - bc = \pm 1$. Do đó diện tích $|\det(\mathbf{u}, \mathbf{v})|$ của một ô không phụ thuộc vào cơ sở. Nó là [diện tích của lưới]{.idx}.

Nhóm của một lưới là $H(\Lambda) = \{A \in O(2) : A\Lambda = \Lambda\}$. Nhóm này luôn chứa $-I$. Như trong @thm:ipl-leonardo, ta viết $C_n$ cho nhóm cyclic gồm $n$ ma trận quay $R_{2\pi k/n}$, và $D_n$ cho một nhóm nhị diện cấp $2n$, gồm các phép quay này và $n$ ma trận phản xạ.

::: definition def:wpg-reduced-basis (Cơ sở rút gọn)
Một **cơ sở rút gọn** của một lưới phẳng là một cơ sở $\mathbf{u}, \mathbf{v}$ với $\lVert \mathbf{u} \rVert \le \lVert \mathbf{v} \rVert$ và $2|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert^2$.
:::

::: lean def:wpg-reduced-basis
:::

Cơ sở $(1, 1)$, $(1, -1)$ của lưới bàn cờ là rút gọn. Cơ sở $(1, 0)$, $(1, 1)$ của $\mathbb{Z}^2$ thì không, vì $2 (1, 0) \cdot (1, 1) = 2 > 1$.

::: proposition prop:wpg-reduced-basis (Các cơ sở rút gọn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Mỗi lưới phẳng có một cơ sở rút gọn.
2. Cho $\mathbf{u}, \mathbf{v}$ là một cơ sở rút gọn. Khi đó $\mathbf{u}$ là một vectơ khác không ngắn nhất của $\Lambda$, và $\mathbf{v}$ là một vectơ ngắn nhất của $\Lambda$ không nằm trên đường thẳng $\mathbb{R}\mathbf{u}$. Các vectơ của $\Lambda$ nằm ngoài đường thẳng này có độ dài $\lVert \mathbf{v} \rVert$ là $\pm\mathbf{v}$, cùng với $\pm(\mathbf{v} - \varepsilon\mathbf{u})$ nếu $2\mathbf{u} \cdot \mathbf{v} = \varepsilon \lVert \mathbf{u} \rVert^2$ với $\varepsilon = \pm 1$.
:::

::: proof
(1) Bắt đầu từ một cơ sở bất kỳ, và đổi chỗ $\mathbf{u}$ và $\mathbf{v}$ nếu $\mathbf{v}$ ngắn hơn. Gọi $k$ là một số nguyên gần $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2$ nhất, và thay $\mathbf{v}$ bởi $\mathbf{v} - k\mathbf{u}$. Đây lại là một cơ sở, và bây giờ $|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert^2 / 2$. Nếu $\lVert \mathbf{v} \rVert \ge \lVert \mathbf{u} \rVert$ thì cơ sở là rút gọn. Nếu không, đổi chỗ và lặp lại. Mỗi lần đổi chỗ làm $\mathbf{u}$ ngắn đi thật sự, và một hình tròn chỉ chứa hữu hạn vectơ của $\Lambda$, nên quá trình dừng.

(2) Cho $\mathbf{w} = a\mathbf{u} + b\mathbf{v}$ với các số nguyên $a$ và $b$. Từ $2|\mathbf{u} \cdot \mathbf{v}| \le \lVert \mathbf{u} \rVert^2$ ta có
$$\lVert \mathbf{w} \rVert^2 = a^2 \lVert \mathbf{u} \rVert^2 + 2ab\, \mathbf{u} \cdot \mathbf{v} + b^2 \lVert \mathbf{v} \rVert^2 \ge (a^2 - |ab|) \lVert \mathbf{u} \rVert^2 + b^2 \lVert \mathbf{v} \rVert^2.$$
Giả sử $b \ne 0$. Nếu $|a| \ge |b|$ thì vế phải ít nhất là $b^2 \lVert \mathbf{v} \rVert^2$. Nếu $|a| < |b|$ thì $a^2 - |ab| \ge -b^2/4$ và $\lVert \mathbf{u} \rVert \le \lVert \mathbf{v} \rVert$ cho vế phải ít nhất là $\frac{3}{4} b^2 \lVert \mathbf{v} \rVert^2$. Trong cả hai trường hợp $\lVert \mathbf{w} \rVert \ge \lVert \mathbf{v} \rVert$, với dấu bằng chỉ khi $|b| = 1$. Với $b = \pm 1$, bất đẳng thức trở thành $\lVert \mathbf{w} \rVert^2 \ge |a|(|a| - 1) \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2$, nên dấu bằng đòi hỏi $|a| \le 1$. Với $|a| = 1$ nó đòi hỏi $2ab\, \mathbf{u} \cdot \mathbf{v} = -\lVert \mathbf{u} \rVert^2$, đó là trường hợp $\mathbf{w} = \pm(\mathbf{v} - \varepsilon\mathbf{u})$. Nếu $b = 0$ thì $\lVert \mathbf{w} \rVert = |a| \lVert \mathbf{u} \rVert$. Vậy không có vectơ khác không nào ngắn hơn $\mathbf{u}$.
:::

::: example ex:wpg-reduce (Rút gọn một cơ sở bằng tay)
Lấy $\mathbf{u} = (5, 3)$ và $\mathbf{v} = (8, 5)$. Khi đó $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2 = 55/34$, nên $k = 2$ và $\mathbf{v} - 2\mathbf{u} = (-2, -1)$. Vectơ này ngắn hơn $\mathbf{u}$, nên ta đổi chỗ: $\mathbf{u} = (-2, -1)$, $\mathbf{v} = (5, 3)$. Bây giờ tỉ số là $-13/5$, $k = -3$ và $\mathbf{v} + 3\mathbf{u} = (-1, 0)$. Lại đổi chỗ: $\mathbf{u} = (-1, 0)$, $\mathbf{v} = (-2, -1)$. Tỉ số là $2$ và $\mathbf{v} - 2\mathbf{u} = (0, -1)$, không ngắn hơn $\mathbf{u}$. Cơ sở rút gọn $(-1, 0)$, $(0, -1)$ cho thấy lưới là $\mathbb{Z}^2$. Điều này khớp với $\det(\mathbf{u}, \mathbf{v}) = 25 - 24 = 1$.
:::

Một cơ sở rút gọn cho ta biết nhóm của lưới. @fig:wpg-lattices cho thấy năm trường hợp.

::: theorem thm:wpg-five-lattices (Năm kiểu lưới phẳng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathbf{u}, \mathbf{v}$ là một cơ sở rút gọn của một lưới phẳng $\Lambda$. Khi đó $H(\Lambda)$ được cho bởi bảng.

| Kiểu | Cơ sở rút gọn | $H(\Lambda)$ |
| --- | --- | --- |
| xiên | $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ và $0 < 2\lvert \mathbf{u} \cdot \mathbf{v} \rvert < \lVert \mathbf{u} \rVert^2$ | $C_2$ |
| chữ nhật | $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ và $\mathbf{u} \cdot \mathbf{v} = 0$ | $D_2$ |
| chữ nhật tâm | $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ và $2\lvert \mathbf{u} \cdot \mathbf{v} \rvert = \lVert \mathbf{u} \rVert^2$, hoặc $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$ và $0 < 2\lvert \mathbf{u} \cdot \mathbf{v} \rvert < \lVert \mathbf{u} \rVert^2$ | $D_2$ |
| vuông | $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$ và $\mathbf{u} \cdot \mathbf{v} = 0$ | $D_4$ |
| lục giác | $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$ và $2\lvert \mathbf{u} \cdot \mathbf{v} \rvert = \lVert \mathbf{u} \rVert^2$ | $D_6$ |

Trong trường hợp chữ nhật, $\Lambda$ có một cơ sở gồm các vectơ nằm trên các gương của $H(\Lambda)$. Trong trường hợp chữ nhật tâm, các vectơ của $\Lambda$ nằm trên các gương chỉ sinh ra một nhóm con chỉ số $2$.
:::

::: proof
Mỗi $A$ thuộc $H(\Lambda)$ giữ nguyên độ dài, nên nó hoán vị các vectơ khác không ngắn nhất. Ta dùng danh sách của @prop:wpg-reduced-basis.

Giả sử $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$. Các vectơ ngắn nhất là $\pm\mathbf{u}$, nên mỗi $A$ thuộc $H(\Lambda)$ giữ nguyên đường thẳng $\mathbb{R}\mathbf{u}$. Khi đó $A$ là $\pm I$ hoặc $\pm\sigma$, trong đó $\sigma$ là ma trận phản xạ giữ cố định $\mathbf{u}$. Vì $\sigma\mathbf{u} = \mathbf{u}$ và
$$\sigma\mathbf{v} = \frac{2\,\mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert^2}\, \mathbf{u} - \mathbf{v},$$
$\sigma$ thuộc $H(\Lambda)$ khi và chỉ khi $2\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2$ là một số nguyên, tức là $0$ hoặc $\pm 1$. Ta được $C_2$ trong trường hợp xiên và $D_2$ trong hai trường hợp kia. Các gương là $\mathbb{R}\mathbf{u}$ và đường thẳng vuông góc với nó. Nếu $\mathbf{u} \cdot \mathbf{v} = 0$ thì $\mathbf{u}$ và $\mathbf{v}$ nằm trên chúng. Nếu $2\mathbf{u} \cdot \mathbf{v} = \varepsilon \lVert \mathbf{u} \rVert^2$ thì $a\mathbf{u} + b\mathbf{v}$ vuông góc với $\mathbf{u}$ chỉ khi $a + \varepsilon b/2 = 0$, nên $b$ chẵn. Khi đó các vectơ trên các gương nằm trong $\mathbb{Z}\mathbf{u} + 2\mathbb{Z}\mathbf{v}$.

Giả sử $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$. Nếu $2\mathbf{u} \cdot \mathbf{v} = \varepsilon \lVert \mathbf{u} \rVert^2$ thì các vectơ ngắn nhất là $\pm\mathbf{u}$, $\pm\mathbf{v}$ và $\pm(\mathbf{v} - \varepsilon\mathbf{u})$: sáu vectơ cách nhau các góc $60^\circ$, là các đỉnh của một lục giác đều. Mỗi phần tử của $H(\Lambda)$ là một phép đối xứng của lục giác, nên $H(\Lambda) \subseteq D_6$. Mỗi phép đối xứng của lục giác biến $\mathbf{u}$ và $\mathbf{v}$ thành các đỉnh, mà các đỉnh nằm trong $\Lambda$, nên $H(\Lambda) = D_6$. Nếu $\mathbf{u} \cdot \mathbf{v} = 0$ thì các vectơ ngắn nhất $\pm\mathbf{u}$, $\pm\mathbf{v}$ là các đỉnh của một hình vuông, và tương tự $H(\Lambda) = D_4$. Nếu không, các vectơ ngắn nhất $\pm\mathbf{u}$, $\pm\mathbf{v}$ là các đỉnh của một hình thoi không phải hình vuông. Các phép đối xứng của nó là $\pm I$ và các phép phản xạ qua các đường thẳng $\mathbb{R}(\mathbf{u} + \mathbf{v})$ và $\mathbb{R}(\mathbf{u} - \mathbf{v})$, và chúng giữ nguyên $\Lambda$, nên $H(\Lambda) = D_2$. Vectơ $a\mathbf{u} + b\mathbf{v}$ nằm trên các đường thẳng này chỉ khi $a = \pm b$, và các vectơ này sinh ra $\mathbb{Z}(\mathbf{u} + \mathbf{v}) + \mathbb{Z}(\mathbf{u} - \mathbf{v})$, có chỉ số $2$.
:::

::: figure fig:wpg-lattices {fig=g2-wpg-lattices width=1}
Năm kiểu lưới phẳng. Trong mỗi hình, hai mũi tên chỉ một cơ sở rút gọn, và hình bình hành tô bóng là ô mà nó sinh ra.
:::

::: definition def:wpg-lattice-type (Kiểu lưới) {lean="none: định nghĩa dùng nhóm đối xứng của một lưới, mà thư viện này chưa định nghĩa"}
Một lưới phẳng $\Lambda$ là xiên nếu $H(\Lambda) = C_2$, vuông nếu $H(\Lambda) = D_4$ và lục giác nếu $H(\Lambda) = D_6$. Nếu $H(\Lambda) = D_2$, nó là chữ nhật khi nó có một cơ sở gồm các vectơ nằm trên hai gương của $H(\Lambda)$, và chữ nhật tâm khi nó không có cơ sở như vậy. Đây là năm **kiểu lưới**.
:::

Định nghĩa chỉ dùng $\Lambda$, và @thm:wpg-five-lattices đọc ra kiểu từ một cơ sở rút gọn bất kỳ. Lưới bàn cờ của @ex:wpg-chessboard có cơ sở rút gọn $(1, 1)$, $(1, -1)$, nên nó là lưới vuông. Lưới có cơ sở $(2, 0)$, $(1, 3)$ là chữ nhật tâm: cơ sở này rút gọn, $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ và $2\mathbf{u} \cdot \mathbf{v} = 4 = \lVert \mathbf{u} \rVert^2$.

Bây giờ đến giới hạn chính, **giới hạn tinh thể học**. Một ngũ giác đều có một phép quay cấp $5$, nhưng không lưới nào có.

::: theorem thm:wpg-crystallographic (Giới hạn tinh thể học) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu một ma trận quay $R_\theta$ biến một lưới phẳng $\Lambda$ thành chính nó thì cấp của $R_\theta$ là $1$, $2$, $3$, $4$ hoặc $6$.
:::

::: proof
Cho $\mathbf{u}, \mathbf{v}$ là một cơ sở của $\Lambda$. Các vectơ $R_\theta\mathbf{u}$ và $R_\theta\mathbf{v}$ nằm trong $\Lambda$, nên ma trận $M$ của ánh xạ tuyến tính $R_\theta$ trong cơ sở $\mathbf{u}, \mathbf{v}$ có các phần tử nguyên. Vết không phụ thuộc vào cơ sở, nên $\operatorname{tr} M = \operatorname{tr} R_\theta = 2\cos\theta$ là một số nguyên. Khi đó $2\cos\theta$ là $-2$, $-1$, $0$, $1$ hoặc $2$, và $\theta$ là một bội của $2\pi$ hoặc là một trong $\pm 2\pi/3$, $\pm\pi/2$, $\pm\pi/3$, $\pi$, sai khác một bội của $2\pi$. Các cấp là $1$, $3$, $4$, $6$ và $2$.
:::

Một chứng minh thứ hai mang tính hình học. Cho $\mathbf{u}$ là một vectơ khác không ngắn nhất của $\Lambda$ và cho $\rho = R_\theta$ giữ nguyên $\Lambda$. Nếu $0 < \theta < \pi/3$ thì $\rho\mathbf{u} - \mathbf{u}$ là một vectơ khác không của $\Lambda$ có độ dài $2\sin(\theta/2)\lVert \mathbf{u} \rVert < \lVert \mathbf{u} \rVert$. Vậy không phép quay nào một góc nhỏ hơn $60^\circ$ giữ nguyên $\Lambda$, và điều này loại các cấp $n \ge 7$. Với $n = 5$, vectơ $\mathbf{u} + \rho^2\mathbf{u}$ có độ dài $2|\cos 72^\circ| \lVert \mathbf{u} \rVert < \lVert \mathbf{u} \rVert$. @fig:wpg-crystallographic cho thấy cả hai trường hợp.

::: figure fig:wpg-crystallographic {fig=g2-wpg-crystallographic width=0.75}
Vì sao không lưới nào có một phép quay cấp $5$ hoặc $8$. Ở đây $\mathbf{u}$ là một vectơ ngắn nhất của lưới. (a) Nếu phép quay $\rho$ một góc $72^\circ$ giữ nguyên lưới thì $\mathbf{u} + \rho^2\mathbf{u}$ sẽ là một vectơ ngắn hơn của lưới. (b) Nếu phép quay một góc $45^\circ$ giữ nguyên lưới thì $\rho\mathbf{u} - \mathbf{u}$ sẽ là một vectơ ngắn hơn của lưới.
:::

::: pitfall pit:wpg-unreduced-basis
Chỉ đọc kiểu của một lưới từ một cơ sở rút gọn. Cơ sở $(1, 0)$, $(1, 1)$ tạo một góc $45^\circ$ và có hai độ dài khác nhau, nên nó trông như xiên. Nhưng nó sinh ra $\mathbb{Z}^2$, là lưới vuông. Định lý không cho thông tin gì về một cơ sở không rút gọn.
:::

::: check chk:wpg-lattices
1. Cơ sở $(3, 0)$, $(1, 2)$ có rút gọn không? Lưới của nó thuộc kiểu nào?
2. Diện tích của lưới có cơ sở $(2, 1)$, $(1, 3)$ là bao nhiêu?
3. Một phép quay một góc $90^\circ$ có thể giữ nguyên một lưới lục giác không?
:::
