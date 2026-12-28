---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/solutions.md
source_hash: "9be6d237"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rrcv-opening

1. Các hàm $1, x, x^2, y, x^3, xy, x^4$ lần lượt có cấp cực điểm $0, 2, 4, 5, 6, 7, 8$. Vậy chúng là một cơ sở, và $\dim L(8P) = 7$.
2. Bây giờ $x$ có một cực điểm cấp $2$ và $y$ có một cực điểm cấp $7$. Các cấp xuất hiện là các số chẵn, và các số lẻ từ $7$ trở đi. Các khoảng trống là $1, 3, 5$.
3. Đường cong $U$ không trơn. Trong đặc số $5$ ta có $x^5 + 1 = (x + 1)^5$, và cả hai đạo hàm đều bằng $0$ tại điểm $(-1, 0)$. Các cấp cực điểm tại $P$ vẫn như trước.
:::

::: answer chk:rrcv-degree

1. Lược đồ $X$ là một đường cong phẳng bậc $2$, nên $\deg\mathcal{O}_X(1) = 2$ theo @eq:rrcv-plane-degree, và $\deg\mathcal{O}_L(1) = 1$. Vành địa phương của $X$ tại điểm tổng quát có độ dài $2$, nên phần 2 nói rằng $2 = 2 \cdot 1$.
2. Theo @cor:rrcv-sections, $h^0(\mathcal{L}) = 0$. Vì $\chi(\mathcal{L}) = \chi(\mathcal{O}_C) = 1 - p_a$, ta được $h^1(\mathcal{L}) = p_a - 1$. (Vậy $p_a \geq 1$.)
3. Đó là các bậc chẵn, và chỉ các bậc đó. Bó $\mathcal{O}(1)$ có bậc $2$. Nếu có một phân thớ đường bậc lẻ thì có một phân thớ đường bậc $1$. Đặc trưng Euler của phân thớ này là $2$, nên nó có một lát cắt khác không. Các không điểm của lát cắt đó lập thành một ước bậc $1$, tức là một điểm thực.
:::

::: answer chk:rrcv-riemann-roch

1. Ta có $h^0(D) = h^0(K - D)$. Cả hai số có thể bằng $0$.
2. Ta có $p_a = 3$ và $\deg\mathcal{O}_C(1) = 4 = 2 \cdot 3 - 2$.
3. Ta có $0 = \chi(\mathcal{E}) = \deg\mathcal{E} + 2(1 - g)$, nên $\deg\mathcal{E} = 2(g - 1)$.
:::

::: answer chk:rrcv-embedding

1. Đó là bậc $5 = 2g + 1$, và khi đó $C \subset \mathbb{P}^3$. Ở bậc $4$, không có phân thớ đường nào là rất dồi dào (@exr:rrcv-genus-two).
2. Hàm $x$ chỉ có một cực điểm, đó là cực điểm kép tại $O$. Vậy $O$ là điểm duy nhất nằm trên $\infty$, chỉ số phân nhánh của nó là $2$, và bậc của cấu xạ là $2$.
3. Câu trả lời là “có”, theo phần 2 của @prop:rrcv-genus-zero, vì $\mathcal{O}_C(P)$ có bậc lẻ $3$.
:::

::: answer chk:rrcv-singular

1. Một đường bậc năm phẳng có $p_a = 6$. Mỗi điểm trong năm điểm có $\delta = 1$, nên $6 = g - 1 + 1 + 5$ và $g = 1$.
2. Ta có $p_a = -2 + 1 + n = n - 1$. Trên mỗi thành phần, các lát cắt của $\omega^\circ$ là các dạng vi phân với các cực điểm đơn tại $n$ điểm. Vậy bậc là $n - 2$, và tổng $2n - 4$ đúng bằng $2p_a - 2$.
3. Ánh xạ $\mathcal{O}_C \to \pi_\ast\mathcal{O}_{\widetilde{C}}$ là đơn ánh chỉ khi $C$ là rút gọn. Hạt nhân của ánh xạ này là bó các hàm lũy linh.
:::

::: answer chk:rrcv-hurwitz

1. Mọi $d_P$ đều bằng $e_P - 1 \leq 1$. Vậy $2g - 2 = -4 + \#\{P : e_P = 2\}$, và có $2g + 2$ điểm rẽ nhánh.
2. Có một điểm rẽ nhánh, đó là điểm $\infty$. Tại điểm nằm trên nó, $d_P = (2 - 1)(5 + 1) = 6$, và $2 \cdot 2 - 2 = -4 + 6$.
3. Ta có $2 = 2\deg f + \deg R$ và $\deg R \geq 0$. Vậy $\deg f = 1$.
:::

::: answer chk:rrcv-canonical

1. Theo định lý Clifford, $h^0(D) - 1 \leq 2$. Vậy các giá trị là $1$, $2$ và $3$. Với $h^0(D) = 3$, đẳng thức xảy ra, còn $D \neq 0$ và $D \not\sim K$ do các bậc. Vậy đường cong là siêu eliptic.
2. Chỉ đường cong thứ hai. Trên đường bậc năm phẳng, $\Omega_C \cong \mathcal{O}_C(2)$ chứ không phải $\mathcal{O}_C(1)$. Một đường cong kiểu $(3, 3)$ là giao của một mặt bậc hai với một mặt bậc ba. Một đường cong kiểu $(2, 4)$ có một phép chiếu bậc $2$ xuống $\mathbb{P}^1$ và có giống $3$, nên nó là siêu eliptic.
3. Các dạng $dx/y$ và $x\,dx/y$ là một cơ sở của $H^0(\Omega_C)$. Thương của chúng là $x$, nên $\varphi_K$ là cấu xạ $x : C \to \mathbb{P}^1$ bậc $2$.
:::

