---
title: "Tháo cuộn"
source: content/G5-algebraic-topology/04-covering-spaces/01-covr-examples.md
source_hash: "0f96bda4"
translator: agent
reviewed_by: ""
---

Chương 2 đã tính $\pi_1(S^1)$ bằng cách nâng các vòng từ đường tròn lên đường thẳng, và phía trên mỗi cung ngắn của đường tròn, đường thẳng là một chồng các bản sao của cung đó. Mục này thu thập thêm những ánh xạ thuộc loại này. Mỗi ánh xạ tháo cuộn một không gian thành một không gian đơn giản hơn, và các vòng trở thành các đường.

## Năm bức tranh

Mỗi ví dụ dưới đây là một ánh xạ $p \colon \tilde{X} \to X$ lên một không gian $X$, có tính chất sau. Mỗi điểm của $X$ có một lân cận mở $U$ mà tạo ảnh $p^{-1}(U)$ là một hợp rời của các tập mở, và $p$ ánh xạ mỗi tập đó đồng phôi lên $U$. Mục 4.2 đặt tên cho tính chất này.

::: example ex:covr-line-circle (Đường thẳng phía trên đường tròn)
Ánh xạ $p \colon \mathbb{R} \to S^1$ của @eq:fgrp-p là ví dụ đầu tiên. Với cung mở $U_+ = S^1 \setminus \{ (-1, 0) \}$, tạo ảnh là hợp của các khoảng $(k - \frac12, k + \frac12)$, $k \in \mathbb{Z}$, và chứng minh của @prop:fgrp-homotopy-lifting cho nghịch đảo của $p$ trên mỗi khoảng đó. Cung $U_-$ cũng như vậy. Tạo ảnh của mỗi điểm của $S^1$ là một bản sao của $\mathbb{Z}$, nên $p$ có vô hạn lá. @fig:covr-opening vẽ đường thẳng dưới dạng một đường xoắn ốc, với các điểm nằm trên $x_0 = (1, 0)$ được đánh dấu.
:::

::: example ex:covr-power (Các ánh xạ lũy thừa của đường tròn)
Cho $n \ge 1$, và viết đường tròn dưới dạng các số phức có môđun một. Ánh xạ $p_n \colon S^1 \to S^1$, $p_n(z) = z^n$, quấn đường tròn $n$ vòng quanh chính nó (@fig:covr-zn). Cho $U$ là đường tròn bỏ đi một điểm $w$. Tạo ảnh của nó là đường tròn bỏ đi $n$ điểm $z$ với $z^n = w$, là một hợp rời của $n$ cung mở, và $p_n$ ánh xạ mỗi cung đồng phôi lên $U$. Mỗi điểm có $n$ tạo ảnh. Vòng $\omega_1$ của @sec:fgrp-examples nâng thành đường $s \mapsto e^{2\pi i s / n}$, đường này chỉ chạy một lần qua $1/n$ đường tròn. Vòng $\omega_n$ nâng thành vòng $\omega_1$.
:::

::: figure fig:covr-zn {fig=g5-covr-zn width=0.8}
Ánh xạ $z \mapsto z^3$ như một phủ. (a) Đường tròn được vẽ như một cuộn dây đi ba vòng, phía trên đường tròn đáy. Ba điểm nằm trên $1$ là $1$, $\zeta$ và $\zeta^2$, với $\zeta = e^{2 \pi i / 3}$, và các cung mở nằm trên cung $U$ được tô đậm. (b) Cùng ánh xạ đó trên đường tròn phía trên, nhìn từ trên xuống: mỗi phần ba của đường tròn quấn một vòng quanh đường tròn đáy.
:::

