---
title: Thương
source: content/G1-topology/03-subspaces-products-quotients/03-spq-quotients.md
source_hash: "98316c8f"
translator: agent
reviewed_by: ""
---

Một quan hệ tương đương $\sim$ trên một tập $X$ cho tập thương $X/{\sim}$ gồm các lớp của nó và ánh xạ $q \colon X \to X/{\sim}$ gửi mỗi điểm vào lớp của nó (@def:quotient-set). Nếu $X$ là một không gian, ta cho $X/{\sim}$ tôpô mịn nhất làm cho $q$ liên tục.

::: definition def:spq-quotient (Tôpô thương)
Cho $X$ là một không gian tôpô với một quan hệ tương đương $\sim$, và cho $q \colon X \to X/{\sim}$ là ánh xạ thương. **Tôpô thương** trên $X/{\sim}$ là tôpô cuối của $q$: một tập $V$ các lớp là mở đúng khi $q^{-1}(V)$ mở trong $X$.
:::

::: lean def:spq-quotient
:::

Tập $q^{-1}(V)$ là hợp của các lớp trong $V$. Vậy một tập mở của $X/{\sim}$ là một họ các lớp mà hợp của chúng mở trong $X$. Thường thì một không gian $Y$ đã được cho sẵn, cùng một ánh xạ lên nó, và ta muốn biết $Y$ có phải là một thương như thế không.

::: definition def:spq-quotient-map (Ánh xạ thương)
Một toàn ánh $f \colon X \to Y$ giữa các không gian tôpô là một **ánh xạ thương** khi, với mỗi $V \subseteq Y$, tập $V$ mở trong $Y$ đúng khi $f^{-1}(V)$ mở trong $X$.
:::

::: lean def:spq-quotient-map
:::

Một ánh xạ thương là liên tục, và $Y$ có tôpô cuối của $f$. Nếu $f$ là một ánh xạ thương và $x \sim x'$ nghĩa là $f(x) = f(x')$, thì song ánh $X/{\sim} \to Y$ gửi lớp của $x$ vào $f(x)$ là một phép đồng phôi. Vậy $Y$ là thương của $X$ theo quan hệ “cùng ảnh”. Tôpô cuối cũng cho tính chất phổ dụng, giờ là cho các ánh xạ hằng trên mỗi lớp.

::: theorem thm:spq-quotient-universal (Ánh xạ ra khỏi một thương)
Cho $f \colon X \to Y$ là một ánh xạ thương, và cho $g \colon X \to Z$ liên tục và hằng trên mỗi tập $f^{-1}(y)$. Khi đó có đúng một ánh xạ $h \colon Y \to Z$ với $h \circ f = g$, và $h$ liên tục. Nếu thêm nữa $g$ là một ánh xạ thương, và $g(x) = g(x')$ đúng khi $f(x) = f(x')$, thì $h$ là một phép đồng phôi.
:::

::: lean thm:spq-quotient-universal
:::

@exr:spq-quotient-universal chứng minh định lý này. Để dùng nó, ta cần những cách chứng tỏ một ánh xạ là ánh xạ thương, và phép thử sau bao quát nhiều trường hợp.

::: proposition prop:spq-closed-surjection (Toàn ánh mở hoặc đóng)
Một toàn ánh liên tục $f \colon X \to Y$ là ánh xạ mở hoặc ánh xạ đóng thì là một ánh xạ thương.
:::

::: proof
Cho $f^{-1}(V)$ mở. Vì $f$ là toàn ánh, $f(f^{-1}(V)) = V$. Nếu $f$ mở thì $V$ mở. Nếu $f$ đóng thì $f(X \setminus f^{-1}(V)) = Y \setminus V$ đóng, nên một lần nữa $V$ mở. Chiều ngược lại đúng vì $f$ liên tục.
:::

::: lean prop:spq-closed-surjection
:::

Trong N3, một ánh xạ liên tục từ một không gian mêtric compact $K$ vào một không gian mêtric là ánh xạ đóng. Một tập con đóng của $K$ là compact (@prop:cpt-closed-subset), ảnh của nó là compact (@thm:mcont-compact-image), và các tập compact là đóng (@prop:cpt-closed-bounded). Chương 5 chứng minh điều tương tự cho các không gian compact nói chung.

::: proposition prop:spq-circle (Đường tròn như một thương)
Cho $\sim$ trên $[0, 1]$ dán $0$ với $1$ và không dán gì khác. Khi đó $[0, 1]/{\sim}$ đồng phôi với đường tròn $S^1$.
:::

