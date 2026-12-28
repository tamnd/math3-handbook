---
title: "Lời giải"
source: content/A15-finite-group-theory/09-classical-groups/solutions.md
source_hash: "2ce010f5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:liet-opening
1. Một vectơ $y$ có $B(1100, y) = 0$ thì có $y_1 = y_2$. Các đường thẳng là $\{1100, 0010, 1110\}$, $\{1100, 0001, 1101\}$ và $\{1100, 0011, 1111\}$.
2. Điểm $1010$. Ta có $B(1000, 0101) = B(0010, 0101) = 1$, nên $B(1010, 0101) = 0$.
3. Nhóm $\mathrm{GL}_4(2)$ tác động lên các dạng này, và nhóm con ổn định của $B$ là $G$. Vậy có $20160/720 = 28$ dạng.
:::

::: answer chk:liet-forms
1. Ở đây $m = 1$ và $\Delta = 4$, nên ta hỏi $-4$ có phải là một bình phương không, tức là $-1$ có phải là một bình phương không. Trên $\mathbb{F}_5$ thì đúng, và loại là $+$. Trên $\mathbb{F}_7$ thì không, và loại là $-$.
2. Loại là $-$ với $m = 2$ và $q = 2$. Vậy có $2^3 - (2^2 - 2) = 6$ không điểm, và chỉ số Witt là 1.
3. Loại $+$, theo phần 2 của @prop:liet-type.
:::

