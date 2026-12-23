---
title: "Lời giải"
source: content/G12-lie-groups/06-representations-su2/solutions.md
source_hash: "7cf51e76"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sutw-opening
1. Vết là $3$, nên dạng là $(x^2 + y^2 + z^2) + (2x^2 - y^2 - z^2 + 2xy)$.
2. Ma trận là $\operatorname{diag}(1, 1, -2)$. Một phép quay bảo toàn dạng đúng khi nó giữ bất biến không gian riêng của $-2$, tức là trục $z$. Đó là các phép xoay quanh trục $z$ và các phép xoay góc $180^\circ$ quanh các trục trong mặt phẳng $z = 0$.
3. Có. Đường thẳng của $x^2 + y^2 - 2z^2$, không gian sinh bởi $xz$ và $yz$, và không gian sinh bởi $x^2 - y^2$ và $xy$ bất biến dưới các phép xoay quanh trục $z$.
:::

::: answer chk:sutw-representations
1. Phép xoay có các trị riêng $1$, $e^{i\theta}$ và $e^{-i\theta}$. Vậy $\chi_V = 1 + 2\cos\theta$ và $\chi_{V \otimes V} = (1 + 2\cos\theta)^2$.
2. Ứng với $\varphi \otimes w$ là ánh xạ tuyến tính $A(v) = \varphi(v)w$. Điều này cho một đẳng cấu giữa $V^* \otimes W$ và không gian các ánh xạ tuyến tính, vì $V$ có số chiều hữu hạn. Tensor $g\varphi \otimes gw$ đi đến $v \mapsto \varphi(g^{-1}v)gw = (gAg^{-1})(v)$.
3. Một $G$-ánh xạ là một ma trận $2 \times 2$ gồm các $G$-ánh xạ $V \to V$. Theo @prop:sutw-schur, mỗi ánh xạ này là một số. Vậy số chiều là $4$.
:::

::: answer chk:sutw-irreducible
1. Các $V_m$ với $m = 2l$ chẵn. Các số chiều là $2l + 1 = 1, 3, 5, \dots$
2. Các trọng là $3, 1, -1, -3$. Theo @eq:sutw-ladder $Fp_0 = \sqrt3\,p_1$ và $Ep_1 = \sqrt3\,p_0$, nên $EFp_0 = 3p_0$.
3. Với $m = 0$ thì có. Với $m \ge 1$ thì không: $d(t)$ đưa $z_2^m$ đến $e^{imt}z_2^m$, và đây không phải là một đa thức thực với $t > 0$ nhỏ.
:::

::: answer chk:sutw-characters
1. Theo @eq:sutw-character-so3 $\chi_4 = 1 + 2\cos\theta + 2\cos 2\theta$. Các giá trị là $1 + 0 - 2 = -1$, $1 - 1 - 1 = -1$ và $1 - 2 + 2 = 1$.
2. $4\cos^2 t = e^{2it} + 2 + e^{-2it}$, nên $n_2 = 1$ và $n_0 = 2$. Theo @eq:sutw-count, nó là $V_2 \oplus V_0$, cũng là $V_1 \otimes V_1$.
3. Không. $F(d(t)) = e^{3it} + e^{-3it}$. Đây là $\chi_3 - \chi_1$, và các $\chi_m$ độc lập tuyến tính. Một đặc trưng không có bội âm.
:::

::: answer chk:sutw-clebsch-gordan
1. $V_6 \oplus V_4 \oplus V_2$ với các số chiều $7 + 5 + 3 = 15 = 5 \cdot 3$.
2. $\Omega P = 2z_1 \cdot 2w_2 = 4z_1w_2$, nên $T_1P = 4z_1z_2$. Lại có $\Omega(4z_1w_2) = 4$, nên $T_2P = 4$.
3. Phần cuối là $V_{|m-n|}$, nên đúng khi $m = n$.
:::

