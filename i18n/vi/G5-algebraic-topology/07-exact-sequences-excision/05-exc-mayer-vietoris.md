---
title: "Dãy Mayer-Vietoris"
source: content/G5-algebraic-topology/07-exact-sequences-excision/05-exc-mayer-vietoris.md
source_hash: "c4da20f2"
translator: agent
reviewed_by: ""
---

Mục 7.1 đã tách một chu trình của $S^2$ thành hai mảnh, mỗi mảnh nằm trong một chỏm. Dãy Mayer-Vietoris biến ý tưởng này thành một dãy khớp cho mỗi không gian là hợp của hai tập mở. Nó là bản tương tự trong đồng điều của định lý van Kampen ở Chương 3, và là cách thông thường để tính đồng điều bằng tay.

## Dãy

::: theorem thm:exc-mayer-vietoris (Dãy Mayer-Vietoris) {lean="none: chứng minh cần phép chia trọng tâm, mà Mathlib không có"}
1. Cho $A, B \subseteq X$ là các không gian con có phần trong phủ $X$. Gọi $i \colon A \cap B \to A$, $j \colon A \cap B \to B$, $k \colon A \to X$ và $l \colon B \to X$ là các phép nhúng. Tồn tại các đồng cấu $\partial \colon H_n(X) \to H_{n-1}(A \cap B)$ sao cho dãy
$$ \cdots \to H_n(A \cap B) \xrightarrow{\Phi} H_n(A) \oplus H_n(B) \xrightarrow{\Psi} H_n(X) \xrightarrow{\partial} H_{n-1}(A \cap B) \to \cdots \to H_0(X) \to 0 $$
là khớp, với $\Phi(x) = (i_* x, -j_* x)$ và $\Psi(y, z) = k_* y + l_* z$. Nếu $A \cap B$ khác rỗng, điều tương tự đúng với đồng điều rút gọn.
2. Cho $A, B \subseteq X$ với $X = A \cup B$. Giả sử $A$ và $B$ là co rút biến dạng của các tập mở $U$ và $V$, và $A \cap B$ là một co rút biến dạng của $U \cap V$. Khi đó dãy trong ý 1 là khớp với $A$ và $B$.
:::

::: proof
1. Đặt $\mathcal{U} = \{ A, B \}$. Một xích của $C^{\mathcal{U}}_n(X)$ là một tổng $a + b$ của một xích $a$ của $A$ và một xích $b$ của $B$. Vậy dãy
$$ 0 \to C_\bullet(A \cap B) \xrightarrow{x \mapsto (x, -x)} C_\bullet(A) \oplus C_\bullet(B) \xrightarrow{(a, b) \mapsto a + b} C^{\mathcal{U}}_\bullet(X) \to 0 $$
khớp ở bên phải. Nếu $a + b = 0$ thì $a = -b$ là một xích của $A$ và của $B$, nên nó là một xích của $A \cap B$. Vậy dãy khớp ở giữa, và nó khớp ở bên trái. Các ánh xạ giao hoán với $\partial$. Theo @thm:exc-long-exact ta được một dãy khớp dài, và @prop:exc-small-chains cho phép thay $H^{\mathcal{U}}_n(X)$ bởi $H_n(X)$. Với đồng điều rút gọn, hãy thêm các ánh xạ tăng cường lên $\mathbb{Z}$, $\mathbb{Z} \oplus \mathbb{Z}$ và $\mathbb{Z}$ ở bậc $-1$. Hàng các nhóm này là khớp, và lập luận cũ vẫn áp dụng được.
2. Vì $A \cup B$ là $X$ nên $U \cup V$ cũng vậy, và phần trong của $U$ và của $V$ phủ $X$. Ý 1 cho dãy với $U$ và $V$. Các phép nhúng của $A$, $B$ và $A \cap B$ là các tương đương đồng luân, nên chúng cảm sinh các đẳng cấu theo @thm:shom-homotopy-invariance. Chúng giao hoán với $\Phi$ và $\Psi$. Hãy thay mỗi nhóm của dãy bởi nhóm đẳng cấu với nó cho $A$, $B$ hoặc $A \cap B$, và dãy vẫn khớp.
:::

