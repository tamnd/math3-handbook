---
title: Phức CW
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/02-cw-complexes.md
source_hash: "dbce8c18"
translator: agent
reviewed_by: ""
---

Mặt xuyến và các mặt cầu của @sec:cw-examples được dựng theo từng giai đoạn: trước hết là các điểm, rồi các ô $1$ chiều, rồi các ô $2$ chiều. Mục này biến các giai đoạn đó thành một định nghĩa. Sau đó nó cho các không gian xạ ảnh một cấu trúc với một ô ở mỗi chiều, và dựng hai không gian có ô ở mọi chiều.

## Định nghĩa

::: definition def:cw-complex (Phức CW)
Một **phức CW** là một không gian $X$ cùng một dãy các không gian con $X^0 \subseteq X^1 \subseteq X^2 \subseteq \cdots$, thỏa mãn ba điều kiện.

1. $X^0$ là một không gian rời rạc.
2. Với mỗi $n \ge 1$, không gian $X^n$ thu được từ $X^{n-1}$ bằng cách dán các ô $n$ chiều $D^n_\alpha$, với $\alpha$ thuộc một tập $J_n$, dọc theo các ánh xạ $\varphi_\alpha \colon S^{n-1} \to X^{n-1}$.
3. $X$ là hợp của các $X^n$, và một tập $F \subseteq X$ là đóng khi và chỉ khi $F \cap X^n$ đóng trong $X^n$ với mỗi $n$.

Không gian $X^n$ là **khung $n$ chiều** của $X$. Nếu $X = X^n$ với một $n$ nào đó, thì $n$ nhỏ nhất như vậy là *số chiều* của $X$. Phức là *hữu hạn* nếu tổng cộng nó có hữu hạn ô.
:::

::: lean def:cw-complex
:::

Tôpô của điều kiện 3 là *tôpô yếu* của các khung. Nếu $X = X^n$, thì điều kiện 3 tự động đúng, vì $F \cap X^n = F$. Vậy điều kiện này chỉ có ý nghĩa khi $X$ có ô ở mọi chiều.

Để dựng một phức CW, ta chọn các tập $J_n$ và các ánh xạ $\varphi_\alpha$ lần lượt từng chiều một, rồi cho hợp của chúng tôpô yếu. Mặt xuyến của @sec:cw-examples có $J_0$, $J_1$ và $J_2$ với $1$, $2$ và $1$ phần tử. Mặt cầu $S^n$ có hai cấu trúc: một ô $0$ chiều và một ô $n$ chiều, hoặc hai ô ở mỗi chiều cho đến $n$. Một đồ thị tôpô (@def:svk-graph) là một phức CW có số chiều nhiều nhất là $1$.

::: definition def:cw-characteristic-map (Ánh xạ đặc trưng và ánh xạ dán)
Cho $X$ là một phức CW, và cho $\alpha \in J_n$. **Ánh xạ đặc trưng** $\Phi_\alpha \colon D^n \to X$ của ô $\alpha$ là ánh xạ $D^n_\alpha \to X^n$ của phép dán, tiếp theo là phép bao hàm $X^n$ vào $X$. Thu hẹp của nó lên $S^{n-1}$ là ánh xạ $\varphi_\alpha \colon S^{n-1} \to X^{n-1}$, tức **ánh xạ dán** của ô. Ảnh $e_\alpha = \Phi_\alpha(\operatorname{int} D^n)$ là *ô mở*, còn $\Phi_\alpha(D^n)$ là *ô đóng*. Với một ô $0$ chiều $x \in X^0$, ô mở, ô đóng và ảnh của $\Phi_x \colon D^0 \to X$ đều là điểm $x$.
:::

::: lean def:cw-characteristic-map
:::

Theo @lem:cw-attach, ánh xạ $\Phi_\alpha$ gửi $\operatorname{int} D^n$ đồng phôi lên $e_\alpha$, và $e_\alpha$ mở trong $X^n$. Nhưng $e_\alpha$ không nhất thiết mở trong $X$, vì các ô có số chiều cao hơn được dán vào nó. Chẳng hạn, ô $1$ chiều $a$ của mặt xuyến không mở trong $T^2$, vì mỗi đĩa quanh một điểm của $a$ đều gặp ô $2$ chiều. Ô đóng là ảnh của một tập compact, nên nó compact (@thm:tcpt-image). Theo tính liên tục, nó nằm trong bao đóng của $e_\alpha$.