::: answer chk:sutw-harmonics
1. $\frac12 \cdot 5 \cdot 6 = 15 = 9 + 5 + 1$, ứng với $\mathcal{H}_4$, $|v|^2\mathcal{H}_2$ và $|v|^4\mathcal{H}_0$.
2. $L(x^2) = 2$ và $L|v|^2 = 6$. Vậy $x^2 = \big( x^2 - \frac13|v|^2 \big) + \frac13|v|^2$.
3. Có, đúng một đa thức, sai khác một hằng số nhân, vì trọng $0$ xuất hiện một lần trong $V_8$. Nó là $35z^4 - 30z^2|v|^2 + 3|v|^4$. Trên mặt cầu, đây là hàm $f_4$ của @ex:sutw-sum sai khác một hằng số nhân.
:::

::: answer chk:sutw-wigner
1. Với $m = 2$ và $j = k = 1$, căn bằng $1$. Các số hạng là $s = 0$ với $\cos^2\frac\beta2$ và $s = 1$ với $-\sin^2\frac\beta2$. Tổng là $\cos\beta = P_1(\cos\beta)$.
2. Tại $\beta = 0$, ma trận là ma trận đơn vị. Tại $\beta = \pi$ ta có $\cos\frac\beta2 = 0$, nên chỉ còn lại một số hạng với $m - k + j = 2s$. Vì $s \le j$ và $s \le m - k$, điều này cần $s = j = m - k$. Vậy các phần tử với $j + k = m$ khác $0$, và chúng bằng $(-1)^k$.
3. Nó là vết $\sum_j D^m_{jj}(g)$. Với $m = 4$, vết của ma trận trong @eq:sutw-ninety là $\frac14 - \frac12 - \frac12 - \frac12 + \frac14 = -1$, và $1 + 2\cos 90^\circ + 2\cos 180^\circ = -1$.
:::

::: answer chk:sutw-types
1. Số chiều $4$ là $V_3$, có kiểu quaternion. Số chiều $5$ là $V_4$, có kiểu thực.
2. Có. Cho $K(v, w) = (-Jw, Jv)$ trên $V \oplus V$. Khi đó $K$ phản tuyến tính và giao hoán với $G$, và $K^2(v, w) = (-J^2v, -J^2w) = (v, w)$. Như trong chứng minh của @prop:sutw-structure, các vectơ với $K(v, w) = (v, w)$ tạo thành một không gian thực mà $G$ giữ bất biến, và một cơ sở của nó là một cơ sở của $V \oplus V$.
3. Một dạng song tuyến tính trên $\mathbb{C}$ là $b(v, w) = cvw$, và $g$ nhân nó với $e^{2ikt}$. Vậy kiểu là thực với $k = 0$ và là phức với $k \ne 0$.
:::

::: answer chk:sutw-computing
1. Với $n = 1$ ta có $x = D_{00} = 1$, và cả bốn căn đều bằng $1$. Vậy $D^1(g) = \begin{pmatrix} a & b \\ -\bar b & \bar a \end{pmatrix} = g$.
2. Theo @eq:sutw-highest $\sqrt{1 \cdot 2}\,c_1 = -\sqrt{2 \cdot 1}\,c_0$ và $\sqrt{2 \cdot 1}\,c_2 = -\sqrt{1 \cdot 2}\,c_1$. Vậy $q_0 = \frac{1}{\sqrt3}(p_0 \otimes p_2 - p_1 \otimes p_1 + p_2 \otimes p_0)$.
3. Viết mọi hệ số với mọi $r$ vào một ma trận vuông có $(a + 1)(b + 1)$ hàng. Kiểm thử rằng các hàng của nó trực chuẩn. Số hàng bằng số chiều, nên khi đó các vectơ là một cơ sở.
:::

::: answer chk:sutw-link-a8
1. Các trọng của $V_4$ cho các thừa số $e^{ik\theta}$ với $k = 2, 1, 0, -1, -2$. Tại các bội của $90^\circ$, các đặc trưng với $k = 2$ và $k = -2$ bằng nhau. Vậy có năm phần có số chiều $1$: phần tầm thường, các phần của $k = 1$ và $k = -1$, và phần của $k = 2$ hai lần.
2. Hàng là $11, 1, -1, -1$, và trung bình của $\chi^2$ là $\frac{1}{24}(121 + 6 + 8 + 9) = 6$. Viết thành một tổng các bình phương, $6$ là $4 + 1 + 1$ hoặc sáu lần $1$. Nhóm chỉ có $5$ lớp, nên nó có $5$ biểu diễn bất khả quy. Vậy $V_{10}$ có $2 + 1 + 1 = 4$ phần, và hai phần trong đó đẳng cấu với nhau.
3. Các giá trị là $13$ tại $0^\circ$, $1 + 2\cos 72^\circ$ tại $72^\circ$, $1 + 2\cos 144^\circ$ tại $144^\circ$, và $1$ tại $120^\circ$ và $180^\circ$. Vì $\cos 72^\circ + \cos 144^\circ = -\frac12$, trung bình là $\frac{1}{60}(13 + 12 \cdot 1 + 20 + 15) = 1$.
:::

