---
title: "Một số modulo 7"
source: content/G9-differential-topology/10-exotic-spheres/04-exot-invariant.md
source_hash: "93f8f868"
translator: agent
reviewed_by: ""
---

Con số mà ta tìm đến từ phân thớ tiếp xúc của 8-đa tạp $W_{h,j}$. Ta cần hai lớp của một phân thớ vectơ mà G11 xây dựng. Ở đây ta phát biểu các tính chất của chúng và không dùng điều gì khác.

## Các sự kiện mà ta dùng

::: theorem thm:exot-pontryagin-facts (Các lớp Pontryagin, phát biểu không chứng minh) {lean="none: Mathlib không có các lớp đặc trưng của phân thớ vectơ"}
Mỗi phân thớ vectơ thực $\xi$ trên một phức CW $B$ có các *lớp Pontryagin* $p_1(\xi) \in H^4(B; \mathbb{Z})$ và $p_2(\xi) \in H^8(B; \mathbb{Z})$ với các tính chất sau.

1. Các phân thớ đẳng cấu có cùng các lớp. Với một ánh xạ $g$, ta có $p_i(g^*\xi) = g^* p_i(\xi)$. Nếu $\varepsilon$ là một phân thớ tầm thường thì $p_i(\xi \oplus \varepsilon) = p_i(\xi)$.
2. Nếu $H^4(B; \mathbb{Z})$ không có phần tử nào cấp $2$ thì $p_1(\xi \oplus \eta) = p_1(\xi) + p_1(\eta)$.
3. Lớp $p_1$ của phân thớ tự nhiên $E_{1,0}$ trên $S^4$ là $2$ lần một phần tử sinh của $H^4(S^4; \mathbb{Z})$.
4. Cho $N$ là một 8-đa tạp đóng có định hướng. Gọi $p_1^2[N]$ và $p_2[N]$ là các giá trị của $p_1(TN)^2$ và $p_2(TN)$ trên lớp $[N]$. Khi đó
$$ 45 \, \sigma(N) = 7 \, p_2[N] - p_1^2[N] . $$ {#eq:exot-signature-theorem}
:::

Các lớp này được định nghĩa trong Mục 15 của cuốn sách của Milnor và Stasheff [@milnorstasheff1974] từ các lớp Chern của $\xi \otimes \mathbb{C}$. Phần 1 là Bổ đề 15.2 ở đó, và phần 2 suy ra từ Định lý 15.3. Phần 3 là Bổ đề 20.9. Phần 4 là định lý ký số Hirzebruch trong số chiều $8$, tức Định lý 19.4 ở đó, và ta đã gặp nó ở @eq:cobd-l-genus. G11 chứng minh tất cả các phần này.

Trong phần 4, từ quan trọng là *số nguyên*. Số $p_2[N]$ là một số nguyên. Vậy $45\sigma(N) + p_1^2[N]$ chia hết cho $7$ với mỗi đa tạp trơn đóng $N$. Ở dạng này, ta không cần biết $p_2$.

## Lớp của phân thớ

Các sự kiện trên không chứa lớp của $E_{h,j}$. Nhưng chúng xác định lớp đó.

::: proposition prop:exot-p1-bundle (Lớp Pontryagin thứ nhất của $E_{h,j}$) {lean="none: Mathlib không có các lớp Pontryagin"}
Có một phần tử sinh $\iota$ của $H^4(S^4; \mathbb{Z})$ sao cho $p_1(E_{h,j}) = 2(h - j) \, \iota$ với mọi số nguyên $h$ và $j$.
:::

::: proof
Một ánh xạ liên tục $c \colon S^3 \to GL_m(\mathbb{R})$ cho một phân thớ $E_c$ trên $S^4$. Ta dán $D^4 \times \mathbb{R}^m$ và $D^4 \times \mathbb{R}^m$ dọc theo $S^3 \times \mathbb{R}^m$ bằng $(u, v) \sim (u, c(u)v)$. Với $c_{h,j}(u)v = u^hvu^j$, ta được $E_{h,j}$.

*Các ánh xạ đồng luân cho các phân thớ đẳng cấu.* Cho $c_t$ là một phép đồng luân. Khi đó $c_tc_0^{-1}$ là một phép đồng luân từ ánh xạ hằng $1$ đến $d = c_1c_0^{-1}$. Vậy $D(su) = c_s(u)c_0(u)^{-1}$ với $0 \leq s \leq 1$ mở rộng $d$ thành một ánh xạ liên tục $D \colon D^4 \to GL_m(\mathbb{R})$. Hãy lấy ánh xạ đồng nhất trên nửa thứ nhất và $(u', v') \mapsto (u', D(u')v')$ trên nửa thứ hai. Trên biên, $D(u)c_0(u) = c_1(u)$. Vậy hai ánh xạ này khớp với nhau và cho một đẳng cấu từ $E_{c_0}$ đến $E_{c_1}$.

*Các tích trở thành các tổng.* Cho $f, g \colon S^3 \to GL_4(\mathbb{R})$. Gọi $R_t$ là phép quay góc $t$ của $\mathbb{R}^4 \oplus \mathbb{R}^4$ di chuyển hạng tử thứ nhất về phía hạng tử thứ hai. Phép đồng luân
$$ \begin{pmatrix} f & 0 \\ 0 & 1 \end{pmatrix} R_t \begin{pmatrix} 1 & 0 \\ 0 & g \end{pmatrix} R_t^{-1} , \qquad 0 \leq t \leq \tfrac{\pi}{2} , $$ {#eq:exot-rotation}
đi từ ma trận có các khối $f, g$ đến ma trận có các khối $fg, 1$. Vậy $E_f \oplus E_g \cong E_{fg} \oplus \varepsilon$ với một phân thớ tầm thường $\varepsilon$ có hạng $4$. Theo các phần 1 và 2 của các sự kiện trên, $p_1(E_{fg}) = p_1(E_f) + p_1(E_g)$.

*Công thức.* Ta có $c_{h,j}c_{h',j'} = c_{h+h',\,j+j'}$. Vậy $p_1(E_{h,j})$ có tính cộng tính theo $(h, j)$. Với một phần tử sinh cố định $\iota$, nó có dạng $(rh + sj)\iota$ với các số nguyên $r$ và $s$. Với $|u| = 1$, liên hợp của $u^hvu^j$ là $u^{-j}\bar{v}u^{-h}$. Vậy $v \mapsto \bar{v}$ trong cả hai nửa là một đẳng cấu $E_{h,j} \cong E_{-j,-h}$. Do đó $rh + sj = -rj - sh$ với mọi $h$ và $j$, và điều này có nghĩa là $s = -r$. Theo phần 3 của các sự kiện trên, $r = \pm 2$. Ta chọn phần tử sinh ứng với $r = 2$.
:::

## Các số của một đa tạp có biên

Cho $W$ là một 8-đa tạp compact có định hướng có biên rỗng hoặc có đồng điều của $S^7$. Khi đó $H^3(\partial W) = H^4(\partial W) = 0$. Vậy dãy khớp của cặp cho một đẳng cấu
$$ J \colon H^4(W, \partial W) \to H^4(W) . $$ {#eq:exot-lift}
Dạng giao $Q_W$ của @eq:hndl-form nằm ở vế trái, còn lớp $p_1(TW)$ nằm ở vế phải.

::: definition def:exot-pontryagin-number (Số $p_1^2[W]$) {lean="none: Mathlib không có các lớp Pontryagin"}
Cho $W$ như ở trên, và đặt $\hat{p} = J^{-1}(p_1(TW))$. Khi đó $p_1^2[W] = Q_W(\hat{p}, \hat{p})$. Đây là một số nguyên.
:::

Khi $\partial W = \emptyset$, đây là số của @thm:exot-pontryagin-facts. Các phần tử có cấp hữu hạn trong $H^4(W)$ không gây khó khăn gì: dạng $Q_W$ được xác định trên cả nhóm và nhận giá trị trong $\mathbb{Z}$. Với $-W$, dạng này và cả hai số $\sigma$ và $p_1^2$ đều đổi dấu.

Nếu hai đa tạp như thế có cùng một biên thì ta có thể dán chúng, như trong @fig:exot-closed. Các số của đa tạp đóng thu được là các hiệu.

::: lemma lem:exot-signature-gluing (Các số của một đa tạp được dán) {lean="none: Mathlib không có ký số của một đa tạp"}
Cho $W$ và $W'$ là các 8-đa tạp compact có định hướng với $\partial W = \partial W' = M$ như các đa tạp có định hướng, và cho $M$ có đồng điều của $S^7$. Đặt $N = W \cup_M (-W')$. Khi đó $N$ là một 8-đa tạp trơn đóng có định hướng với
$$ H^4(N) \cong H^4(W) \oplus H^4(W') , \qquad \sigma(N) = \sigma(W) - \sigma(W') , \qquad p_1^2[N] = p_1^2[W] - p_1^2[W'] . $$ {#eq:exot-gluing-numbers}
:::

::: proof
Cấu trúc trơn và định hướng đến từ các vành cổ, theo @prop:tubn-gluing. Trong các vành cổ, ta có thể làm dày $W$ và $W'$ thêm một chút mà không thay đổi kiểu đồng luân. Vậy ta được dùng phép cắt bỏ và dãy Mayer-Vietoris cho chúng.

*Nhóm.* Các phép thu hẹp cho một ánh xạ $(r, r') \colon H^4(N) \to H^4(W) \oplus H^4(W')$. Trong dãy Mayer-Vietoris, nó đứng giữa $H^3(M) = 0$ và $H^4(M) = 0$. Vậy nó là một đẳng cấu.

*Mở rộng bằng số 0.* Theo phép cắt bỏ, $H^4(W, M) \cong H^4(N, W')$. Gọi $e \colon H^4(W, M) \to H^4(N)$ là hợp thành với ánh xạ $H^4(N, W') \to H^4(N)$, và định nghĩa $e'$ trên $H^4(W', M)$ theo cùng cách đó. Khi đó
$$ r \circ e = J_W , \qquad r' \circ e = 0 , \qquad r' \circ e' = J_{W'} , \qquad r \circ e' = 0 . $$ {#eq:exot-extension}
Phương trình thứ nhất đúng vì cả hai vế đều đến từ các phép bao hàm $W \to N \to (N, W')$. Phương trình thứ hai đúng vì dãy của cặp $(N, W')$ là khớp. Vậy $(r, r') \circ (e + e')$ là đẳng cấu $J_W \oplus J_{W'}$. Do đó $e + e' \colon H^4(W, M) \oplus H^4(W', M) \to H^4(N)$ là một đẳng cấu.

*Dạng giao.* Cho $a, b \in H^4(W, M)$. Tích của hai lớp của $(N, W')$ nằm trong $H^8(N, W')$. Ảnh của $[N]$ trong $H_8(N, W') \cong H_8(W, M)$ là $[W]$. Vậy $Q_N(ea, eb) = Q_W(a, b)$. Ở phía bên kia, ảnh của $[N]$ là $-[W']$, và $Q_N(e'a, e'b) = -Q_{W'}(a, b)$. Một tích hỗn hợp $ea \cup e'b$ đến từ $H^8(N, W \cup W') = 0$. Vậy $Q_N$ là tổng trực giao của $Q_W$ và $-Q_{W'}$. Điều này cho công thức của ký số.

*Lớp Pontryagin.* Thu hẹp của $TN$ trên $W$ là $TW$. Vậy $r(p_1(TN)) = p_1(TW) = J_W(\hat{p})$, và với $W'$ cũng vậy. Theo @eq:exot-extension, lớp $e(\hat{p}) + e'(\hat{p}')$ có cùng các thu hẹp, nên nó là $p_1(TN)$. Công thức của $Q_N$ cho phương trình cuối cùng.
:::

Chứng minh không cần $W$ hay $W'$ liên thông.

::: figure fig:exot-closed {fig=g9-exot-closed width=1.0}
Đóng một đa tạp có biên. (a) Hai 8-đa tạp compact $W$ và $W'$ có cùng biên $M$ cho một đa tạp trơn đóng $N$. (b) Trường hợp $M \cong S^7$ với $W' = D^8$. Với $W = W_{2,-1}$, đa tạp này sẽ có $45\sigma + p_1^2 = 81$, mà số này không phải là một bội của $7$. Vậy biên của nó không vi phôi với $S^7$.
:::

## Bất biến Milnor

::: theorem thm:exot-milnor-invariant (Bất biến Milnor) {lean="none: kết quả này dùng định lý ký số, mà Mathlib không có định lý đó"}
Cho $M$ là một 7-đa tạp đóng có định hướng có đồng điều của $S^7$, và cho $M = \partial W$ với một 8-đa tạp compact có định hướng $W$. Khi đó
$$ \ell(M) = 2 p_1^2[W] - \sigma(W) \bmod 7 $$ {#eq:exot-invariant}
không phụ thuộc vào $W$. Nó có các tính chất sau.

1. Nếu $M$ và $M'$ vi phôi với nhau qua một ánh xạ bảo toàn định hướng thì $\ell(M) = \ell(M')$.
2. Ta có $\ell(-M) = -\ell(M)$ và $\ell(S^7) = 0$.
3. Ta có $\ell(M \# M') = \ell(M) + \ell(M')$.
:::

Số $\ell(M) \in \mathbb{Z}/7$ được gọi là **bất biến Milnor**.

::: proof
Cho $M = \partial W$ và $M' = \partial W'$, và cho $g \colon M \to M'$ là một vi phôi bảo toàn định hướng. Ta dùng $g$ để đồng nhất hai biên với nhau. Đa tạp $N$ của @lem:exot-signature-gluing là đóng và trơn. Vậy theo @eq:exot-signature-theorem, số $45\sigma(N) + p_1^2[N]$ chia hết cho $7$. Hãy nhân nó với $2$. Vì $90 \equiv -1$ modulo $7$, ta được
$$ 0 \equiv 2p_1^2[N] - \sigma(N) = \bigl( 2p_1^2[W] - \sigma(W) \bigr) - \bigl( 2p_1^2[W'] - \sigma(W') \bigr) \pmod 7 . $$ {#eq:exot-well-defined}
Với $M = M'$ và $g = \mathrm{id}$, điều này chứng tỏ rằng $\ell(M)$ không phụ thuộc vào $W$. Với $g$ tổng quát, đó là phần 1.

*Phần 2.* Biên của $-W$ là $-M$, và cả hai số đều đổi dấu. Mặt cầu $S^7$ là biên của $D^8$, và $H^4(D^8) = 0$.

*Phần 3.* Một thành phần của $W$ không có biên là một đa tạp đóng và đóng góp $0$ vào $\ell(M)$, nên ta có thể bỏ nó đi. Cho $W$ và $W'$ liên thông. Tổng liên thông theo biên $V = W \natural W'$ của @sec:hndl-order là $W \sqcup W'$ cùng với một 1-quai, và $\partial V = M \# M'$. Một 1-quai không làm thay đổi $H^4$. Vậy phép thu hẹp cho $H^4(V) \cong H^4(W) \oplus H^4(W')$, và $p_1(TV)$ được biến thành $(p_1(TW), p_1(TW'))$. Theo @exr:hndl-boundary-sum, dạng của $V$ là tổng trực giao của các dạng của $W$ và $W'$. Vậy cả hai số đều cộng lại.
:::

Tại sao là modulo $7$? Phương trình @eq:exot-signature-theorem chứa số chưa biết $p_2$ với hệ số $7$. Mọi số khác trong đó đều tính được từ $W$.

*Có phải mỗi $M$ đều là một biên không?* Có: nhóm $\Omega_7$ gồm các [[cobordism-group|lớp cobordism]] của các 7-đa tạp có định hướng bằng $0$ [@milnorstasheff1974]. Vậy $\ell$ được xác định với mỗi 7-đa tạp đóng có định hướng có đồng điều của $S^7$. Trong mục này, ta không cần điều đó, vì các đa tạp của ta có sẵn một $W$. Ta dùng nó một lần, trong @sec:exot-group.

## Những mặt cầu 7 chiều không phải là mặt cầu chuẩn tắc

::: theorem thm:exot-seven-spheres (Các mặt cầu lạ của Milnor) {lean="none: Mathlib không có ví dụ nào về một mặt cầu lạ"}
Cho $k$ là số lẻ, $h = (1 + k)/2$ và $j = (1 - k)/2$. Hãy định hướng $M_{h,j}$ như biên của $W_{h,j}$ có định hướng mà $\sigma(W_{h,j}) = 1$. Khi đó
$$ \ell(M_{h,j}) = k^2 - 1 \bmod 7 . $$ {#eq:exot-value}
Nếu $k^2 \not\equiv 1$ modulo $7$ thì $M_{h,j}$ là một mặt cầu lạ: nó đồng phôi với $S^7$ và không vi phôi với $S^7$.
:::

::: proof
Đặt $W = W_{h,j}$ và gọi $s \colon S^4 \to W$ là lát cắt không. Nó là một tương đương đồng luân. Vậy $H^4(W) = \mathbb{Z}x$, trong đó $s^*x$ là phần tử sinh $\iota$ của @prop:exot-p1-bundle.

*Ký số.* Đặt $\hat{x} = J^{-1}(x)$. Theo @prop:hndl-radical, dạng $Q_W$ là unimodular trên $H^4(W, M) = \mathbb{Z}\hat{x}$. Vậy $Q_W(\hat{x}, \hat{x}) = \pm 1$. Ta chọn định hướng của $W$ để số này là $1$. Khi đó $\sigma(W) = 1$.

*Lớp Pontryagin.* Dọc theo lát cắt không, $TW$ là tổng của $TS^4$ và phân thớ pháp, và phân thớ pháp là $E_{h,j}$. Phân thớ $TS^4 \oplus \varepsilon^1$ là tầm thường theo @exr:vbd-tsn-sum, nên $p_1(TS^4) = 0$. Do đó
$$ s^* p_1(TW) = p_1(TS^4) + p_1(E_{h,j}) = 2k \, \iota , \qquad p_1(TW) = 2k\,x , \qquad p_1^2[W] = 4k^2 . $$ {#eq:exot-p1-w}
Bây giờ $\ell(M_{h,j}) = 8k^2 - 1 \equiv k^2 - 1$ modulo $7$.

*Kết luận.* Theo @thm:exot-topological-sphere, $M_{h,j}$ đồng phôi với $S^7$. Giả sử có một vi phôi từ $M_{h,j}$ đến $S^7$. Nó bảo toàn hoặc đảo ngược định hướng. Trong trường hợp thứ nhất, $\ell(M_{h,j}) = \ell(S^7) = 0$. Trong trường hợp thứ hai, $-\ell(M_{h,j}) = 0$. Cả hai đều mâu thuẫn với $k^2 \not\equiv 1$.
:::

::: example ex:exot-first-sphere (Số $81/7$)
Cho $h = 2$ và $j = -1$. Khi đó $k = 3$ và $\ell(M_{2,-1}) = 8 \equiv 1$. Ta xét trường hợp này mà không dùng định lý tổng quát, như trong phần (b) của @fig:exot-closed. Ta có $\sigma(W) = 1$ và $p_1^2[W] = 4 \cdot 9 = 36$. Giả sử $M_{2,-1}$ vi phôi với $S^7$. Khi đó ta đóng $W$ bằng một đĩa $D^8$ và được một đa tạp trơn $N$. Định hướng của nó là định hướng của $W$. Đĩa này không thêm gì vào $H^4$. Vậy $\sigma(N) = 1$, $p_1^2[N] = 36$ và
$$ p_2[N] = \frac{45 \cdot 1 + 36}{7} = \frac{81}{7} . $$ {#eq:exot-eighty-one}
Đây không phải là một số nguyên. Vậy đĩa không khớp.

Với $h = 1$, cùng phép tính đó cho $p_2 = (45 + 4)/7 = 7$, và ở đây đĩa khớp: đa tạp $N$ là mặt phẳng xạ ảnh quaternion, với $\sigma = 1$, $p_1^2 = 4$ và $p_2 = 7$, như trong @eq:cobd-hp2.
:::

Nếu ta dán đĩa bằng một đồng phôi thì $N$ vẫn là một đa tạp tôpô đóng. Phép tính chứng tỏ rằng $N$ không có cấu trúc trơn nào phù hợp với cấu trúc trơn trên $W$.

*Những giá trị nào xuất hiện?* Bình phương của $k$ modulo $7$ là $0$, $1$, $4$ hoặc $2$ khi $k \equiv 0, \pm 1, \pm 2, \pm 3$. Vậy
$$ k^2 - 1 \bmod 7 \in \{ 6, 0, 3, 1 \} \quad \text{khi} \quad k \equiv 0, \ \pm 1, \ \pm 2, \ \pm 3 . $$ {#eq:exot-values}
Cả bốn giá trị đều xuất hiện với $k$ lẻ, vì $k$ và $k + 7$ khác nhau về tính chẵn lẻ. Vậy trong các $M_{h,j}$ có ít nhất ba mặt cầu lạ khác nhau như các đa tạp có định hướng. Các giá trị $1$ và $6 = -1$ có thể thuộc về cùng một đa tạp với hai định hướng của nó. Vậy khi không có định hướng, số $\ell$ chỉ cho thấy hai mặt cầu lạ. Nếu $\ell(M) = 0$ thì ta không biết gì: con số này không đủ mạnh để nhận ra mặt cầu chuẩn tắc. Một con số tinh hơn có trong @sec:exot-table.

::: check chk:exot-invariant
1. Có phải $M_{3,-2}$ là một mặt cầu lạ không? Có phải $M_{4,-3}$ là một mặt cầu lạ không?
2. Trong chứng minh của @thm:exot-milnor-invariant, ta dùng ở đâu việc vi phôi $g$ là trơn?
3. Đa tạp $W_{h,j}$ với định hướng ngược lại có $\sigma = -1$. Hãy tính $\ell(-M_{2,-1})$ từ định nghĩa.
4. Tại sao $p_1^2[W]$ cần một điều kiện về biên của $W$?
:::