::: answer chk:rrcv-bundles

1. Định thức của $\mathcal{E}^\vee \otimes \mathcal{E}$ là tầm thường; hoặc hãy dùng phần 3 của @thm:rrcv-degree với $\deg\mathcal{E}^\vee = -\deg\mathcal{E}$. Vậy bậc bằng $0$ và $\chi = r^2(1 - g)$.
2. Các dãy sau khi xoắn cho ta $h^0(\mathcal{F}_2(P)) = 1 + 1 = 2$, vì $H^1(\mathcal{O}_E(P)) = 0$, và $h^0(\mathcal{F}_2(-P)) = 0$.
3. Đó là bước đi từ không xoắn đến tự do. Iđêan tối đại của một điểm nút là không xoắn, và nó cần hai phần tử sinh.
:::

## Bài tập

::: solution exr:rrcv-degree-two

1. Tại $P$ ta có $y^2 = -2$, nên $\kappa(P) = \mathbb{Q}(\sqrt{-2})$ và $\deg P = 2$. Bậc của $3P - 2O$ là $6 - 2 = 4$.
2. Ở đây $g = 1$. Vậy $h^0(0) = 1$, và $h^0(nP) = 2n$ với $n \geq 1$ theo @cor:rrcv-vanishing. Iđêan của $P$ là $(x, y^2 + 2)$, và $y^2 + 2 = x^3$. Vậy $x$ có một không điểm đơn tại $P$. Hàm này có một cực điểm kép tại $O$ và không có không điểm nào khác, nên $\operatorname{div} x = P - 2O$. Do đó $1, 1/x$ là một cơ sở của $L(P)$.
3. Ta có $h^0(O) = 1$ và $h^0(P) = 2$. Bậc của cấu xạ cho bởi một hàm là bậc của ước các cực điểm của hàm đó. Với $1/x$, số này là $\deg P = 2$. Chỉ một cực điểm đơn tại một điểm bậc $1$ mới cho ta một đẳng cấu.
:::

::: solution exr:rrcv-forms

1. Bậc là $n(2g - 2)$, nên $\chi = n(2g - 2) + 1 - g = (2n - 1)(g - 1)$.
2. Với $n < 0$, bậc là âm và $h^0 = 0$. Với $n = 0$, số cần tìm là $1$, và với $n = 1$, đó là $g$. Với $n \geq 2$, bậc lớn hơn $2g - 2$, nên $h^0 = (2n - 1)(g - 1)$.
3. Ở đây $g = 3$ và $\Omega_C = \mathcal{O}_C(1)$. Công thức cho ta $6, 10, 14$. Có $6$, $10$ và $15$ đơn thức của ba biến, lần lượt có bậc $2, 3, 4$. Ở bậc $4$, có một dạng triệt tiêu trên $C$, đó là phương trình của $C$.
:::

::: solution exr:rrcv-genus-one-gap

1. Ta có $h^0(0) = 1$, và $h^0(nP) = n$ với $n \geq 1$ theo @cor:rrcv-vanishing. Vậy $h^0(P) = h^0(0)$, và từ $n = 2$ trở đi mỗi bước làm tăng thêm $1$.
2. Ta có $h^0(P + Q) = 2$ và $h^0(P) = h^0(Q) = 1$. Vậy một hàm không hằng trong $L(P + Q)$ không thuộc $L(P)$ cũng không thuộc $L(Q)$, và nó có các cực điểm đơn tại cả hai điểm. Nếu $f$ là một hàm như thế thì $1, f$ là một cơ sở của $L(P + Q)$.
:::

::: solution exr:rrcv-delta

1. Cho $n = 2m$. Khi đó $y^2 - x^{2m} = (y - x^m)(y + x^m)$. Chuẩn hóa gồm hai đường thẳng với tọa độ $x$, và hàm $a + by$ với $a, b \in k[x]$ trở thành cặp $(a + bx^m, a - bx^m)$. Vì $2$ là khả nghịch, đó là tất cả các cặp có hiệu chia hết cho $x^m$. Vậy $\delta_Q = m$.

   Cho $n = 2m + 1$. Chuẩn hóa là $x = t^2$, $y = t^{2m+1}$. Vành $k[x, y]$ có một cơ sở gồm các lũy thừa của $t$ với số mũ là số chẵn hoặc ít nhất là $2m + 1$. Các số mũ $1, 3, \dots, 2m - 1$ bị thiếu, nên $\delta_Q = m$.

   Vậy $\delta_Q$ là $1, 1, 2, 2, 3$ với $n = 2, \dots, 6$, và nói chung là $\lfloor n/2 \rfloor$.
2. Theo @prop:rrcv-singular-genus, $3 = g + \lfloor n/2 \rfloor$. Vậy $g = 3 - \lfloor n/2 \rfloor$. Vì $g \geq 0$, ta có $n \leq 7$.
:::

::: solution exr:rrcv-char-two

1. Các hàm chính quy trên $X$ có cơ sở $x^i, x^iy$ trên $k$. Theo @eq:rrcv-as-orders, cấp cực điểm của chúng tại $P$ là $2i$ và $m + 2i$, và tất cả các số này đều khác nhau. Vậy các khoảng trống là các số lẻ $1, 3, \dots, m - 2$. Với $n$ lớn, điều này cho ta $h^0(nP) = n + 1 - (m - 1)/2$, còn theo @cor:rrcv-vanishing thì số đó là $n + 1 - g$.
2. Cấu xạ $x$ là étale trên $X$, nên $dx$ không có không điểm và không có cực điểm ở đó. Do đó $\operatorname{div}(dx) = (2g - 2)P = (m - 3)P$. Dạng $h\,dx$ là chính quy khi và chỉ khi $h$ chính quy trên $X$ và có cực điểm cấp nhiều nhất $m - 3$ tại $P$. Vậy các dạng $x^i\,dx$ với $0 \leq i \leq (m - 3)/2 = g - 1$ là một cơ sở.
:::