::: lemma lem:cw-topology (Tôpô của một phức CW) {lean="none: thư viện này có phần 2 và phần 3 ở một dạng khác, nhưng không có phần 1"}
Cho $X$ là một phức CW.

1. Mỗi khung $X^n$ là một tập con đóng của $X$, và tôpô của $X^n$ là tôpô con của nó.
2. $X$ là hợp rời của các ô mở của nó, thuộc mọi chiều.
3. Một tập $F \subseteq X$ là đóng khi và chỉ khi $\Phi_\alpha^{-1}(F)$ đóng trong $D^n$ với mỗi ô $\alpha$, thuộc mỗi chiều $n$. Vậy $X$ mang tôpô cuối của các ánh xạ đặc trưng của nó (@def:tmap-final), và một ánh xạ $f$ từ $X$ vào một không gian là liên tục khi và chỉ khi mỗi $f \Phi_\alpha$ liên tục.
:::

::: proof
Với phần 1, @lem:cw-attach nói rằng $X^{m-1}$ là một không gian con đóng của $X^m$. Bằng quy nạp, $X^n$ là một không gian con đóng của $X^m$ với $n \le m$. Cho $C \subseteq X^n$ đóng trong $X^n$. Với $m \le n$, tập $C \cap X^m$ đóng trong không gian con $X^m$ của $X^n$. Với $m > n$, tập $C$ đóng trong $X^n$, tập này lại đóng trong $X^m$, nên $C$ đóng trong $X^m$. Theo điều kiện 3 của @def:cw-complex, $C$ đóng trong $X$. Với $C = X^n$, điều này cho thấy $X^n$ đóng trong $X$. Ngược lại, nếu $F$ đóng trong $X$, thì $F \cap X^n$ đóng trong $X^n$ theo điều kiện 3. Vậy các tập đóng của $X^n$ là vết của các tập đóng của $X$.

Với phần 2, cho $x \in X$, và cho $n$ là số nhỏ nhất với $x \in X^n$. Nếu $n = 0$, thì $x$ là một ô $0$ chiều. Nếu $n \ge 1$, thì $x \in X^n \setminus X^{n-1}$. Theo phần 2 của @lem:cw-attach, tập này là hợp rời của các ô $n$ chiều mở. Vậy mỗi điểm nằm trong đúng một ô mở.

Với phần 3, nếu $F$ đóng, thì mỗi $\Phi_\alpha^{-1}(F)$ đóng, vì $\Phi_\alpha$ liên tục. Ngược lại, giả sử mọi nghịch ảnh này đều đóng. Ta chứng minh bằng quy nạp theo $n$ rằng $F \cap X^n$ đóng trong $X^n$. Với $n = 0$ điều này đúng, vì $X^0$ rời rạc. Với $n \ge 1$, phần 3 của @lem:cw-attach nói rằng $F \cap X^n$ đóng khi $F \cap X^{n-1}$ đóng trong $X^{n-1}$ và mỗi $\Phi_\alpha^{-1}(F)$ với $\alpha \in J_n$ đóng trong $D^n$. Cả hai đều đúng, theo giả thiết quy nạp và theo giả thiết. Vậy $F$ đóng theo điều kiện 3. Khẳng định cuối cùng là @thm:tmap-final-universal.
:::

Phần 3 là dạng của tôpô mà ta dùng nhiều nhất. Một ánh xạ đi ra từ một phức CW có thể được dựng từng ô một, và nó liên tục khi nó liên tục trên mỗi quả cầu đóng $D^n_\alpha$. Điều tương tự đúng cho một phép đồng luân $H \colon X \times I \to Z$. Theo phần 3, ánh xạ từ hợp rời của các quả cầu $D^n_\alpha$ lên $X$ là một ánh xạ thương. Vậy theo @lem:htpy-quotient-product, $H$ liên tục khi và chỉ khi mỗi ánh xạ $H \circ (\Phi_\alpha \times \mathrm{id})$ trên $D^n_\alpha \times I$ liên tục.

