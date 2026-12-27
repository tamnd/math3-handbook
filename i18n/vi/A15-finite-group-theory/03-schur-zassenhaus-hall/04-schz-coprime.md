---
title: "Tác động nguyên tố cùng nhau"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/04-schz-coprime.md
source_hash: "f058441f"
translator: agent
reviewed_by: ""
---

Tính liên hợp của các phần bù cho ta một công cụ mà các chương sau dùng ở hầu như mọi trang. Công cụ này cho biết một nhóm $A$ gồm các tự đẳng cấu tác động lên $G$ như thế nào khi $|A|$ nguyên tố cùng nhau với $|G|$. Câu trả lời là các phần tử của $G$ mà $A$ giữ cố định kiểm soát một phần lớn của nhóm.

Cho một nhóm $A$ tác động lên một nhóm $G$ bằng các tự đẳng cấu, và ký hiệu $a(g)$ là ảnh của $g \in G$ dưới $a \in A$. Trong tích nửa trực tiếp $\Gamma = G \rtimes A$, ta có $a(g) = aga^{-1}$. Vậy hoán tử của $g$ và $a$ là
$$
[g, a] = gag^{-1}a^{-1} = g\,a(g)^{-1} \in G .
$$ {#eq:schz-commutator}
Gọi $C_G(A)$ là nhóm con gồm các $g \in G$ thỏa mãn $a(g) = g$ với mọi $a \in A$, và gọi $[G, A]$ là nhóm con sinh bởi mọi $[g, a]$. Một nhóm con $U$ của $G$ là *$A$-bất biến* nếu $a(U) = U$ với mọi $a \in A$.

::: definition def:schz-coprime-action (Tác động nguyên tố cùng nhau) {lean="none: không có trong Mathlib"}
Một **tác động nguyên tố cùng nhau** là một tác động của một nhóm hữu hạn $A$ lên một nhóm hữu hạn $G$ bằng các tự đẳng cấu sao cho $|A|$ và $|G|$ nguyên tố cùng nhau. Nếu ngoài ra $A$ hoặc $G$ giải được, ta gọi nó là một *tác động nguyên tố cùng nhau giải được*.
:::

Theo định lý cấp lẻ, mọi tác động nguyên tố cùng nhau đều giải được, vì $|A|$ hoặc $|G|$ là lẻ [@feitthompson1963]. Cũng như ở mục trước, ta không dùng điều này. Trong hầu hết các áp dụng, $A$ là cyclic hoặc là một $p$-nhóm, và giả thiết đúng mà không cần đến định lý ấy.

## Bổ đề Glauberman

::: lemma lem:schz-glauberman (Bổ đề Glauberman) {lean="none: không có trong Mathlib"}
Cho $A$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau giải được. Cho cả $A$ và $G$ tác động lên một tập $X \ne \varnothing$ sao cho $G$ bắc cầu và
$$
a(gx) = a(g)\,(ax) \qquad \text{với } a \in A,\ g \in G,\ x \in X .
$$ {#eq:schz-compatible}
Khi đó $A$ giữ cố định một điểm của $X$, và $C_G(A)$ tác động bắc cầu lên tập các điểm mà $A$ giữ cố định.
:::

Đây là **bổ đề Glauberman**.

::: proof
Theo @eq:schz-compatible, nhóm $\Gamma = G \rtimes A$ tác động lên $X$ với $(ga)x = g(ax)$. Trong $\Gamma$, nhóm con chuẩn tắc $G$ có phần bù $A$. Kế hoạch là tìm các liên hợp của $A$ trong các nhóm con ổn định của các điểm. Cho $x \in X$, và cho $\Gamma_x$ và $G_x = G \cap \Gamma_x$ là các nhóm con ổn định của nó. Với mỗi $\gamma \in \Gamma$, có $g \in G$ với $\gamma x = gx$, vì $G$ bắc cầu. Vậy $\gamma \in G\Gamma_x$, và $\Gamma = G\Gamma_x$. Do đó $\Gamma_x/G_x \cong \Gamma/G \cong A$, và $|G_x|$ nguyên tố cùng nhau với $|A|$.

*Một điểm bất động.* Theo @thm:schz-existence, $G_x$ có một phần bù $B$ trong $\Gamma_x$, và $|B| = |A|$. Vậy $B$ là một phần bù của $G$ trong $\Gamma$. Theo @thm:schz-conjugacy, áp dụng cho $G \trianglelefteq \Gamma$, có $g \in G$ với $A = gBg^{-1}$. Vì $B$ giữ cố định $x$, nhóm $A$ giữ cố định $gx$.

*Tính bắc cầu.* Cho $A$ giữ cố định $x$ và $y$, và chọn $g \in G$ với $gx = y$. Khi đó $A$ và $gAg^{-1}$ nằm trong $\Gamma_y$, và cả hai là phần bù của $G_y$ ở đó. Theo @thm:schz-conjugacy, có $h \in G_y$ với $hgAg^{-1}h^{-1} = A$. Phần tử $c = hg$ của $G$ chuẩn hóa $A$. Với $a \in A$, hoán tử $[c, a]$ nằm trong $G$ và trong $A$, nên nó bằng 1. Do đó $c \in C_G(A)$, và $cx = hy = y$.
:::

## Các nhóm con Sylow, các thương, các hoán tử

::: theorem thm:schz-coprime-action (Tác động nguyên tố cùng nhau) {lean="none: không có trong Mathlib"}
Cho $A$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau giải được, và cho $C = C_G(A)$.

1. Với mỗi số nguyên tố $p$, có một $p$-nhóm con Sylow $A$-bất biến của $G$, và $C$ hoán vị bắc cầu các nhóm con này bằng phép liên hợp. Mỗi $p$-nhóm con $A$-bất biến của $G$ nằm trong một trong số chúng.
2. Nếu $N$ là một nhóm con chuẩn tắc $A$-bất biến của $G$, thì $C_{G/N}(A) = CN/N$. Vậy mỗi lớp kề của $N$ mà $A$ biến thành chính nó chứa một phần tử mà $A$ giữ cố định.
3. Nhóm $[G, A]$ là một nhóm con chuẩn tắc $A$-bất biến của $G$, và $G = [G, A]\,C$.
4. $[[G, A], A] = [G, A]$.
:::

::: proof
1. Nhóm $G$ tác động bắc cầu lên tập các $p$-nhóm con Sylow của nó bằng phép liên hợp, và $a(gPg^{-1}) = a(g)\,a(P)\,a(g)^{-1}$. Vậy @lem:schz-glauberman cho hai khẳng định đầu tiên. Với khẳng định thứ ba, cho $Q$ là một $p$-nhóm con $A$-bất biến tối đại chứa nhóm con đã cho. Ta chứng minh rằng $Q$ là một nhóm con Sylow của $G$. Nhóm $N_G(Q)$ cũng $A$-bất biến, nên nó có một $p$-nhóm con Sylow $A$-bất biến $R$. $p$-nhóm con chuẩn tắc $Q$ của $N_G(Q)$ nằm trong $R$, nên $Q = R$. Nếu $Q$ không phải là một $p$-nhóm con Sylow của $G$, thì nó nhỏ hơn chuẩn hóa tử của nó trong một $p$-nhóm con Sylow chứa nó, theo @prop:solv-normalizers-grow. Điều này mâu thuẫn với $Q = R$.
2. Một phần tử của $CN/N$ được $A$ giữ cố định. Ngược lại, cho $gN$ được $A$ giữ cố định. Điều này có nghĩa là $A$ biến tập $X = gN$ thành chính nó. Nhóm $N$ tác động lên $X$ bằng phép nhân từ bên trái, tác động này bắc cầu vì $gN = Ng$, và @eq:schz-compatible đúng. Tác động của $A$ lên $N$ lại là một tác động nguyên tố cùng nhau giải được. Theo @lem:schz-glauberman, $A$ giữ cố định một phần tử của $gN$.
3. Với $g, x \in G$ và $a \in A$, các quy tắc của @lem:pgrp-commutator-rules cho $[xg, a] = x[g, a]x^{-1} \cdot [x, a]$. Vậy $x[g, a]x^{-1} \in [G, A]$, và $[G, A]$ chuẩn tắc. Nó $A$-bất biến, vì $b([g, a]) = [b(g), bab^{-1}]$ với $b \in A$. Theo @eq:schz-commutator, $A$ giữ cố định mọi phần tử của $G/[G, A]$. Vậy phần 2 với $N = [G, A]$ cho $G = C\,[G, A]$.
4. Cho $g \in G$ và viết $g = uc$ với $u \in [G, A]$ và $c \in C$. Khi đó $[g, a] = uc\,a(c)^{-1}a(u)^{-1} = u\,a(u)^{-1} = [u, a]$. Vậy các phần tử sinh của $[G, A]$ nằm trong $[[G, A], A]$. Bao hàm thức kia đúng vì $[G, A]$ là $A$-bất biến.
:::

::: corollary cor:schz-trivial-series (Tầm thường trên các nhân tử) {lean="none: không có trong Mathlib"}
Cho $A$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau, và cho $1 = G_0 \le G_1 \le \dots \le G_k = G$ là các nhóm con $A$-bất biến, mỗi nhóm con chuẩn tắc trong nhóm con kế tiếp. Nếu $A$ giữ cố định mọi phần tử của mỗi $G_i/G_{i-1}$, thì $A$ giữ cố định mọi phần tử của $G$.
:::

::: proof
Chỉ cần chứng minh điều này cho nhóm cyclic sinh bởi một phần tử của $A$. Vậy cho $A$ là cyclic. Ta quy nạp theo $k$, và với $k = 0$ thì không có gì phải chứng minh. Theo giả thiết quy nạp, $G_{k-1} \le C_G(A)$. Theo phần 2 của @thm:schz-coprime-action, $G = C_G(A)\,G_{k-1} = C_G(A)$.
:::

Với một $p$-nhóm $P$, ta có một chứng minh mới của @thm:pgrp-coprime-automorphism. Nếu $A$ giữ cố định mọi phần tử của $P/\Phi(P)$, thì $P = C_P(A)\,\Phi(P)$, và do đó $P = C_P(A)$ theo @thm:pgrp-nongenerators.

Các cấp phải nguyên tố cùng nhau. Nhóm $\mathbb{Z}/2$ tác động lên $\mathbb{Z}/4$ bởi $x \mapsto -x$. Trên thương $(\mathbb{Z}/4)/\{0, 2\}$, tác động này là phép đồng nhất, nhưng lớp kề $\{1, 3\}$ không có phần tử nào được giữ cố định. Ở đây $C = [G, A] = \{0, 2\}$, nên các phần 2, 3 và 4 đều sai.

## Các nhóm abel

Với một $G$ abel, tích trong phần 3 là tích trực tiếp. Khi đó không cần giả thiết giải được nào ngoài việc chính $G$ là abel.

::: corollary cor:schz-abelian-split (Tác động nguyên tố cùng nhau lên một nhóm abel) {lean="none: không có trong Mathlib"}
Cho $A$ tác động lên một nhóm abel $G$ bằng một tác động nguyên tố cùng nhau. Khi đó $G = [G, A] \times C_G(A)$.
:::

::: proof
Theo phần 3 của @thm:schz-coprime-action, $G = [G, A]\,C_G(A)$. Xét ánh xạ $E(g) = \prod_{a \in A} a(g)$. Nó là một đồng cấu vì $G$ là abel. Với $b \in A$, tích $E(b(g)) = \prod_a ab(g)$ có cùng các nhân tử với $E(g)$. Vậy $E(b(g)) = E(g)$, do đó $E([g, a]) = 1$ và $E$ tầm thường trên $[G, A]$. Với $c \in C_G(A)$, ta có $E(c) = c^{|A|}$. Vậy một phần tử $c$ của giao thỏa mãn $c^{|A|} = 1$, và $c = 1$ vì $|A|$ nguyên tố cùng nhau với $|G|$.
:::

::: example ex:schz-order-seven (Cấp 7 trên bảy vectơ)
Cho $V = (\mathbb{Z}/2)^3$, và cho $\alpha$ là ánh xạ tuyến tính có ma trận
$$
\begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} .
$$
Nó đưa vectơ cơ sở $e_1$ đến $e_2$, rồi đến $e_3$, rồi đến $e_1 + e_2$, và cứ thế qua cả bảy vectơ, xem @fig:schz-coprime. Vậy $A = \langle \alpha \rangle$ có cấp 7 và chỉ giữ cố định 0. Do đó $C_V(A) = 0$ và $[V, A] = V$.

Bây giờ cho $B$ cấp 3 hoán vị các tọa độ của $V$ theo một chu trình. Khi đó $C_V(B) = \{000, 111\}$, và $[V, B]$ gồm các vectơ có một số chẵn các số 1. Vậy $V = [V, B] \times C_V(B)$ với các cấp lần lượt là 4 và 2.
:::

::: figure fig:schz-coprime {fig=a15-schz-coprime width=0.9}
Các vectơ của $(\mathbb{Z}/2)^3$ là các đỉnh của một hình lập phương. Bên trái: ánh xạ cấp 7 dịch chuyển bảy vectơ khác 0 theo một chu trình. Bên phải: ánh xạ cấp 3 quay hình lập phương quanh đường chéo đi qua 000 và 111. Các đỉnh tô đặc tạo thành $[V, B]$, và hai đỉnh trong khung tạo thành $C_V(B)$.
:::

::: example ex:schz-field-automorphism (Một tác động lên một nhóm không giải được)
Cho $G = \mathrm{SL}_2(\mathbb{F}_{32})$, có cấp $32 \cdot 31 \cdot 33 = 32736$. Nó là nhóm đơn, như Chương 8 chứng minh, nên nó không giải được. Ánh xạ $x \mapsto x^2$ là một tự đẳng cấu cấp 5 của trường $\mathbb{F}_{32}$. Áp dụng cho các phần tử của các ma trận, nó cho một nhóm $A$ cấp 5 tác động lên $G$. Tác động này là nguyên tố cùng nhau, vì 5 không là ước của 32736, và $A$ giải được. Ta có $C_G(A) = \mathrm{SL}_2(2)$, có cấp 6. Các 2-nhóm con Sylow của $G$ ứng với 33 đường thẳng qua 0 trong $\mathbb{F}_{32}^2$. Các nhóm con $A$-bất biến trong số đó ứng với ba đường thẳng chứa một vectơ khác 0 có các tọa độ trong $\mathbb{F}_2$. Nhóm $\mathrm{SL}_2(2)$ hoán vị bắc cầu ba đường thẳng này, như phần 1 nói.
:::

::: check chk:schz-coprime
1. Cho $A$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau giải được với $C_G(A) = 1$. Chứng minh rằng $G$ có đúng một $p$-nhóm con Sylow $A$-bất biến với mỗi $p$.
2. Nhóm $\mathbb{Z}/2$ tác động lên $\mathbb{Z}/15$ bởi $x \mapsto 4x$. Tìm $[G, A]$ và $C_G(A)$.
3. Cho $A$ tác động lên $G$ bằng một tác động nguyên tố cùng nhau với $[[G, A], A] = 1$. Chứng minh rằng $A$ giữ cố định mọi phần tử của $G$.
:::