::: solution exr:rrcv-genus-two

1. Công thức là $h^0(\mathcal{L}) = d - 1 + h^0(\Omega_C \otimes \mathcal{L}^\vee)$.
   - Với $d < 0$, số này là $0$; với $d = 0$, nó là $1$ nếu $\mathcal{L} \cong \mathcal{O}_C$, và là $0$ trong trường hợp còn lại.
   - Với $d = 1$, số này là $1$ nếu $\mathcal{L} \cong \mathcal{O}_C(P)$ với một điểm $P$, và là $0$ trong trường hợp còn lại. Nó không là $2$, vì $C \not\cong \mathbb{P}^1$.
   - Với $d = 2$, số này là $2$ nếu $\mathcal{L} \cong \Omega_C$, và là $1$ trong trường hợp còn lại.
   - Với $d \geq 3$, số này là $d - 1$.
2. Với $d \leq 0$, chỉ có $\mathcal{O}_C$. Với $d = 1$, không có bó nào, và với $d = 2$, chỉ có $\Omega_C$ (@thm:rrcv-canonical), vì một lát cắt của một bó có bậc dương thì có không điểm. Với $d = 3$, ta cần $h^0(\mathcal{L}(-P)) = 1$ với mọi $P$ (@lem:rrcv-test). Vậy $\mathcal{L}$ sinh bởi các lát cắt của nó khi và chỉ khi $\mathcal{L} \not\cong \Omega_C(P)$ với mọi $P$. Với $d \geq 4$, mọi $\mathcal{L}$ đều sinh bởi các lát cắt của nó, theo @thm:rrcv-embedding.
3. Đó là các bó với $d \geq 5$, và chỉ các bó đó. Với các bó này, hãy dùng @thm:rrcv-embedding. Với $d \leq 3$ ta có $h^0(\mathcal{L}) \leq 2$, và một phép nhúng đóng vào $\mathbb{P}^1$ sẽ cho ta $g = 0$. Cho $d = 4$. Bó $\mathcal{L} \otimes \Omega_C^\vee$ có bậc $2$, nên theo phần 1 nó có một lát cắt khác không, và nó là $\mathcal{O}_C(P + Q)$ với $P, Q$ nào đó. Khi đó $\mathcal{L}(-P - Q) \cong \Omega_C$ có $h^0 = 2$ chứ không phải $h^0(\mathcal{L}) - 2 = 1$. Theo @lem:rrcv-test, $\mathcal{L}$ không là rất dồi dào.
:::

::: solution exr:rrcv-not-plane

1. Một đường cong phẳng trơn bậc $d$ có giống $(d - 1)(d - 2)/2$ (@eq:sfin-plane-genus). Các số này là $0, 0, 1, 3$ với $d \leq 4$, và sau đó chúng tăng. Số $2$ không xuất hiện.
2. Cho $C \subset \mathbb{P}^N$ là một giao đầy đủ. Nếu $N = 1$ thì $C = \mathbb{P}^1$ và $g = 0$. Nếu $N \geq 2$ thì $\Omega_C \cong \mathcal{O}_C(m)$ với một $m \in \mathbb{Z}$ nào đó, theo @eq:sdua-complete-intersection. Bậc của $\Omega_C$ là $2 > 0$, nên $m \geq 1$. Khi đó $\Omega_C$ là rất dồi dào. Điều này mâu thuẫn với phần 3 của @exr:rrcv-genus-two.
:::

::: solution exr:rrcv-cusp

1. Ở đây $\mathcal{O}_{C, P} = k + t^2\widetilde{\mathcal{O}}_P$. Theo @eq:rrcv-rosenlicht, một dạng $\omega$ thuộc thớ này khi và chỉ khi $\operatorname{Res}(\omega) = 0$ và $\operatorname{Res}(bt^2\omega) = 0$ với mọi $b \in \widetilde{\mathcal{O}}_P$. Điều kiện thứ hai nói rằng cực điểm có cấp nhiều nhất là $2$. Vậy thớ gồm các dạng $(c + t^2b)\,dt/t^2$ với $c \in k$ và $b \in \widetilde{\mathcal{O}}_P$. Đó là $\mathcal{O}_{C, P} \cdot dt/t^2$.
2. Các lớp của $t$ và $t^2$ là một cơ sở của $\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$, nên $\delta_P = 2$. Cũng như trên, thớ của $\omega^\circ_C$ gồm các dạng có cực điểm cấp nhiều nhất là $3$ và có thặng dư $0$. Đó là
$$ \omega^\circ_{C, P} = k\,\frac{dt}{t^3} + k\,\frac{dt}{t^2} + \widetilde{\mathcal{O}}_P\,dt . $$
   Iđêan tối đại là $t^3\widetilde{\mathcal{O}}_P$, và tích của nó với $\omega^\circ_{C, P}$ là $\widetilde{\mathcal{O}}_P\,dt$. Vậy thương có số chiều $2$. Theo @thm:jrad-nakayama, cần hai phần tử sinh, và $C$ không là Gorenstein tại $P$.
:::

::: solution exr:rrcv-two-lines