@fig:cw-skeleta cho thấy các khung của một cấu trúc thứ hai trên mặt xuyến. Cho mỗi đường tròn thừa số hai ô $0$ chiều và hai ô $1$ chiều, như trong @sec:cw-examples. Các tích của các ô là $4$ điểm, $2 \cdot 2 + 2 \cdot 2 = 8$ khoảng mở và $4$ hình vuông mở. Số đếm đan dấu là $4 - 8 + 4 = 0$, giống như với cấu trúc có $1$, $2$ và $1$ ô.

::: figure fig:cw-skeleta {fig=g5-cw-skeleta width=0.95}
Một cấu trúc mịn hơn trên mặt xuyến, tích của hai đường tròn, mỗi đường tròn có hai ô $0$ chiều và hai ô $1$ chiều. Hình vuông đại diện cho mặt xuyến, và các cạnh đối diện được dán với nhau. (a) Khung $0$ chiều, với $4$ điểm. (b) Khung $1$ chiều, với $8$ cạnh. (c) Mặt xuyến, với $4$ hình vuông làm các ô $2$ chiều.
:::

## Phức con

::: definition def:cw-subcomplex (Phức con)
Một **phức con** của một phức CW $X$ là một tập con đóng $A \subseteq X$ là hợp của các ô mở của $X$. Khi đó cặp $(X, A)$ là một *cặp CW*.
:::

::: lean def:cw-subcomplex
:::

Mỗi khung $X^n$ là một phức con, theo @lem:cw-topology. Trong cấu trúc trên $S^n$ với hai ô ở mỗi chiều, mỗi $S^k$ với $k \le n$ là một phức con. Một đỉnh cùng với một cạnh mở của một đồ thị không phải là một phức con, vì nó không đóng: đầu mút kia của cạnh nằm trong bao đóng của nó.

Cho $A$ là một phức con và cho $e_\alpha \subseteq A$ là một ô $n$ chiều mở. Ô đóng $\Phi_\alpha(D^n)$ nằm trong bao đóng của $e_\alpha$, mà bao đóng này nằm trong $A$ vì $A$ đóng. Đặc biệt, ánh xạ dán $\varphi_\alpha$ nhận giá trị trong $A^{n-1} = A \cap X^{n-1}$. Vậy các ô của $A$ được dán vào các ô của $A$. Kết quả tiếp theo nói rằng bản thân $A$ là một phức CW.

::: proposition prop:cw-subcomplex-complex (Một phức con là một phức CW)
Cho $A$ là một phức con của một phức CW $X$, và đặt $A^n = A \cap X^n$. Khi đó $A$, với các khung $A^n$, các ô của $X$ nằm trong $A$ và các ánh xạ dán của chúng, là một phức CW. Tôpô của nó như một phức là tôpô con cảm sinh từ $X$.
:::

::: proof
Tập $A^0$ rời rạc vì là một tập con của $X^0$. Cho $n \ge 1$, và cho $J'_n \subseteq J_n$ là tập các ô $n$ chiều nằm trong $A$. Ánh xạ thương $q \colon X^{n-1} \sqcup \bigsqcup_{J_n} D^n_\alpha \to X^n$ gửi $A^{n-1} \sqcup \bigsqcup_{J'_n} D^n_\alpha$ lên $A^n$, theo đoạn văn trước. Trên tập con này, nó dán đúng những điểm mà phép dán các ô $J'_n$ vào $A^{n-1}$ dán. Còn lại là so sánh các tôpô. Cho $F \subseteq A^n$ gặp $A^{n-1}$ và mỗi $D^n_\alpha$ với $\alpha \in J'_n$ theo các tập đóng. Bằng quy nạp theo $n$, tập $A^{n-1}$ mang tôpô con và đóng trong $X^{n-1}$, nên $F \cap A^{n-1}$ đóng trong $X^{n-1}$. Với $\beta \in J_n \setminus J'_n$, ô mở $e_\beta$ không gặp $A$. Vậy nghịch ảnh của $F$ trong $D^n_\beta$ nằm trong $S^{n-1}$, nơi nó là $\varphi_\beta^{-1}(F \cap A^{n-1})$, một tập đóng. Theo phần 3 của @lem:cw-attach, $F$ đóng trong $X^n$. Do đó $A^n$ là không gian dán, với tôpô con, và nó đóng trong $X^n$.

