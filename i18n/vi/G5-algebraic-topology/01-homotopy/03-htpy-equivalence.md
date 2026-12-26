---
title: Tương đương đồng luân
source: content/G5-algebraic-topology/01-homotopy/03-htpy-equivalence.md
source_hash: "75bf5fa1"
translator: agent
reviewed_by: ""
---

Một phép đồng phôi có một nghịch đảo. Một tương đương đồng luân có một nghịch đảo sai khác đồng luân, và đó là nghĩa mà theo đó một vòng đặc giống một đường tròn.

## Các tương đương đồng luân

::: definition def:htpy-equivalence (Tương đương đồng luân)
Một ánh xạ $f \colon X \to Y$ là một **tương đương đồng luân** khi có một ánh xạ $g \colon Y \to X$ với $g f \simeq \mathrm{id}_X$ và $f g \simeq \mathrm{id}_Y$. Khi đó $g$ là một nghịch đảo đồng luân của $f$. Hai không gian có cùng **kiểu đồng luân**, hay tương đương đồng luân, khi có một tương đương đồng luân từ không gian này sang không gian kia. Ta viết $X \simeq Y$.
:::

::: lean def:htpy-equivalence
:::

Một phép đồng phôi là một tương đương đồng luân, với nghịch đảo của nó làm nghịch đảo đồng luân. Quan hệ $X \simeq Y$ là một quan hệ tương đương trên các không gian. Nó phản xạ và đối xứng theo định nghĩa. Về tính bắc cầu, cho $f \colon X \to Y$ và $f' \colon Y \to Z$ có các nghịch đảo đồng luân $g$ và $g'$. Khi đó theo @prop:htpy-composition
$$ (g g')(f' f) = g (g' f') f \simeq g \, \mathrm{id}_Y \, f = g f \simeq \mathrm{id}_X , $$
và theo cùng cách đó $(f' f)(g g') \simeq \mathrm{id}_Z$.

Nếu $X \simeq X'$ và $Y \simeq Y'$, thì phép hợp thành với các tương đương đồng luân cho một song ánh từ $[X, Y]$ vào $[X', Y']$, theo @prop:htpy-composition. Vậy mỗi bất biến được xây dựng từ các lớp đồng luân của ánh xạ là một bất biến của kiểu đồng luân. Nhóm cơ bản của Chương 2 được xây dựng theo cách này.

::: definition def:htpy-contractible (Không gian co rút được)
Một không gian $X$ là một **không gian co rút được** khi nó có kiểu đồng luân của một điểm.
:::

::: lean def:htpy-contractible
:::

Cho $X \simeq \{ * \}$ qua các ánh xạ $f \colon X \to \{ * \}$ và $g \colon \{ * \} \to X$, và cho $x_0 = g(*)$. Khi đó $f g = \mathrm{id}$, và $g f$ là ánh xạ hằng $x_0$. Vậy $X$ co rút được khi và chỉ khi $X$ khác rỗng và ánh xạ đồng nhất của nó đồng luân không (@exr:htpy-contractible-id). Theo @prop:htpy-convex, một tập lồi khác rỗng trong $\mathbb{R}^n$ là co rút được, và một tập hình sao đối với một trong các điểm của nó cũng vậy, qua đồng luân $H(x, t) = (1 - t) x + t c$. Nói riêng, $\mathbb{R}^n$ và đĩa $D^n$ là co rút được. Mỗi ánh xạ vào một không gian co rút được là đồng luân không, và hai ánh xạ bất kỳ vào một không gian co rút được là đồng luân với nhau (@exr:htpy-into-contractible).

## Không gian bị thủng

::: proposition prop:htpy-punctured-space (Không gian bị thủng)
Với $n \ge 1$, không gian $\mathbb{R}^n \setminus \{ 0 \}$ có kiểu đồng luân của mặt cầu $S^{n-1}$.
:::

::: proof
Cho $i \colon S^{n-1} \to \mathbb{R}^n \setminus \{ 0 \}$ là phép bao hàm, và cho $r(x) = x / |x|$. Khi đó $r i = \mathrm{id}$. Đồng luân
$$ H(x, t) = (1 - t) x + t \frac{x}{|x|} = \Bigl( 1 - t + \frac{t}{|x|} \Bigr) x $$
đi từ ánh xạ đồng nhất đến $i r$. Nó liên tục, và nó không bao giờ nhận giá trị $0$, vì $H(x, t)$ là một bội dương của $x$. Vậy $i r \simeq \mathrm{id}$.
:::

::: lean prop:htpy-punctured-space
:::

Mỗi điểm di chuyển dọc theo tia của nó từ gốc tọa độ đến mặt cầu đơn vị, như trong @fig:htpy-punctured-plane. Các điểm của mặt cầu hoàn toàn không di chuyển. @sec:htpy-retraction gọi một đồng luân như vậy là một phép co rút biến dạng.

::: figure fig:htpy-punctured-plane {fig=g5-htpy-punctured-plane width=0.7}
Mặt phẳng bỏ đi gốc tọa độ, co lại về đường tròn đơn vị. Mỗi điểm $x$ di chuyển dọc theo tia của nó đến $x / |x|$: các điểm ở ngoài đường tròn đi vào, các điểm ở trong đi ra. Các mũi tên cho thấy chuyển động của $24$ điểm, và đường cong màu xám là ảnh qua $H_{1/2}$ của đường tròn bán kính $2.2$, tức là đường tròn bán kính $1.6$.
:::

Với $n = 1$, mệnh đề nói rằng $\mathbb{R} \setminus \{ 0 \}$ có kiểu đồng luân của $S^0 = \{ -1, 1 \}$, hai điểm. Với $n = 2$, mặt phẳng bỏ đi một điểm có kiểu đồng luân của đường tròn.