1. Hãy dùng @eq:rrcv-picard. Các phần tử khả nghịch toàn cục là $k^\times$ trên $C$ và $(k^\times)^2$ trên $\widetilde{C}$. Với mỗi điểm nút, cho điểm thứ nhất nằm trên thành phần thứ nhất. Ánh xạ từ các phần tử khả nghịch của $\widetilde{C}$ đến $(k^\times)^n$ là $(a, b) \mapsto (a/b, \dots, a/b)$, và đối hạt nhân của nó đẳng cấu với $(k^\times)^{n-1}$. Nhóm $\operatorname{Pic}\widetilde{C} = \mathbb{Z}^2$ là tự do. Vậy $\operatorname{Pic} C \cong (k^\times)^{n-1} \times \mathbb{Z}^2$.
2. Cho $s \neq 0$ là một lát cắt. Trên mỗi thành phần, $\mathcal{L}$ là tầm thường, nên ở đó $s$ bằng $0$ hoặc không có không điểm. Các thành phần gặp nhau, nên $s$ không có không điểm trên $C$. Do đó $s$ là một cơ sở của $\mathcal{L}$, và $\mathcal{L} \cong \mathcal{O}_C$. Hơn nữa $h^0(\mathcal{O}_C) = 1$, vì $C$ là rút gọn và liên thông.
3. Chọn các tọa độ $t$ và $u$ trên hai thành phần sao cho trên cả hai thành phần, các điểm nút ở tại $0$ và $\infty$. Các dạng $dt/t$ và $-du/u$ có các thặng dư $1, -1$ tại $0$, và $-1, 1$ tại $\infty$. Vậy theo @prop:rrcv-nodal-dualizing, chúng lập thành một lát cắt toàn cục của $\omega^\circ_C$. Lát cắt này là một cơ sở tại hai điểm nút. Nó cũng là một cơ sở tại mọi điểm khác, vì các dạng đó không có không điểm. Vậy $\omega^\circ_C \cong \mathcal{O}_C$.
:::

::: solution exr:rrcv-frobenius

1. Không gian $\Omega_{K/k}$ có số chiều $1$ (@prop:smo-fields). Chọn $x \in K$ với $dx \neq 0$. Khi đó $\Omega_{K/k(x)} = 0$, nên $K/k(x)$ là hữu hạn và tách được theo cùng mệnh đề đó. Ánh xạ $a \mapsto a^p$ là một đẳng cấu $K \to K^p$. Ánh xạ này biến $k(x)$ thành $k(x^p)$, vì $k$ là hoàn chỉnh. Vậy $[K^p : k(x^p)] = [K : k(x)]$. Khi đó
$$ [K : K^p]\,[K^p : k(x^p)] = [K : k(x)]\,[k(x) : k(x^p)] = [K : k(x)] \cdot p $$
   cho ta khẳng định.
2. Một lát cắt địa phương của $\mathcal{O}_D$ là $b = a^p$ với $a \in K$. Trong $\Omega_{K/k}$ ta có $db = pa^{p-1}da = 0$. Bó $\Omega_C$ là một bó con của bó hằng $\Omega_{K/k}$. Vậy $F^\ast\Omega_D \to \Omega_C$ bằng $0$, và $\Omega_{C/D} \cong \Omega_C$ theo @thm:smo-sequences.
3. Đẳng cấu $K \to K^p$ biến $k$ thành $k$, và biến các vành định giá rời rạc của $K$ chứa $k$ thành các vành như thế của $K^p$. Vậy nó cho ta một đẳng cấu lược đồ $D \to C$ trên một tự đẳng cấu của $k$. Do đó $h^1(\mathcal{O}_D) = h^1(\mathcal{O}_C)$. Công thức sẽ nói rằng $\deg R = -(p - 1)(2g - 2)$. Với $g \geq 2$, số này là âm, và điều đó không thể xảy ra. Với $g = 1$, các con số cho phép $R = 0$, và với $g = 0$, chúng cho phép bậc $2(p - 1)$. Nhưng với mọi giống, dãy @eq:rrcv-hurwitz-sequence đều không khớp.
:::

::: solution exr:rrcv-cone

Theo @prop:rrcv-low-genus, $C = Q \cap G$ với một mặt bậc ba $G$.

1. Phương trình của $Q$ không có số hạng tuyến tính tại $v$. Vậy không gian tiếp xúc của $Q \cap G$ tại $v$ có số chiều ít nhất là $2$, nếu $v \in G$. Nhưng $C$ là trơn và có số chiều $1$.
2. *Các ước như thế nằm trên các đường thẳng.* Cho $D$ là hữu hiệu, có bậc $3$, với $h^0(D) = 2$. Theo @eq:rrcv-canonical-span, $h^0(K - D) = 2$, nên $D$ nằm trên một đường thẳng $\ell$. Mặt bậc hai chứa một lược đồ con có độ dài $3$ của $\ell$, nên nó chứa $\ell$. Phép chiếu từ $v$ biến $Q$ thành đường conic, và đường conic này không chứa đường thẳng nào. Vậy $\ell$ đi qua $v$.

   *Mỗi đường thẳng như thế cho ta một ước.* Cho $\ell \subset Q$ là một đường thẳng đi qua $v$. Đường cong bất khả quy $C$ bậc $6$ không chứa $\ell$. Vậy $C \cap \ell = G \cap \ell$ là một ước $D$ bậc $3$ trên $C$. Có hai dạng tuyến tính độc lập triệt tiêu trên $D$, nên $h^0(D) = h^0(K - D) \geq 2$, và theo định lý Clifford, $h^0(D) = 2$.

   *Hai đường thẳng.* Cho $\ell \neq \ell'$ là hai đường thẳng như thế với các ước $D$ và $D'$. Theo phần 1, hai ước này không có điểm chung. Mặt phẳng đi qua $\ell$ và $\ell'$ cắt $C$ theo một ước bậc $6$ chứa cả hai ước đó. Vậy $K \sim D + D'$. Bây giờ cho $D_1$ và $D_2$ là hai ước bất kỳ trong các ước này, và chọn $D'$ trên một đường thẳng thứ ba. Khi đó $D_1 \sim K - D' \sim D_2$. Vậy tất cả các ước này tương đương với nhau, và $K \sim 2D$.
