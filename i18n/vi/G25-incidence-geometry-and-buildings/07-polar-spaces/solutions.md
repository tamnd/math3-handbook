---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/solutions.md
source_hash: "7163c5b5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shlt-opening
1. Ở đây $a = 0$, $b = 1$ và $c = 0$, nên các điều kiện của @ex:shlt-tower-lines là $d_1^2 + d_2^2 = 1$ và $d_2 = 0$. Vậy $d_1 = \pm 1$, và các đường thẳng là $(t, 1, t)$ và $(-t, 1, t)$. Cả hai đường thẳng này nằm trên mặt đó, vì $t^2 + 1 = t^2 + 1$.
2. Theo @ex:shlt-grid, có $6^2 = 36$ điểm và $2 \cdot 6 = 12$ đường thẳng. Cônic ở vô cực có $6$ điểm, nên $30$ điểm có $w \ne 0$.
3. Mọi điểm của $L$. Chính đường thẳng $L$ nối $p$ với mỗi điểm của $L$.
:::

::: answer chk:shlt-axioms
1. Đúng một điểm. Lưới có $4$ hàng và $4$ cột, và các điểm cộng tuyến với $p$ là các điểm của hàng của $p$ và của cột của $p$. Đó là $4 + 4 - 1 = 7$ điểm, kể cả chính $p$.
2. P1 đúng, vì mỗi đường thẳng có $3$ điểm. P2 đúng, vì hai điểm bất kỳ cộng tuyến, nên mỗi điểm nhìn thấy mọi điểm của mỗi đường thẳng. P3 sai vì cùng lý do đó.
3. Tập đó là một không gian con theo phần 1 của @lem:shlt-span. Tập đó không nhất thiết kỳ dị. Trong lưới, tập đó là đường thẳng $xy$, và đường thẳng này là kỳ dị. Với $x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $F^6$, đặt $x = \langle e_1 \rangle$ và $y = \langle e_2 \rangle$. Khi đó theo phần 2 của @thm:shlt-forms, $\{x, y\}^\perp$ là tập các điểm kỳ dị của $\langle e_1, e_2, e_3, f_3 \rangle$. Tập này chứa $\langle e_3 \rangle$ và $\langle f_3 \rangle$, và $B(e_3, f_3) = 1$, nên hai điểm này không cộng tuyến.
:::

::: answer chk:shlt-forms
1. Trên $\langle e_1, e_2 \rangle$, chỉ $x_1$ và $x_2$ có thể khác $0$, nên $Q = x_1 y_1 + x_2 y_2 = 0$. Trên $\langle e_1, f_2 \rangle$, chỉ $x_1$ và $y_2$ có thể khác $0$, và lại có $Q = 0$. Vậy cả hai không gian con là hoàn toàn kỳ dị có số chiều $2$, và hai không gian con này là các đường thẳng. Hai đường thẳng này có chung điểm $\langle e_1 \rangle$.
2. Các cặp rời với $14$ là các cặp của $\{2, 3, 5, 6\}$. Các đường thẳng là $\{14, 23, 56\}$, $\{14, 25, 36\}$ và $\{14, 26, 35\}$.
3. Lấy $w = f_1$. Khi đó $B(e_1, f_1) = 1$ và $Q(f_1) = 0$, nên $\alpha = -Q(w) = 0$ và $y = f_1$.
:::

::: answer chk:shlt-singular
1. Điểm $c$ nằm trên $L$ và trên $M$, nên $c$ cộng tuyến với mỗi điểm của $L$ và của $M$. Nhưng $u \not\sim c$.
2. Hai điểm. Hàng của $x$ cắt cột của $y$ tại một điểm, và cột của $x$ cắt hàng của $y$ tại một điểm. Hai điểm này khác nhau, vì $x \not\sim y$. Không có điểm nào khác cộng tuyến với cả $x$ và $y$.
3. Điểm $w$ nằm trong $Y = X^\perp \cap y^\perp$, nên $w \sim X$. Ngoài ra $w \sim h$ theo cách chọn $w$. Nếu $w \in Xh$, thì $w \perp Xh$ theo quy ước. Nếu không, $w$ cộng tuyến với hai điểm $X$ và $h$ của đường thẳng $Xh$, và P2 cho $w \perp Xh$.
:::

::: answer chk:shlt-maximal
1. Điểm $13$ chỉ rời với $56$, nên $H = \{56\}$. Đường thẳng $W$ đi qua $13$ và $56$ là $\{13, 24, 56\}$.
2. Ví dụ $\{13, 25, 46\}$. Không cặp nào của đường thẳng này là $12$, $34$ hoặc $56$.
3. Theo @prop:shlt-residue, phần dư của một điểm $p$ là một không gian cực có hạng $2$. Một mặt phẳng kỳ dị là một mặt phẳng xạ ảnh có ba điểm trên mỗi đường thẳng, nên mặt phẳng đó có ba đường thẳng đi qua $p$. Vậy mỗi đường thẳng của phần dư có $3$ điểm, và $s = 2$. Mỗi điểm của phần dư, tức một đường thẳng đi qua $p$, nằm trên đúng ba mặt phẳng, nên $t = 2$. Theo @ex:shlt-small, phần dư có $3 \cdot 5 = 15$ điểm. Vậy có $15$ đường thẳng đi qua $p$.
:::

