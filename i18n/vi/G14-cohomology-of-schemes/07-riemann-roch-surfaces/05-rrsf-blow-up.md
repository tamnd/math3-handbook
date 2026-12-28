---
title: "Nổ một điểm"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/05-rrsf-blow-up.md
source_hash: "f83eaefe"
translator: agent
reviewed_by: ""
---

## Phép nổ của một vành địa phương chính quy

Cho $(A, \mathfrak{m}, \kappa)$ là một vành địa phương chính quy có số chiều $2$ với $\mathfrak{m} = (u, v)$. Gọi $B$ là [[blow-up-of-subscheme|phép nổ]] của $\operatorname{Spec} A$ tại điểm đóng (@def:prj-blow-up), và $E \subset B$ là ước ngoại lệ. Ta dùng các tọa độ $x, y$ trên $\mathbb{P}^1_A$.

::: lemma lem:rrsf-blow-up-equation (Một phương trình) {lean="none: Mathlib không có các phép nổ"}
Phép nổ $B$ là lược đồ con đóng $xv = yu$ của $\mathbb{P}^1_A$, và $xv - yu$ là một lát cắt chính quy của $\mathcal{O}(1)$. Lược đồ $B$ là chính quy. Đường cong $E$ là $\mathbb{P}^1_\kappa$, và $\mathcal{O}_B(-E) \cong \mathcal{O}(1)|_B$.
:::

::: proof
Theo @prop:prj-blow-up-pieces, đồng cấu $x \mapsto ut$, $y \mapsto vt$ làm cho $B$ trở thành một lược đồ con đóng của $\mathbb{P}^1_A$. Mảnh của nó trên $x \neq 0$ là phổ của $A[v/u] \subset \operatorname{Frac} A$, với $s = y/x \mapsto v/u$.

*Hạt nhân.* Đặt $R = A[s]/(us - v)$. Ta khẳng định rằng $u$ không là ước của không trên $R$. Giả sử $ug = (us - v)h$ trong $A[s]$. Modulo $u$, đẳng thức này nói rằng $v\bar{h} = 0$ trong $(A/u)[s]$, và $A/u$ là một miền nguyên mà trong đó $v \neq 0$. Vậy $h = uh'$ và $g = (us - v)h'$, và điều này chứng minh khẳng định. Do đó $R$ là một vành con của $R[u^{-1}] = A[u^{-1}][s]/(s - v/u) = A[u^{-1}]$, và $R \cong A[v/u]$. Vậy $B$ có phương trình $us - v = 0$ trên $x \neq 0$. Do tính đối xứng, nó có phương trình $u - v(x/y) = 0$ trên $y \neq 0$. Các phần tử $us - v$ và $u - v(x/y)$ khác $0$ trong các vành đa thức trên một miền nguyên, nên lát cắt này là chính quy.

*Đường cong $E$.* Trên $\operatorname{Spec} R$, iđêan $\mathfrak{m}R$ là $uR$, vì $v = su$, và $R/uR = \kappa[s]$. Vậy $E$ là toàn bộ $\mathbb{P}^1_\kappa$. Iđêan của $E$ có các cơ sở địa phương $u$ và $v$ trên hai mảnh, với $u = (x/y)v$. Bó $\mathcal{O}(1)$ có các cơ sở địa phương $x$ và $y$ với $x = (x/y)y$. Vậy $x \mapsto u$, $y \mapsto v$ là một đẳng cấu $\mathcal{O}(1)|_B \cong \mathcal{O}_B(-E)$.

*Tính chính quy.* Bên ngoài $E$, lược đồ $B$ là $\operatorname{Spec} A$ bỏ đi điểm đóng, và lược đồ này là chính quy. Tại một điểm của $E$, phần tử $u$ hoặc $v$, vốn không là ước của không, sinh ra iđêan của $E$, và vành thương là một vành địa phương của $\mathbb{P}^1_\kappa$, chính quy với số chiều $d \leq 1$. Vậy vành địa phương của $B$ có số chiều $d + 1$ (@prop:hsam-hypersurface), và iđêan tối đại của nó có $d + 1$ phần tử sinh.
:::

::: theorem thm:rrsf-blow-up-cohomology (Đối đồng điều của một phép nổ) {lean="none: Mathlib không có các phép nổ"}