3. Nếu $x_0 = x_2 = 0$ thì $x_1 = 0$ và $x_3 = 0$. Vậy chỉ cần xét hai mảnh $x_0 = 1$ và $x_2 = 1$, và chúng có dạng giống nhau. Trong mảnh thứ nhất, $x_2 = x_1^2$, và đường cong là đường cong phẳng $x_3^3 = 1 + x_1^6$. Các đạo hàm $3x_3^2$ và $6x_1^5$ cùng bằng $0$ chỉ khi $x_1 = x_3 = 0$, và đây không là một điểm của đường cong. Vậy lược đồ này là một giao đầy đủ trơn kiểu $(2, 3)$. Theo @prop:rrcv-low-genus, đó là một đường cong chính tắc có giống $4$. Mặt bậc hai $x_0x_2 = x_1^2$ là một nón với đỉnh $(0 : 0 : 0 : 1)$.
:::

::: solution exr:rrcv-degree-five

1. Theo @cor:rrcv-vanishing, $h^0(\mathcal{O}_C(2)) = 10 - 1 = 9$. Có $10$ đơn thức bậc hai, nên có một dạng bậc hai $F \neq 0$ triệt tiêu trên $C$. Không có dạng tuyến tính khác $0$ nào triệt tiêu trên $C$, vì phép nhúng ứng với tất cả các lát cắt của bó. Vậy $F$ là bất khả quy. Nếu $F'$ là một dạng thứ hai không là bội của $F$ thì $V_+(F, F')$ là một giao đầy đủ bậc $4$ chứa $C$. Theo phần 2 của @thm:rrcv-degree, $5 \leq 4$, và điều này sai.
2. Ta có $h^0(\mathcal{O}_C(3)) = 15 - 1 = 14$, và có $20$ đơn thức bậc ba. Vậy không gian các dạng bậc ba triệt tiêu trên $C$ có số chiều ít nhất là $6$. Không gian các bội của $F$ có số chiều $4$.
3. Đặt $Y = \mathbb{P}^1 \times \mathbb{P}^1$, và gọi $X$ là đường cong đã cho. Hãy dùng dãy $0 \to \mathcal{O}_Y(-2, -3) \to \mathcal{O}_Y \to \mathcal{O}_X \to 0$ và @thm:cech-kunneth. Bó $\mathcal{O}_Y(-2, -3)$ chỉ có $H^2$ khác $0$, với số chiều $1 \cdot 2$. Vậy $h^0(\mathcal{O}_X) = 1$ và $h^1(\mathcal{O}_X) = 2$. Đường cong này liên thông và có giống $2$. Bó $\mathcal{O}_Y(-1, -2)$ có mọi nhóm đối đồng điều bằng $0$, nên $\chi(\mathcal{O}_X(1, 1)) = \chi(\mathcal{O}_Y(1, 1)) = 4$. Bậc là $4 - \chi(\mathcal{O}_X) = 4 + 1 = 5$.
:::

::: solution exr:rrcv-hermitian

1. Trên $\mathbb{F}_3$, ánh xạ $y \mapsto y^3 + y = 2y$ là song ánh. Vậy mỗi $x$ cho ta một $y$, và $N_1 = 3 + 1 = 4$. Theo phép đếm trong Mục 6.6, $N_2 = 28$. Ánh xạ $y \mapsto y^3 + y$ là cộng tính. Nếu $y \neq 0$ thuộc hạt nhân của ánh xạ này thì $y^2 = -1$. Nhưng $-1$ không là bình phương trong $\mathbb{F}_{27}$, vì $27 \equiv 3$ modulo $4$. Vậy ánh xạ này là song ánh, và $N_3 = 27 + 1 = 28$.
2. Chương trình trong `examples/G14/curves` biểu diễn $\mathbb{F}_{3^n}$ bằng các đa thức modulo một đa thức bất khả quy bậc $n$. Chương trình cho ta $4, 28, 28, 28$. Vậy trên $\mathbb{F}_{81}$, đường cong không có điểm nào khác ngoài các điểm trên $\mathbb{F}_9$. Điều này đúng mặc dù trường đó có số phần tử gấp chín lần.
:::

::: solution exr:rrcv-line-covers

1. Vành $B = k[x, y]/(y^p - y - h)$ là tự do hạng $p$ trên $k[x]$, và đạo hàm của phương trình theo $y$ là $-1$. Vậy $x$ là hữu hạn và étale, có bậc $p$. Nếu $h = u^p - u$ thì $y^p - y - h = \prod_{i \in \mathbb{F}_p}(y - u - i)$, và $X_h$ là hợp rời của $p$ đường thẳng.

   Đảo lại, giả sử $X_h$ không liên thông. Khi đó có một thành phần nào đó là hữu hạn và étale trên $\mathbb{A}^1$, có bậc $r$ với $0 < r < p$. Vậy đa thức $T^p - T - h$ có một nhân tử đơn khởi bậc $r$ trên $k(x)$. Nếu $y_0$ là một nghiệm của nhân tử này trong một trường lớn hơn thì mọi nghiệm đều có dạng $y_0 + i$ với $i \in \mathbb{F}_p$. Tổng của $r$ nghiệm của nhân tử là $ry_0 + j$ với $j \in \mathbb{F}_p$, và tổng này thuộc $k(x)$. Vì $r \neq 0$ trong $k$, ta được $y_0 \in k(x)$. Phần tử này là nguyên trên $k[x]$, nên $u = y_0$ là một đa thức, và $h = u^p - u$.