## Bài tập

::: solution exr:sutw-small-products
$V_2 \otimes V_2 = V_4 \oplus V_2 \oplus V_0$, và $9 = 5 + 3 + 1$. Với tích thứ hai, $V_1 \otimes V_1 = V_2 \oplus V_0$, và
$$ (V_2 \oplus V_0) \otimes V_1 = V_3 \oplus V_1 \oplus V_1 , \qquad 8 = 4 + 2 + 2 . $$
:::

::: solution exr:sutw-character-value
$\chi_3 = \sin\pi/\sin\frac\pi4 = 0$. Từ các trọng $3, 1, -1, -3$ ta được $2\cos\frac{3\pi}4 + 2\cos\frac\pi4 = -\sqrt2 + \sqrt2 = 0$. Phần tử $d(\pi/4)$ đi đến phép xoay góc $90^\circ$.
:::

::: solution exr:sutw-descend
Đó chính là các $V_m$ với $m$ chẵn (@thm:sutw-irreducible): phần tử $-1$ phải tác động như $1$, và nó tác động lên $V_m$ bởi $(-1)^m$. Trên $V_m \otimes V_n$, nó tác động bởi $(-1)^{m+n}$. Vậy $V_1 \otimes V_1 = V_2 \oplus V_0$ là một biểu diễn của $SO(3)$, còn $V_1 \otimes V_2 = V_3 \oplus V_1$ thì không.
:::

::: solution exr:sutw-trace
Vết là $6$, nên ma trận là $2I + \begin{pmatrix} 0 & 1 & 0 \\ 1 & -2 & 3 \\ 0 & 3 & 2 \end{pmatrix}$. Dạng của phần thứ hai là $-2y^2 + 2z^2 + 2xy + 6yz$. Toán tử Laplace áp dụng lên nó cho $-4 + 4 = 0$, nên nó nằm trong $\mathcal{H}_2$. Dạng của phần thứ nhất là $2|v|^2$, nằm trong $|v|^2\mathcal{H}_0$. Nó không điều hòa, nhưng trên mặt cầu nó là hằng số $2 \in \mathcal{H}_0$.
:::

::: solution exr:sutw-squares
Cho $(sP)(z, w) = P(w, z)$. Việc đổi chỗ $z$ và $w$ đổi dấu $\Omega$, nên $\Omega^r(sP) = (-1)^rs(\Omega^rP)$. Với $w = z$, điều này cho $T_r(sP) = (-1)^rT_rP$. Vậy với $P$ thay phiên và $r$ chẵn, và với $P$ đối xứng và $r$ lẻ, $T_rP = 0$.

Do đó đẳng cấu của @thm:sutw-clebsch-gordan đưa $\operatorname{Sym}^2 V_m$ vào tổng của các $V_{2m-2r}$ với $r$ chẵn, và $\Lambda^2 V_m$ vào tổng của các không gian đó với $r$ lẻ. Nó là toàn ánh, nên cả hai thu hẹp là toàn ánh.
:::

::: solution exr:sutw-cubic
Như trong @ex:sutw-cubic, phần trong $|v|^2\mathcal{H}_1$ là $\frac{1}{10}|v|^2Lp$. Với $p = x^2y$ ta có $Lp = 2y$, nên $x^2y = \big( x^2y - \frac15y|v|^2 \big) + \frac15y|v|^2$. Đa thức $xyz$ điều hòa.