::: answer chk:liet-witt
1. Có đúng một, đó là ánh xạ $(x, y) \mapsto (2x, 3y)$. Một phép đẳng cự hoán vị hai đường thẳng có $xy = 0$, và ở đây nó giữ nguyên đường thứ nhất, nên nó cũng giữ nguyên đường thứ hai. Trên đường thứ hai, nhân tử là $2^{-1} = 3$.
2. Cho $g$ là một phép đẳng cự như thế. Khi đó $g(f_1) = f_1 + p$ và $g(f_2) = f_2 + p'$, trong đó $p$ và $p'$ trực giao với $e_1, e_2$. Vậy chúng nằm trong mặt phẳng $\langle e_1, e_2 \rangle$. Trong 16 cách chọn, những cách có $B(p, f_2) = B(p', f_1)$ giữ cho $B(f_1, f_2) = 0$. Có 8 cách như vậy.
3. Trong Bước 4. Nếu $B(p, z'') = 0$, thì giá trị của dạng sẽ như nhau tại mọi $z'' + ap$, và ta không thể làm cho nó bằng 0.
:::

::: answer chk:liet-orders
1. Có $(2^3 + 1)(2^2 - 1) = 27$ vectơ đẳng hướng, nên có 9 điểm. Ta có $|\mathrm{SU}_3(2)| = 2^3 \cdot 3 \cdot 9 = 216$, và $|\mathrm{PSU}_3(2)| = 216/3 = 72$.
2. $|\mathrm{O}_3(3)| = 2 \cdot 3 \cdot 8 = 48$, gấp đôi cấp $24$ của $\mathrm{PGL}_2(3)$. Lý do nằm trong @exr:liet-so3.
3. Các cấp là $2 \cdot 9 \cdot 8 \cdot 8 = 1152$ và $2 \cdot 9 \cdot 10 \cdot 8 = 1440$. Ta chia $|\mathrm{GL}_4(3)| = 24261120$ cho chúng, và được $21060$ dạng loại $+$ và $16848$ dạng loại $-$.
:::

::: answer chk:liet-symplectic
1. Với $q = 2$, mỗi vectơ trong $63$ vectơ khác không cho một phép co dịch. Nó giữ cố định $2^5 = 32$ vectơ của trục của nó.
2. Không. Nếu $g\tau_{a,1}g^{-1} = \tau_{ga,1}$ bằng $\tau_{a,c}$, thì hai tâm trùng nhau. Vậy $ga = ba$ với một $b$ nào đó, và $\tau_{ba,1} = \tau_{a,b^2}$ cho $c = b^2$.
3. Với $q = 2$, ma trận $2bE_{11}$ bằng 0. Tổng các ma trận $zz^T$ cần bảy vectơ, nên $m \ge 3$. Còn $\mathrm{SL}_2(2)$ không phải là nhóm hoàn hảo.
:::

::: answer chk:liet-unitary
1. Có $(q^3 + 1)(q^2 - 1)/(q^2 - 1) = q^3 + 1$ điểm. Hai điểm nằm trên đúng một cát tuyến, và một cát tuyến có $q + 1$ điểm. Vậy có $(q^3 + 1)q^3/((q + 1)q) = q^2(q^2 - q + 1)$ cát tuyến.
2. Khi đó chúng sẽ sinh ra một mặt phẳng hoàn toàn đẳng hướng, nhưng chỉ số Witt là 1.
3. Đó là phần về các phần tử sinh. Các phép co dịch của $\mathrm{SU}_3(2)$ sinh ra một nhóm cấp 54, còn $\mathrm{SU}_3(2)$ có cấp 216. Bước $G' = G$ dùng việc các phép co dịch sinh ra nhóm, nên nó cũng hỏng theo.
:::

::: answer chk:liet-orthogonal
1. Định thức ấy là $(-1)^k$. Một phần tử của $\Omega_n^\varepsilon(q)$ là một tích các hoán tử, nên định thức của nó bằng 1.
2. Đó là các tập con chứa một số chẵn các chữ cái trong $\{1, 2, 3, 4\}$. Một tập có $Q = 0$ và có bốn chữ cái, khác tập đã cho và phần bù của nó, thì có hai chữ cái ở mỗi bên. Có $6 \cdot 6 = 36$ tập như thế, nên có 18 lớp.
3. Chứng minh ấy dùng $4Q(v) \ne 0$ để thấy rằng ít nhất một trong hai vectơ $w - v$ và $w + v$ không đẳng hướng. Với $q$ chẵn, hai vectơ này bằng nhau, và cả hai có thể đẳng hướng. Hơn nữa, $\{v\}^\perp$ chứa $v$, nên nó không phải là một phần bù của $\langle v \rangle$.
:::

::: answer chk:liet-families
1. $15 \cdot 3 = 45$. Trong hình, một cờ là một điểm cùng với một đường thẳng đi qua nó.
2. $8^2 \cdot 65 \cdot 7 = 29120$. Số này không chia hết cho 3, vì tổng các chữ số của nó là 14.
3. Các số là 2 và 6. Ta dự đoán rằng $W$ có cấp $2 \cdot 6 = 12$, và điều này đúng: nó là một nhóm nhị diện.
:::

::: answer chk:liet-computing
1. Nếu $b_i$ đẳng hướng, thì $x = 0$ có thể là một nghiệm của các phương trình và có giá trị đúng. Nhưng một phép đẳng cự là đơn ánh.
2. $63, 32, 15, 8, 3, 2$. Tích là $1451520$.
3. Lấy $g$ từ thuật toán và một vectơ đơn vị $u$. Sau đó hợp $g$ với phép đẳng cự nhân $u$ với $\det(g)^{-1}$ và là ánh xạ đồng nhất trên $\{u\}^\perp$. Mỗi phần tử của $\mathrm{SU}_n(q)$ nhận được từ $q + 1$ phần tử $g$, nên mọi phần tử có cùng xác suất.
:::

## Bài tập

::: solution exr:liet-sp62
Theo @thm:liet-orders, cấp là $2^9 \cdot 3 \cdot 15 \cdot 63 = 1451520$. Có 63 điểm, và mỗi điểm trực giao với $32 - 2 = 30$ điểm khác. Một mặt phẳng hoàn toàn đẳng hướng có ba điểm, nên nó chứa sáu cặp có thứ tự. Vậy có $63 \cdot 30/6 = 315$ mặt phẳng.
:::

::: solution exr:liet-lines
Có $(q^4 - 1)/(q - 1) = (q + 1)(q^2 + 1)$ điểm, và tất cả đều đẳng hướng. Cho $x$ là một trong các điểm ấy. Các mặt phẳng hoàn toàn đẳng hướng đi qua $x$ là các mặt phẳng $W$ với $x \subset W \subset x^\perp$. Chúng tương ứng với các điểm của $x^\perp/x$, một không gian có số chiều 2, nên có $q + 1$ mặt phẳng như thế. Mỗi mặt phẳng chứa $q + 1$ điểm. Vậy số mặt phẳng là $(q + 1)(q^2 + 1)(q + 1)/(q + 1)$, tức là bằng số điểm.
:::

::: solution exr:liet-dihedral
*Loại $+$.* Cho $Q = xy$. Một phép đẳng cự hoán vị hai đường thẳng mà trên đó $Q$ bằng 0. Vậy nó là $r_c \colon (x, y) \mapsto (cx, c^{-1}y)$ hoặc $(x, y) \mapsto (cy, c^{-1}x)$. Các $r_c$ tạo thành một nhóm cyclic cấp $q - 1$, đẳng cấu với $\mathbb{F}_q^\times$. Với ánh xạ thứ hai $s$ khi $c = 1$, ta có $s^2 = 1$ và $sr_cs = r_c^{-1}$. Vậy nhóm này là nhóm nhị diện cấp $2(q - 1)$.

*Loại $-$.* Theo chứng minh của @thm:liet-orders, các phép đẳng cự của $\mathbb{F}_{q^2}$ với $N$ là các ánh xạ $z \mapsto cz$ và $z \mapsto c\bar z$ với $N(c) = 1$. Các ánh xạ nêu trước tạo thành một nhóm cyclic cấp $q + 1$. Với $s(z) = \bar z$, ta được $s(c\,s(z)) = \bar cz = c^{-1}z$.

Nhóm $\mathrm{O}_2^+(3)$ có cấp 4. Nó là nhóm bốn Klein, vì $r_{-1}$ và $s$ giao hoán với nhau.
:::

::: solution exr:liet-sp2
1. Trên $\mathbb{F}_q^2$, đặt $B(v, w) = \det(v\ w) = v_1w_2 - v_2w_1$. Dạng này thay phiên và không suy biến, và $B(gv, gw) = \det(g(v\ w)) = \det(g)B(v, w)$. Vậy $g$ bảo toàn $B$ khi và chỉ khi $\det g = 1$.
2. Có $(q^{2m} - 1)/(q - 1)$ tâm, và mỗi tâm cho $q - 1$ ánh xạ $\tau_{a,c}$ với $c \ne 0$. Vậy có $q^{2m} - 1$ phép co dịch symplectic. Với một phép co dịch $t_{a,f}$ của $\mathrm{SL}_{2m}(q)$, ta chọn tâm rồi chọn $f \ne 0$ bất kỳ có $f(a) = 0$. Điều này cho $(q^{2m} - 1)(q^{2m-1} - 1)/(q - 1)$. Với $m = 1$, hai số này bằng nhau.
:::

::: solution exr:liet-two-squares
Với $q$ chẵn, mỗi phần tử là một bình phương. Hơn nữa, $x^2 + y^2 = (x + y)^2$. Vậy $x + y$ là căn bậc hai của $c$, và có $q$ cặp.

Cho $q$ lẻ. Hai tập $\{x^2\}$ và $\{c - y^2\}$ đều có $(q + 1)/2$ phần tử. Tổng hai cỡ là $q + 1 > q$, nên hai tập có phần tử chung. Để tìm số cặp, xét dạng $Q = x^2 + y^2$, có định thức 4. Nếu $-1$ là một bình phương, thì dạng này có loại $+$, và nó đẳng cự với $xy$. Phương trình $xy = c$ có $q - 1$ nghiệm. Nếu $-1$ không phải là một bình phương, thì loại là $-$, và $Q$ đẳng cự với $N$. Chuẩn nhận giá trị $c$ đúng $q + 1$ lần.
:::

::: solution exr:liet-zeros
1. $R$ là một không gian con, vì $Q(r + s) = Q(r) + Q(s)$ trên $V^\perp$. Với $v \in V$ và $r \in R$, ta có $Q(v + r) = Q(v)$. Vậy $Q$ cho một dạng toàn phương trên $V/R$ với căn $V^\perp/R$, và dạng này không suy biến. Nếu $Z$ là số không điểm của nó, trong số chiều $n - k$, thì $Q$ có $q^kZ$ không điểm.
2. Với $a \ne 0$, dạng $aQ$ có cùng các không gian con hoàn toàn đẳng hướng với $Q$, nên nó có cùng loại. Cho $g$ là một ánh xạ tuyến tính song ánh với $Q(gv) = aQ(v)$. Nó biến các nghiệm của $Q = c$ thành các nghiệm của $Q = ac$. Vậy mọi giá trị $c \ne 0$ xuất hiện với số lần bằng nhau. Theo @eq:liet-zeros, số nghiệm là
$$
\frac{q^{2m} - q^{2m-1} - \varepsilon(q^m - q^{m-1})}{q - 1} = q^{2m-1} - \varepsilon q^{m-1} .
$$
3. Cho $d = 4 - k$ là số chiều của $V/R$. Với $d = 0$ và $d = 1$, ta được 16 và $8 \cdot 1 = 8$ không điểm. Với $d = 2$, ta được $4 \cdot 3 = 12$ hoặc $4 \cdot 1 = 4$, với $d = 3$ ta được $2 \cdot 4 = 8$, và với $d = 4$ ta được 10 hoặc 6. Vậy các số là $4, 6, 8, 10, 12, 16$.
:::

::: solution exr:liet-sp-polynomial
1. Cho $J$ là ma trận của dạng. Khi đó $M^TJM = J$ và $\det J \ne 0$, nên $(\det M)^2 = 1$. Điều này cũng đúng cho một ma trận đối xứng $J$, và ở đó các phép phản xạ có định thức $-1$. Vậy phương trình này không thể cho biết dấu. Các phép co dịch cho biết dấu, vì chúng sinh ra nhóm và có định thức 1.
2. Từ $M^{-1} = J^{-1}M^TJ$, ta thấy rằng $M^{-1}$ và $M^T$ đồng dạng. Vậy $M^{-1}$ có đa thức đặc trưng $\chi$. Vì $\det M = 1$ và số chiều chẵn,
$$
\chi(X) = \det(X - M^{-1}) = \det(M^{-1})\det(XM - 1) = \det(XM - 1) = X^{2m}\det(X^{-1} - M) .
$$
3. Theo phần 2, các nghiệm $\lambda$ và $\lambda^{-1}$ của $\chi$ trong một bao đóng đại số có cùng bội. Tích của mọi nghiệm là $\det M = 1$. Các nghiệm khác $\pm 1$ tạo thành các cặp có tích 1. Nếu $k$ là bội của $-1$, thì $(-1)^k = 1$, nên $k$ chẵn. Số tất cả các nghiệm là $2m$, nên bội của 1 cũng chẵn.
:::

::: solution exr:liet-rank-three
Cho $x$ là một điểm. Mọi điểm đều đẳng hướng. Theo @thm:liet-witt, nhóm này bắc cầu trên các cặp $(x, y)$ gồm hai điểm khác nhau và trực giao, và bắc cầu trên các cặp $(x, y)$ gồm hai điểm không trực giao. Điều này nằm trong chứng minh của @thm:liet-sp-simple. Vậy nhóm con ổn định của $x$ có ba quỹ đạo: $\{x\}$, các điểm khác của $x^\perp$, và các điểm nằm ngoài $x^\perp$. Với $m \ge 2$, không có quỹ đạo nào trong số đó là rỗng. Không gian $x^\perp$ có số chiều $2m - 1$. Vậy các độ dài là
$$
1, \qquad \frac{q^{2m-1} - 1}{q - 1} - 1 = \frac{q(q^{2m-2} - 1)}{q - 1}, \qquad \frac{q^{2m} - q^{2m-1}}{q - 1} = q^{2m-1} .
$$
:::

::: solution exr:liet-hermitian-points
Giá trị $B(v, v)$ nằm trong $\mathbb{F}_q$. Ta có $Q(av) = a^2Q(v)$ với $a \in \mathbb{F}_q$, và $Q(v + w) - Q(v) - Q(w) = B(v, w) + \overline{B(v, w)}$ là song tuyến tính trên $\mathbb{F}_q$. Trong một cơ sở trực chuẩn, $Q = N(z_1) + \cdots + N(z_n)$. Đây là tổng trực giao của $n$ mặt phẳng loại $-$. Theo @prop:liet-type, nó không suy biến và có loại $\varepsilon = (-1)^n$. Trong số chiều $2n$, có $(q^n - \varepsilon)(q^{n-1} + \varepsilon)$ vectơ đẳng hướng. Một điểm trên $\mathbb{F}_{q^2}$ chứa $q^2 - 1$ vectơ trong số đó. Vậy số điểm đẳng hướng là
$$
\frac{(q^n - (-1)^n)(q^{n-1} - (-1)^{n-1})}{q^2 - 1} .
$$
:::

::: solution exr:liet-psu32
1. Có $63/3 = 21$ điểm, và 9 điểm trong số đó đẳng hướng theo @lem:liet-isotropic-count. Vậy 12 điểm còn lại không đẳng hướng. Cho $\langle u \rangle$ là một trong các điểm này. Mặt phẳng $\{u\}^\perp$ không suy biến. Nó có 5 điểm, và $(2^2 - 1)(2 + 1)/3 = 3$ điểm trong số đó đẳng hướng. Cho $y$ là một trong hai điểm còn lại. Các điểm của $\{u\}^\perp$ trực giao với $y$ chỉ gồm một điểm, và điểm này không đẳng hướng, vì mặt phẳng không suy biến. Vậy đó là điểm còn lại kia. Do đó $\langle u \rangle$ nằm trong đúng một bộ ba, và có $12/3 = 4$ bộ ba.
2. Cấp là $216/3 = 72$. Nhóm $G = \mathrm{SU}_3(2)$ hoán vị bốn bộ ba. Điều này cho một đồng cấu $G \to S_4$ với hạt nhân $K$. Nhóm $K$ hoán vị ba điểm của bộ ba thứ nhất, và ta được một đồng cấu $K \to S_3$. Trong một cơ sở gồm các vectơ của ba điểm này, các phần tử của hạt nhân $L$ của nó là các ma trận chéo. Vậy $L$ là nhóm abel. Các nhóm $S_3$ và $S_4$ cùng các nhóm con của chúng giải được theo @thm:solv-sn và @thm:solv-closure. Vậy $K$ và $G$ giải được, và nhóm thương $\mathrm{PSU}_3(2)$ cũng giải được.
:::

::: solution exr:liet-o4minus
Cấp của $G = \mathrm{O}_4^-(2)$ là 120. Có $(2^2 + 1)(2 - 1) = 5$ vectơ đẳng hướng, và $G$ hoán vị chúng. Ta chứng minh rằng chúng sinh ra $V$. Cho $Q = xy + N(z)$ trên $\mathbb{F}_2^2 \oplus \mathbb{F}_4$. Các vectơ đẳng hướng là $(1, 0, 0)$, $(0, 1, 0)$ và $(1, 1, z)$ với ba phần tử $z \ne 0$ của $\mathbb{F}_4$. Không gian con sinh bởi chúng chứa mọi $(0, 0, z)$, nên nó là $V$. Do đó chỉ có phép đồng nhất giữ cố định cả năm vectơ, và $G$ đẳng cấu với một nhóm con của $S_5$. Vì $120 = 5!$, nó là $S_5$.
:::

::: solution exr:liet-so3
1. Với $A = \begin{pmatrix} x & y \\ z & -x \end{pmatrix}$, ta có $\det A = -x^2 - yz$. Các ma trận có $x = 0$ tạo thành một mặt phẳng có một cặp hyperbolic, và dạng này không suy biến trên mặt phẳng ấy và trên đường thẳng trực giao với nó. Ánh xạ $c_g \colon A \mapsto gAg^{-1}$ bảo toàn vết và định thức. Nếu $c_g = 1$ trên $V$, thì $g$ giao hoán với mọi ma trận $2 \times 2$, vì $M_2(\mathbb{F}_q) = \langle 1 \rangle \oplus V$. Vậy $g$ là một ma trận vô hướng. Điều này cho một đồng cấu đơn ánh $\mathrm{PGL}_2(q) \to \mathrm{O}_3(q)$. Trên $M_2(\mathbb{F}_q) \cong \mathbb{F}_q^4$, ánh xạ $A \mapsto gA$ có định thức $(\det g)^2$, và $A \mapsto Ag^{-1}$ có định thức $(\det g)^{-2}$. Vậy $c_g$ có định thức 1 trên $M_2(\mathbb{F}_q)$. Nó giữ cố định ma trận đơn vị, nên nó có định thức 1 trên $V$. Theo @thm:liet-orders, $|\mathrm{O}_3(q)| = 2q(q^2 - 1)$. Vì $-1$ có định thức $-1$, ta được $|\mathrm{SO}_3(q)| = q(q^2 - 1) = |\mathrm{PGL}_2(q)|$.
2. Vì $\mathrm{O}_3(q) = \mathrm{SO}_3(q) \times \{1, -1\}$, nhóm $\Omega_3(q)$ là nhóm con hoán tử của $\mathrm{SO}_3(q)$. Vậy ta cần nhóm con hoán tử của $\mathrm{PGL}_2(q)$. Nó nằm trong $\mathrm{PSL}_2(q)$, một nhóm con chuẩn tắc chỉ số 2. Với $q \ge 5$, nhóm $\mathrm{PSL}_2(q)$ hoàn hảo, nên nó bằng nhóm con hoán tử ấy. Với $q = 3$, ta có $\mathrm{PGL}_2(3) \cong S_4$, với nhóm con hoán tử $A_4 \cong \mathrm{PSL}_2(3)$, xem @thm:pslq-isomorphisms.
:::

::: solution exr:liet-omega4
*Dạng.* Tập $V$ là một không gian có số chiều 4 trên $\mathbb{F}_q$. Nó gồm các $X$ có $\bar X^T = X$. Ta có $\det X = ad - N(b)$. Đây là một mặt phẳng hyperbolic cùng với dạng $-N$. Dạng $-N$ không đẳng hướng, nên nó đẳng cự với $N$. Vậy $Q = \det$ không suy biến và có loại $-$.

*Tác động.* Với $g \in \mathrm{SL}_2(q^2)$, ma trận $gX\bar g^T$ lại nằm trong $V$ và có định thức $\det X$. Vậy ta được một đồng cấu vào $\mathrm{O}_4^-(q)$. Cho $g$ thuộc hạt nhân của nó. Với $X = 1$, ta được $g\bar g^T = 1$, nên $\bar g^T = g^{-1}$, và khi đó $gX = Xg$ với mọi $X \in V$. Không gian $V$ sinh ra tất cả các ma trận $2 \times 2$ trên $\mathbb{F}_{q^2}$: nó chứa hai ma trận chéo có một phần tử 1, và các ma trận có $a = d = 0$ và $b = 1$ hoặc $b = \beta \notin \mathbb{F}_q$. Vậy $g$ là một vô hướng, và $g = \pm 1$. Do đó ảnh $M$ đẳng cấu với $\mathrm{PSL}_2(q^2)$.

*Chỉ số.* Ta có $|M| = q^2(q^4 - 1)/2$ và $|\mathrm{O}_4^-(q)| = 2q^2(q^2 + 1)(q^2 - 1)$. Vậy chỉ số là 4.

*Nhóm con hoán tử.* Cho $G = \mathrm{O}_4^-(q)$. Vì $q^2 \ge 9$, nhóm $M$ hoàn hảo theo @thm:pslq-perfect. Vậy $M = M' \le G'$. Nhóm con $S$ gồm các phần tử có định thức 1 có chỉ số 2 trong $G$. Nó chứa $M$, vì $M$ hoàn hảo, và chỉ số của $M$ trong $S$ là 2. Vậy $S/M$ là nhóm abel và $S' \le M = M' \le S'$. Do đó $M = S'$ chuẩn tắc trong $G$. Nhóm thương $G/M$ cấp 4 là nhóm abel, nên $G' \le M$.

*$q$ chẵn.* Khi đó $-1 = 1$, và $M$ có cấp $q^2(q^4 - 1)$ và có chỉ số 2 trong $G$. Nó hoàn hảo, vì $q^2 \ge 4$. Vậy $M = G'$, và ở đây ta cũng có $\Omega_4^-(q) \cong \mathrm{PSL}_2(q^2)$. Với $q = 2$, đó là nhóm con $A_5$ của $S_5$.
:::

::: solution exr:liet-sp-forms
1. Hiệu $D$ của hai dạng có dạng cực $B$ thỏa mãn $D(v + w) = D(v) + D(w)$. Vậy nó tuyến tính trên $\mathbb{F}_2$, và $D(v) = B(a, v)$ với đúng một $a$, vì $B$ không suy biến. Ngược lại, mỗi $Q_a$ là một dạng toàn phương với dạng cực $B$, vì $B(a, v) = B(a, v)^2$. Cho $e_i, f_i$ là một cơ sở symplectic và $a = \sum_i (x_ie_i + y_if_i)$. Khi đó $B(a, e_i) = y_i$ và $B(a, f_i) = x_i$, và
$$
\sum_i Q_a(e_i)Q_a(f_i) = \sum_i Q(e_i)Q(f_i) + \sum_i \bigl(x_iQ(e_i) + y_iQ(f_i) + x_iy_i\bigr) = \sum_i Q(e_i)Q(f_i) + Q(a) .
$$
Theo @prop:liet-type với $D = \{0\}$, hai loại bằng nhau khi và chỉ khi $Q(a) = 0$. Với $Q$ có loại $\varepsilon$, số các $a$ này là $2^{2m-1} + \varepsilon2^{m-1}$ theo @eq:liet-zeros. Đó là số các dạng loại $\varepsilon$. Với $m = 2$, các số là 10 và 6.
2. Cho $G = \mathrm{Sp}_{2m}(2)$. Với hai dạng $Q$ và $Q'$ cùng loại, có một phép đẳng cự $g$ với $Q'(gv) = Q(v)$. Nó bảo toàn dạng cực $B$, nên $g \in G$. Vậy $G$ bắc cầu trên các dạng của mỗi loại. Nhóm con ổn định của $Q$ là nhóm trực giao của $Q$. Với $g$ trong nhóm này, ta có $Q_a(g^{-1}v) = Q(v) + B(ga, v) = Q_{ga}(v)$. Các dạng khác cùng loại là các $Q_a$ với $a \ne 0$ và $Q(a) = 0$. Theo @cor:liet-witt, nhóm trực giao bắc cầu trên các $a$ này. Vậy $G$ là 2-bắc cầu.
:::

::: solution exr:liet-s8
1. Cho $Y$ là một tập gồm bốn chữ cái. Một cách chia $\{Z, I \setminus Z\}$ khác cách chia đã cho thì có $|Y \cap Z| = 2$, hoặc $|Y \cap Z| \in \{1, 3\}$. Trong trường hợp thứ nhất có $6 \cdot 6/2 = 18$ cách chia, trong trường hợp thứ hai có $4 \cdot 4 = 16$. Nhóm con ổn định chứa mọi hoán vị biến $Y$ thành chính nó, nên nó bắc cầu trên cả hai tập cách chia. Các cách chia thuộc trường hợp thứ nhất là các cách chia thẳng hàng, vì $B(Y, Z) = |Y \cap Z| \bmod 2$. Vậy các độ dài là $1, 18, 16$.
2. Ta đếm các cờ gồm một điểm đẳng hướng, một mặt phẳng hoàn toàn đẳng hướng và một không gian con hoàn toàn đẳng hướng có số chiều 3. Có 35 điểm $x$. Không gian $x^\perp/x$ ứng với $\mathrm{O}_4^+(2)$ và có 9 điểm đẳng hướng. Với mỗi điểm trong số này, không gian thương tiếp theo ứng với $\mathrm{O}_2^+(2)$ và có 2 điểm đẳng hướng. Vậy có $35 \cdot 9 \cdot 2 = 630$ cờ. Một không gian có số chiều 3 trên $\mathbb{F}_2$ có $7 \cdot 3 = 21$ cờ. Vậy có $630/21 = 30$ không gian con $T$. Cho $s$ là phép phản xạ ứng với một vectơ $a$ có $Q(a) = 1$, và giả sử $sT = T$. Với $t \in T$, ta được $B(a, t)a \in T$. Vì $a \notin T$, mọi $B(a, t)$ đều bằng 0. Nhưng khi đó $T + \langle a \rangle$ nằm trong $T^\perp$, một không gian có số chiều 3 giống như $T$. Đây là một mâu thuẫn. Theo @thm:liet-a8, các phép chuyển vị là những phép phản xạ như thế.
3. Theo @thm:liet-a8, $A_8 \cong \mathrm{SL}_4(2)$. Theo @lem:pslq-points, nhóm này tác động 2-bắc cầu trên 15 điểm của $\mathbb{F}_2^4$. Nói theo $E_8$, tập này gồm 15 trong 30 không gian con, cụ thể là các $T_v = \{v \wedge w : w \in \mathbb{F}_2^4\}$.
:::

::: solution exr:liet-psp43-psu42
1. Theo @ex:liet-small-orders, cả hai cấp đều là 25920. Viết thành tích, $3^4(3^2 - 1)(3^4 - 1)/2$ và $2^6(2^2 - 1)(2^3 + 1)(2^4 - 1)$ đều bằng $2^6 \cdot 3^4 \cdot 5$.
2. Tất cả $(3^4 - 1)/2 = 40$ điểm đều đẳng hướng. Theo @exr:liet-lines, có $4 \cdot 10 = 40$ mặt phẳng hoàn toàn đẳng hướng, mỗi mặt phẳng có bốn điểm, và mỗi điểm nằm trên bốn mặt phẳng trong số đó. Nhóm bắc cầu trên cả hai tập theo @cor:liet-witt.
3. Có $255/3 = 85$ điểm, và $(2^4 - 1)(2^3 + 1)/3 = 45$ điểm trong số đó đẳng hướng. Vậy có 40 điểm không đẳng hướng. Với một điểm $\langle u \rangle$ như thế, không gian $\{u\}^\perp$ có bốn bộ ba trực giao theo @exr:liet-psu32. Vậy $\langle u \rangle$ nằm trong bốn khung, và có $40 \cdot 4/4 = 40$ khung. Theo @thm:liet-witt, $\mathrm{GU}_4(2)$ bắc cầu trên các vectơ đơn vị và trên các cơ sở trực chuẩn. Một ma trận chéo trong một cơ sở như thế hiệu chỉnh định thức và giữ nguyên khung. Vậy $\mathrm{SU}_4(2)$ cũng bắc cầu trên cả hai tập.

Thật ra hai hình học này đẳng cấu với nhau, và hai nhóm cũng vậy. Ta không chứng minh điều này.
:::

::: solution exr:liet-ranks
Chương trình của ta lấy sáu phép đẳng cự ngẫu nhiên, cho chúng tác động lên các điểm đẳng hướng, và tính các quỹ đạo của nhóm con giữ cố định một điểm. Một số kết quả nằm trong bảng.

| nhóm | độ dài | nhóm | độ dài |
| --- | --- | --- | --- |
| $\mathrm{Sp}_4(2)$ | $1, 6, 8$ | $\mathrm{O}_4^+(3)$ | $1, 6, 9$ |
| $\mathrm{Sp}_4(3)$ | $1, 12, 27$ | $\mathrm{O}_5(3)$ | $1, 12, 27$ |
| $\mathrm{Sp}_6(2)$ | $1, 30, 32$ | $\mathrm{O}_6^+(2)$ | $1, 18, 16$ |
| $\mathrm{Sp}_6(3)$ | $1, 120, 243$ | $\mathrm{O}_6^-(2)$ | $1, 10, 16$ |
| $\mathrm{GU}_4(2)$ | $1, 12, 32$ | $\mathrm{O}_6^-(3)$ | $1, 30, 81$ |
| $\mathrm{GU}_5(2)$ | $1, 36, 128$ | $\mathrm{O}_4^-(3)$ | $1, 9$ |

*Các công thức.* Cho $x$ là một điểm đẳng hướng, và cho $\ell$ là số phần tử của trường. Gọi $P$ là số điểm đẳng hướng của không gian $x^\perp/x$ có số chiều $n - 2$. Khi đó có $\ell P$ điểm thẳng hàng với $x$ và khác $x$. Thật vậy, mỗi mặt phẳng hoàn toàn đẳng hướng đi qua $x$ cho một điểm đẳng hướng của $x^\perp/x$ và chứa $\ell$ điểm khác $x$. Mỗi điểm $y$ không thẳng hàng với $x = \langle e \rangle$ chứa đúng một $f$ sao cho $(e, f)$ là một cặp hyperbolic. Vậy số các điểm này là $J$ trong @lem:liet-isotropic-count, tức là $q^{2m-1}$ với $\mathrm{Sp}_{2m}(q)$, $q^{2n-3}$ với $\mathrm{GU}_n(q)$ và $q^{n-2}$ với các nhóm trực giao. Ví dụ, $\mathrm{GU}_5(2)$ cho $4 \cdot 9 = 36$ và $2^7 = 128$.

*Các quỹ đạo.* Theo @thm:liet-witt, nhóm bắc cầu trên các cặp thuộc mỗi trường hợp trong hai trường hợp này. Điều kiện bổ sung của định lý được thỏa mãn, vì một cặp hyperbolic sinh ra một mặt phẳng mà trên đó $B$ có căn 0, và một mặt phẳng hoàn toàn đẳng hướng cắt $V^\perp$ chỉ tại 0.

*Ít hơn ba quỹ đạo.* Điều này xảy ra nếu $P = 0$, tức là nếu chỉ số Witt là 1: với $\mathrm{Sp}_2(q)$, $\mathrm{GU}_2(q)$, $\mathrm{GU}_3(q)$, $\mathrm{O}_2^+(q)$, $\mathrm{O}_3(q)$ và $\mathrm{O}_4^-(q)$. Khi đó nhóm là 2-bắc cầu trên các điểm đẳng hướng.
:::

::: solution exr:liet-lean
```lean
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.Ring

theorem transvection_keeps {R V : Type*} [CommRing R]
    [AddCommGroup V] [Module R V] (B : V →ₗ[R] V →ₗ[R] R)
    (hB : B.IsAlt) (a : V) (c : R) (v w : V) :
    B (v + (c * B a v) • a) (w + (c * B a w) • a) = B v w := by
  have h : B v a = -B a v := by rw [← hB.neg a v]
  have h0 : B a a = 0 := hB a
  simp only [map_add, map_smul, LinearMap.add_apply,
    LinearMap.smul_apply, smul_eq_mul, h, h0]
  ring
```

Kiểu của `B` nói rằng nó tuyến tính theo cả hai biến. Giả thiết `hB` nói rằng `B v v = 0` với mọi `v`, và từ đó Mathlib suy ra `B v a = -B a v`. Sau `simp only`, vế trái là `B v w` cùng với hai hạng tử nữa, và hai hạng tử này triệt tiêu nhau trong mọi vành giao hoán.
:::
