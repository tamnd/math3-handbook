---
title: "Đồng điều địa phương và định lý bất biến miền"
source: content/G5-algebraic-topology/07-exact-sequences-excision/06-exc-invariance.md
source_hash: "3cb65c63"
translator: agent
reviewed_by: ""
---

Định lý cắt bỏ nói rằng đồng điều của một cặp $(X, A)$ không thay đổi khi ta cắt bỏ một tập nằm hẳn bên trong $A$. Với $A = X \setminus \{ x \}$, các nhóm $H_n(X, A)$ chỉ nhìn thấy phần không gian gần $x$. Chúng phân biệt một điểm trong của một đa tạp với một điểm biên, và chúng cho các định lý cổ điển của Jordan và Brouwer về các mặt cầu trong $S^n$.

## Đồng điều địa phương

::: definition def:exc-local-homology (Đồng điều địa phương) {lean="none: định nghĩa dùng đồng điều tương đối, mà Mathlib không có"}
Cho $X$ là một không gian và $x \in X$. Các **nhóm đồng điều địa phương** của $X$ tại $x$ là các nhóm $H_n(X, X \setminus \{ x \})$, mà ta viết là $H_n(X, X - x)$.
:::

Cho $X$ là Hausdorff, để $\{ x \}$ là tập đóng, và cho $U$ là một tập mở chứa $x$. Khi đó $Z = X \setminus U$ là tập đóng, và nó nằm trong tập mở $X - x$. Vậy định lý cắt bỏ (@thm:exc-excision) cho
$$ H_n(U, U - x) \cong H_n(X, X - x) . $$ {#eq:exc-local-excision}
Một phép đồng phôi $f \colon X \to Y$ biến cặp $(X, X - x)$ lên $(Y, Y - f(x))$, nên nó cho các đẳng cấu giữa các nhóm đồng điều địa phương. Cùng với @eq:exc-local-excision, điều tương tự đúng cho một phép đồng phôi giữa các lân cận mở của $x$ và của $f(x)$. Hai trường hợp trong mặt phẳng được vẽ ở @fig:exc-local-homology.

::: figure fig:exc-local-homology {fig=g5-exc-local-homology width=0.85}
Đồng điều địa phương trong mặt phẳng. (a) Tại một điểm $x$ của $\mathbb{R}^2$, một đĩa nhỏ bỏ đi $x$ co rút về một đường tròn quanh $x$, nên $H_2(\mathbb{R}^2, \mathbb{R}^2 - x) \cong \tilde{H}_1(S^1) \cong \mathbb{Z}$. (b) Tại một điểm $p$ trên đường thẳng biên của nửa mặt phẳng $\mathbb{H}^2$, một nửa đĩa nhỏ bỏ đi $p$ co rút về một nửa đường tròn, mà nửa đường tròn thì co rút được. Vậy mọi nhóm đồng điều địa phương tại $p$ đều bằng $0$.
:::

Gọi $\mathbb{H}^n = \{ y \in \mathbb{R}^n : y_n \ge 0 \}$ là nửa không gian đóng, với siêu phẳng biên $y_n = 0$.

::: proposition prop:exc-manifold-local (Đồng điều địa phương của một đa tạp) {lean="none: phát biểu dùng đồng điều tương đối, mà Mathlib không có"}
Cho $X$ là một không gian Hausdorff, $x \in X$ và $n \ge 1$.

1. Nếu $x$ có một lân cận mở đồng phôi với $\mathbb{R}^n$ thì $H_k(X, X - x)$ bằng $\mathbb{Z}$ khi $k = n$ và bằng $0$ khi $k \ne n$.
2. Nếu $x$ có một lân cận mở $U$ với một phép đồng phôi $h$ lên một tập con mở của $\mathbb{H}^n$, và $h(x)$ nằm trên siêu phẳng $y_n = 0$, thì $H_k(X, X - x) = 0$ với mọi $k$.
:::

::: proof
1. Theo @eq:exc-local-excision, ta có thể lấy $X = \mathbb{R}^n$ và $x = 0$. Trong dãy rút gọn của cặp (@prop:exc-pair-sequence),
$$ \tilde{H}_k(\mathbb{R}^n) \to H_k(\mathbb{R}^n, \mathbb{R}^n - 0) \xrightarrow{\partial} \tilde{H}_{k-1}(\mathbb{R}^n - 0) \to \tilde{H}_{k-1}(\mathbb{R}^n) , $$
các nhóm ở hai đầu bằng $0$, vì $\mathbb{R}^n$ co rút được. Vậy $\partial$ là một đẳng cấu. Không gian $\mathbb{R}^n - 0$ có kiểu đồng luân của $S^{n-1}$ (@prop:htpy-punctured-space), và @thm:exc-spheres cho các nhóm.
2. Đặt $p = h(x)$, và chọn $\varepsilon > 0$ đủ nhỏ để nửa quả cầu $B = \{ y \in \mathbb{H}^n : |y - p| < \varepsilon \}$ nằm trong $h(U)$. Áp dụng @eq:exc-local-excision hai lần, $H_k(X, X - x) \cong H_k(B, B - p)$. Tập $B$ lồi, nên nó co rút được. Tập $B - p$ có hình sao đối với $q = p + \frac{\varepsilon}{2} e_n$. Đoạn thẳng từ $y \in B - p$ tới $q$ nằm trong $B$, và các điểm của nó khác $y$ có tọa độ cuối dương, nên chúng không phải là $p$. Vậy $B - p$ co rút được, và dãy rút gọn của cặp cho $H_k(B, B - p) = 0$.
:::

Một đa tạp $n$ chiều có biên là một không gian Hausdorff $M$ trong đó mỗi điểm có một lân cận mở đồng phôi với một tập con mở của $\mathbb{H}^n$. Một điểm là điểm trong nếu có một phép đồng phôi như vậy gửi nó tới một điểm với $y_n > 0$, và là điểm biên nếu có một phép đồng phôi như vậy gửi nó tới một điểm với $y_n = 0$. G4 Mục 1.7 dùng hệ quả sau để định nghĩa biên.

::: corollary cor:exc-boundary (Biên được định nghĩa tốt) {lean="none: chứng minh cần đồng điều địa phương, mà Mathlib không có"}
Cho $M$ là một đa tạp $n$ chiều có biên, $n \ge 1$. Không có điểm nào của $M$ vừa là điểm trong vừa là điểm biên. Một phép đồng phôi giữa các đa tạp có biên gửi các điểm biên lên các điểm biên.
:::

::: proof
Tại một điểm trong, một quả cầu mở nhỏ quanh điểm ảnh nằm trong $\{ y_n > 0 \}$ và trong ảnh mở của bản đồ. Vậy điểm đó có một lân cận đồng phôi với $\mathbb{R}^n$, và nhóm $H_n(M, M - x)$ của nó bằng $\mathbb{Z}$ theo ý 1 của @prop:exc-manifold-local. Tại một điểm biên, mọi nhóm đồng điều địa phương đều bằng $0$ theo ý 2. Đồng điều địa phương được bảo toàn qua các phép đồng phôi, nên khẳng định thứ hai suy ra.
:::

Đồng điều địa phương cũng nhìn thấy các đỉnh của một đồ thị. Cho $G$ là một đồ thị và $v$ là một đỉnh có $k \ge 1$ cạnh, không cạnh nào là khuyên. Một sao mở nhỏ $U$ của $v$ là một nón trên $k$ điểm, nên nó co rút được, và $U - v$ là $k$ cung mở rời nhau. Dãy rút gọn của $(G, G - v)$ cho $H_1(G, G - v) \cong \tilde{H}_0(U - v) \cong \mathbb{Z}^{k-1}$. Một điểm nằm trong một cạnh có $H_1 \cong \mathbb{Z}$, như với $k = 2$. Vậy một phép đồng phôi giữa các đồ thị gửi các đỉnh có $k \ne 2$ cạnh tới các đỉnh có cùng số cạnh.

## Mặt cầu và đĩa bên trong một mặt cầu

::: proposition prop:exc-complements (Phần bù của một đĩa hoặc một mặt cầu) {lean="none: chứng minh cần dãy Mayer-Vietoris, mà Mathlib không có"}
Cho $n \ge 1$.

1. Với mỗi phép nhúng $h \colon I^k \to S^n$, tập $S^n \setminus h(I^k)$ có $\tilde{H}_i = 0$ với mọi $i$.
2. Với mỗi phép nhúng $h \colon S^k \to S^n$ với $k < n$, nhóm $\tilde{H}_i(S^n \setminus h(S^k))$ bằng $\mathbb{Z}$ khi $i = n - k - 1$, và bằng $0$ với mọi $i$ khác.
:::

::: proof
Ảnh của một tập compact là compact, do đó đóng trong $S^n$, nên mọi phần bù đều mở trong $S^n$. Chúng khác rỗng, vì $I^k$ và $S^k$ không đồng phôi với $S^n$: $I^k$ co rút được, còn $S^n$ thì không (@thm:exc-spheres).

1. Quy nạp theo $k$. Với $k = 0$, tập $S^n$ bỏ đi một điểm đồng phôi với $\mathbb{R}^n$ qua phép chiếu nổi, nên nó co rút được. Cho $k \ge 1$, và giả sử tồn tại một lớp $\alpha \ne 0$ của $\tilde{H}_i(S^n \setminus h(I^k))$. Gọi $A$ và $B$ là phần bù của $h(I^{k-1} \times [0, \frac{1}{2}])$ và của $h(I^{k-1} \times [\frac{1}{2}, 1])$. Khi đó $A \cap B$ là phần bù của $h(I^k)$. Hợp $A \cup B$ là phần bù của đĩa $h(I^{k-1} \times \{ \frac{1}{2} \})$, nên các nhóm rút gọn của nó bằng $0$ theo giả thiết quy nạp. Theo dạng rút gọn của @thm:exc-mayer-vietoris, $\Phi$ là một đẳng cấu, nên $\alpha$ khác không trong ít nhất một trong hai nhóm $\tilde{H}_i(A)$ và $\tilde{H}_i(B)$. Lặp lại với nửa khoảng. Ta được các khoảng $J_1 \supset J_2 \supset \cdots$ có độ dài $2^{-m}$, sao cho $\alpha$ khác $0$ trong đồng điều của phần bù của $h(I^{k-1} \times J_m)$. Gọi $\{ t \}$ là giao của các khoảng. Theo giả thiết quy nạp, $\alpha$ bằng $0$ trong đồng điều của phần bù của $h(I^{k-1} \times \{ t \})$. Vậy một chu trình $z$ của $\alpha$ là biên của một xích $c$ ở đó. Ảnh $C$ của $c$ là compact. Các tập compact $h(I^{k-1} \times J_m)$ giảm dần, và giao của chúng không gặp $C$. Vậy một trong số chúng không gặp $C$, và $\alpha$ bằng $0$ trong đồng điều của phần bù của tập đó. Đây là một mâu thuẫn.
2. Quy nạp theo $k$. Với $k = 0$, tập $S^n$ bỏ đi hai điểm đồng phôi với $\mathbb{R}^n$ bỏ đi một điểm, tập này có kiểu đồng luân của $S^{n-1}$. Cho $k \ge 1$, và viết $S^k$ là hợp của nửa mặt cầu đóng trên $D_+$ và nửa mặt cầu đóng dưới $D_-$, hai đĩa gặp nhau theo $S^{k-1}$. Đặt $A = S^n \setminus h(D_+)$ và $B = S^n \setminus h(D_-)$. Khi đó $A \cap B = S^n \setminus h(S^k)$ và $A \cup B = S^n \setminus h(S^{k-1})$. Theo ý 1, $A$ và $B$ không có đồng điều rút gọn. Ngoài ra $A \cap B$ khác rỗng, vì $S^k$ không đồng phôi với $S^n$ theo @thm:exc-spheres. Vậy dãy rút gọn cho $\tilde{H}_i(A \cap B) \cong \tilde{H}_{i+1}(A \cup B)$, và quy nạp cho các nhóm.
:::

Với $k = 1$ và $n = 3$, phần bù của mỗi nút trong $S^3$ có đồng điều của một đường tròn, $\tilde{H}_1 \cong \mathbb{Z}$. Vậy đồng điều không phân biệt được các nút. Nhóm cơ bản của Chương 3 phân biệt được một số nút, chẳng hạn nút ba lá với nút tầm thường (@exr:exc-knot-complement).

## Định lý Jordan-Brouwer

::: theorem thm:exc-jordan-brouwer (Định lý tách Jordan-Brouwer) {lean="none: chứng minh cần dãy Mayer-Vietoris, mà Mathlib không có"}
Cho $n \ge 1$, và cho $h \colon S^{n-1} \to S^n$ là một phép nhúng, với ảnh $C$. Khi đó $S^n \setminus C$ có đúng hai thành phần liên thông đường. Chúng là các tập mở, và $C$ là biên của mỗi thành phần.
:::

::: proof
Theo ý 2 của @prop:exc-complements với $k = n - 1$, $\tilde{H}_0(S^n \setminus C) \cong \mathbb{Z}$. Vậy $H_0 \cong \mathbb{Z}^2$, và có hai thành phần liên thông đường $W_1$ và $W_2$ (@thm:shom-h0). Tập $S^n \setminus C$ mở trong $S^n$, và mỗi điểm có một quả cầu nhỏ quanh nó, quả cầu này liên thông đường. Vậy $W_1$ và $W_2$ là các tập mở. Bao đóng của $W_1$ không gặp tập mở $W_2$, nên biên của $W_1$ nằm trong $C$. Ngược lại, cho $x = h(s) \in C$, và cho $N$ là một lân cận mở của $x$. Chọn một đĩa đóng nhỏ $D \subseteq S^{n-1}$ quanh $s$ với $h(D) \subseteq N$. Phần còn lại của mặt cầu, tức là bao đóng của $S^{n-1} \setminus D$, là một đĩa đóng. Vậy ảnh của nó không tách $S^n$, theo ý 1 của @prop:exc-complements. Lấy một đường $\gamma$ từ một điểm của $W_1$ tới một điểm của $W_2$ không gặp ảnh này. Đường đó phải gặp $C$, và thời điểm đầu tiên $t$ mà nó gặp $C$ cho $\gamma(t) \in h(D) \subseteq N$. Với $s < t$ gần $t$, $\gamma(s)$ nằm trong $N$ và trong $W_1$. Vậy $x$ nằm trong bao đóng của $W_1$, và nằm trên biên của nó. Điều tương tự đúng với $W_2$.
:::

Nếu $C$ bỏ sót một điểm của $S^n$ thì bỏ điểm này đi ta được $\mathbb{R}^n$. Vậy mỗi mặt cầu $C \subseteq \mathbb{R}^n$ được nhúng, có số chiều $n - 1$, có hai thành phần trong phần bù của nó. Một thành phần chứa phần bên ngoài của một quả cầu lớn, và thành phần kia bị chặn (@fig:exc-jordan). Với $n = 2$, đây là định lý đường cong Jordan [@jordan1887; @veblen1905]. Alexander chứng minh định lý ở mọi số chiều bằng đồng điều, theo phương pháp của @prop:exc-complements [@alexander1922]. Với $n = 3$, các phần không nhất thiết là quả cầu: phần bên ngoài của mặt cầu có sừng của Alexander không đơn liên.

::: figure fig:exc-jordan {fig=g5-exc-jordan width=0.75}
Định lý Jordan-Brouwer với $n = 2$. Một đường cong đóng $C$ không tự cắt, vẽ trên mặt phẳng, tức là mặt cầu bỏ đi một điểm. Phần bù của nó có hai phần: phần bên trong $W_1$, bị chặn, và phần bên ngoài $W_2$. Mỗi điểm của $C$ là giới hạn của các điểm của $W_1$ và của các điểm của $W_2$.
:::

## Định lý bất biến miền

::: theorem thm:exc-invariance-domain (Định lý bất biến miền) {lean="none: Mathlib không có định lý bất biến miền"}
Cho $U \subseteq \mathbb{R}^n$ là tập mở, và cho $f \colon U \to \mathbb{R}^n$ liên tục và đơn ánh. Khi đó $f(U)$ là tập mở, và $f$ là một phép đồng phôi từ $U$ lên $f(U)$.
:::

Đây là **định lý bất biến miền** của Brouwer [@brouwer1912]. G4 Mục 2.6 dùng nó cho các bản đồ của đa tạp.

::: proof
Xem $\mathbb{R}^n$ là $S^n$ bỏ đi một điểm. Cho $x \in U$, cho $D \subseteq U$ là một quả cầu đóng quanh $x$, và cho $S$ là mặt cầu biên của nó. Các thu hẹp của $f$ lên $D$ và lên $S$ là các phép nhúng, theo @thm:tcpt-homeomorphism. Theo @thm:exc-jordan-brouwer, $S^n \setminus f(S)$ có hai thành phần liên thông đường. Nó là hợp rời của $S^n \setminus f(D)$ và $f(D \setminus S)$. Tập thứ nhất liên thông đường theo ý 1 của @prop:exc-complements, vì $D$ đồng phôi với $I^n$. Tập thứ hai là ảnh của một quả cầu mở, nên nó liên thông đường. Mỗi tập trong hai tập này nằm trong một thành phần, và cùng nhau chúng lấp đầy cả hai thành phần. Vậy $f(D \setminus S)$ là một thành phần liên thông đường, và nó mở theo @thm:exc-jordan-brouwer. Nó chứa $f(x)$ và nằm trong $f(U)$. Vậy $f(U)$ mở trong $\mathbb{R}^n$. Cùng lập luận đó cho mỗi tập con mở của $U$ cho thấy $f$ biến tập mở thành tập mở. Vậy nghịch đảo của $f$ liên tục.
:::

Hai số chiều phải bằng nhau. Ánh xạ $t \mapsto (\cos t, \sin t)$ từ khoảng mở $(0, 2 \pi)$ vào $\mathbb{R}^2$ liên tục và đơn ánh, nhưng ảnh của nó không mở. Định lý bất biến miền cho lại @cor:exc-invariance-dimension như sau. Cho $g \colon \mathbb{R}^n \to \mathbb{R}^m$ là một phép đồng phôi với $m < n$. Khi đó $g$ theo sau bởi phép nhúng $\mathbb{R}^m$ vào $\mathbb{R}^n$ là liên tục và đơn ánh, nhưng ảnh của nó nằm trong một siêu phẳng và không mở.

::: check chk:exc-invariance
1. Các nhóm đồng điều địa phương của $\mathbb{R}$ tại một điểm, và của nửa đường thẳng đóng $[0, \infty)$ tại $0$, là gì?
2. Đồng điều của $S^4$ bỏ đi một đường tròn được nhúng là gì?
3. Một ánh xạ liên tục đơn ánh $\mathbb{R}^2 \to \mathbb{R}^2$ có thể có ảnh là nửa mặt phẳng đóng $\mathbb{H}^2$ không?
:::