Một cơ sở của $\mathcal{H}_3$ là
$$ xyz , \quad x(y^2 - z^2) , \; y(z^2 - x^2) , \; z(x^2 - y^2) , \quad x^3 - \tfrac35x|v|^2 , \; y^3 - \tfrac35y|v|^2 , \; z^3 - \tfrac35z|v|^2 . $$
Cả bảy đa thức đều điều hòa. Các đơn thức của $x(y^2 - z^2)$ và $x^3 - \frac35x|v|^2$ là $x^3$, $xy^2$ và $xz^2$, và không đa thức nào khác trong danh sách chứa chúng. Hai đa thức này độc lập, và điều tương tự đúng với $y$ và $z$. Vậy bảy đa thức độc lập, và $\dim\mathcal{H}_3 = 7$. Một phép xoay góc $90^\circ$ quanh một trục đưa $x, y, z$ đến một hoán vị của $\pm x, \pm y, \pm z$. Vậy nó hoán vị danh sách sai khác dấu.
:::

::: solution exr:sutw-elastic-law
Không gian các ma trận đối xứng là $V_4 \oplus V_0$ (với hệ số phức), và nó tự đối ngẫu. Các hệ số tạo thành
$$ \operatorname{Sym}^2(V_4 \oplus V_0) = \operatorname{Sym}^2 V_4 \oplus (V_4 \otimes V_0) \oplus \operatorname{Sym}^2 V_0 = (V_8 \oplus V_4 \oplus V_0) \oplus V_4 \oplus V_0 $$
theo @exr:sutw-squares. Các số chiều là $9 + 5 + 1 + 5 + 1 = 21$. Có hai bản sao của $V_0$, nên các dạng toàn phương bất biến có số chiều $2$. Các dạng $(\operatorname{tr} S)^2$ và $\operatorname{tr}(S^2)$ bất biến, và chúng độc lập: chỉ dạng thứ nhất bằng $0$ trên mọi ma trận có vết $0$.
:::

::: solution exr:sutw-y-turn
Cho $g = r(\beta)$, $c = \cos\beta$ và $s = \sin\beta$. Khi đó $g$ đưa $\mathbf{e}_1$ đến $(c, 0, -s)$, giữ cố định $\mathbf{e}_2$ và đưa $\mathbf{e}_3$ đến $(s, 0, c)$. Hàm $gz$ có tại $v$ giá trị $\langle \mathbf{e}_3, g^{-1}v \rangle = \langle g\mathbf{e}_3, v \rangle = sx + cz$. Tương tự, $gx = cx - sz$ và $gy = y$. Với $x = \frac{1}{\sqrt2}(p_2 - p_0)$, cột $k = 1$ là
$$ gp_1 = -\tfrac{s}{\sqrt2}\,p_0 + c\,p_1 + \tfrac{s}{\sqrt2}\,p_2 . $$
Từ $gp_0 = -\frac{1}{\sqrt2}(cx - sz - iy)$ và $iy = \frac{1}{\sqrt2}(p_0 + p_2)$ ta được $gp_0 = \frac{1+c}2p_0 + \frac{s}{\sqrt2}p_1 + \frac{1-c}2p_2$. Cột $k = 2$ suy ra tương tự từ $p_2 = \frac{1}{\sqrt2}(x + iy)$. Vậy
$$ D^2(r(\beta)) = \begin{pmatrix} \frac{1+c}2 & -\frac{s}{\sqrt2} & \frac{1-c}2 \\ \frac{s}{\sqrt2} & c & -\frac{s}{\sqrt2} \\ \frac{1-c}2 & \frac{s}{\sqrt2} & \frac{1+c}2 \end{pmatrix} . $$
:::