Đây là **dãy Mayer-Vietoris trong đồng điều**. Ánh xạ $\partial$ đến từ đường zigzag của @fig:exc-zigzag. Cho $z$ là một chu trình của $X$, và sau khi chia nhỏ, hãy viết nó dưới dạng $z = u + v$ với $u$ trong $A$ và $v$ trong $B$. Khi đó $\partial [z] = [\partial u]$. Xích $\partial u = -\partial v$ nằm trong $A \cap B$. Đây chính là phép tính của Mục 7.1. Với $S^n$, $n \ge 1$, hãy lấy các chỏm $U = \{ x_{n+1} > -\frac{1}{2} \}$ và $V = \{ x_{n+1} < \frac{1}{2} \}$ của @fig:exc-opening. Chúng co rút được, và $U \cap V$ co rút biến dạng lên xích đạo $S^{n-1}$. Vậy dãy rút gọn cho $\tilde{H}_k(S^n) \cong \tilde{H}_{k-1}(S^{n-1})$, một chứng minh thứ hai của @thm:exc-spheres.

Ý 2 không cần tập mở, và nó áp dụng được cho các phức con. Nếu $A$ và $B$ là các phức con của một phức Delta $X$ với $X = A \cup B$, thì các xích đơn hình của chúng cho một dãy khớp ngắn như trong chứng minh, không cần chia nhỏ. Vậy dãy này cũng đúng cho đồng điều đơn hình. Hãy lấy $U$ và $V$ như trong ý 2, và đặt $\mathcal{U} = \{ U, V \}$. Ánh xạ $\theta$ của @thm:shom-simplicial-singular gửi các xích đơn hình của $A \cap B$, $A$, $B$ và $X$ vào $C_\bullet(U \cap V)$, $C_\bullet(U)$, $C_\bullet(V)$ và $C^{\mathcal{U}}_\bullet(X)$. Theo ý 2 của @thm:exc-long-exact, nó gửi dãy đơn hình tới dãy kỳ dị, và nó giao hoán với $\partial$. Nó là một đẳng cấu trên các nhóm của $A \cap B$, $A$ và $B$, nên bổ đề năm (@prop:exc-five-lemma) khiến nó là một đẳng cấu trên các nhóm của $X$. Vậy hai dãy là như nhau.

## Các mặt từ hai mảnh

::: example ex:exc-mv-torus (Mặt xuyến)
Viết $T^2 = S^1 \times S^1$. Gọi $U$ là $T^2$ bỏ đi đường tròn $S^1 \times \{ -1 \}$, và gọi $V$ là $T^2$ bỏ đi $S^1 \times \{ 1 \}$ (@fig:exc-mv-torus). Mỗi tập là tích của $S^1$ với một cung mở, nên nó co rút biến dạng lên một đường tròn $S^1 \times \{ y \}$. Nhóm $H_1$ của nó là $\mathbb{Z}$ theo @thm:shom-hurewicz. Phần giao $U \cap V$ là tích của $S^1$ với hai cung, nên nó có kiểu đồng luân của hai đường tròn $\alpha$ và $\beta$. Cả hai đường tròn này đều đồng luân trong $U$ với đường tròn lõi, và điều tương tự đúng trong $V$. Dãy rút gọn có dạng
$$ 0 \to H_2(T^2) \to \mathbb{Z}^2 \xrightarrow{\Phi} \mathbb{Z} \oplus \mathbb{Z} \xrightarrow{\Psi} H_1(T^2) \xrightarrow{\partial} \tilde{H}_0(U \cap V) \to 0 , $$
vì $H_2(U) = H_2(V) = 0$ và $\tilde{H}_0(U) = \tilde{H}_0(V) = 0$. Với các cơ sở $[\alpha], [\beta]$ và hai lõi, $\Phi(s, t) = (s + t, -(s + t))$. Hạt nhân của nó được sinh bởi $(1, -1)$, nên $H_2(T^2) \cong \mathbb{Z}$. Đối hạt nhân của nó là $\mathbb{Z}^2 / \langle (1, -1) \rangle \cong \mathbb{Z}$, và $\tilde{H}_0(U \cap V) \cong \mathbb{Z}$. Vậy $0 \to \mathbb{Z} \to H_1(T^2) \to \mathbb{Z} \to 0$ là khớp. Nó chẻ ra vì $\mathbb{Z}$ tự do, và $H_1(T^2) \cong \mathbb{Z}^2$.
:::