2. Với $u \in k[x]$, ánh xạ $y \mapsto y - u$ cho ta $X_h \cong X_{h_1}$ với $h_1 = h - u^p + u$. Nếu $h$ có số hạng bậc cao nhất $ax^{pi}$ với $i \geq 1$, hãy lấy $u = a^{1/p}x^i$. Phép đổi này làm bậc nhỏ đi. Nếu $h$ là một hằng số $c \neq 0$, hãy lấy một nghiệm $u \in k$ của $u^p - u = c$, và ta được $0$. Sau hữu hạn bước, bậc là nguyên tố cùng nhau với $p$ hoặc đa thức bằng $0$.
3. Phép tính trong @ex:rrcv-artin-schreier chỉ dùng bậc của đa thức. Có một điểm $P$ nằm trên $\infty$, với $\operatorname{ord}_P(x) = -p$ và $\operatorname{ord}_P(y) = -m$. Bây giờ $-dy = h'(x)\,dx$, và $h'$ có bậc $m - 1$ vì $m \neq 0$ trong $k$. Vậy một lần nữa $g = (p - 1)(m - 1)/2$. Nói riêng, $X_h$ là liên thông.

   Một đẳng cấu $X_h \cong X_{h_1}$ trên $k$ mở rộng được lên các đường cong xạ ảnh trơn, nên các giống bằng nhau. Với các $m$ khác nhau, các giống khác nhau, và có vô hạn số $m$ nguyên tố cùng nhau với $p$.
:::

::: solution exr:rrcv-wild-line

1. Giả sử $f$ không có phân nhánh hoang dã. Khi đó $d_P = e_P - 1$ với mọi $P$. Mọi $P$ với $d_P > 0$ đều nằm trên cùng một điểm, nên $\sum_P d_P \leq n - 1$ theo @eq:rrcv-fibre. Công thức Hurwitz cho ta $-2 \leq -2n + n - 1$, nên $n \leq 1$. Điều này sai. Phân nhánh hoang dã chỉ tồn tại khi $p > 0$.
2. Ta có $df = -dy$, nên $f$ là étale trên $\mathbb{A}^1$, và $\infty$ là điểm rẽ nhánh duy nhất. Tại đó $e = p$. Đặt $s = 1/y$. Khi đó
$$ d(1/f) = -\frac{df}{f^2} = \frac{dy}{f^2} = -\frac{ds}{s^2f^2} , $$
   và cấp tại $s = 0$ là $2p - 2$. Vậy $d_P = 2(p - 1)$, và $-2 = -2p + 2(p - 1)$.
3. Ở đây $f$ là một đa thức bậc $n$ của $y$. Ánh xạ $f$ không phân nhánh trên $\mathbb{A}^1$, nên $f'$ không có không điểm. Vậy $f' = a$ là một hằng số, và $a \neq 0$. Đạo hàm của $f - ay$ bằng $0$, nên đa thức này chỉ chứa các lũy thừa của $y^p$. Vì $n \geq 2$, bậc của $f$ là $n = p\deg b$. Như trong phần 2, cấp của $d(1/f) = a\,ds/(s^2f^2)$ là $2n - 2$.
:::

::: solution exr:rrcv-pencil

1. Theo @eq:rrcv-divisor-form, $h^0((g + 1)P) \geq (g + 1) + 1 - g = 2$. Vậy có một hàm $f$ không hằng mà cực điểm duy nhất ở tại $P$, với cấp $m \leq g + 1$ nào đó. Khi xem $f$ là một cấu xạ vào $\mathbb{P}^1$, ta có $f^\ast(\infty) = mP$. Vậy bậc của cấu xạ này là $m$.
2. Cho $D$ là một tổng của $g - 2$ điểm. Mỗi điểm làm $h^0$ giảm nhiều nhất $1$, nên $h^0(K - D) \geq g - (g - 2) = 2$. Bậc của $K - D$ là $2g - 2 - (g - 2) = g$. Cho $E \sim K - D$ là hữu hiệu, và cho $f \in L(E)$ là một hàm không hằng. Ước các cực điểm của $f$ nhiều nhất là $E$, nên $\deg f \leq g$.
3. Giống là $3$, nên có một cấu xạ có bậc nhiều nhất là $3$. Theo @prop:rrcv-low-genus, $C$ là một đường cong chính tắc, nên nó không là siêu eliptic, và bậc $2$ là không thể. Bậc $1$ sẽ cho ta $C \cong \mathbb{P}^1$. Vậy bậc nhỏ nhất là $3$. Một ví dụ là phép chiếu từ một điểm của $C$.
:::

::: solution exr:rrcv-weierstrass

1. Theo @eq:rrcv-divisor-form
$$ h^0(nP) - h^0((n - 1)P) = 1 - \bigl(h^0(K - (n - 1)P) - h^0(K - nP)\bigr) . $$
   Vậy $n$ là một khoảng trống khi và chỉ khi $H^0(\Omega_C(-nP))$ nhỏ hơn $H^0(\Omega_C(-(n - 1)P))$. Điều này nói rằng có một dạng có không điểm cấp đúng bằng $n - 1$. Các không gian $H^0(\Omega_C(-nP))$ bắt đầu với số chiều $g$ và kết thúc với số chiều $0$, và mỗi bước giảm nhiều nhất $1$. Vậy có $g$ khoảng trống, và tất cả đều nhiều nhất là $2g - 1$.