## Dải Möbius và xuyến đặc

::: example ex:htpy-mobius (Dải Möbius)
Cho dải Möbius $M$ là hình vuông $[0, 1] \times [-1, 1]$ với $(0, y)$ được dán vào $(1, -y)$ với mỗi $y$. Đoạn giữa $y = 0$ trở thành một không gian con $C$ của $M$. Ánh xạ $(s, y) \mapsto (\cos 2 \pi s, \sin 2 \pi s)$ tôn trọng phép dán, nên nó cho một ánh xạ $M \to S^1$ (@thm:spq-quotient-universal). Thu hẹp của nó trên $C$ là một song ánh liên tục từ một không gian compact vào một không gian Hausdorff, nên $C \cong S^1$ theo @thm:tcpt-homeomorphism. Định nghĩa một đồng luân trên hình vuông bởi
$$ J((s, y), t) = (s, (1 - t) y) . $$
Nó tôn trọng phép dán: $J((0, y), t) = (0, (1 - t) y)$ được dán vào $(1, -(1 - t) y) = J((1, -y), t)$. Vậy nó cho một đồng luân $H$ trên $M$ theo @cor:htpy-quotient-homotopy. Giờ $H_0 = \mathrm{id}_M$, ánh xạ $H_1$ gửi $M$ lên $C$, và mỗi $H_t$ giữ cố định các điểm của $C$. Với phép bao hàm $i \colon C \to M$ và $r = H_1 \colon M \to C$, ta có $r i = \mathrm{id}_C$ và $i r = H_1 \simeq \mathrm{id}_M$. Vậy $M \simeq C \cong S^1$ (@fig:htpy-mobius).
:::

::: figure fig:htpy-mobius {fig=g5-htpy-mobius width=0.9}
Dải Möbius co lại về đường tròn lõi của nó. (a) Dải tại $t = 0$, vẽ trong không gian cùng với đường tròn lõi. (b) Dải tại $t = 1/2$, rộng bằng một nửa. (c) Đường tròn lõi tại $t = 1$. Mỗi đoạn ngang qua dải co lại về trung điểm của nó trên lõi.
:::

Xuyến đặc $S^1 \times D^2$ co lại về đường tròn $S^1 \times \{ 0 \}$ theo cùng cách đó, qua $((z, w), t) \mapsto (z, (1 - t) w)$ (@exr:htpy-solid-torus). Vậy cái bánh vòng của @fig:htpy-opening có kiểu đồng luân của đường tròn, và cái cốc cà phê cũng vậy.

## Các chữ cái in hoa

::: example ex:htpy-letters (Các chữ cái in hoa)
Hãy vẽ các chữ cái in hoa như trong @fig:htpy-letters, như những hợp của các đoạn thẳng và các cung. Nhiều chữ có một nhánh, một nét $a$ có một đầu tự do, gặp phần còn lại $L'$ của chữ tại một điểm đầu mút $p$. Việc di chuyển mỗi điểm của $a$ dọc theo $a$ về $p$ là một đồng luân giữ $L'$ cố định. Nó cho một ánh xạ $r \colon L \to L'$ với $r i = \mathrm{id}$ và $i r \simeq \mathrm{id}_L$, nên $L \simeq L'$. Hãy bỏ đi các nhánh lần lượt từng cái một.

1. Các chữ C, E, F, G, H, I, J, K, L, M, N, S, T, U, V, W, X, Y và Z trở thành một nét duy nhất không có vòng, rồi thành một điểm. Chúng co rút được. Đó là 19 chữ.
2. Các chữ A, D, O, P, Q và R trở thành một vòng, đồng phôi với đường tròn. Đó là 6 chữ.
3. Chữ B trở thành hai vòng gặp nhau ở giữa thân chữ. Nó đồng phôi với $S^1 \vee S^1$.
:::

::: figure fig:htpy-letters {fig=g5-htpy-letters width=0.95}
26 chữ cái in hoa của một phông chữ không chân, màu xám, được xếp vào ba kiểu đồng luân. Có 19 chữ co rút được, 6 chữ có kiểu đồng luân của đường tròn, và chữ B có kiểu đồng luân của hình số tám. Phía trên mỗi chữ, phần còn lại sau khi bỏ các nhánh được vẽ màu: một điểm, một vòng hoặc hai vòng.
:::

Vậy có nhiều nhất ba lớp. Một điểm, đường tròn và hình số tám có thuộc các kiểu đồng luân khác nhau không? Chương 2 chứng tỏ rằng đường tròn không co rút được, và Chương 3 chứng tỏ rằng hình số tám không có kiểu đồng luân của đường tròn.

## Không gian cái lược

Không gian cái lược $P$ của @prop:tcon-comb, gồm đáy $[0, 1] \times \{ 0 \}$ với các răng $\{ 0 \} \times [0, 1]$ và $\{ 1/n \} \times [0, 1]$ với $n \ge 1$, cũng co rút được. @sec:htpy-retraction cho một phép co và chứng tỏ rằng không phải mọi điểm của $P$ đều có thể giữ cố định trong một phép co như vậy.

::: check chk:htpy-equivalence
1. Hãy chứng tỏ rằng phép bao hàm $\{ 1 \}$ vào $\mathbb{R} \setminus \{ 0 \}$ không phải là một tương đương đồng luân. (Hãy xét $[\{ * \}, \cdot\,]$.)
2. Các chữ số 0, 1, 6, 8 và 9, vẽ cùng phông chữ, rơi vào lớp nào của @ex:htpy-letters?
3. Hãy chứng tỏ rằng hình vành khăn $1 \le |x| \le 2$ trong $\mathbb{R}^2$ có kiểu đồng luân của $S^1$.
:::