1. Ta có $H^0(B, \mathcal{O}_B) = A$ và $H^i(B, \mathcal{O}_B) = 0$ với $i > 0$.
2. Cho $\pi : \widetilde{X} \to X$ là phép nổ của một mặt $X$ tại một điểm đóng $x$. Khi đó $\pi_\ast\mathcal{O}_{\widetilde{X}} = \mathcal{O}_X$ và $R^i\pi_\ast\mathcal{O}_{\widetilde{X}} = 0$ với $i > 0$. Với mỗi bó tự do địa phương $\mathcal{E}$ hạng hữu hạn trên $X$ và mọi $i$, ta có $H^i(\widetilde{X}, \pi^\ast\mathcal{E}) \cong H^i(X, \mathcal{E})$.
:::

::: proof

1. Bổ đề cho ta một dãy khớp $0 \to \mathcal{O}(-1) \to \mathcal{O} \to \mathcal{O}_B \to 0$ trên $\mathbb{P}^1_A$. Theo @thm:cpsp-cohomology, mọi nhóm đối đồng điều của $\mathcal{O}(-1)$ bằng $0$, $H^0(\mathcal{O}) = A$, và $H^i(\mathcal{O}) = 0$ với $i > 0$.
2. Đại số Rees giao hoán với phép địa phương hóa, nên phép nổ giao hoán với cấu xạ phẳng $\operatorname{Spec} \mathcal{O}_{X, y} \to X$ với mỗi $y \in X$. Theo @thm:cech-flat-base-change, thớ của $R^i\pi_\ast\mathcal{O}_{\widetilde{X}}$ tại $y$ là $H^i$ của bó cấu trúc trên $\operatorname{Spec} \mathcal{O}_{X, y}$. Với $y = x$, đây là phần 1. Nếu $x$ không thuộc $\operatorname{Spec} \mathcal{O}_{X, y}$ thì phép nổ ở đó là một đẳng cấu. Điểm $x$ là đóng, nên đây là tất cả các trường hợp. Theo công thức chiếu (@prop:cech-projection), $\pi_\ast\pi^\ast\mathcal{E} = \mathcal{E}$ và $R^i\pi_\ast\pi^\ast\mathcal{E} = 0$ với $i > 0$. Bây giờ hãy dùng @cor:shfc-leray.
:::

## Phép nổ của một mặt

::: theorem thm:rrsf-blow-up (Phép nổ của một mặt tại một điểm) {lean="none: Mathlib không có các phép nổ"}
Cho $X$ là một mặt, $\pi : \widetilde{X} \to X$ là phép nổ tại một điểm đóng $x$, và $E = \pi^{-1}(x)$. Cho $D$ và $D'$ là các ước trên $X$.

1. Lược đồ $\widetilde{X}$ là một mặt, $E \cong \mathbb{P}^1_k$, và $E^2 = -1$.
2. Ta có $\pi^\ast D \cdot \pi^\ast D' = D \cdot D'$ và $\pi^\ast D \cdot E = 0$.
3. Ánh xạ $\operatorname{Pic} X \oplus \mathbb{Z} \to \operatorname{Pic} \widetilde{X}$, $(\mathcal{L}, n) \mapsto \pi^\ast\mathcal{L} \otimes \mathcal{O}(nE)$, là một đẳng cấu.
4. Nếu $K$ là một ước chính tắc của $X$ thì $\pi^\ast K + E$ là một ước chính tắc của $\widetilde{X}$.
:::

::: proof

1. *Tính xạ ảnh.* Cho $\mathcal{I}$ là bó iđêan của $x$ và $\mathcal{H}$ là một bó rất dồi dào trên $X$. Với một $n$ nào đó, bó $\mathcal{I} \otimes \mathcal{H}^n$ được sinh bởi các lát cắt $s_0, \dots, s_r$. Trên một tập mở afin $\operatorname{Spec} R$ mà ở đó $\mathcal{H}^n$ có một cơ sở, các lát cắt này là các phần tử sinh $f_0, \dots, f_r$ của iđêan, và chúng cho ta một phép nhúng đóng vào $\mathbb{P}^r_R$ (@prop:prj-blow-up-pieces). Một cơ sở khác nhân mọi $f_i$ với cùng một phần tử khả nghịch, nên các phép nhúng này trùng nhau trên các phần chung và dán lại được. Vậy $\widetilde{X}$ là đóng trong $\mathbb{P}^r \times X$, và nó là xạ ảnh trên $k$ (@prop:prj-segre).

   *Tính trơn và tính liên thông.* Theo bổ đề, $\widetilde{X}$ là chính quy, do đó trơn trên trường hoàn chỉnh $k$ (@thm:smo-regular). Tập mở $\widetilde{X} \setminus E \cong X \setminus \{x\}$ là bất khả quy, có số chiều $2$ và trù mật. Vậy $\widetilde{X}$ là nguyên và có số chiều $2$.

   *Đường cong $E$.* Theo bổ đề, $E \cong \mathbb{P}^1_k$ và $\mathcal{O}(E)|_E \cong \mathcal{O}(-1)$. Theo @thm:rrsf-pairing, $E^2 = \deg\mathcal{O}(-1) = -1$.