Với tôpô yếu, cho $F \subseteq A$ gặp mỗi $A^n$ theo một tập đóng của $A^n$. Vì $A^n$ đóng trong $X^n$, tập $F \cap X^n = F \cap A^n$ đóng trong $X^n$. Vậy $F$ đóng trong $X$.
:::

::: lean prop:cw-subcomplex-complex
:::

## Các không gian xạ ảnh

G1 đã định nghĩa không gian xạ ảnh thực $\mathbb{R}P^n$ là không gian quỹ đạo $S^n / \{ \pm 1 \}$, không gian các đường thẳng qua gốc tọa độ của $\mathbb{R}^{n+1}$. Ta viết $[x]$ cho lớp của một vectơ đơn vị $x$, nên $[x] = [-x]$. Ánh xạ $\mathbb{R}^n \to \mathbb{R}^{n+1}$, $x \mapsto (x, 0)$, gửi $S^{n-1}$ vào $S^n$ và cảm sinh một ánh xạ $\mathbb{R}P^{n-1} \to \mathbb{R}P^n$. Nó là đơn ánh, và ta xem $\mathbb{R}P^{n-1}$ như một tập con của $\mathbb{R}P^n$. Hai sự kiện làm cho các không gian này khớp với @lem:cw-recognize. Không gian $\mathbb{R}P^n$ compact, vì là ảnh của $S^n$. Nó cũng Hausdorff. Ánh xạ $[x] \mapsto x x^{\mathsf{T}}$ vào các ma trận đối xứng là liên tục, theo @thm:spq-quotient-universal. Nó là đơn ánh: nếu $x x^{\mathsf{T}} = y y^{\mathsf{T}}$, áp dụng hai vế lên $x$ ta được $x = (y^{\mathsf{T}} x) \, y$, nên $y = \pm x$. Một không gian có một đơn ánh liên tục vào một không gian Hausdorff thì Hausdorff.

**Không gian xạ ảnh phức** $\mathbb{C}P^n$ là không gian các đường thẳng phức qua gốc tọa độ của $\mathbb{C}^{n+1}$. Nó là không gian quỹ đạo của mặt cầu đơn vị $S^{2n+1} \subseteq \mathbb{C}^{n+1}$ dưới tác động của nhóm đường tròn, trong đó $\lambda \in S^1$ tác động bởi $z \mapsto \lambda z$. Ta viết $[z]$ cho lớp của $z$, nên $[z] = [\lambda z]$ với $|\lambda| = 1$. Cùng các lập luận đó cho thấy $\mathbb{C}P^n$ compact và Hausdorff: nếu $z z^* = w w^*$ với chuyển vị liên hợp $w^*$, thì $z = (w^* z) \, w$ với $|w^* z| = 1$. Một lần nữa $\mathbb{C}P^{n-1} \subseteq \mathbb{C}P^n$ qua $[z] \mapsto [z, 0]$. Không gian $\mathbb{C}P^0$ là một điểm.

::: proposition prop:cw-projective (Các không gian xạ ảnh) {lean="none: Mathlib không có cấu trúc CW trên các không gian xạ ảnh"}
1. $\mathbb{R}P^n$ là một phức CW với một ô ở mỗi chiều $0, 1, \ldots, n$. Khung $k$ chiều của nó là $\mathbb{R}P^k$, và ánh xạ dán của ô $k$ chiều là ánh xạ thương $S^{k-1} \to \mathbb{R}P^{k-1}$.
2. $\mathbb{C}P^n$ là một phức CW với một ô ở mỗi chiều $0, 2, \ldots, 2n$. Khung $2k$ chiều của nó là $\mathbb{C}P^k$, và ánh xạ dán của ô $2k$ chiều là ánh xạ thương $S^{2k-1} \to \mathbb{C}P^{k-1}$.
:::