::: solution exr:sutw-casimir-polynomials
Viết $x_1, x_2, x_3$ cho các tọa độ và $\partial_i$ cho các đạo hàm. Các trường $\pm Y_k$ là $x_i\partial_j - x_j\partial_i$ với $i < j$. Quy tắc tích cho
$$ (x_i\partial_j - x_j\partial_i)^2 = x_i^2\partial_j^2 + x_j^2\partial_i^2 - 2x_ix_j\partial_i\partial_j - x_i\partial_i - x_j\partial_j . $$
Ta cộng ba bình phương. Hai số hạng đầu cho $|v|^2L - \sum_i x_i^2\partial_i^2$, và hai số hạng cuối cho $-2\mathcal{E}$. Vậy tổng là $|v|^2L - \sum_{i,j} x_ix_j\partial_i\partial_j - 2\mathcal{E}$. Vì $\mathcal{E}^2 = \sum_{i,j} x_ix_j\partial_i\partial_j + \mathcal{E}$, ta được
$$ C = \sum_k Y_k^2 = |v|^2L - \mathcal{E}^2 - \mathcal{E} . $$
Với $p \in \mathcal{H}_l$ ta có $Lp = 0$ và $\mathcal{E}p = lp$. Vậy $Cp = -(l^2 + l)p$.
:::

::: solution exr:sutw-u2
Cho $V$ bất khả quy dưới $U(2)$. Các ma trận vô hướng $\lambda \in U(1)$ giao hoán với $U(2)$, nên chúng tác động bởi các số (@prop:sutw-schur), và theo @ex:sutw-circle, số đó là $\lambda^n$ với $n \in \mathbb{Z}$. Mỗi $g \in U(2)$ là $\lambda h$ với $\lambda^2 = \det g$ và $h \in SU(2)$. Vậy $SU(2)$ có cùng các không gian con bất biến như $U(2)$, và $V \cong V_m$ như các biểu diễn của $SU(2)$. Phần tử $-1$ nằm trong cả hai nhóm, nên $(-1)^n = (-1)^m$.

Đảo lại, với $m \ge 0$ và $k \in \mathbb{Z}$, cho $U(2)$ tác động lên các đa thức bậc $m$ bởi $(gp)(z) = (\det g)^k\,p(g^{-1}z)$. Đây là $V_m$ trên $SU(2)$, và $\lambda$ tác động bởi $\lambda^{2k-m}$. Mỗi $n$ với $n \equiv m \pmod 2$ xuất hiện với đúng một $k$. Cặp $(m, n)$ xác định $V$, vì $g = \lambda h$. Vậy danh sách là đầy đủ, và các cặp $(m, k)$ khác nhau cho các biểu diễn không đẳng cấu.
:::

::: solution exr:sutw-catalan
Tích phân là bội của $V_0$ trong $V_1^{\otimes 2n}$, nên nó là số chiều của không gian các vectơ bất biến. Theo @thm:sutw-integration, nó là
$$ \frac2\pi\int_0^\pi (2\cos t)^{2n}\sin^2 t \, dt = \frac1\pi\int_0^\pi \big( e^{it} + e^{-it} \big)^{2n}(1 - \cos 2t) \, dt . $$
Trong $(e^{it} + e^{-it})^{2n}$, số hạng hằng là $\binom{2n}n$, và $e^{2it}$ và $e^{-2it}$ có hệ số $\binom{2n}{n-1}$. Vậy tích phân là $\binom{2n}n - \binom{2n}{n-1} = \binom{2n}n\big( 1 - \frac{n}{n+1} \big) = \frac{1}{n+1}\binom{2n}n$. Các giá trị đầu là $1, 2, 5, 14, 42$ với $n = 1, \dots, 5$.

Với $t$ phân phối đều, trung bình là $\binom{2n}n$. Đây là một số khác: nó là số chiều của không gian trọng $0$.
:::

