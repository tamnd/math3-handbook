---
title: "Các hệ quả của đối ngẫu"
source: content/G5-algebraic-topology/11-poincare-duality/06-pdual-consequences.md
source_hash: "dd01b762"
translator: agent
reviewed_by: ""
---

Mục này rút ra các hệ quả của @thm:pdual-closed. Tích cup ghép cặp đối đồng điều ở các bậc bù nhau, và phép ghép cặp đó là hoàn hảo. Nó cho tính đối xứng của các số Betti, đặc trưng Euler của các đa tạp có số chiều lẻ, dạng giao, và vành của $\mathbb{C}P^n$.

Cho $M$ là một đa tạp đóng $n$ chiều. Mỗi đa tạp compact có đồng điều hữu hạn sinh [@hatcher2002, Corollaries A.8 and A.9]. Vậy các số Betti $b_k = b_k(M)$ của @def:shom-betti được định nghĩa, và $H_k(M; F)$ có số chiều hữu hạn với mỗi trường $F$.

## Phép ghép cặp

Theo phần 2 của @prop:pdual-cap-cup, $\langle a \smile b, [M] \rangle = \langle b, a \frown [M] \rangle$. Vậy phép ghép cặp các tích cup là ánh xạ đối ngẫu tiếp theo bởi phép đánh giá.