2. Với các hàm $h_1, \dots, h_g$, đặt $W_t(h) = \det(h_i^{(j-1)})$ với các đạo hàm theo $t$. Ta cần hai quy tắc.
   - Với một hàm $\varphi$, ta có $W_t(\varphi h_1, \dots, \varphi h_g) = \varphi^gW_t(h)$. Thật vậy, theo quy tắc đạo hàm của tích, cột $(\varphi h_i)^{(j-1)}$ là $\varphi h_i^{(j-1)}$ cộng với một tổ hợp của các cột đứng trước nó. Các hệ số của tổ hợp này không phụ thuộc vào $i$.
   - Cho $u$ là một hàm khác với $du \neq 0$, và đặt $\rho = dt/du$. Khi đó $dh/du = \rho\,dh/dt$. Vậy đạo hàm cấp $j$ theo $u$ là $\rho^jh^{(j)}$ cộng với một tổ hợp của các đạo hàm cấp thấp hơn theo $t$. Do đó $W_u(h) = \rho^{0 + 1 + \dots + (g-1)}W_t(h) = \rho^{g(g-1)/2}W_t(h)$.

   Đặt $N = g(g + 1)/2$. Ta có $\omega_i = f_i\,dt = f_i\rho\,du$. Vậy định thức Wronski ứng với $u$ là
$$ W_u(\rho f_1, \dots, \rho f_g) = \rho^{g + g(g-1)/2}\,W_t(f) = \rho^NW_t(f) , $$
   và $W_u(\rho f)(du)^N = W_t(f)(dt)^N$. Bây giờ cho $P$ là một điểm và lấy $t$ là một phần tử sinh của iđêan tối đại tại điểm đó. Khi đó $dt$ là một cơ sở của $\Omega_{C, P}$. Vậy các $f_i$ là chính quy tại $P$, và các đạo hàm theo $t$ của các hàm chính quy là chính quy. Vậy $W$ là chính quy tại $P$. Điều này đúng với mọi $P$, và $W(dt)^N$ là một lát cắt của $\Omega_C^{\otimes N}$.
3. Lấy $t$ như ở cuối phần 2. Một cơ sở khác của $H^0(C, \Omega_C)$ nhân $W$ với một hằng số khác không. Theo phần 1, có một cơ sở sao cho $f_i$ có cấp $a_i = n_i - 1$ tại $P$, và ta có thể giả sử rằng $f_i = t^{a_i} + \cdots$. Đạo hàm $f_i^{(j-1)}$ bắt đầu bằng $a_i(a_i - 1)\cdots(a_i - j + 2)\,t^{a_i - j + 1}$. Vậy $W$ là
$$ \det\bigl(a_i(a_i - 1) \cdots (a_i - j + 2)\bigr) \cdot t^{\sum a_i - g(g-1)/2} + \text{các lũy thừa cao hơn của } t . $$
   Các phép biến đổi cột đưa định thức này về định thức Vandermonde của $a_1, \dots, a_g$. Định thức đó là $\prod_{i < l}(a_l - a_i)$. Trong đặc số $0$, tích này khác $0$, vì các $a_i$ đôi một khác nhau. Vậy $W \neq 0$, và cấp của $W$ tại $P$ là $\sum_i (n_i - 1) - \sum_i (i - 1) = w(P)$. Bậc của $\Omega_C^{\otimes N}$ là $N(2g - 2) = g(g + 1)(g - 1) = g^3 - g$, và đây là $\sum_P w(P)$. Ta có $n_i \geq i$, nên $w(P) \geq 0$, và $w(P) = 0$ chỉ khi các khoảng trống là $1, \dots, g$.
4. Cho $\psi : C \to \mathbb{P}^1$ có bậc $2$. Theo công thức Hurwitz, có $2g + 2$ điểm $P$ với $e_P = 2$. Với một điểm như thế, $2P$ là một thớ của $\psi$, nên có một hàm có một cực điểm kép tại $P$ và không có cực điểm nào khác. Các lũy thừa của hàm này cho thấy không có số chẵn nào là khoảng trống. Tất cả $g$ khoảng trống đều nhiều nhất là $2g - 1$, nên chúng là $1, 3, \dots, 2g - 1$. Trọng số là $\sum_i (2i - 1 - i) = g(g - 1)/2$. Tổng của các trọng số này là $(2g + 2)g(g - 1)/2 = g^3 - g$. Vậy không có điểm Weierstrass nào khác.
:::

::: solution exr:rrcv-atiyah

Kết quả này là một phần của phép phân loại của Atiyah đối với các phân thớ vectơ có hạng và bậc tùy ý trên $E$. Biswas và Schaffhauser nhắc lại phép phân loại đó với $k = \mathbb{C}$ [@biswasschaffhauser2016, Mục 3.1]. Các bước dưới đây là của ta. Lưu ý rằng $\Omega_E \cong \mathcal{O}_E$, vì $\Omega_E$ có bậc $0$ và có một lát cắt khác không.