::: example ex:covr-plane-torus (Mặt phẳng phía trên mặt xuyến)
Cho $q \colon \mathbb{R}^2 \to T^2 = S^1 \times S^1$ là $q(x, y) = (p(x), p(y))$. Hai điểm có cùng ảnh đúng khi chúng sai khác nhau một vectơ của lưới $\mathbb{Z}^2$. Cho $U$ là ảnh của một hình vuông mở cạnh $1$, chẳng hạn $(x_1 - \frac12, x_1 + \frac12) \times (y_1 - \frac12, y_1 + \frac12)$. Tạo ảnh của nó là hợp của các ảnh tịnh tiến của hình vuông bởi $\mathbb{Z}^2$, các ảnh này rời nhau, và $q$ ánh xạ mỗi ảnh tịnh tiến đồng phôi lên $U$. Một vòng tại $q(0, 0)$ nâng thành một đường từ $(0, 0)$ tới một điểm lưới $(m, n)$, và theo @cor:fgrp-torus lớp của nó trong $\pi_1(T^2) \cong \mathbb{Z}^2$ là $(m, n)$ (@fig:covr-torus-plane).
:::

::: figure fig:covr-torus-plane {fig=g5-covr-torus-plane width=0.9}
Mặt phẳng phía trên mặt xuyến. (a) Mặt phẳng với lưới $\mathbb{Z}^2$ và các hình vuông cạnh $1$. Đường đậm là phép nâng từ $(0, 0)$ của một vòng trong mặt xuyến, và nó kết thúc tại điểm lưới $(2, 1)$. (b) Cùng vòng đó trên mặt xuyến, vẽ trên hình vuông của @fig:fgrp-torus-loops. Nó bắt đầu và kết thúc tại góc, và trên đường đi nó cắt cạnh thẳng đứng một lần, nên hình vuông cắt nó thành hai mảnh.
:::

::: example ex:covr-sphere-projective (Mặt cầu phía trên mặt phẳng xạ ảnh)
Cho $n \ge 1$. Không gian xạ ảnh $\mathbb{R}P^n$ là không gian quỹ đạo của $S^n$ dưới nhóm $\{ 1, -1 \}$, nhóm này tác động bởi $x \mapsto -x$ (@sec:spq-groups). Cho $p \colon S^n \to \mathbb{R}P^n$ là ánh xạ thương, và cho $x \in S^n$. Tập mở $V = \{ y \in S^n : y \cdot x > 0 \}$ là một bán cầu, và $-V$ là bán cầu đối diện, rời với $V$. Tập $U = p(V)$ là mở, vì $p$ là ánh xạ mở (@prop:spq-orbit-open), và $p^{-1}(U) = V \cup (-V)$. Trên $V$ ánh xạ $p$ là đơn ánh, liên tục và mở, nên nó là một phép đồng phôi lên $U$, và điều tương tự đúng trên $-V$. Mỗi điểm của $\mathbb{R}P^n$ có hai tạo ảnh, một cặp điểm xuyên tâm đối (@fig:covr-sphere-rp2). Với $n = 1$, $\mathbb{R}P^1$ là một đường tròn và $p$ là ánh xạ $z \mapsto z^2$ của @ex:covr-power.
:::

::: figure fig:covr-sphere-rp2 {fig=g5-covr-sphere-rp2 width=0.85}
Mặt cầu phía trên mặt phẳng xạ ảnh. (a) Mặt cầu $S^2$ với ba cặp điểm xuyên tâm đối, mỗi cặp được nối bởi một đoạn nét đứt đi qua tâm. Mỗi cặp là một điểm của $\mathbb{R}P^2$. Một chỏm nhỏ $V$ quanh cực bắc và chỏm đối diện $-V$ được tô bóng, và $p$ ánh xạ mỗi chỏm đồng phôi lên cùng một tập mở của $\mathbb{R}P^2$. (b) Nửa đường tròn lớn từ cực bắc tới cực nam. Nó là một đường trong $S^2$, và ảnh của nó trong $\mathbb{R}P^2$ là một vòng không nâng được thành một vòng.
:::

::: example ex:covr-tree (Cây phía trên hình số tám)
Cho $\Gamma$ là đồ thị Cayley của $F_2$ và $S^1 \vee S^1$ là hình số tám của @ex:svk-figure-eight, với các vòng $a$ và $b$ tại $x_0$. Ánh xạ $p \colon \Gamma \to S^1 \vee S^1$ của @sec:svk-graphs gửi mỗi đỉnh tới $x_0$, mỗi cạnh mang nhãn $a$ đi một vòng quanh đường tròn $a$, và mỗi cạnh mang nhãn $b$ đi một vòng quanh đường tròn $b$. Cho $U$ là tập mở gồm các điểm của $S^1 \vee S^1$ có khoảng cách tới $x_0$ dọc theo các đường tròn nhỏ hơn $\frac12$, tức sao mở của $x_0$. Nó là một hình chữ thập có bốn nhánh. Tạo ảnh của nó là hợp của các sao mở của các đỉnh của $\Gamma$, đó là các hình chữ thập rời nhau, và $p$ ánh xạ mỗi hình đồng phôi lên $U$. Một từ theo $a$ và $b$ nâng thành đường đi từ $1$ đọc từ đó, và đường đi này khép kín đúng khi từ đó rút gọn về $1$ (@fig:covr-tree).
:::