2. Theo @thm:rrsf-blow-up-cohomology, $\chi(\pi^\ast\mathcal{L}) = \chi(\mathcal{L})$ với mỗi bó khả nghịch $\mathcal{L}$. Vậy khẳng định thứ nhất suy ra từ định nghĩa. Bó $\pi^\ast\mathcal{O}_X(D)|_E$ là một kéo lùi từ điểm $x$. Vậy nó tầm thường và có bậc $0$.
3. Giả sử $\pi^\ast\mathcal{L} \otimes \mathcal{O}(nE)$ là tầm thường. Tích của bó này với $E$ là $-n$, nên $n = 0$, và $\mathcal{L} \cong \pi_\ast\pi^\ast\mathcal{L} \cong \mathcal{O}_X$. Vậy ánh xạ là đơn ánh. Cho $\mathcal{M}$ là một bó khả nghịch trên $\widetilde{X}$. Theo @cor:rrsf-divisors, có một bó $\mathcal{L}$ trên $X$ với $\mathcal{M} \cong \pi^\ast\mathcal{L}$ trên $\widetilde{X} \setminus E$. Bó $\mathcal{M} \otimes \pi^\ast\mathcal{L}^{-1}$ có một lát cắt hữu tỉ không có không điểm và cực điểm nào bên ngoài $E$. Ước của lát cắt này là $nE$ với một $n$ nào đó, nên $\mathcal{M} \cong \pi^\ast\mathcal{L} \otimes \mathcal{O}(nE)$.
4. Bên ngoài $E$, hai bó $\omega_{\widetilde{X}}$ và $\pi^\ast\omega_X$ trùng nhau. Như trong phần 3, ta được $\widetilde{K} \sim \pi^\ast K + aE$ với một số nguyên $a$. Công thức liên hợp cho $E$, với $p_a(E) = 0$, nói rằng
$$ -2 = E \cdot (E + \pi^\ast K + aE) = -1 - a . $$
   Vậy $a = 1$.
:::

Hệ số trong phần 4 cũng có thể được tìm ra bằng một phép tính: trong mảnh $v = su$ ta có $du \wedge dv = u\,du \wedge ds$. Dạng này triệt tiêu một lần trên $E$.

## Đường cong qua một phép nổ

Cho $C$ là một ước hữu hiệu trên $X$ với phương trình địa phương $f \in \mathcal{O}_{X, x} = A$ tại $x$. *Bội* của $C$ tại $x$ là số $m$ lớn nhất sao cho $f \in \mathfrak{m}^m$. Bội này bằng $0$ nếu $x \notin C$. Nếu $C$ là một đường cong đi qua $x$ thì bội bằng $1$ khi và chỉ khi $A/(f)$ là chính quy (@prop:rlr-quotient), tức là khi và chỉ khi $C$ trơn tại $x$. Một điểm nút có bội $2$ (@fig:rrsf-blow-up).

::: corollary cor:rrsf-multiplicity (Biến đổi ngặt) {lean="none: Mathlib không có các phép nổ"}
Cho $C$ là một ước hữu hiệu trên $X$ có bội $m$ tại $x$.