::: figure fig:exc-mv-torus {fig=g5-exc-mv-torus width=0.85}
Mặt xuyến như hai hình trụ. (a) Hình trụ mở $U$ là mặt xuyến bỏ đi đường tròn trong, và hình trụ mở $V$ là mặt xuyến bỏ đi đường tròn ngoài. (b) Phần giao $U \cap V$ của chúng là hai dải mở, nửa trên và nửa dưới, với các đường tròn lõi $\alpha$ và $\beta$. Trong mỗi hình trụ, cả $\alpha$ lẫn $\beta$ đều đồng luân với đường tròn lõi.
:::

Phần tử sinh của $H_2(T^2)$ được gửi tới $[\alpha] - [\beta]$. Trong đường zigzag, nó là một chu trình $2$ chiều $u + v$, trong đó $u$ là một xích của $U$ có biên $\alpha - \beta$. Ánh xạ $\partial$ gửi lớp của đường tròn $z = \{ x \} \times S^1$ tới một phần tử sinh. Ở đây $u$ là cung của $z$ trong $U$ đi từ một điểm $p$ của một dải tới một điểm $q$ của dải kia, và $\partial u = q - p$.

::: example ex:exc-mv-klein (Chai Klein)
Cắt $K$ thành hai dải Möbius mở $U$ và $V$ (@fig:exc-mv-klein). Mỗi dải có kiểu đồng luân của đường tròn lõi của nó (@ex:htpy-mobius). Phần giao $U \cap V$ là một hình vành khăn mở với đường tròn lõi $\gamma$. Đường tròn biên của một dải Möbius chạy hai vòng quanh dải. Vậy với các phần tử sinh thích hợp, $i_* [\gamma] = 2$ trong $H_1(U) \cong \mathbb{Z}$ và $j_* [\gamma] = 2$ trong $H_1(V)$. Giờ $\Phi(1) = (2, -2)$ là đơn ánh, nên $H_2(K) = 0$. Đối hạt nhân của nó là $\mathbb{Z}^2 / \langle (2, -2) \rangle$. Với cơ sở $(1, -1)$ và $(0, 1)$ của $\mathbb{Z}^2$, nhóm này là $\mathbb{Z}/2 \oplus \mathbb{Z}$. Ở đây $\tilde{H}_0(U \cap V) = 0$, nên $H_1(K) \cong \mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: figure fig:exc-mv-klein {fig=g5-exc-mv-klein width=0.85}
Chai Klein như hai dải Möbius. (a) Hình vuông của chai Klein: cạnh trái và cạnh phải được dán trực tiếp, còn cạnh trên và cạnh dưới được dán kèm một phép lật. Dải $U$ quanh các cạnh được dán và dải $V$ quanh đường thẳng đứng ở giữa là các dải Möbius, vì phép lật lật ngược mỗi dải. (b) Phần giao là hai dải thẳng đứng, được phép lật nối lại thành một hình vành khăn. Đường tròn lõi $\gamma$ của nó chạy hai vòng quanh lõi của mỗi dải.
:::