::: proof
Với phần 1, bằng quy nạp theo $n$, chỉ cần chứng minh rằng $\mathbb{R}P^n$ thu được từ $\mathbb{R}P^{n-1}$ bằng cách dán một ô $n$ chiều dọc theo ánh xạ thương $\pi \colon S^{n-1} \to \mathbb{R}P^{n-1}$. Định nghĩa $g$ trên $\mathbb{R}P^{n-1} \sqcup D^n$ bởi phép bao hàm trên $\mathbb{R}P^{n-1}$, và bởi
$$ g(x) = \bigl[ x, \sqrt{1 - |x|^2} \, \bigr] \qquad (x \in D^n) . $$
Nó liên tục, vì $x \mapsto (x, \sqrt{1 - |x|^2})$ ánh xạ $D^n$ lên bán cầu trên đóng của $S^n$. Mỗi đường thẳng qua gốc tọa độ gặp bán cầu trên đóng, nên $g$ là toàn ánh. Một điểm $[y, t]$ với $t \neq 0$ có đúng một đại diện với $t > 0$, nên $g$ đơn ánh trên $\operatorname{int} D^n$, với ảnh rời với $\mathbb{R}P^{n-1}$. Với $x \in S^{n-1}$ ta được $g(x) = [x, 0] = \pi(x)$, chính là cách dán của phép dán. Vậy $g$ dán đúng những điểm mà phép dán dán, và @lem:cw-recognize cho ta khẳng định.

Với phần 2, cho $D^{2n}$ là quả cầu đơn vị của $\mathbb{C}^n = \mathbb{R}^{2n}$, và định nghĩa $g(z) = [z, \sqrt{1 - |z|^2}]$ trên nó, cùng phép bao hàm trên $\mathbb{C}P^{n-1}$. Một điểm $[w, s]$ với $s \neq 0$ có đúng một đại diện với $s$ thực và dương: nhân với $\lambda = |s|/s$. Các điểm với $s = 0$ tạo thành $\mathbb{C}P^{n-1}$. Phần còn lại của chứng minh phần 1 giữ nguyên từng chữ.
:::

Với $n = 2$, ánh xạ dán $S^1 \to \mathbb{R}P^1$ dán $x$ với $-x$. Qua phép đồng phôi $\mathbb{R}P^1 \cong S^1$ của G1, nó là ánh xạ $z \mapsto z^2$ theo ký hiệu phức. Vậy $\mathbb{R}P^2$ là đĩa với các điểm biên xuyên tâm đối được dán với nhau, tức hình vuông $a b a b$ của @sec:svk-surfaces và đa giác $a a$ của @fig:cw-rp2. Tương tự, $\mathbb{C}P^1$ là một điểm được dán thêm một ô $2$ chiều, nên $\mathbb{C}P^1 \cong S^2$ theo @ex:cw-sphere-one-cell.

::: figure fig:cw-rp2 {fig=g5-cw-rp2 width=0.85}
Mặt phẳng xạ ảnh $\mathbb{R}P^2$ như một phức CW. (a) Đĩa $D^2$, với mỗi điểm biên $x$ được dán với $-x$. Hai nửa của biên đều đọc chữ cái $a$, nên từ là $a a$. (b) Các ô: một điểm $v$, một ô $1$ chiều $a$ có bao đóng là đường tròn $\mathbb{R}P^1$, và một ô $2$ chiều được dán dọc theo vòng $a a$.
:::

Các không gian thấu kính của Chương 4 cũng có một ô ở mỗi chiều, nhưng các ánh xạ dán của chúng không phải là ánh xạ thương [@hatcher2002, Example 2.43]. Cho $n \ge 2$, $m \ge 2$, $\zeta = e^{2 \pi i / m}$, và cho $r_1, \ldots, r_n$ là các số nguyên nguyên tố cùng nhau với $m$. Cho $L$ là không gian quỹ đạo của tác động $k \cdot z = (\zeta^{k r_1} z_1, \ldots, \zeta^{k r_n} z_n)$ trên $S^{2n-1} \subseteq \mathbb{C}^n$ của @exr:covr-lens-higher, với ánh xạ quỹ đạo $\pi$. Với $n = 2$, $r_1 = 1$ và $r_2 = r$, đây là không gian thấu kính $L(m, r)$ của @eq:covr-lens-action. Với $m = 2$ nó là $\mathbb{R}P^{2n-1}$. Với $k \le n$, ta xem $S^{2k-1}$ là tập các điểm của $S^{2n-1}$ có $z_j = 0$ với $j > k$.