::: theorem thm:pdual-pairing (Phép ghép cặp tích cup) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $M$ là một đa tạp đóng được $R$-định hướng $n$ chiều, và xét
$$ H^k(M; R) \times H^{n-k}(M; R) \to R , \qquad (a, b) \mapsto \langle a \smile b, [M] \rangle . $$ {#eq:pdual-pairing}

1. Nếu $R$ là một trường, phép ghép cặp không suy biến. Với mỗi $a \ne 0$ có $b$ với $\langle a \smile b, [M] \rangle \ne 0$, và với mỗi $b \ne 0$ có $a$ với cùng tính chất đó.
2. Nếu $R = \mathbb{Z}$, cho $\mathcal{T}^k$ là nhóm con xoắn của $H^k(M)$. Khi đó phép ghép cặp cảm sinh một phép ghép cặp giữa $H^k(M) / \mathcal{T}^k$ và $H^{n-k}(M) / \mathcal{T}^{n-k}$. Ma trận của nó trong hai cơ sở bất kỳ là vuông với định thức $\pm 1$.
:::

::: proof
1. Cho $a \ne 0$. Khi đó $D a = a \frown [M] \ne 0$ theo @thm:pdual-closed. Các đối xích $\operatorname{Hom}(C_k(M), R)$ là các ánh xạ $R$-tuyến tính trên $C_k(M; R)$, và đối ngẫu của một dãy khớp các không gian vectơ là khớp. Vậy phép đánh giá $H^{n-k}(M; R) \to \operatorname{Hom}_R(H_{n-k}(M; R), R)$ là một đẳng cấu, và có một $b$ với $\langle b, D a \rangle \ne 0$. Với phía còn lại, $a \smile b = \pm b \smile a$ theo @thm:cup-commutative, và cùng lập luận áp dụng được cho $b$.
2. Giá trị của một lớp xoắn trên một chu trình là một phần tử xoắn của $\mathbb{Z}$, nên nó bằng $0$. Do đó phép ghép cặp chuyển xuống các thương. Theo @eq:coh-uct-z, phép đánh giá cho một đẳng cấu $H^{n-k}(M) / \mathcal{T}^{n-k} \cong \operatorname{Hom}(H_{n-k}(M), \mathbb{Z})$. Mỗi đồng cấu vào $\mathbb{Z}$ triệt tiêu phần xoắn của $H_{n-k}(M)$. Theo @thm:pdual-closed, $D$ cảm sinh một đẳng cấu $H^k(M) / \mathcal{T}^k \cong H_{n-k}(M) / \text{torsion}$. Gộp lại, chúng cho một đẳng cấu $b \mapsto (a \mapsto \langle b, D a \rangle)$ từ $H^{n-k}(M) / \mathcal{T}^{n-k}$ vào $\operatorname{Hom}(H^k(M) / \mathcal{T}^k, \mathbb{Z})$. Cả hai nhóm đều tự do với cùng hạng. Trong các cơ sở, ma trận của ánh xạ này là ma trận của phép ghép cặp, và một ma trận nguyên cho một đẳng cấu của $\mathbb{Z}^r$ có định thức $\pm 1$.
:::

Phần 1 đúng với mọi đa tạp đóng với $F = \mathbb{Z}/2$. Trên $\mathbb{R}P^2$, phép ghép cặp $H^1 \times H^1 \to \mathbb{Z}/2$ là ma trận $(1)$, nên $\alpha \smile \alpha \ne 0$, phù hợp với @ex:cup-rp2.

## Số Betti và đặc trưng Euler

::: corollary cor:pdual-betti-symmetry (Tính đối xứng của các số Betti) {lean="none: chứng minh cần đối ngẫu Poincaré, mà Mathlib không có"}
Cho $M$ là một đa tạp đóng liên thông định hướng được $n$ chiều. Khi đó $b_k = b_{n-k}$ với mỗi $k$, và các nhóm con xoắn của $H_k(M)$ và $H_{n-k-1}(M)$ đẳng cấu. Với mọi $M$ đóng, $\dim H_k(M; \mathbb{Z}/2) = \dim H_{n-k}(M; \mathbb{Z}/2)$.
:::

::: proof
Cho $T_j$ là nhóm con xoắn của $H_j(M)$. Theo @thm:pdual-closed và @eq:coh-uct-z,
$$ H_k(M) \cong H^{n-k}(M) \cong \mathbb{Z}^{b_{n-k}} \oplus T_{n-k-1} . $$
Một nhóm abel hữu hạn sinh là tổng của nhóm con xoắn của nó và một nhóm tự do, và cả hai được xác định sai khác đẳng cấu. Vậy $b_k = b_{n-k}$ và $T_k \cong T_{n-k-1}$. Khẳng định cuối suy ra từ @thm:pdual-closed với $\mathbb{Z}/2$ và trường hợp trường trong chứng minh của @thm:pdual-pairing.
:::

Với một đa tạp đóng liên thông định hướng được $3$ chiều, điều này cho $H_3 \cong \mathbb{Z}$, $H_2 \cong \mathbb{Z}^{b_1}$ tự do, và $H_0 \cong \mathbb{Z}$. Toàn bộ phần xoắn nằm trong $H_1$. Không gian thấu kính $L(m, r)$ có $H_\bullet = \mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$. Với $\mathbb{R}P^2$, các nhóm $\mathbb{Z}, \mathbb{Z}/2, 0$ không có tính đối xứng đó, nhưng các số chiều $1, 1, 1$ trên $\mathbb{Z}/2$ thì có.

::: example ex:pdual-three-torus (Mặt xuyến ba chiều)
Theo @prop:cup-tn, $H^*(T^3)$ có cơ sở $1$; $\alpha_1, \alpha_2, \alpha_3$; $\alpha_{23}, \alpha_{13}, \alpha_{12}$; $\alpha_{123}$, với $\alpha_{jk} = \alpha_j \alpha_k$. Vậy $H^3(T^3) \cong \mathbb{Z}$. Theo @eq:coh-uct-z, $H^3(T^3)$ là tổng của $\mathbb{Z}^{b_3}$ và nhóm con xoắn của $H_2(T^3)$. Do đó $b_3 = 1$, và $T^3$ định hướng được theo phần 2 của @thm:pdual-top-homology. Hãy chọn định hướng với $\langle \alpha_{123}, [T^3] \rangle = 1$.

Các số Betti là $1, 3, 3, 1$, như @cor:pdual-betti-symmetry đòi hỏi. Phép ghép cặp $H^1 \times H^2 \to \mathbb{Z}$ của @thm:pdual-pairing gửi $(a, b)$ tới $\langle a \smile b, [T^3] \rangle$. Một tích $\alpha_i \alpha_j \alpha_k$ bằng $0$ khi hai chỉ số bằng nhau, vì $\alpha_i^2 = 0$. Ngược lại nó bằng $\pm \alpha_{123}$, và mỗi lần đổi chỗ hai thừa số kề nhau làm đổi dấu. Vậy
$$ \alpha_1 \alpha_{23} = \alpha_{123} , \qquad \alpha_2 \alpha_{13} = - \alpha_{123} , \qquad \alpha_3 \alpha_{12} = \alpha_{123} . $$
Trong các cơ sở $\alpha_1, \alpha_2, \alpha_3$ và $\alpha_{23}, \alpha_{13}, \alpha_{12}$, ma trận của phép ghép cặp là ma trận chéo với các phần tử $1, -1, 1$. Định thức của nó là $-1$, nên phép ghép cặp là đơn môđula, như @thm:pdual-pairing khẳng định. Ánh xạ đối ngẫu gửi cơ sở $\alpha_{23}, \alpha_{13}, \alpha_{12}$ của $H^2$ tới một cơ sở của $H_1(T^3)$, và cơ sở $\alpha_1, \alpha_2, \alpha_3$ của $H^1$ tới một cơ sở của $H_2(T^3)$.
:::

Tương tự [[euler-characteristic-cw|đặc trưng Euler của một phức CW]], đặc trưng Euler của một đa tạp đóng là $\chi(M) = \sum_k (-1)^k b_k$. Theo @thm:cell-euler-invariance, đây là số của @def:cell-euler khi $M$ là một phức CW hữu hạn.

::: proposition prop:pdual-odd-euler (Số chiều lẻ) {lean="none: chứng minh cần đối ngẫu Poincaré, mà Mathlib không có"}
Cho $M$ là một đa tạp đóng $n$ chiều. Khi đó $\chi(M) = \sum_k (-1)^k \dim H_k(M; \mathbb{Z}/2)$. Nếu $n$ lẻ, thì $\chi(M) = 0$.
:::

::: proof
Cho $t_k$ là số hạng tử cyclic có cấp chẵn trong $H_k(M)$. Theo @thm:coh-uct-homology, $H_k(M; \mathbb{Z}/2)$ là tổng của $H_k(M) \otimes \mathbb{Z}/2$, có số chiều $b_k + t_k$, và $\operatorname{Tor}(H_{k-1}(M), \mathbb{Z}/2)$, có số chiều $t_{k-1}$. Trong tổng đan dấu, mỗi $t_k$ xuất hiện một lần với dấu $(-1)^k$ và một lần với dấu $(-1)^{k+1}$, nên các $t_k$ triệt tiêu nhau. Bây giờ cho $n$ lẻ và $d_k = \dim H_k(M; \mathbb{Z}/2)$. Khi đó $d_k = d_{n-k}$ theo @cor:pdual-betti-symmetry, và $(-1)^{n-k} = - (-1)^k$. Vậy các số hạng của $k$ và $n - k$ triệt tiêu nhau, và tổng bằng $0$.
:::

Chứng minh này không cần định hướng. Chẳng hạn $\mathbb{R}P^3$ có $b_\bullet = 1, 0, 0, 1$ và $\chi = 0$, và mỗi đa tạp đóng $3$ chiều có $\chi = 0$. Ở số chiều chẵn không có quy tắc như vậy: $\chi(S^2) = 2$ và $\chi(T) = 0$.

## Dạng giao

Cho $M$ là một đa tạp đóng đã định hướng có số chiều chẵn $n = 2m$, và cho $\mathcal{T}^m$ là nhóm con xoắn của $H^m(M)$.

::: definition def:pdual-intersection-form (Dạng giao) {lean="none: định nghĩa dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Ta gọi **dạng giao** của $M$ là dạng song tuyến tính
$$ Q_M \colon H^m(M) / \mathcal{T}^m \times H^m(M) / \mathcal{T}^m \to \mathbb{Z} , \qquad Q_M(a, b) = \langle a \smile b, [M] \rangle . $$ {#eq:pdual-intersection-form}
:::

Theo @thm:cup-commutative, $Q_M(b, a) = (-1)^{m^2} Q_M(a, b) = (-1)^m Q_M(a, b)$. Vậy $Q_M$ đối xứng khi $m$ chẵn. Khi $m$ lẻ, $2 \, Q_M(a, a) = 0$, nên $Q_M$ là thay phiên (@def:form-alternating). Theo @thm:pdual-pairing, ma trận của nó có định thức $\pm 1$: dạng này là đơn môđula. Đổi định hướng thì đổi dấu của $Q_M$. Khi $m$ chẵn, [[signature|ký số]] của $Q_M$ trên $\mathbb{R}$ (@def:form-signature) được gọi là ký số $\sigma(M)$ của $M$.

Cái tên đến từ các đường cong. Trên mặt xuyến, $\alpha$ và $\beta$ đối ngẫu với các vòng $a$ và $b$. Theo @prop:cup-surfaces, $Q_T(\alpha, \beta) = 1$, nên
$$ Q_T = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} . $$
Hai đường cong gặp nhau một lần, như trong @fig:pdual-intersection-torus và @fig:cup-intersection. Tổng quát, $Q_M(a, b)$ đếm có dấu các điểm mà hai chu trình đối ngẫu với $a$ và $b$ cắt nhau, nhưng chương này không chứng minh điều đó.

::: figure fig:pdual-intersection-torus {fig=g5-pdual-intersection-torus width=0.75}
Mặt xuyến như một hình vuông với các cạnh đối diện được đồng nhất. Các đường cong $a$ và $b$ cắt nhau một lần. Ma trận của $Q_T$ trong cơ sở $\alpha$, $\beta$ đối ngẫu với $a$ và $b$ có định thức $1$.
:::

Với mặt $M_g$, @prop:cup-surfaces cho ma trận khối với $g$ khối $Q_T$ trên đường chéo. Các đường cong $a_i$ và $b_i$ cắt nhau một lần, và các đường cong từ các quai khác nhau không gặp nhau (@fig:pdual-genus-two-form). Trên một trường, @thm:form-symplectic-basis nói rằng mỗi dạng thay phiên không suy biến có một ma trận dạng này. Với $\mathbb{C}P^2$, @prop:pdual-cpn dưới đây chứng tỏ rằng $x^2$ sinh $H^4$, nên $Q_{\mathbb{C}P^2} = (1)$ với định hướng có $\langle x^2, [\mathbb{C}P^2] \rangle = 1$, và khi đó $\sigma(\mathbb{C}P^2) = 1$.

::: figure fig:pdual-genus-two-form {fig=g5-pdual-genus-two-form width=0.85}
Mặt có giống $2$ với các đường cong $a_1$, $b_1$, $a_2$, $b_2$. Mỗi $a_i$ cắt $b_i$ một lần, và các cặp khác không gặp nhau. Ma trận của dạng giao có hai khối.
:::

::: algorithm alg:pdual-pairing (Ma trận của phép ghép cặp)
1. đầu vào: một mặt đóng cho dưới dạng một phức đơn hình có thứ tự, và một môđun $\ell$, với $\ell = 0$ cho $\mathbb{Z}$
2. tìm một lớp cơ bản $z$ bằng @alg:pdual-orient; nếu $\ell = 0$ và các tam giác không thể định hướng nhất quán, dừng
3. tính các đối chu trình $\alpha_1, \ldots, \alpha_r$ bậc $1$ có các lớp lập thành một cơ sở của $H^1$
4. với mỗi cặp $(i, j)$, tính $\alpha_i \smile \alpha_j$ bằng @alg:cup-aw và đặt $t_{i j} = (\alpha_i \smile \alpha_j)(z)$, rút gọn modulo $\ell$
5. trả về ma trận $(t_{i j})$ và định thức của nó
:::

Các hàm `Pairing` và `Det` của `examples/G5/duality/duality.go` làm theo thuật toán này. Trên mặt xuyến với $7$ đỉnh, chúng cho $\left( \begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix} \right)$, trong một cơ sở khác $\alpha$, $\beta$, với định thức $1$. Trên một mặt giống $2$ với $11$ đỉnh, ma trận $4 \times 4$ có định thức $1$. Trên $\mathbb{R}P^2$ với $6$ đỉnh, chương trình dừng với $\ell = 0$ và cho $(1)$ với $\ell = 2$.

## Vành của các không gian xạ ảnh

::: proposition prop:pdual-cpn (Vành của các không gian xạ ảnh qua đối ngẫu) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
1. $H^*(\mathbb{C}P^n) \cong \mathbb{Z}[x] / (x^{n+1})$, với $x$ là một phần tử sinh của $H^2(\mathbb{C}P^n)$.
2. $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[\alpha] / (\alpha^{n+1})$, với $\alpha$ là phần tử sinh của $H^1(\mathbb{R}P^n; \mathbb{Z}/2)$.
:::

::: proof
*Phần 1.* Không gian $\mathbb{C}P^n$ compact và Hausdorff, và các tập $\{ z_i \ne 0 \}$ là mở và đồng phôi với $\mathbb{C}^n$. Vậy nó là một đa tạp đóng $2n$ chiều. Theo @prop:cell-cpn, nó có một ô ở mỗi số chiều chẵn tới $2n$, và khung $2$ chiều của nó là $\mathbb{C}P^1 = S^2$. Các ô khác có số chiều ít nhất $4$, nên $\pi_1(\mathbb{C}P^n) \cong \pi_1(S^2) = 1$ theo @prop:svk-higher-cells. Khi đó @prop:pdual-orientation-cover chứng tỏ rằng $\mathbb{C}P^n$ định hướng được. Theo @prop:cell-cpn và @prop:coh-free-case, $H^{2k}(\mathbb{C}P^n) \cong \mathbb{Z}$ với $0 \le k \le n$, và các nhóm khác bằng $0$.

Ta chứng minh bằng quy nạp theo $n$ rằng $x^k$ sinh $H^{2k}(\mathbb{C}P^n)$ với $k \le n$. Với $n = 1$, điều này đúng. Cho $n \ge 2$, và cho $i \colon \mathbb{C}P^{n-1} \to \mathbb{C}P^n$ là phép nhúng. Nó chứa mọi ô trừ ô cao nhất, nên $\mathbb{C}P^{n-1}$ là khung $(2n-1)$ chiều của $\mathbb{C}P^n$. Theo phần 1 của @lem:cell-skeleta, $H_j(\mathbb{C}P^n, \mathbb{C}P^{n-1})$ bằng $\mathbb{Z}$ với $j = 2n$ và bằng $0$ trong các trường hợp khác. Vậy @thm:coh-uct, áp dụng cho phức tự do $C_\bullet(\mathbb{C}P^n, \mathbb{C}P^{n-1})$, cho $H^j(\mathbb{C}P^n, \mathbb{C}P^{n-1}) = 0$ với $j < 2n$. Theo dãy khớp của cặp, $i^*$ là một đẳng cấu ở các bậc tới $2n - 2$. Nó bảo toàn tích cup, nên $x^k$ sinh $H^{2k}(\mathbb{C}P^n)$ với $k \le n - 1$ theo quy nạp. Bây giờ $H^2$ và $H^{2n-2}$ bằng $\mathbb{Z}$, không có xoắn, và phần 2 của @thm:pdual-pairing nói rằng phép ghép cặp của chúng có một ma trận $1 \times 1$ với định thức $\pm 1$. Vậy $\langle x \smile x^{n-1}, [\mathbb{C}P^n] \rangle = \pm 1$, và $x^n$ sinh $H^{2n}$. Do đó $x^k$ sinh $H^{2k}$ với mọi $k \le n$, và $x^{n+1} = 0$ vì $H^{2n+2} = 0$.

*Phần 2.* Như với $\mathbb{C}P^n$, không gian $\mathbb{R}P^n$ compact và Hausdorff, và các tập $\{ x_i \ne 0 \}$ là mở và đồng phôi với $\mathbb{R}^n$, nên nó là một đa tạp đóng $n$ chiều. Cùng phép quy nạp đó dùng được với $\mathbb{R}P^{n-1} \subset \mathbb{R}P^n$, các nhóm $\mathbb{Z}/2$ của @prop:coh-rpn ở các bậc từ $0$ tới $n$, và phần 1 của @thm:pdual-pairing với $\mathbb{Z}/2$. Không gian $\mathbb{R}P^n$ có thể không định hướng được, nhưng lớp cơ bản hệ số $\mathbb{Z}/2$ của nó tồn tại theo @thm:pdual-fundamental-class. Vì $H^1 = \{ 0, \alpha \}$ và $\alpha^{n-1} \ne 0$, tính không suy biến cho $\alpha^{n-1} \smile \alpha \ne 0$.
:::

Chứng minh này chỉ dùng tích cup và đối ngẫu, chứ không dùng hình học của @thm:cup-projective trong Mục 10.5.

::: proposition prop:pdual-wedge (Một tổng nêm không là đa tạp) {lean="none: chứng minh cần tích cup, mà Mathlib không có"}
$\mathbb{C}P^2$ không tương đương đồng luân với $S^2 \vee S^4$. Tổng quát hơn, $S^2 \vee S^4$ không tương đương đồng luân với bất kỳ đa tạp đóng $4$ chiều nào.
:::

::: proof
Cho $X = S^2 \vee S^4$. Các nhóm của nó là $\mathbb{Z}$, $0$, $\mathbb{Z}$, $0$, $\mathbb{Z}$, giống như của $\mathbb{C}P^2$. Theo @prop:cup-wedge, bình phương của mỗi lớp $a \in H^2(X)$ là $r^* (c \smile c)$ với một $c \in H^2(S^2)$ nào đó, và $c \smile c \in H^4(S^2) = 0$. Vậy mọi tích của hai lớp bậc $2$ đều bằng $0$. Giả sử $X$ tương đương đồng luân với một đa tạp đóng $4$ chiều $M$. Khi đó $M$ liên thông với $H_4(M) \cong \mathbb{Z}$, nên $M$ định hướng được theo @thm:pdual-top-homology. Phép ghép cặp $H^2(M) \times H^2(M) \to \mathbb{Z}$ khi đó bằng $0$ trên $\mathbb{Z} \times \mathbb{Z}$, nhưng định thức của nó phải bằng $\pm 1$ theo @thm:pdual-pairing. Đây là một mâu thuẫn. Đặc biệt, $M = \mathbb{C}P^2$ là không thể.
:::

::: check chk:pdual-consequences
1. Hãy tìm mọi số Betti của một đa tạp đóng liên thông định hướng được $4$ chiều $M$ với $b_1 = 1$ và $b_2 = 3$, và tìm $\chi(M)$.
2. Hãy viết ma trận của $Q_{M_2}$ và tính định thức của nó.
3. Trong chứng minh của @prop:pdual-cpn với $n = 2$, phép ghép cặp nào chứng tỏ rằng $x^2$ sinh $H^4(\mathbb{C}P^2)$?
:::