Cả hai kết quả đều khớp với các phức Delta của @prop:shom-torus và @prop:shom-klein, mà không cần ma trận nào. Cùng phương pháp đó áp dụng được cho mỗi không gian $Y$ thu được từ một không gian $X$ bằng cách dán một ô $2$ chiều dọc theo một vòng $\varphi$. Gọi $c$ là tâm của ô. Lấy $U$ là không gian bỏ đi $c$ và $V$ là ô mở, như trong chứng minh của @thm:svk-attach-cell. Khi đó $U$ co rút biến dạng lên $X$, $V$ co rút được, và $U \cap V$ là một đĩa mở bỏ đi tâm. Một đường tròn quanh $c$ đồng luân trong $U$ với $\varphi$, nên nó được gửi tới lớp $[\varphi]$ trong $H_1(X)$, theo @thm:shom-hurewicz. Nếu $H_2(X) = 0$, dãy rút gọn cho
$$ 0 \to H_2(Y) \to \mathbb{Z} \xrightarrow{1 \mapsto [\varphi]} H_1(X) \to H_1(Y) \to 0 . $$ {#eq:exc-two-cell}

## Tổng nêm

Cho $x_0 \in X$ và $y_0 \in Y$ là các điểm sao cho $(X, \{ x_0 \})$ và $(Y, \{ y_0 \})$ là các cặp tốt. Khi đó $(X \sqcup Y, \{ x_0, y_0 \})$ là một cặp tốt, và không gian thương của nó là tổng nêm $X \vee Y$ (@def:spq-wedge). Theo @prop:exc-good-pair-quotient, @prop:exc-pair-sequence và tổng trực tiếp các xích của một hợp rời,
$$ \tilde{H}_n(X \vee Y) \cong H_n(X \sqcup Y, \{ x_0, y_0 \}) \cong H_n(X, x_0) \oplus H_n(Y, y_0) \cong \tilde{H}_n(X) \oplus \tilde{H}_n(Y) . $$ {#eq:exc-wedge}
Theo quy nạp, một tổng nêm $k$ đường tròn có $H_1 \cong \mathbb{Z}^k$ và $H_n = 0$ với $n \ge 2$, và một tổng nêm các mặt cầu số chiều $n_1, \dots, n_k$ có một bản sao của $\mathbb{Z}$ ở mỗi bậc $n_i$. Đẳng cấu này đến từ các phép nhúng $X$ và $Y$ vào $X \vee Y$.

## Các mặt có giống g

Theo @lem:svk-polygon và @prop:svk-surfaces, mặt $M_g$ là một bó $X$ gồm $2 g$ đường tròn với một ô $2$ chiều, được dán dọc theo từ $w = a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$. Theo @eq:exc-wedge, $H_1(X)$ là nhóm tự do trên các chữ cái và $\tilde{H}_n(X) = 0$ với $n \ne 1$. Lớp $[\varphi]$ là ảnh của $w$ trong abel hóa của nhóm tự do, ảnh này đếm mỗi chữ cái kèm dấu. Mỗi chữ cái xuất hiện một lần với mỗi dấu, nên $[\varphi] = 0$, và @eq:exc-two-cell cho
$$ H_2(M_g) \cong \mathbb{Z} , \qquad H_1(M_g) \cong \mathbb{Z}^{2 g} . $$
Với $N_h$, từ là $a_1 a_1 \cdots a_h a_h$, nên $[\varphi] = 2 (a_1 + \cdots + a_h)$, khác $0$. Vậy $H_2(N_h) = 0$. Với cơ sở $a_1, \dots, a_{h-1}, a_1 + \cdots + a_h$ của $\mathbb{Z}^h$, nhóm thương là
$$ H_1(N_h) \cong \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2 . $$
Trong mọi trường hợp $H_n = 0$ với $n \ge 3$, theo dãy. Đồng điều phân biệt $M_g$ với $N_h$: $H_2$ tách hai họ, và $H_1$ cho $g$ và $h$. Đây là dạng đồng điều của @prop:svk-surfaces, và phần tự do của $H_1$ khớp với các số Betti của Mục 6.7.

## Đường tròn bốn điểm

Cho $S$ là đường tròn bốn điểm của Mục 1.7, với các điểm mở $a$ và $b$, các điểm đóng $c$ và $d$, và $a, b < c, d$. Các tập mở nhỏ nhất chứa $c$ và $d$ là $U_c = \{ a, b, c \}$ và $U_d = \{ a, b, d \}$. Chúng phủ $S$ và chúng mở, nên ý 1 của @thm:exc-mayer-vietoris áp dụng được. Trong $U_c$, điểm $c$ là phần tử lớn nhất. Ánh xạ hằng tại $c$ nằm trên ánh xạ đồng nhất, nên hai ánh xạ đồng luân với nhau theo @lem:htpy-finite-order-homotopy, và $U_c$ co rút được. Điều tương tự đúng với $U_d$. Phần giao $U_c \cap U_d = \{ a, b \}$ gồm hai điểm mở, một không gian rời rạc. Dãy rút gọn cho
$$ 0 \to H_1(S) \xrightarrow{\partial} \tilde{H}_0(\{ a, b \}) \cong \mathbb{Z} \to 0 , $$
và $\tilde{H}_n(S) = 0$ với $n \ne 1$. Vậy $S$ có đồng điều của $S^1$, như Mục 1.7 đã hứa, mặc dù không có ánh xạ $S \to S^1$ nào là tương đương đồng luân. McCord đã chứng minh nhiều hơn [@mccord1966]. Với mỗi không gian $T_0$ hữu hạn $X$, có một phức đơn hình $\mathcal{K}_X$, có các đơn hình là các xích của $X$, và một ánh xạ $|\mathcal{K}_X| \to X$ cảm sinh các đẳng cấu trên mọi nhóm đồng luân và trên mọi nhóm đồng điều. Với đường tròn bốn điểm, $\mathcal{K}_S$ là một hình vuông (@exr:htpy-mccord).

## Tính toán với dãy

Dãy này cũng dùng để kiểm tra các phép tính. Cho $A$ và $B$ là các phức con của một phức đơn hình hữu hạn, với $X = A \cup B$. Với các xích đơn hình có hệ số hữu tỉ, mọi nhóm đều là không gian vectơ trên $\mathbb{Q}$, và dãy khớp dài của @thm:exc-long-exact là một dãy khớp các không gian vectơ. Số chiều của nhóm thứ $n$ của một phức hữu hạn là $c_n - r_n - r_{n+1}$, tức là số Betti $b_n$ của @def:shom-betti. Viết $\varphi_n$ cho hạng của $\Phi$ ở bậc $n$. Tính khớp tại ba nhóm quanh $H_n(X)$ và @cor:quo-alternating-sum cho
$$ b_n(X) = b_n(A) + b_n(B) - \varphi_n + b_{n-1}(A \cap B) - \varphi_{n-1} . $$ {#eq:exc-mv-ranks}
Tổng đan dấu của các số hạng $\varphi_n$ triệt tiêu, nên $\chi(X) = \chi(A) + \chi(B) - \chi(A \cap B)$. Điều này cũng suy ra từ việc đếm các đơn hình.

::: algorithm alg:exc-subdivide (Phép chia trọng tâm của một phức đơn hình)
1. đầu vào: một phức đơn hình $\mathcal{K}$, cho dưới dạng một danh sách các mặt cực đại, mỗi mặt là một tập đỉnh
2. liệt kê mọi mặt của mọi mặt cực đại, không lặp lại; đó là các đỉnh của $\operatorname{Sd} \mathcal{K}$
3. với mỗi mặt cực đại $\tau$, liệt kê các xích mặt $\sigma_0 \subset \sigma_1 \subset \cdots \subset \sigma_d = \tau$ với $\dim \sigma_i = i$
4. trả về các xích này làm các mặt cực đại của $\operatorname{Sd} \mathcal{K}$
:::

Một mặt cực đại số chiều $d$ có $(d + 1)!$ xích như vậy, mỗi xích ứng với một thứ tự của các đỉnh của nó. Với một phức số chiều $2$ có $f_0$ đỉnh, $f_1$ cạnh và $f_2$ tam giác, phép chia có $f_0 + f_1 + f_2$ đỉnh, $2 f_1 + 6 f_2$ cạnh và $6 f_2$ tam giác. Với một tam giác, các số này là $7$, $12$ và $6$, như trong @fig:exc-subdivision.

::: algorithm alg:exc-mv (Các hạng của một dãy Mayer-Vietoris)
1. đầu vào: hai phức đơn hình hữu hạn $A$ và $B$, cho dưới dạng các danh sách mặt cực đại
2. lập $X = A \cup B$ và $A \cap B$, gồm các mặt nằm trong cả hai
3. tính các số Betti $b_n$ của $A \cap B$, $A$, $B$ và $X$ từ hạng của các ma trận biên của chúng trên $\mathbb{Q}$
4. với mỗi $n$, tìm một cơ sở $z_1, \dots, z_m$ của các chu trình $n$ chiều của $A \cap B$ trên $\mathbb{Q}$
5. đặt $\varphi_n$ là hạng của các vectơ $(z_i, -z_i)$ cùng với các biên của $A$ và của $B$, trừ đi hạng của các biên này
6. dự đoán $b_n(X)$ theo @eq:exc-mv-ranks, so sánh với bước 3, và trả về mọi con số
:::

Gói `examples/G5/mayervietoris` làm theo cả hai thuật toán. Hàm `Subdivide` của nó cho $25$, $60$ và $36$ đơn hình với phép chia lần thứ hai của một tam giác. Hàm `Sequence` của nó tách mặt xuyến $7$ đỉnh (@fig:cw-triangulation) thành sao của một đỉnh và phần còn lại. Mục 6.3 cho thấy $7$ đỉnh là số đỉnh ít nhất cho mặt xuyến. Chương trình tìm được các số Betti $1$, $2$ và $1$ từ các mảnh.

Sao $A$ của một đỉnh là một lục giác được cắt thành $6$ tam giác, một đĩa. Phần còn lại $B$ là mặt xuyến bỏ đi một đĩa mở, có kiểu đồng luân của $S^1 \vee S^1$. Chúng gặp nhau theo liên kết của đỉnh, một chu trình gồm $6$ cạnh. Lớp của nó được gửi tới $0$ trong $H_1(B)$, vì nó là từ biên $a b a^{-1} b^{-1}$, nên $\varphi_1 = 0$.

| $n$ | $b_n(A \cap B)$ | $b_n(A)$ | $b_n(B)$ | $\varphi_n$ | $b_n(X)$ theo @eq:exc-mv-ranks |
| --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $1$ | $1$ | $1$ | $1 + 1 - 1 = 1$ |
| $1$ | $1$ | $0$ | $2$ | $0$ | $0 + 2 - 0 + 1 - 1 = 2$ |
| $2$ | $0$ | $0$ | $0$ | $0$ | $0 + 0 - 0 + 1 - 0 = 1$ |

::: check chk:exc-mayer-vietoris
1. Hãy phủ $S^1$ bởi hai cung mở gặp nhau theo hai cung. Dãy rút gọn cho gì về $H_1(S^1)$?
2. Mặt phẳng xạ ảnh là một điểm với một ô $1$ chiều và một ô $2$ chiều, được dán dọc theo vòng $a a$. @eq:exc-two-cell cho gì?
3. Đồng điều của $S^1 \vee S^2$ là gì?
:::