::: proposition prop:cw-lens (Các ô của một không gian thấu kính) {lean="none: Mathlib không có không gian thấu kính"}
Không gian $L$ là một phức CW với một ô ở mỗi chiều $0, 1, \ldots, 2n - 1$. Với $1 \le k \le n$, các điều sau đúng.

1. Khung $(2k-1)$ chiều là $\pi(S^{2k-1})$.
2. Ô $(2k-2)$ chiều có ánh xạ đặc trưng $\Phi_k(x) = \pi(x, \sqrt{1 - |x|^2})$ trên quả cầu $D^{2k-2}$ của $\mathbb{C}^{k-1}$. Ánh xạ dán của nó là ánh xạ quỹ đạo $S^{2k-3} \to \pi(S^{2k-3})$.
3. Chọn $b$ với $b r_k \equiv -1 \pmod m$, và đặt $\rho(x) = (\zeta^{b r_1} x_1, \ldots, \zeta^{b r_{k-1}} x_{k-1})$. Ô $(2k-1)$ chiều được dán bởi $\Phi_k(x)$ tại các điểm $(x, u)$ của $S^{2k-2} \subseteq \mathbb{C}^{k-1} \times \mathbb{R}$ với $u \le 0$, và bởi $\Phi_k(\rho(x))$ tại các điểm với $u \ge 0$.
:::