::: answer chk:shlt-counts
1. Ở đây $n = 2$ và $e = 1$. Có $(9 - 1)(9 + 1)/2 = 40$ điểm và $(3 + 1)(9 + 1) = 40$ đường thẳng. Mỗi đường thẳng có $4$ điểm, nên có $40 \cdot 4 / 40 = 4$ đường thẳng đi qua một điểm.
2. Ánh xạ $\sigma$ phải là một tự đẳng cấu cấp $2$ của $\mathbb{F}_q$. Nhóm các tự đẳng cấu của $\mathbb{F}_{p^k}$ là nhóm cyclic cấp $k$, và nhóm này có một phần tử cấp $2$ chỉ khi $k$ chẵn. Vậy $q = p^k$ là một số chính phương.
3. Với $e = 0$, công thức cho $M_n = (1 + 1)(q + 1)(q^2 + 1) \cdots (q^{n - 1} + 1)$. Với $n = 2$, số này là $2(q + 1)$, tổng của số hàng và số cột của lưới.
:::

::: answer chk:shlt-klein
1. Mỗi điểm trong $3$ điểm của $L$ nằm trên $7$ đường thẳng, và một trong các đường thẳng đó là $L$. Vậy có $3 \cdot 6 = 18$ đường thẳng cắt $L$ tại một điểm. Trong mặt bậc hai Klein, các đường thẳng đi qua điểm $\kappa(L)$ là các điểm của phần dư của $\kappa(L)$. Theo @ex:shlt-residue-grid, có $9$ đường thẳng như vậy, và mỗi đường thẳng đó có $2$ điểm khác $\kappa(L)$. Điều này cho $9 \cdot 2 = 18$ điểm cộng tuyến với $\kappa(L)$, và theo phần 2 của @thm:shlt-klein, các điểm này là ảnh của các đường thẳng cắt $L$.
2. Dạng song tuyến tính là $B(x, x') = x_{12} x'_{34} + x_{34} x'_{12} - x_{13} x'_{24} - x_{24} x'_{13} + x_{14} x'_{23} + x_{23} x'_{14}$. Vậy $B(e_{12}, e_{13}) = 0$ và $B(e_{12}, e_{34}) = 1$. Các vectơ này cho các đường thẳng $\langle e_1, e_2 \rangle$, $\langle e_1, e_3 \rangle$ và $\langle e_3, e_4 \rangle$. Hai đường thẳng đầu cắt nhau tại $\langle e_1 \rangle$, hai đường thẳng sau cắt nhau tại $\langle e_3 \rangle$, và đường thẳng đầu và đường thẳng cuối chéo nhau.
3. $\mathcal{M} = \{\langle e_1 \rangle, \langle f_1 \rangle\}$. Ở đây $c(\langle e_1 \rangle, \langle f_1 \rangle) = 1$ là số lẻ, nên các lớp là $\{\langle e_1 \rangle\}$ và $\{\langle f_1 \rangle\}$. Điều này phù hợp với phần 4, vì $n = 1$ là số lẻ.
4. Một mặt phẳng cắt $U$ theo một đường thẳng khi và chỉ khi $c = 1$, nên mặt phẳng đó thuộc họ kia. Theo phần 3 của @thm:shlt-two-families, mỗi đường thẳng của $U$ nằm trong đúng một mặt phẳng như vậy, và các đường thẳng khác nhau cho các mặt phẳng khác nhau. Mặt phẳng $U$ trên $\mathbb{F}_3$ có $13$ đường thẳng, nên có $13$ mặt phẳng cắt $U$ theo một đường thẳng.
:::

::: answer chk:shlt-classification
1. Họ thay phiên là symplectic. Hai họ Hermite là unita. Các họ hyperbolic, parabolic và elliptic là trực giao.
2. Lưới có hạng $2$, và định lý cần hạng ít nhất $4$.
3. Mỗi phần tử $x + \sigma(x) = 2x$ bằng $0$, nên $K_0 = \{0\}$.
:::

## Bài tập

::: solution exr:shlt-tower-point
Ở đây $a = b = c = 1$, nên các điều kiện của @ex:shlt-tower-lines là $d_1^2 + d_2^2 = 1$ và $d_1 + d_2 = 1$. Thay $d_2 = 1 - d_1$ vào điều kiện thứ nhất. Điều này cho $2 d_1^2 - 2 d_1 = 0$, nên $d_1 = 0$ hoặc $d_1 = 1$. Các đường thẳng là $(1, 1 + t, 1 + t)$ và $(1 + t, 1, 1 + t)$. Với đường thẳng thứ nhất, $1 + (1 + t)^2 = (1 + t)^2 + 1$, và đường thẳng thứ hai cho cùng đẳng thức đó khi đổi chỗ $x$ và $y$.
:::

::: solution exr:shlt-grid-two
1. Các điểm của $\mathbf{P}^1(\mathbb{F}_2)$ là $(1 : 0)$, $(0 : 1)$ và $(1 : 1)$. Ảnh của $((a : b), (c : d))$ là $(ac : bd : ad : bc)$. Các hàng là:

    - với $(a : b) = (1 : 0)$: $(1 : 0 : 0 : 0)$, $(0 : 0 : 1 : 0)$, $(1 : 0 : 1 : 0)$;
    - với $(a : b) = (0 : 1)$: $(0 : 0 : 0 : 1)$, $(0 : 1 : 0 : 0)$, $(0 : 1 : 0 : 1)$;
    - với $(a : b) = (1 : 1)$: $(1 : 0 : 0 : 1)$, $(0 : 1 : 1 : 0)$, $(1 : 1 : 1 : 1)$.

    Các cột là:

    - với $(c : d) = (1 : 0)$: $(1 : 0 : 0 : 0)$, $(0 : 0 : 0 : 1)$, $(1 : 0 : 0 : 1)$;
    - với $(c : d) = (0 : 1)$: $(0 : 0 : 1 : 0)$, $(0 : 1 : 0 : 0)$, $(0 : 1 : 1 : 0)$;
    - với $(c : d) = (1 : 1)$: $(1 : 0 : 1 : 0)$, $(0 : 1 : 0 : 1)$, $(1 : 1 : 1 : 1)$.

2. Điểm $p$ nằm trên hàng thứ nhất và trên cột thứ nhất. Với $B$ như trong @ex:shlt-grid, $B(p, X') = v'_1$, nên một điểm của mặt bậc hai cộng tuyến với $p$ khi và chỉ khi tọa độ $v_1$ của điểm đó bằng $0$. Trên hàng thứ hai, đó là $(0 : 0 : 0 : 1)$, trên hàng thứ ba là $(1 : 0 : 0 : 1)$, trên cột thứ hai là $(0 : 0 : 1 : 0)$, và trên cột thứ ba là $(1 : 0 : 1 : 0)$. Trong mỗi trường hợp có đúng một điểm, như trong tính chất lưới.
:::

::: solution exr:shlt-symmetric-char-two
1. Vì $x_i^2 = x_i$ trong $\mathbb{F}_2$, ta có $B(x, x) = x_1 + x_2$. Vậy các vectơ đó là $(0, 0)$ và $(1, 1)$. Hai vectơ này tạo thành một không gian con, và $B((1, 1), (1, 1)) = 0$.
2. Trong đặc số $2$, ta có $B(x + y, x + y) = B(x, x) + 2 B(x, y) + B(y, y) = B(x, x) + B(y, y)$, và $B(\lambda x, \lambda x) = \lambda^2 B(x, x)$. Vậy tổng và bội của các vectơ như vậy là các vectơ như vậy, và các vectơ này tạo thành một không gian con. Trên không gian con đó, $B(x, x) = 0$ với mỗi $x$, và đây là định nghĩa của một dạng thay phiên.
:::

::: solution exr:shlt-anisotropic
1. $Q(1, 0) = 1$, $Q(0, 1) = 1$ và $Q(1, 1) = 1 + 1 + 1 = 1$. Dạng song tuyến tính là $B((x, y), (x', y')) = 2 x x' + x y' + x' y + 2 y y' = x y' + x' y$. Một vectơ $(x, y)$ với $B((x, y), V) = 0$ có $y = B((x, y), (1, 0)) = 0$ và $x = B((x, y), (0, 1)) = 0$.
2. Một đa thức bậc $2$ bất khả quy khi và chỉ khi đa thức đó không có nghiệm. Ở đây $0^2 + 0 + 1 = 1$ và $1^2 + 1 + 1 = 1$.
3. Các tọa độ tách $V$ thành hai mặt phẳng hyperbolic của $x_1 y_1$ và $x_2 y_2$ và mặt phẳng $W_0$ của $x_0, y_0$, và $W_0$ không có vectơ kỳ dị nào khác $0$. Theo phần 3 của @lem:shlt-split, áp dụng hai lần, hạng là $2$. Vậy $m = 6 = 2n + 2$, và dạng là elliptic với $e = 2$. Đây là dạng của chương trình với $a = b = 1$. Theo @thm:shlt-counts, dạng này có $(4 - 1)(8 + 1) = 27$ điểm kỳ dị và $(4 + 1)(8 + 1) = 45$ đường thẳng.
:::

::: solution exr:shlt-odd-char
1. Nếu $Q(U) = 0$, thì $B(u, u') = Q(u + u') - Q(u) - Q(u') = 0$ với $u, u' \in U$. Ngược lại, $B(u, u) = Q(2u) - 2 Q(u) = 2 Q(u)$. Vậy $B(U, U) = 0$ cho $Q(u) = B(u, u) / 2 = 0$.
2. Nếu $B(x, V) = 0$, thì $Q(x) = B(x, x) / 2 = 0$. Vậy "không có $x \ne 0$ nào có $Q(x) = 0$ và $B(x, V) = 0$" nói cùng một điều với "không có $x \ne 0$ nào có $B(x, V) = 0$".
:::

::: solution exr:shlt-count-p5
Ở đây $n = 3$, $e = 0$ và $q = 3$. Theo @thm:shlt-counts, có $(27 - 1)(9 + 1)/2 = 130$ điểm kỳ dị và $(1 + 1)(3 + 1)(9 + 1) = 80$ mặt phẳng kỳ dị. Các đường thẳng đi qua một điểm $\langle x \rangle$ tương ứng với các điểm kỳ dị của $W$, như trong @sec:shlt-counts, và $W$ là lưới trên $\mathbb{F}_3$ có $16$ điểm. Vậy có $16$ đường thẳng đi qua mỗi điểm. Mỗi đường thẳng có $4$ điểm, nên có $130 \cdot 16 / 4 = 520$ đường thẳng. Mỗi mặt phẳng có $13$ đường thẳng, và theo phần 1 của @thm:shlt-two-families, mỗi đường thẳng nằm trong đúng hai mặt phẳng. Vậy ta lại có $80 \cdot 13 / 2 = 520$ đường thẳng.
:::

::: solution exr:shlt-alternating-even
Ta áp dụng @lem:shlt-split nhiều lần nhất có thể. Mỗi lần áp dụng là có thể khi còn một vectơ kỳ dị $x \ne 0$, và mỗi lần áp dụng tách ra một mặt phẳng hyperbolic. Ta được $V = P_1 \oplus \dots \oplus P_r \oplus W_0$, trong đó theo phần 3 của bổ đề, $r$ là số chiều lớn nhất của một không gian con hoàn toàn kỳ dị. Theo phần 2, dạng trên $W_0$ lại là thay phiên, và $W_0$ không có vectơ kỳ dị nào khác $0$. Nhưng với một dạng thay phiên, mỗi vectơ là kỳ dị. Vậy $W_0 = 0$ và $m = 2r$.
:::

::: solution exr:shlt-hermitian-line
1. Ta có $B(x, x) = N(x_1) + N(x_2)$ với $N(t) = t^{s + 1}$. Nếu $x_2 = 0$, thì $N(x_1) = 0$ và $x = 0$. Vậy mỗi điểm kỳ dị có một vectơ với $x_2 = 1$, và vectơ này là kỳ dị khi và chỉ khi $N(x_1) = -1$. Theo @sec:shlt-counts, ánh xạ $N$ là một đồng cấu từ $\mathbb{F}_q^\times$ lên $\mathbb{F}_s^\times$, và $-1 \in \mathbb{F}_s^\times$. Vậy $N$ nhận giá trị $-1$ đúng $(q - 1)/(s - 1) = s + 1$ lần. Vậy có $s + 1$ điểm kỳ dị. Định lý với $n = 1$ và $e = \frac{1}{2}$ cho $(q - 1)(q^{1/2} + 1)/(q - 1) = s + 1$.
2. Với $q = 4$, ta có $s = 2$ và $N(t) = t^3 = 1$ với mỗi $t \ne 0$, và $-1 = 1$. Vậy các điểm kỳ dị là $\langle (t, 1) \rangle$ với $t \ne 0$. Đó là $3$ điểm $\langle (1, 1) \rangle$, $\langle (\omega, 1) \rangle$ và $\langle (\omega^2, 1) \rangle$, trong đó $\omega^2 = \omega + 1$.
:::

::: solution exr:shlt-line-count
1. Giả sử $\langle x \rangle$ là một điểm kỳ dị, và lấy $y$ và $W$ như trong @lem:shlt-split. Một đường thẳng đi qua $\langle x \rangle$ là một không gian con hoàn toàn kỳ dị $U$ có số chiều $2$ với $x \in U$, nên $U \subseteq x^\perp = \langle x \rangle \oplus W$. Như trong chứng minh của @thm:shlt-counts, với $2$ thay cho $n$, ánh xạ $U \mapsto \pi(U)$ là một song ánh lên các không gian con hoàn toàn kỳ dị có số chiều $1$ của $W$. Dạng trên $W$ có hạng $n - 1$ và cùng $e$, nên $W$ có $P_{n - 1}$ điểm kỳ dị.
2. Ta đếm các cặp gồm một điểm kỳ dị và một đường thẳng đi qua điểm đó. Mỗi đường thẳng có $q + 1$ điểm, nên số $L$ các đường thẳng thỏa $L (q + 1) = P_n P_{n - 1}$.
3. Ở đây $q = 2$, $n = 3$ và $e = 1$. Vậy $P_3 = (8 - 1)(8 + 1) = 63$, $P_2 = (4 - 1)(4 + 1) = 15$, có $63 \cdot 15 / 3 = 315$ đường thẳng, và có $(2 + 1)(4 + 1)(8 + 1) = 135$ mặt phẳng kỳ dị.
:::

::: solution exr:shlt-dual-basis
1. $U + U'$ có số chiều $n + n - 0 = 2n$, nên $U + U' = V$, và tổng này là trực tiếp.
2. Ánh xạ $\varphi : U' \to U^*$ với $\varphi(u')(u) = B(u, u')$ là tuyến tính. Nếu $\varphi(u') = 0$, thì $u' \in U^\perp = U$, nên $u' \in U \cap U' = 0$. Vậy $\varphi$ là đơn ánh, và $\varphi$ là toàn ánh, vì cả hai không gian có số chiều $n$. Gọi $u'_j$ là tạo ảnh của vectơ thứ $j$ của cơ sở đối ngẫu của $u_1, \dots, u_n$.
3. Đặt $v = \sum_i a_i u_i + \sum_j b_j u'_j$. Khi đó
$$ Q(v) = Q\Big( \sum_i a_i u_i \Big) + Q\Big( \sum_j b_j u'_j \Big) + B\Big( \sum_i a_i u_i, \sum_j b_j u'_j \Big) = 0 + 0 + \sum_i a_i b_i. $$
:::

::: solution exr:shlt-four-lines
1. Với $u = (1, 0, 0, 1)$ và $v = (0, 1, -1, 0)$, các tọa độ $y_{ij} = u_i v_j - u_j v_i$ là
$$ y_{12} = 1, \quad y_{13} = -1, \quad y_{14} = 0, \quad y_{23} = 0, \quad y_{24} = -1, \quad y_{34} = 1. $$
Dạng song tuyến tính của @eq:shlt-klein là $B(x, y) = x_{12} y_{34} + x_{34} y_{12} - x_{13} y_{24} - x_{24} y_{13} + x_{14} y_{23} + x_{23} y_{14}$. Vậy $B(e_{12}, y) = y_{34} = 1$ và $B(e_{34}, y) = y_{12} = 1$. Với $\kappa(L_3) = e_{12} + e_{14} - e_{23} + e_{34}$, ta được $B = y_{34} + y_{12} + y_{23} - y_{14} = 2$, và $2 \ne 0$. Theo phần 2 của @thm:shlt-klein, $L_4$ chéo nhau với ba đường thẳng đó.
2. Theo @ex:shlt-regulus, các đường thẳng cắt $L_1$, $L_2$ và $L_3$ là các đường thẳng $M_{(s : t)}$, với $x_{13} = s^2$, $x_{14} = x_{23} = st$, $x_{24} = t^2$ và $x_{12} = x_{34} = 0$. Khi đó
$$ B(\kappa(M_{(s : t)}), y) = - s^2 y_{24} - t^2 y_{13} + st (y_{23} + y_{14}) = s^2 + t^2. $$
Vậy $M_{(s : t)}$ cắt $L_4$ khi và chỉ khi $s^2 + t^2 = 0$.
3. Trên $\mathbb{R}$, $s^2 + t^2 = 0$ cho $s = t = 0$, nên không có đường thẳng nào cắt cả bốn đường thẳng. Trên $\mathbb{C}$, các nghiệm là $(s : t) = (1 : i)$ và $(1 : -i)$, và hai đường thẳng là $\langle e_1 + i e_2, e_3 + i e_4 \rangle$ và $\langle e_1 - i e_2, e_3 - i e_4 \rangle$.
:::

::: solution exr:shlt-compute-counts
Phép kiểm thử `TestCounts` của examples/G25/polar tạo ra các số này, và các số này phù hợp với @thm:shlt-counts.

| Họ | $q$ | điểm, $n = 2$ | tối đại, $n = 2$ | điểm, $n = 3$ | tối đại, $n = 3$ |
| --- | --- | --- | --- | --- | --- |
| thay phiên | $3$ | $40$ | $40$ | $364$ | $1120$ |
| hyperbolic | $3$ | $16$ | $8$ | $130$ | $80$ |
| parabolic | $3$ | $40$ | $40$ | $364$ | $1120$ |
| elliptic | $3$ | $112$ | $280$ | $1066$ | $22960$ |
| Hermite trên $\mathbb{F}_q^{2n}$ | $4$ | $45$ | $27$ | $693$ | $891$ |
| Hermite trên $\mathbb{F}_q^{2n + 1}$ | $4$ | $165$ | $297$ | $2709$ | $38313$ |

Ví dụ, mặt bậc hai elliptic với $n = 3$ có $e = 2$, nên có $(27 - 1)(81 + 1)/2 = 1066$ điểm và $(9 + 1)(27 + 1)(81 + 1) = 22960$ không gian con tối đại. Họ thay phiên và họ parabolic cho cùng các số, vì cả hai họ có $e = 1$, và các công thức chỉ phụ thuộc vào $q$, $n$ và $e$. Các số bằng nhau không cho một đẳng cấu. @exr:shlt-perfect cho một đẳng cấu khi $q$ chẵn. Với $q = 3$, chương này không giải quyết câu hỏi đó.
:::

::: solution exr:shlt-lean-one-or-all
```lean
import Mathlib

theorem one_or_all {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (h : Module.finrank K V = 2) (f : V →ₗ[K] K) :
    f = 0 ∨ Module.finrank K (LinearMap.ker f) = 1 := by
  by_cases hf : f = 0
  · exact Or.inl hf
  · right
    have hle : Module.finrank K (LinearMap.range f) ≤ 1 := by
      simpa using Submodule.finrank_le (LinearMap.range f)
    have hne : Module.finrank K (LinearMap.range f) ≠ 0 := by
      rw [Ne, Submodule.finrank_eq_zero, LinearMap.range_eq_bot]
      exact hf
    have hsum := LinearMap.finrank_range_add_finrank_ker f
    omega
```

Ảnh của $f$ là một không gian con của $K$, nên số chiều của ảnh nhiều nhất là $1$. Số chiều này khác $0$, vì $f \ne 0$. Vậy ảnh có số chiều $1$, và tổng số chiều của ảnh và của hạt nhân là $2$.
:::

::: solution exr:shlt-meet-of-maximal
Ta dùng hai sự kiện. Nếu một điểm $z$ cộng tuyến với mỗi điểm của một tập $X$, thì $z$ cộng tuyến với mỗi điểm của $\langle X \rangle$, vì theo @lem:shlt-span, $z^\perp$ là một không gian con. Và theo phần 2 của @lem:shlt-span, một không gian con kỳ dị $M$ là tối đại khi và chỉ khi không có điểm nào nằm ngoài $M$ cộng tuyến với mọi điểm của $M$.

1. Một không gian con kỳ dị tối đại đi qua $S$ chỉ chứa các điểm cộng tuyến với mọi điểm của $S$. Vậy không gian con đó không chứa $p$.
2. Giả sử $M'$ là một không gian con kỳ dị tối đại sao cho $M \cap M'$ có số chiều nhỏ nhất. Nếu $M \cap M'$ có một điểm, thì chứng minh của phần 4 của @thm:shlt-maximal cho một không gian con tối đại $W$ sao cho $W \cap M$ nhỏ hơn $M \cap M'$. Trong chứng minh đó, $M$ được giữ cố định. Điều này mâu thuẫn với cách chọn $M'$, nên $M \cap M' = \emptyset$.
3. Giả sử $T$ là một không gian con của $M$ và $t \in M \setminus T$, và đặt $T' = \langle T, t \rangle$. Theo sự kiện thứ nhất, $f(T') = f(T) \cap t^\perp$. Theo @lem:shlt-perp-hyperplane, tập này là $f(T)$ hoặc là một siêu phẳng của $f(T)$. Vậy số chiều giảm nhiều nhất $1$. Bây giờ lấy một dãy $\emptyset = T_0 \subset T_1 \subset \dots \subset T_n = M$ với $\dim T_i = i - 1$. Khi đó $f(T_0) = M'$ có số chiều $n - 1$. Ngoài ra $f(M) = \emptyset$: một điểm của $M'$ cộng tuyến với mọi điểm của $M$ nằm trong $M$, vì $M$ là tối đại, và $M \cap M' = \emptyset$. Vậy trong $n$ bước, số chiều giảm từ $n - 1$ xuống $-1$, và mỗi bước giảm số chiều đúng $1$. Mỗi không gian con $T$ của $M$ là một phần tử của một dãy như vậy, nên $\dim f(T) = n - 2 - \dim T$.
4. Theo @lem:shlt-span, không gian con $\langle S, p \rangle$ là kỳ dị. Giả sử $M$ là một không gian con kỳ dị tối đại chứa $\langle S, p \rangle$, và giả sử $M'$ như trong phần 2. Theo phần 3, $f(\langle S, p \rangle)$ có số chiều nhỏ hơn số chiều của $f(S)$. Vậy có một điểm $x \in M'$ cộng tuyến với mọi điểm của $S$ và không cộng tuyến với $p$. Không gian con $\langle S, x \rangle$ là kỳ dị, và không gian con này nằm trong một không gian con kỳ dị tối đại $M''$. Khi đó $S \subseteq M''$, và $p \notin M''$, vì $p \not\sim x$.

Vậy mỗi điểm nằm ngoài $S$ nằm ngoài một trong các không gian con kỳ dị tối đại đi qua $S$.
:::

::: solution exr:shlt-planes-count
1. Giả sử $U_1 \ne U_2$ thuộc cùng một họ. Khi đó $c(U_1, U_2)$ chẵn, và $c(U_1, U_2)$ khác $0$, nên $c(U_1, U_2) = 2$. Vậy $U_1 \cap U_2$ có số chiều $1$, và giao này là một điểm.
2. Theo @prop:shlt-residue và nhận xét sau @lem:shlt-split, phần dư của $p$ là không gian cực của dạng trên $W$. Đây là lưới trên $\mathbb{F}_q$, với $q + 1$ hàng và $q + 1$ cột. Các đường thẳng của lưới này là các mặt phẳng kỳ dị đi qua $p$. Hai mặt phẳng khác nhau đi qua $p$ cắt nhau theo một đường thẳng đi qua $p$ hoặc chỉ tại $p$. Trong trường hợp thứ nhất, $c = 1$, và các đường thẳng của hai mặt phẳng đó trong phần dư cắt nhau. Trong trường hợp thứ hai, $c = 2$, và các đường thẳng của hai mặt phẳng đó trong phần dư rời nhau. Vậy các mặt phẳng đi qua $p$ thuộc họ của $U$ là các đường thẳng của lưới thuộc lớp của đường thẳng của $U$. Có $q$ mặt phẳng như vậy khác $U$.
3. Theo phần 1, mỗi mặt phẳng của họ của $U$ khác $U$ cắt $U$ tại đúng một điểm. Theo phần 2, có $q$ mặt phẳng như vậy đi qua mỗi điểm trong $q^2 + q + 1$ điểm của $U$. Vậy họ của $U$ có $1 + q(q^2 + q + 1) = (q + 1)(q^2 + 1)$ mặt phẳng. Theo @thm:shlt-counts, có tất cả $2(q + 1)(q^2 + 1)$ mặt phẳng, nên họ kia cũng có $(q + 1)(q^2 + 1)$ mặt phẳng. Một mặt phẳng của họ kia có $c = 1$ hoặc $c = 3$, nên mặt phẳng đó cắt $U$ theo một đường thẳng hoặc hoàn toàn không cắt $U$. Theo phần 3 của @thm:shlt-two-families, mỗi đường thẳng trong $q^2 + q + 1$ đường thẳng của $U$ nằm trong đúng một mặt phẳng như vậy, và các đường thẳng khác nhau cho các mặt phẳng khác nhau. Vậy có $q^2 + q + 1$ mặt phẳng cắt $U$ theo một đường thẳng, và có $(q + 1)(q^2 + 1) - (q^2 + q + 1) = q^3$ mặt phẳng rời $U$. Với $q = 2$, điều này cho $7$ và $8$, và họ của $U$ có $14$ mặt phẳng khác $U$, như trong @ex:shlt-planes-meet.
:::

::: solution exr:shlt-three-points
Ta dùng phần 1 của @prop:shlt-rank-two: một điểm không nằm trên một đường thẳng cộng tuyến với đúng một điểm của đường thẳng đó. Ở đây $s = 2$, và theo @ex:shlt-small, có $3(1 + 2t)$ điểm.

1. Mỗi đường thẳng đi qua $x$ có đúng một điểm cộng tuyến với $y$, và điểm đó không phải là $x$. Các đường thẳng khác nhau đi qua $x$ cho các điểm khác nhau. Mỗi điểm của $T$ nằm trên một đường thẳng như vậy, nên $|T| = t + 1$. Điểm $x$ cộng tuyến với chính $x$ và với $2(t + 1)$ điểm khác, nên $|x^\perp| = 2t + 3$, và điều tương tự đúng với $y$. Vậy $|x^\perp \cup y^\perp| = 2(2t + 3) - (t + 1) = 3t + 5$, và $|V| = 6t + 3 - (3t + 5) = 3t - 2$.
2. Giả sử $u \in T$. Các đường thẳng $ux$ và $uy$ khác nhau, vì $x \not\sim y$. Giả sử $K$ là một trong $t - 1$ đường thẳng khác đi qua $u$, và giả sử $z \in K$ với $z \ne u$. Nếu $z \sim x$, thì $x$, một điểm không nằm trên $K$, cộng tuyến với hai điểm $u$ và $z$ của $K$, và điều đó không thể xảy ra. Vậy $z \not\sim x$, và tương tự $z \not\sim y$. Các điểm của $ux$ và $uy$ cộng tuyến với $x$ hoặc với $y$. Vậy đúng $2(t - 1)$ điểm của $V$ cộng tuyến với $u$, và điều này cho tổng thứ nhất.

    Bây giờ giả sử $u \ne u'$ là các điểm của $T$. Nếu $u \sim u'$, thì $x$ cộng tuyến với hai điểm của đường thẳng $uu'$, nên $x \in uu'$, và tương tự $y \in uu'$. Khi đó $x \sim y$, và điều này sai. Vậy $u \not\sim u'$, và theo bước 1, tập $\{u, u'\}^\perp$ có $t + 1$ điểm. Hai trong các điểm đó là $x$ và $y$. Giả sử $z$ là một trong các điểm còn lại. Nếu $z \sim x$, thì $u$ cộng tuyến với hai điểm $x$ và $z$ của đường thẳng $xz$, nên $u \in xz$, và tương tự $u' \in xz$. Khi đó $u \sim u'$, và điều này sai. Vậy $z \in V$. Vậy mỗi cặp có thứ tự $(u, u')$ cho $t - 1$ điểm $z \in V$, và tổng thứ hai đếm các bộ ba $(z, u, u')$.
3. Hai tổng cho $\sum_z a_z^2 = (t + 1)(t - 1)(t + 2)$. Vậy với $t \ge 2$,
$$ 4 (t + 1)^2 (t - 1)^2 \le (3t - 2)(t + 1)(t - 1)(t + 2). $$
Ta chia cho $(t + 1)(t - 1) > 0$ và được $4t^2 - 4 \le 3t^2 + 4t - 4$, nên $t^2 \le 4t$ và $t \le 4$.

Cameron chứng minh nhiều hơn: $t$ bằng $1$, $2$ hoặc $4$, cũng không cần giả thiết rằng $\mathcal{S}$ hữu hạn, và với mỗi giá trị có đúng một không gian như vậy [@cameronpps, Theorem 7.3]. Lưới trên $\mathbb{F}_2$, @ex:shlt-doily và mặt bậc hai elliptic trên $\mathbb{F}_2^6$ có $t = 1, 2, 4$.
:::

::: solution exr:shlt-perfect
Dạng song tuyến tính của $Q$ là $B(v, v') = \sum_{i \ge 1} (x_i y'_i + x'_i y_i)$, vì $2 x_0 x'_0 = 0$. Dạng này là thay phiên, vì $B(v, v) = 2 Q(v) = 0$. Các vectơ $v$ với $B(v, V) = 0$ tạo thành không gian con $\langle e_0 \rangle$ có số chiều $1$. Gọi $\pi : V \to \bar{V} = F^{2n}$ là ánh xạ bỏ tọa độ $x_0$. Khi đó $B(v, v') = \bar{B}(\pi(v), \pi(v'))$ với dạng thay phiên không suy biến $\bar{B} = \sum_i (x_i y'_i + x'_i y_i)$ trên $\bar{V}$. Không gian cực của $\bar{B}$ có mọi điểm của $\mathbf{P}(\bar{V})$ làm điểm.

Các tạo ảnh kỳ dị. Giả sử $\bar{v} \ne 0$ trong $\bar{V}$ và $\pi(v) = \bar{v}$. Khi đó $Q(v + \alpha e_0) = Q(v) + \alpha^2$, vì $B(v, e_0) = 0$. Vì $F$ hoàn hảo, có đúng một $\alpha$ với $\alpha^2 = Q(v)$. Vậy $\bar{v}$ có đúng một tạo ảnh kỳ dị, và ta gọi tạo ảnh đó là $\lambda(\bar{v})$. Ta đặt $\lambda(0) = 0$.

Ánh xạ trên các điểm. Một vectơ kỳ dị $v \ne 0$ không nằm trong $\langle e_0 \rangle$, vì $Q(e_0) = 1$. Vậy $\langle v \rangle \mapsto \langle \pi(v) \rangle$ là một ánh xạ từ các điểm kỳ dị của $Q$ đến các điểm của $\mathbf{P}(\bar{V})$. Ánh xạ này là toàn ánh, vì $\langle \bar{v} \rangle$ là ảnh của $\langle \lambda(\bar{v}) \rangle$. Ánh xạ này là đơn ánh. Giả sử $v$ và $v'$ là các vectơ kỳ dị sao cho $\pi(v) = \beta \pi(v')$ với một $\beta \ne 0$. Khi đó $v$ và $\beta v'$ là các tạo ảnh kỳ dị của $\pi(v)$, nên $v = \beta v'$.

Các đường thẳng. Giả sử $U$ là một không gian con hoàn toàn kỳ dị của $Q$ có số chiều $2$. Khi đó $U \cap \langle e_0 \rangle = 0$, nên $\pi(U)$ có số chiều $2$, và $\bar{B}$ bằng $0$ trên $\pi(U)$, vì $B$ bằng $0$ trên $U$. Ngược lại, giả sử $\bar{U}$ có số chiều $2$ với $\bar{B}(\bar{U}, \bar{U}) = 0$. Với $\bar{u}, \bar{w} \in \bar{U}$,
$$ Q(\lambda(\bar{u}) + \lambda(\bar{w})) = 0 + 0 + \bar{B}(\bar{u}, \bar{w}) = 0, $$
nên $\lambda(\bar{u}) + \lambda(\bar{w})$ là tạo ảnh kỳ dị của $\bar{u} + \bar{w}$. Ngoài ra $\beta \lambda(\bar{u})$ là một tạo ảnh kỳ dị của $\beta \bar{u}$ với $\beta \in F$. Vậy $\lambda$ là tuyến tính trên $\bar{U}$, và $\lambda(\bar{U})$ là một không gian con hoàn toàn kỳ dị có số chiều $2$ với $\pi(\lambda(\bar{U})) = \bar{U}$. Vậy song ánh trên các điểm biến các đường thẳng của $Q$ thành các đường thẳng của $\bar{B}$.

Với $F = \mathbb{F}_2$ và $n = 2$, điều này giải thích ví dụ ở cuối @sec:shlt-forms: mặt bậc hai trên $\mathbb{F}_2^5$ có $15$ điểm và $15$ đường thẳng của @ex:shlt-doily. Nếu $F$ không hoàn hảo, thì một số điểm của $\mathbf{P}(\bar{V})$ không có tạo ảnh kỳ dị nào, và ánh xạ không là toàn ánh.
:::