::: proof
Ánh xạ $w(t) = (\cos 2\pi t, \sin 2\pi t)$ từ $[0, 1]$ lên $S^1$ là liên tục, và $w(t) = w(t')$ đúng khi $t = t'$ hoặc $\{ t, t' \} = \{ 0, 1 \}$. Khoảng $[0, 1]$ là compact (@thm:cpt-heine-borel), nên $w$ là ánh xạ đóng và do đó là một ánh xạ thương theo @prop:spq-closed-surjection. Áp dụng @thm:spq-quotient-universal cho $q$ và $w$.
:::

Cùng chứng minh đó dùng được cho hình vuông. Cho $\sim$ dán $(s, 0)$ với $(s, 1)$ và $(0, t)$ với $(1, t)$; khi đó bốn đỉnh tạo thành một lớp. Ánh xạ $(s, t) \mapsto (w(s), w(t))$ từ $[0, 1]^2$ lên $S^1 \times S^1 \subseteq \mathbb{R}^4$ là liên tục và đóng, và nó dán đúng các điểm này. Vậy $[0, 1]^2/{\sim}$ đồng phôi với $S^1 \times S^1$. Đây là mặt xuyến $T^2$. Mặt xuyến trong không gian của @fig:spq-torus là một bản sao khác của nó, theo cùng chứng minh đó với ánh xạ của hình vẽ.

::: figure fig:spq-torus {fig=g1-spq-torus width=0.95}
Mặt xuyến qua hai bước. (a) Dán các cạnh $a$ của hình vuông cuộn nó thành một cái ống, với đường nối $a$ ở trên và hai đầu $b$. (b) Dán hai đường tròn ở hai đầu uốn cái ống thành mặt xuyến.
:::

Những cách dán khác các cạnh của một hình vuông cho những mặt khác, như trong @fig:spq-gluing-words. Ta đọc các cạnh một vòng quanh hình vuông, và một từ cạnh như $a b a^{-1} b^{-1}$ ghi lại cách dán. Một chữ cái đánh dấu một cặp cạnh được dán sao cho các mũi tên khớp nhau, và số mũ $-1$ đánh dấu một mũi tên ngược với chiều đọc. Từ $a b a^{-1} b$ cho chai Klein và từ $a b a b$ cho mặt phẳng xạ ảnh. Nếu chỉ dán hai cạnh đối diện, có lật ngược, ta được dải Möbius, vẽ trong @fig:spq-mobius. Nó có một mặt và một cạnh biên.

::: figure fig:spq-gluing-words {fig=g1-spq-gluing-words width=1}
Bốn hình vuông với các từ cạnh của chúng, đọc từ đỉnh dưới bên trái một vòng quanh hình vuông. Các cạnh cùng chữ cái được dán sao cho các mũi tên khớp nhau; các cạnh màu xám để tự do. (a) Mặt xuyến, $a b a^{-1} b^{-1}$. (b) Chai Klein, $a b a^{-1} b$. (c) Mặt phẳng xạ ảnh, $a b a b$. (d) Dải Möbius.
:::

::: figure fig:spq-mobius {fig=g1-spq-mobius width=0.6}
Dải Möbius trong không gian. Cạnh biên của nó, vẽ đậm, là một đường tròn đi hai vòng trước khi khép lại. Đường tròn mảnh chạy dọc giữa dải.
:::

Dải Möbius và mặt xuyến nằm trong $\mathbb{R}^3$. Chai Klein và mặt phẳng xạ ảnh không nhúng được vào $\mathbb{R}^3$, nhưng chứng minh cần những công cụ vượt ra ngoài tập sách này. Mỗi mặt đó nhúng được vào $\mathbb{R}^4$.

Một kiểu dán thứ hai co cả một tập về một điểm. Với $A \subseteq X$, quan hệ đặt mọi điểm của $A$ vào một lớp, và mỗi điểm khác vào một lớp riêng, cho không gian $X/A$. Khoảng $[0, 1]/\{ 0, 1 \}$ là đường tròn của @prop:spq-circle. Tương tự, hình tròn đóng $D^2$ với đường tròn biên bị co lại là mặt cầu: ánh xạ
$$ g(r \cos\theta, r \sin\theta) = (\sin \pi r \cos\theta, \sin \pi r \sin\theta, -\cos \pi r) $$
gửi $D^2$ lên $S^2$, gửi đường tròn biên vào cực bắc, và là đơn ánh trên hình tròn mở. Nó liên tục và đóng, nên $D^2/S^1 \cong S^2$ (@fig:spq-collapse).

::: figure fig:spq-collapse {fig=g1-spq-collapse width=0.85}
(a) Hình tròn đóng $D^2$, với đường tròn biên $S^1$ vẽ đậm. (b) Ánh xạ $g$ gửi các đường tròn quanh tâm thành các vĩ tuyến, và cả đường tròn biên vào cực bắc $N$. Vậy $D^2/S^1$ là mặt cầu.
:::

Các thương có thể hành xử tệ. Một thương của $\mathbb{R}$ có thể có tôpô thô (@exr:spq-r-mod-q), và tích của hai ánh xạ thương không nhất thiết là ánh xạ thương. Một không gian con của một thương cũng không nhất thiết có tôpô thương. Tính chất phổ dụng đúng trong mọi trường hợp, và công việc nằm ở chỗ chứng minh một ánh xạ cho trước là ánh xạ thương.

::: check chk:spq-quotients
1. Cho $f \colon \mathbb{R} \to \{ 0, 1 \}$ gửi $x$ vào $0$ nếu $x < 0$ và vào $1$ nếu $x \ge 0$. Tìm tôpô trên $\{ 0, 1 \}$ làm cho $f$ là một ánh xạ thương.
2. Chứng tỏ rằng phép chiếu $p_1 \colon X \times Y \to X$ là một ánh xạ thương khi $Y$ khác rỗng.
3. $[0, 1]/[0, \tfrac12]$ là không gian nào?
:::