::: figure fig:covr-tree {fig=g5-covr-tree width=0.95}
Cây phía trên hình số tám. (a) Đồ thị Cayley $\Gamma$ của $F_2$ tới độ sâu $4$, với các cạnh nằm ngang mang nhãn $a$ và các cạnh thẳng đứng mang nhãn $b$. Đường đi đậm từ $1$ đọc từ $a b a^{-1} b^{-1}$ và kết thúc tại đỉnh $a b a^{-1} b^{-1}$, không phải tại $1$. (b) Hình số tám với các vòng $a$ và $b$ tại $x_0$, và sao mở $U$ của $x_0$ được vẽ đậm: hình số tám bỏ đi hai điểm đối diện với $x_0$.
:::

## Các không gian quỹ đạo

Trong mỗi ví dụ, một nhóm tác động lên một không gian và $p$ là ánh xạ lên không gian quỹ đạo. Nhắc lại từ G1 rằng khi một nhóm $G$ tác động lên một không gian $Y$ bởi các phép đồng phôi, không gian quỹ đạo $Y / G$ là tập các quỹ đạo với tôpô thương (@def:spq-orbit-space).

- Nhóm $\mathbb{Z}$ tác động lên $\mathbb{R}$ bởi $n \cdot x = x + n$, và $\mathbb{R} / \mathbb{Z}$ là đường tròn (@ex:spq-r-mod-z).
- Nhóm $\mathbb{Z}^2$ tác động lên $\mathbb{R}^2$ bởi các phép tịnh tiến, và $\mathbb{R}^2 / \mathbb{Z}^2$ là mặt xuyến.
- Nhóm $\{ 1, -1 \}$ tác động lên $S^n$, và $S^n / \{ \pm 1 \}$ là $\mathbb{R}P^n$.

Ánh xạ lũy thừa $z \mapsto z^n$ là ánh xạ quỹ đạo của các căn bậc $n$ của đơn vị, chúng tác động bởi phép nhân. Cây là ánh xạ quỹ đạo của $F_2$, nhóm này tác động lên $\Gamma$ bởi phép nhân trái (@sec:covr-deck).

Trong mỗi trường hợp, mỗi điểm $y$ có một lân cận $V$ mà các ảnh $g V$ đôi một rời nhau, chẳng hạn một hình vuông mở cạnh $1$ trong mặt phẳng. Khi đó các ảnh $g V$ là các lá nằm trên $p(V)$. Mục 4.4 tính $\pi_1$ của các không gian quỹ đạo như vậy từ nhóm.

Không phải ánh xạ quỹ đạo nào cũng có tính chất này. Các phép tịnh tiến bởi $\mathbb{Q}$ có các quỹ đạo trù mật, nên không khoảng nào có các ảnh rời nhau, và $\mathbb{R} / \mathbb{Q}$ có tôpô thô (@exr:spq-r-mod-q).

::: check chk:covr-examples
1. Hãy liệt kê ba tạo ảnh của $-1$ qua ánh xạ $z \mapsto z^3$, và phép nâng từ $1$ của vòng $\omega_2$ qua ánh xạ này. Phép nâng đó có phải là một vòng không?
2. Trong @ex:covr-plane-torus, hãy tìm điểm cuối của phép nâng từ $(0, 0)$ của vòng $s \mapsto (\omega_3(s), \omega_{-1}(s))$ của mặt xuyến.
3. Trong cây của @ex:covr-tree, đường đi của từ rút gọn nào kết thúc tại đỉnh mà đường đi $a b b^{-1} a b$ đi tới?
:::