1. Ước $C' = \pi^\ast C - mE$ là hữu hiệu và không chứa $E$. Nếu $C$ là một đường cong thì $C'$ là một đường cong, đó là biến đổi ngặt của $C$ (@prop:prj-strict).
2. Ta có $C' \cdot E = m$ và $C'^2 = C^2 - m^2$.
3. Nếu $C \neq 0$ thì $p_a(C') = p_a(C) - \frac{m(m - 1)}{2}$.
:::

::: proof

1. Viết $f = \sum_i a_iu^{m - i}v^i$ với $a_i \in A$. Vì $\operatorname{gr}_{\mathfrak{m}}A = k[U, V]$ (@thm:rlr-graded) và $f \notin \mathfrak{m}^{m + 1}$, dạng $\sum_i \bar{a}_iU^{m - i}V^i$ khác $0$. Trong mảnh $v = su$, ta được $f = u^mf_1$ với $f_1 = \sum_i a_is^i$, và $f_1$ modulo $u$ là $\sum_i \bar{a}_is^i \neq 0$. Mảnh còn lại cũng như vậy. Vậy $C'$ có phương trình địa phương $f_1$, và $E$ không là một thành phần của nó.
   Cho $C$ là một đường cong. Trên $\widetilde{X} \setminus E$, ước $C'$ là đường cong $C \setminus \{x\}$ với bội $1$. Theo @cor:rrsf-divisors, $C'$ là một tổng các đường cong, và không đường cong nào trong số đó là $E$. Vậy $C'$ là một đường cong duy nhất, bao đóng của $\pi^{-1}(C \setminus \{x\})$.
2. Đây là @thm:rrsf-blow-up: ta có $C' \cdot E = -mE^2 = m$, và $C'^2 = C^2 + m^2E^2$.
3. Theo công thức liên hợp, $2p_a(C') - 2$ bằng $(\pi^\ast C - mE) \cdot (\pi^\ast(C + K) - (m - 1)E) = C \cdot (C + K) - m(m - 1)$.
:::

::: figure fig:rrsf-blow-up {fig=g14-rrsf-blow-up width=0.95}
Một đường cong có một điểm nút, trước và sau phép nổ tại điểm nút đó. Hai nhánh gặp $E$ tại hai điểm ứng với các phương tiếp xúc của chúng, nên $C' \cdot E = 2$. Bình phương của đường cong giảm $4$ và giống số học của nó giảm $1$.
:::

::: corollary cor:rrsf-resolution (Phép giải kỳ dị của một đường cong trên một mặt) {lean="none: Mathlib không có các phép nổ"}
Cho $C$ là một đường cong trên một mặt. Hãy nổ một điểm kỳ dị của $C$, rồi một điểm kỳ dị của biến đổi ngặt, và cứ tiếp tục như vậy. Sau hữu hạn bước, biến đổi ngặt là trơn.
:::

::: proof
Trong mỗi bước, $m \geq 2$, nên $p_a$ giảm ít nhất $1$. Nhưng $p_a \geq 0$ với mỗi đường cong trên một mặt, vì đường cong đó là nguyên.
:::

Đường cong cuối cùng $\widetilde{C}$ là chuẩn hóa của $C$, và $p_a(C) = p_a(\widetilde{C}) + \sum \frac{m(m - 1)}{2}$, trong đó mỗi bước cho một số hạng. Hãy so sánh công thức này với $\sum_P\delta_P$ trong @prop:rrcv-singular-genus và với @thm:blw-resolution cho các đường cong phẳng. Trong @fig:rrsf-blow-up, một bước là đủ. Đường cong tiếp theo cần hai bước.

::: example ex:rrsf-tacnode (Một điểm tự tiếp xúc)
Cho $C$ có phương trình địa phương $v^2 = u^4$ tại $x$, với $\operatorname{char} k \neq 2$. Đây là hai nhánh trơn $v = u^2$ và $v = -u^2$ có cùng tiếp tuyến. Ở đây $m = 2$. Trong mảnh $v = su$, biến đổi ngặt là $s^2 = u^2$, một điểm nút nằm trên $E$ (@fig:rrsf-tacnode). Ta nổ điểm nút này với $s = ru$ và được $r^2 = 1$, tức là hai điểm. Vậy hai nhánh được tách ra sau hai bước, $\delta = 1 + 1 = 2$, và $C^2$ giảm $8$.
:::

::: figure fig:rrsf-tacnode {fig=g14-rrsf-tacnode width=0.95}
Một điểm tự tiếp xúc và hai phép nổ của nó. Sau phép nổ thứ nhất, hai nhánh cắt nhau trên $E_1$ với các tiếp tuyến khác nhau. Sau phép nổ thứ hai, chúng gặp đường cong mới $E_2$ tại hai điểm, và $E_1$ gặp $E_2$ tại điểm thứ ba.
:::

## Sáu điểm trong mặt phẳng

Hãy nổ $r$ điểm khác nhau $P_1, \dots, P_r$ của $\mathbb{P}^2_k$, và gọi $X_r$ là kết quả. Gọi $L$ là kéo lùi của một đường thẳng và $E_i$ là đường cong nằm phía trên $P_i$. Theo định lý, $\operatorname{Pic} X_r$ là tự do với cơ sở $L, E_1, \dots, E_r$, và
$$ L^2 = 1 , \quad E_i^2 = -1 , \quad L \cdot E_i = E_i \cdot E_j = 0 , \quad K \sim -3L + \sum_i E_i , \quad K^2 = 9 - r . $$ {#eq:rrsf-plane-blow-up}

::: proposition prop:rrsf-six-points (27 lớp) {lean="none: Mathlib không có nhóm Picard của một lược đồ"}
Cho $r = 6$. Có đúng $27$ lớp $D$ trong $\operatorname{Pic} X_6$ với $D^2 = -1$ và $K \cdot D = -1$: đó là $6$ lớp $E_i$, $15$ lớp $L - E_i - E_j$ với $i < j$, và $6$ lớp $2L - \sum_j E_j + E_i$.
:::

::: proof
Cho $D \sim aL - \sum_i b_iE_i$. Các điều kiện là
$$ \sum_i b_i^2 = a^2 + 1 , \qquad \sum_i b_i = 3a - 1 . $$ {#eq:rrsf-six-conditions}
Theo bất đẳng thức Cauchy-Schwarz, $(3a - 1)^2 \leq 6(a^2 + 1)$, nên $3a^2 - 6a - 5 \leq 0$. Với $a = -1$ và $a = 3$, vế trái bằng $4$, và vế trái lớn hơn $4$ khi $a$ nằm ngoài đoạn giữa hai giá trị này. Vậy $a \in \{0, 1, 2\}$.

Với $a = 0$, có đúng một $b_i$ là $\pm 1$, các số còn lại bằng $0$, và tổng là $-1$: đó là các lớp $E_i$. Với $a = 1$, cả hai tổng đều là $2$, và với $a = 2$, cả hai đều là $5$. Nếu $\sum b_i^2 = \sum b_i$ với các số nguyên $b_i$ thì mọi $b_i$ là $0$ hoặc $1$, vì $b^2 > b$ với các số nguyên khác. Vậy có hai số $b_i$ bằng $1$ khi $a = 1$, và có năm số như vậy khi $a = 2$.
:::

Chương trình trong `examples/G14/surfaces` tìm ra cùng $27$ lớp này bằng một phép tìm kiếm, và với $r = 1, 2, 3, 4, 5$ điểm, nó lần lượt tìm ra $1, 3, 6, 10, 16$ lớp.

Giả sử không có ba điểm nào nằm trên một đường thẳng và cả sáu điểm không cùng nằm trên một đường conic. Khi đó $X_6$ là một mặt bậc ba trơn (@thm:cubs-six-points), và $27$ đường thẳng của nó là các lớp này. Chúng là các đường cong $E_i$, các biến đổi ngặt của các đường thẳng $P_iP_j$ và các biến đổi ngặt của các đường conic đi qua năm trong số các điểm (@fig:rrsf-six-points). Bình phương của một đường thẳng đi qua hai trong số các điểm là $1 - 2 = -1$, và bình phương của một đường conic đi qua năm điểm là $4 - 5 = -1$. Đây là câu trả lời cho Mục 7.1.

::: figure fig:rrsf-six-points {fig=g14-rrsf-six-points width=0.95}
Sáu điểm trong mặt phẳng, một đường thẳng đi qua hai điểm trong số đó, và đường conic đi qua bốn điểm còn lại cùng với một trong hai điểm ấy. Mỗi điểm được nổ nằm trên một đường cong làm bình phương của đường cong đó giảm $1$.
:::

::: check chk:rrsf-blow-up

1. Một đường cong phẳng bậc $5$ có một điểm kỳ dị duy nhất, với bội $3$, và trở thành trơn sau một phép nổ. Tìm giống của nó và bình phương của biến đổi ngặt của nó.
2. Hãy nổ một điểm của $X$, rồi nổ một điểm của $E$. Bình phương của biến đổi ngặt của $E$ là bao nhiêu?
3. Những lớp nào trong $27$ lớp có tích với $E_1$ bằng $1$?
:::