1. Gọi $\mathcal{L}$ là sự bão hòa của bó con đó, như trong @prop:rrcv-filtration. Bó con này được ánh xạ đơn ánh vào $\mathcal{L}$, nên $a = \deg\mathcal{L}$ là dương (@cor:rrcv-sections). Thương $\mathcal{M} = \mathcal{E}/\mathcal{L}$ là khả nghịch, có bậc $-a$. Lớp của mở rộng thuộc $H^1(E, \mathcal{L} \otimes \mathcal{M}^\vee)$. Nhóm này bằng $0$, vì bậc là $2a > 0$. Vậy dãy chẻ ra.
2. Bậc của $\mathcal{E}(P)$ là $2$, nên $h^0(\mathcal{E}(P)) \geq \chi(\mathcal{E}(P)) = 2$. Cho $s_1, s_2$ là các lát cắt độc lập. Giả sử các giá trị của chúng là độc lập trong thớ của phân thớ tại mỗi điểm $Q$. Khi đó $\mathcal{O}_E^2 \to \mathcal{E}(P)$ là một đẳng cấu theo @thm:jrad-nakayama. Điều này sai, vì các bậc là $0$ và $2$. Vậy tại một điểm $Q$ nào đó, có một tổ hợp $s \neq 0$ của hai lát cắt có giá trị $0$. Tổ hợp này là một lát cắt khác không của $\mathcal{E}(P - Q)$. Đó là một ánh xạ đơn ánh $\mathcal{O}_E(Q - P) \to \mathcal{E}$, và $\deg(Q - P) = 0$.
3. Gọi $\mathcal{L}$ là sự bão hòa của bó con trong phần 2. Bậc của nó ít nhất là $0$, và theo phần 1 bậc này không dương. Vậy $\mathcal{L}$ và $\mathcal{M} = \mathcal{E}/\mathcal{L}$ có bậc $0$. Dãy không chẻ ra, nên $H^1(E, \mathcal{L} \otimes \mathcal{M}^\vee) \neq 0$. Theo định lý Riemann-Roch, $\mathcal{L}^\vee \otimes \mathcal{M}$ có một lát cắt khác không, và theo @cor:rrcv-sections, bó này là tầm thường. Vậy $\mathcal{M} \cong \mathcal{L}$, và $\mathcal{E} \otimes \mathcal{L}^\vee$ là một mở rộng không chẻ ra của $\mathcal{O}_E$ bởi $\mathcal{O}_E$. Theo @prop:rrcv-elliptic-extension, đó là $\mathcal{F}_2$.

   Theo cùng mệnh đề đó, bó con khả nghịch duy nhất có bậc $0$ trong $\mathcal{F}_2 \otimes \mathcal{L}$ đẳng cấu với $\mathcal{L}$. Vậy $\mathcal{E}$ xác định $\mathcal{L}$.
4. Cho $\mathcal{E} \cong \mathcal{L} \oplus \mathcal{M}$ với $\deg\mathcal{L} = a \geq 0$ và $\deg\mathcal{M} = -a$. Một ánh xạ khác không từ một bó khả nghịch $\mathcal{N}$ đến $\mathcal{L}$ chỉ tồn tại khi $\deg\mathcal{N} \leq a$, và khi $\deg\mathcal{N} = a$ thì chỉ tồn tại nếu $\mathcal{N} \cong \mathcal{L}$. Điều tương tự cũng đúng với $\mathcal{M}$ và $-a$. Vậy $a$ là bậc lớn nhất của một bó con khả nghịch. Với $a > 0$, các bó con bậc $a$ đẳng cấu với $\mathcal{L}$, và $\mathcal{M} \cong \det\mathcal{E} \otimes \mathcal{L}^\vee$. Với $a = 0$, các bó con bậc $0$ đẳng cấu với $\mathcal{L}$ hoặc $\mathcal{M}$, và cả hai đều xuất hiện. Nếu chỉ một lớp xuất hiện thì $\mathcal{L} \cong \mathcal{M}$.

   Danh sách đầy đủ như sau:

   - các tổng $\mathcal{L} \oplus \mathcal{M}$ với $\deg\mathcal{L} = a > 0$ và $\deg\mathcal{M} = -a$;
   - tổng $\mathcal{L} \oplus \mathcal{M}$ ứng với mỗi cặp không có thứ tự gồm hai lớp trong $\operatorname{Pic}^0(E)$;
   - bó $\mathcal{F}_2 \otimes \mathcal{L}$ ứng với mỗi lớp trong $\operatorname{Pic}^0(E)$.

   Không có bó nào trong dòng cuối là tổng của hai bó khả nghịch. Theo @prop:rrcv-genus-one, các lớp trong $\operatorname{Pic}^0(E)$ là các điểm của $E$.
:::

::: solution exr:rrcv-lean

Trên giấy: trên một trường đóng đại số, $f$ là một hằng số nhân với một tích của $\deg f$ nhân tử $x - a$. Vậy các bội của các nghiệm có tổng là $\deg f$, và cấp tại vô cực triệt tiêu tổng này. Với $f = 0$, Lean dùng các quy ước rằng không có nghiệm nào và bậc là $0$, và phát biểu cũng đúng. Trong chứng minh, bội của $a$ là số lần $a$ xuất hiện trong đa tập các nghiệm.

```lean
import Mathlib.FieldTheory.IsAlgClosed.Basic

open Polynomial

theorem degree_principal_divisor {k : Type*} [Field k] [IsAlgClosed k] [DecidableEq k]
    (f : k[X]) :
    ∑ a ∈ f.roots.toFinset, (f.rootMultiplicity a : ℤ) - f.natDegree = 0 := by
  have h : ∑ a ∈ f.roots.toFinset, f.rootMultiplicity a = f.natDegree := by
    simp_rw [← count_roots]
    rw [Multiset.toFinset_sum_count_eq, IsAlgClosed.card_roots_eq_natDegree]
  rw [← h, Nat.cast_sum, sub_self]
```
:::