::: proof
Tác động là bởi các ánh xạ unita, nên nó bảo toàn khoảng cách. Trước hết, $L$ là Hausdorff. Cho $\pi(y) \neq \pi(y')$. Hai quỹ đạo là hữu hạn và rời nhau. Cho $\varepsilon$ nhỏ hơn một nửa khoảng cách nhỏ nhất giữa chúng, và cho $U$ và $U'$ là hợp của các quả cầu mở bán kính $\varepsilon$ quanh các điểm của hai quỹ đạo. Các tập này mở, rời nhau và bất biến, nên $\pi(U)$ và $\pi(U')$ là hai tập mở rời nhau tách hai điểm. Mỗi tập $\pi(S^j)$ compact, vì là ảnh của một tập compact.

Cho $H_k$ là tập các điểm của $S^{2k-1}$ với $z_k$ thực và $z_k \ge 0$, sao cho $\pi(H_k) = \Phi_k(D^{2k-2})$. Nhân với $\zeta^{j r_k}$ với $j = 0, \ldots, m - 1$ sẽ quay $z_k$ qua tất cả các căn bậc $m$ của đơn vị, vì $r_k$ nguyên tố cùng nhau với $m$. Vậy mỗi quỹ đạo của một điểm với $z_k \neq 0$ có đúng một điểm với $0 \le \arg z_k < 2 \pi / m$. Ta chứng minh bằng quy nạp rằng $\pi(H_k)$ thu được từ $\pi(S^{2k-3})$ bằng cách dán ô $(2k-2)$ chiều, và $\pi(S^{2k-1})$ thu được từ $\pi(H_k)$ bằng cách dán ô $(2k-1)$ chiều. Với $k = 1$, tập $\pi(H_1)$ là điểm $\pi(1, 0, \ldots, 0)$. Mỗi bước dùng @lem:cw-recognize, vì tất cả các không gian này đều compact Hausdorff.

Ánh xạ $\Phi_k$ ánh xạ $D^{2k-2}$ lên $\pi(H_k)$. Với $|x| < 1$, tọa độ $z_k$ của $(x, \sqrt{1 - |x|^2})$ là dương, nên quỹ đạo không có điểm nào khác của $H_k$ và không có điểm nào của $S^{2k-3}$. Với $|x| = 1$ ta được $\pi(x, 0)$. Vậy $\Phi_k$ dán đúng như ánh xạ dán của phần 2.

Với ô lẻ chiều, viết $t = \sqrt{1 - |x|^2}$ cho $(x, u) \in D^{2k-1}$, sao cho $|u| \le t$. Đặt
$$ h(x, u) = \bigl( x, \ t \, e^{\pi i (1 + u / t) / m} \bigr) \quad (t > 0) , \qquad h(x, u) = (x, 0) \quad (t = 0) . $$
Nó liên tục, vì $|h(x, u) - (x, 0)| = t$, và nó ánh xạ vào $S^{2k-1}$. Khi $u$ chạy từ $-t$ đến $t$, argument của $z_k$ chạy từ $0$ đến $2 \pi / m$. Ánh xạ $\pi h$ gửi phần trong của $D^{2k-1}$ một cách đơn ánh lên các quỹ đạo với $0 < \arg z_k < 2 \pi / m$, những quỹ đạo không gặp $\pi(H_k)$. Cùng với các quỹ đạo trong $\pi(H_k)$, đây là toàn bộ $\pi(S^{2k-1})$. Tại $u = -t$ ta được $\pi h(x, u) = \Phi_k(x)$. Tại $u = t$, điểm $h(x, u) = (x, t \zeta)$ có cùng quỹ đạo với $b \cdot (x, t \zeta) = (\rho(x), t)$, nên $\pi h(x, u) = \Phi_k(\rho(x))$. Đây là các cách dán của phần 3. Phép quy nạp kết thúc với $\pi(S^{2n-1}) = L$.
:::

Với $k = 2$, ô $2$ chiều được dán dọc theo ánh xạ quỹ đạo $S^1 \to S^1 / (\mathbb{Z}/m)$. Sau phép đồng phôi $z \mapsto z^m$ giữa $S^1 / (\mathbb{Z}/m)$ và $S^1$, vòng này chạy $m$ lần quanh đường tròn. Vậy khung $2$ chiều là không gian của @ex:svk-cyclic với vòng $z \mapsto z^m$. Khi đó @thm:cw-two-skeleton lại cho $\pi_1(L) \cong \mathbb{Z}/m$, như trong @prop:covr-lens.

## Các phức có số chiều vô hạn

Các mặt cầu nằm lồng trong nhau: $S^n \subseteq S^{n+1}$ là tập nơi tọa độ cuối cùng bằng $0$. Trong cấu trúc với hai ô ở mỗi chiều, $S^{n+1}$ thu được từ $S^n$ bằng cách dán hai ô $(n+1)$ chiều, tức hai bán cầu. Hợp của chúng, với tôpô yếu của điều kiện 3 của @def:cw-complex, là phức CW $S^\infty$. Như một tập hợp, $S^\infty$ là tập các dãy số thực $(x_1, x_2, \ldots)$ chỉ có hữu hạn số hạng khác không và $\sum x_i^2 = 1$. Một tập là đóng khi nó gặp mỗi $S^n$ theo một tập đóng.

Tương tự, $\mathbb{R}P^{n+1}$ thu được từ $\mathbb{R}P^n$ bằng cách dán một ô, theo @prop:cw-projective. Hợp của chúng, với tôpô yếu, là phức CW $\mathbb{R}P^\infty$, với một ô ở mỗi chiều. Ánh xạ $x \mapsto -x$ của $S^\infty$ hoán đổi hai ô của mỗi chiều, và $\mathbb{R}P^\infty$ là thương của $S^\infty$ theo ánh xạ đó, cả như một không gian. Thật vậy, trong cả hai tôpô, một tập $F$ đóng khi và chỉ khi mỗi $F \cap \mathbb{R}P^n$ có nghịch ảnh đóng trong $S^n$, vì $\mathbb{R}P^n = S^n / \{ \pm 1 \}$. Các không gian xạ ảnh phức cho ta $\mathbb{C}P^\infty$, với một ô ở mỗi chiều chẵn. Trong @sec:cw-properties ta chứng minh rằng $S^\infty$ co rút được, dù không mặt cầu $S^n$ nào co rút được.

::: check chk:cw-complexes
1. Cho $S^1$ cấu trúc với ba ô $0$ chiều và ba ô $1$ chiều. Hãy liệt kê mọi phức con liên thông của nó.
2. Vì sao ô mở $e$ của $\mathbb{R}P^1$ không phải là một phức con của $\mathbb{R}P^2$, và phức con nhỏ nhất chứa nó là gì?
3. Điểm nào của $\mathbb{R}P^2$ là $g(\frac12, 0)$ trong chứng minh của @prop:cw-projective, xem như một đường thẳng trong $\mathbb{R}^3$?
:::