::: solution exr:sutw-so4
*Phần 1.* Vectơ $p_i \otimes p_j$ là một vectơ riêng của $(d(t), d(t'))$ với giá trị $e^{i(m-2i)t + i(n-2j)t'}$, ở đó $i$ đầu tiên trong mỗi số hạng của số mũ là đơn vị ảo. Các cặp chỉ số khác nhau cho các hàm khác nhau. Vậy một không gian con bất biến $U \ne 0$ chứa một $p_i \otimes p_j$, và theo các ánh xạ bậc thang của cả hai nhân tử, nó chứa mọi vectơ như vậy.

Cho $V$ bất khả quy có số chiều hữu hạn. Nhân tử thứ nhất $SU(2) \times 1$ có một không gian con bất khả quy trong $V$, chẳng hạn $V_m$. Cho $W$ là không gian các ánh xạ $A \colon V_m \to V$ giao hoán với nhân tử thứ nhất. Nhân tử thứ hai tác động lên $W$ bởi $A \mapsto hA$, vì nó giao hoán với nhân tử thứ nhất. $W \ne 0$ chứa một $V_n$ bất khả quy. Khi đó $v \otimes A \mapsto Av$ là một ánh xạ $V_m \otimes V_n \to V$ giao hoán với cả hai nhân tử. Nó khác $0$, nên nó là song ánh (@prop:sutw-schur). Cặp $(m, n)$ là duy nhất, vì nhân tử thứ nhất tác động lên $V_m \otimes V_n$ như $n + 1$ bản sao của $V_m$, và nhân tử thứ hai như $m + 1$ bản sao của $V_n$.

*Phần 2.* Hạt nhân của ánh xạ lên $SO(4)$ là $\{\pm(1, 1)\}$, và $(-1, -1)$ tác động lên $V_m \otimes V_n$ bởi $(-1)^{m+n}$. Vậy điều kiện là $m + n$ chẵn. Trên $\mathbb{R}^4$, không gian các quaternion, $(p, q)$ tác động bởi $x \mapsto px\bar q$. Ở đây $(-1, 1)$ và $(1, -1)$ tác động bởi $-1$. Vậy trong mỗi phần bất khả quy của $\mathbb{C}^4$, cả $m$ và $n$ đều lẻ, và số chiều của nó ít nhất là $4$. Do đó $\mathbb{C}^4 \cong V_1 \otimes V_1$.

*Phần 3.* Phép đổi chỗ hai nhân tử của $(V_1 \otimes V_1) \otimes (V_1 \otimes V_1)$ là tích $ss'$. Ở đây $s$ đổi chỗ hai không gian $V_1$ của nhóm thứ nhất, và $s'$ đổi chỗ hai không gian của nhóm thứ hai. Tích bằng $-1$ đúng ở nơi một trong hai $s$, $s'$ bằng $1$ và cái kia bằng $-1$. Vậy
$$ \Lambda^2(V_1 \otimes V_1) = (\operatorname{Sym}^2 V_1 \otimes \Lambda^2 V_1) \oplus (\Lambda^2 V_1 \otimes \operatorname{Sym}^2 V_1) = (V_2 \otimes V_0) \oplus (V_0 \otimes V_2) . $$
Cả hai phần có số chiều $3$, và chúng không đẳng cấu.
:::

::: solution exr:sutw-curvature
Hai quy tắc đầu nói rằng $R$ là một dạng song tuyến tính đối xứng trên $\Lambda^2\mathbb{R}^3$, có số chiều $3$. Các dạng này có số chiều $6$.

Quy tắc thứ ba suy ra từ hai quy tắc đầu. Cho $B(x, y, z, w)$ là vế trái của nó. Nó không đổi nếu ta hoán vị vòng quanh $x, y, z$. Với $y = x$, nó là $0 + R(x, z, x, w) + R(z, x, x, w) = 0$. Vậy $B$ thay phiên theo $x, y, z$, và chỉ cần lấy $x, y, z = \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ và $w$ là một trong số chúng. Theo tính đối xứng vòng quanh, cho $w = \mathbf{e}_1$. Với $R_{ijkl} = R(\mathbf{e}_i, \mathbf{e}_j, \mathbf{e}_k, \mathbf{e}_l)$, tổng là
$$ R_{1231} + R_{2311} + R_{3121} = R_{1231} + 0 + R_{2131} = 0 , $$
ở đó $R_{3121} = R_{2131}$ là phép đổi chỗ các cặp, và $R_{2131} = -R_{1231}$.

Tích có hướng cho một đẳng cấu $\Lambda^2\mathbb{R}^3 \to \mathbb{R}^3$ giao hoán với $SO(3)$. Vậy $R$ tương ứng với một dạng toàn phương trên $\mathbb{R}^3$, và các dạng này tách thành $1 + 5$ (@prop:sutw-five).
:::

::: solution exr:sutw-triple
Số chiều của không gian các vectơ bất biến là bội của $V_0$. Theo @thm:sutw-clebsch-gordan, $V_a \otimes V_b$ là tổng của các $V_n$ với $n = a + b, a + b - 2, \dots, |a - b|$, và $V_n \otimes V_c$ chứa $V_0$ đúng khi $n = c$, và khi đó chứa một lần. Vậy có một vectơ bất biến $v \ne 0$ đúng khi $a + b + c$ chẵn và $|a - b| \le c \le a + b$, và nó là duy nhất sai khác một hằng số nhân.

Cho $[z, w] = z_1w_2 - z_2w_1$. Nó không đổi dưới một phép thế chung có định thức $1$. Trong trường hợp trên, các số mũ trong
$$ [z, w]^{(a+b-c)/2} \, [w, u]^{(b+c-a)/2} \, [u, z]^{(c+a-b)/2} $$
là các số nguyên $\ge 0$. Đa thức này có bậc $a$ theo $z$, bậc $b$ theo $w$ và bậc $c$ theo $u$. Nó bất biến, và nó khác $0$ vì là một tích của các đa thức khác $0$.
:::

::: solution exr:sutw-hermite
Theo @cor:sutw-multiplicity, chỉ cần so sánh các đặc trưng trên $d(t)$, nên ta đếm các trọng. $\operatorname{Sym}^n V_m$ có cơ sở gồm các tích $p_{i_1}p_{i_2}\cdots p_{i_n}$ với $m \ge i_1 \ge \dots \ge i_n \ge 0$. Trọng của tích này là $\sum_k (m - 2i_k) = mn - 2(i_1 + \dots + i_n)$. Các số $i_1 \ge \dots \ge i_n$ tạo thành một phân hoạch của tổng $s$ của chúng với nhiều nhất $n$ phần, mỗi phần nhiều nhất là $m$. Vậy trọng $mn - 2s$ xuất hiện với số lần đúng bằng số các phân hoạch như vậy.

Với $\operatorname{Sym}^m V_n$, ta đếm các phân hoạch của $s$ với nhiều nhất $m$ phần, mỗi phần nhiều nhất là $n$. Vẽ một phân hoạch thành các hàng ô và đổi chỗ các hàng và các cột. Đây là một song ánh giữa hai tập, và $s$ không đổi. Vậy mỗi trọng xuất hiện với số lần như nhau. (Các phân hoạch này cũng xuất hiện trong @exr:sltw-partitions-in-a-box.)
:::

::: solution exr:sutw-coefficients
*Ánh xạ.* Với $p \in V_M$, cho
$$ \Phi(p) = (z_1w_2 - z_2w_1)^r \, \frac{(a-r)!}{M!}\Big( w_1\frac{\partial}{\partial z_1} + w_2\frac{\partial}{\partial z_2} \Big)^{b-r}p . $$
Nó có bậc $a$ theo $z$ và bậc $b$ theo $w$, vì $M - (b - r) + r = a$. Như trong chứng minh của @prop:sutw-recursion, nó là một $G$-ánh xạ, và nhân tử đầu bất biến. Đạo hàm theo hướng $w$ của $\ell(z)^n$ là $n\,\ell(w)\ell(z)^{n-1}$. Vậy $\Phi(\ell^M) = (z_1w_2 - z_2w_1)^r\,\ell(z)^{a-r}\ell(w)^{b-r}$.

*Các hệ số.* Lấy $\ell(z) = \sigma z_2 - \tau z_1$ với các tham số $\sigma, \tau$. Theo @eq:sutw-basis
$$ \ell^M = \sum_j \binom Mj \sigma^{M-j}\tau^jz_2^{M-j}(-z_1)^j = \sum_j \sigma^{M-j}\tau^j \, \frac{M!}{\sqrt{(M-j)!\,j!}} \, p_j . $$
Ta cũng khai triển $\Phi(\ell^M)$. Ta lấy $\tau$ từ $x$ nhân tử của $\ell(z)^{a-r}$ và từ $j - x$ nhân tử của $\ell(w)^{b-r}$, và ta viết
$$ (z_1w_2 - z_2w_1)^r = \sum_s \binom rs (-1)^s(-z_1)^sw_2^s \, z_2^{r-s}(-w_1)^{r-s} . $$
Số mũ của $-z_1$ là $i = x + s$, và số mũ của $-w_1$ là $j - x + r - s = j + r - i = k$. Đơn thức $z_2^{a-i}(-z_1)^i$ là $\sqrt{(a-i)!\,i!}\,p_i$, và điều tương tự đúng với $w$. Ta so sánh các hệ số của $\sigma^{M-j}\tau^j$. Hệ số của $p_i \otimes p_k$ trong $\Phi(p_j)$ là
$$ \frac{\sqrt{(M-j)!\,j!\,(a-i)!\,i!\,(b-k)!\,k!}}{M!} \sum_s (-1)^s \binom rs \binom{a-r}{i-s} \binom{b-r}{j-i+s} . $$

*Chuẩn.* $\Phi^*\Phi$ là một $G$-ánh xạ của $V_M$, nên nó là một số $\nu^2$, và $|\Phi(p_j)| = \nu$ với mọi $j$. Với $j = 0$, chỉ $s = i$ và $k = r - i$ cho một số hạng. Vậy
$$ \nu^2 = \frac{1}{M!}\sum_{i=0}^r \binom ri^2 (a-i)!\,i!\,(b-r+i)!\,(r-i)! = \frac{(r!)^2(a-r)!\,(b-r)!}{M!} \sum_{i=0}^r \binom{a-i}{r-i}\binom{b-r+i}{i} . $$
Tổng cuối là hệ số của $x^r$ trong $(1 - x)^{-(a-r+1)}(1 - x)^{-(b-r+1)} = (1 - x)^{-(M+2)}$. Đây là $\binom{M+1+r}{r} = \binom{a+b-r+1}{r}$.

*Cùng một cơ sở.* Các vectơ $\Phi(p_j)/\nu$ trực chuẩn, và $F$ di chuyển chúng như trong @eq:sutw-ladder. Hệ số của $p_0 \otimes p_r$ trong $\Phi(p_0)$ chỉ có số hạng $s = 0$, nên nó dương. Theo tính duy nhất của $q_0$, chúng là các vectơ $q_j$ của @alg:sutw-cg-coefficient.
:::

::: solution exr:sutw-forms-table
Các dạng tuyến tính có các trọng $2, 0, -2$. Một đơn thức với $i$ nhân tử có trọng $2$ và $j$ nhân tử có trọng $-2$ có trọng $2(i - j)$. Hàm `FormParts` của gói `examples/G12/su2` đếm các đơn thức này với $i + j \le d$ và lấy các hiệu của @eq:sutw-count. Kết quả là

| $d$ | các phần $V_m$, theo $m$ |
| --- | --- |
| $1$ | $2$ |
| $2$ | $0, 4$ |
| $3$ | $2, 6$ |
| $4$ | $0, 4, 8$ |
| $5$ | $2, 6, 10$ |
| $6$ | $0, 4, 8, 12$ |
| $7$ | $2, 6, 10, 14$ |
| $8$ | $0, 4, 8, 12, 16$ |
| $9$ | $2, 6, 10, 14, 18$ |
| $10$ | $0, 4, 8, 12, 16, 20$ |

Đây là các phần $\mathcal{H}_d, |v|^2\mathcal{H}_{d-2}, \dots$ với $\mathcal{H}_l \cong V_{2l}$, mỗi phần một lần.
:::

::: solution exr:sutw-lean
Ta viết $(m + 2)t = (m + 1)t + t$ và $mt = (m + 1)t - t$. Hai công thức cộng có tổng $2\sin((m + 1)t)\cos t$, và $\sin 2t = 2\sin t\cos t$.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Real

example (m : ℕ) (t : ℝ) (ht : sin t ≠ 0) :
    sin (2 * t) / sin t * (sin ((m + 1) * t) / sin t) =
      sin ((m + 2) * t) / sin t + sin (m * t) / sin t := by
  have h1 : sin ((m + 2) * t) = sin ((m + 1) * t) * cos t + cos ((m + 1) * t) * sin t := by
    rw [← sin_add]
    ring_nf
  have h2 : sin (m * t) = sin ((m + 1) * t) * cos t - cos ((m + 1) * t) * sin t := by
    rw [← sin_sub]
    ring_nf
  rw [h1, h2, sin_two_mul]
  field_simp
  ring
```
:::
