---
title: Lời giải
source: content/A4-rings/09-pid-modules/solutions.md
source_hash: "48e9d519"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:snf-two-forms
1. $xI - A = \operatorname{diag}(x - 2, x - 2)$ đã ở dạng chuẩn Smith, vì $x - 2$ chia hết $x - 2$. Nó biểu diễn $\mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 2)$, tức là $\mathbb{Q}^2$ với $x$ tác động như phép nhân với $2$, chính là môđun $V_A$.
2. Ước chung lớn nhất của các phần tử là $2$ và định thức là $36 - 16 = 20$, nên dạng là $\operatorname{diag}(2, 10)$. Nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/10$, có cấp $20$.
3. Trừ hàng $2$ cho $3$ lần hàng $1$, ta được $\begin{pmatrix} 1 & 2 \\ 0 & -2 \end{pmatrix}$. Trừ cột $2$ cho $2$ lần cột $1$, và nhân hàng $2$ với $-1$. Ta được $\operatorname{diag}(1, 2)$. Trên $\mathbb{Q}$ cả hai ma trận đều khả nghịch, và một ma trận khả nghịch $B$ thỏa $B^{-1} B I = I$. Trên $\mathbb{Z}$, các ma trận tương đương có định thức sai khác một phần tử khả nghịch $\pm 1$. Các định thức $-2$ và $2$ không phải $\pm 1$, nên không ma trận nào tương đương với $I$.
:::

::: answer chk:snf-submodules
1. Các phần tử cuối của các vectơ của $N$ tạo thành toàn bộ $\mathbb{Z}$, vì $(-3, 0, 1) \in N$. Các vectơ của $N$ có phần tử cuối bằng $0$ là các $(a, b, 0)$ với $a + 2b = 0$, và các phần tử thứ hai của chúng tạo thành $\mathbb{Z}$, với $(-2, 1, 0)$. Các vectơ có hai phần tử cuối bằng $0$ chỉ có $0$. Vậy $(-2, 1, 0)$ và $(-3, 0, 1)$ tạo thành một cơ sở, và hạng là $2$.
2. Có. Iđêan đó là $(x - 1)$, vì $x - 1$ chia hết $x^2 - 1$. Một iđêan chính khác không $(a)$ của một miền là tự do với cơ sở $a$, vì $ra = 0$ buộc $r = 0$.
3. Môđun con $2\mathbb{Z} \oplus \mathbb{Z}$ có hạng $2$ và chỉ số $2$. Môđun con $\mathbb{Z}(1, 1)$ có hạng $1$.
:::

::: answer chk:snf-smith
1. Ở đây $g = 2 = 1 \cdot 10 + (-2) \cdot 4$, nên $s = 1$, $t = -2$, và $U = \begin{pmatrix} 1 & -2 \\ -2 & 5 \end{pmatrix}$. Khi đó $\det U = 5 - 4 = 1$, và $U(10, 4) = (10 - 8, -20 + 20) = (2, 0)$.
2. Phần tử ở góc $2$ chia hết phần còn lại của hàng đầu và cột đầu, đều là $0$, nhưng không chia hết phần tử $3$. Bước 4 của chứng minh cộng hàng $2$ vào hàng $1$, ta được $\begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$. Một bước Bézout trên các cột đưa ước chung lớn nhất $1$ vào góc. Kết quả là $\operatorname{diag}(1, 6)$, vì định thức vẫn là $6$, sai khác dấu.
3. Các phần tử có ước chung lớn nhất $\Delta_1 = 1$. Các định thức con cỡ $2 \times 2$ là $60$, $90$ và $60$, có ước chung lớn nhất $\Delta_2 = 30$. Vậy dạng là $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 30 & 0 \end{pmatrix}$.
4. Định thức của $xI - A$ là đa thức đặc trưng $\chi_A$, đơn khởi bậc $n$ nên khác $0$. Tích các phần tử trên đường chéo của dạng chuẩn Smith là $\det(P(xI - A)Q)$, bằng $\chi_A$ nhân một phần tử khả nghịch. Vậy không phần tử nào trên đường chéo bằng $0$.
:::

::: answer chk:snf-stacked
1. Các vectơ $(2, 3)$ và $(1, 1)$ tạo thành một cơ sở của $\mathbb{Z}^2$, vì $\det \begin{pmatrix} 2 & 1 \\ 3 & 1 \end{pmatrix} = -1$. Các vectơ $e_1 = (2, 3)$ và $6e_2 = (6, 6)$ nằm trong $N$. Ngược lại $(2, 0) = -2e_1 + 6e_2$ và $(0, 3) = 3e_1 - 6e_2$. Vậy $e_1$ và $6e_2$ sinh ra $N$, và chúng độc lập, nên chúng tạo thành một cơ sở của $N$.
2. Mọi cơ sở $e_1, e_2$ của $\mathbb{Z}^2$ đều dùng được với $d_1 = d_2 = 2$: các vectơ $2e_1$ và $2e_2$ tạo thành một cơ sở của $2\mathbb{Z}^2$, vì một vectơ nằm trong $2\mathbb{Z}^2$ khi và chỉ khi cả hai tọa độ của nó trong cơ sở $e_1, e_2$ đều chẵn.
3. Theo @cor:snf-quotient-of-stacked với $r = n$, $\mathbb{Z}^n / N \cong \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_n$, có $|d_1 \cdots d_n|$ phần tử.
:::

::: answer chk:snf-invariant
1. Các lũy thừa nguyên tố là $2, 3$ từ $6$, rồi $2, 5$ từ $10$, và $3, 5$ từ $15$. Mỗi số nguyên tố xuất hiện hai lần với số mũ $1$, nên các nhân tử bất biến là $30, 30$.
2. Ma trận đã ở dạng chuẩn Smith, vì $x$ chia hết $x(x - 1)$. Các nhân tử bất biến là $x$ và $x(x - 1)$, và $\operatorname{Ann}(M) = (x(x - 1))$ theo @prop:snf-annihilator.
3. Các nhân tử bất biến là $2, 12$, nên linh hóa tử là $12\mathbb{Z}$. Phần tử $(1, 1)$ có cấp $\operatorname{lcm}(4, 6) = 12$, nên linh hóa tử của nó cũng là $12\mathbb{Z}$.
:::

::: answer chk:snf-elementary
1. Ở đây $12 = 4 \cdot 3$ và $18 = 2 \cdot 9$, nên các ước sơ cấp là $2, 4, 3, 9$. Các nhân tử bất biến là $2 \cdot 3 = 6$ và $4 \cdot 9 = 36$.
2. Nhân tử bất biến lớn nhất lấy lũy thừa lớn nhất của mỗi số nguyên tố: $8 \cdot 9 = 72$. Rồi $4 \cdot 3 = 12$, rồi $2$. Vậy các nhân tử là $2, 12, 72$, và cấp là $2 \cdot 12 \cdot 72 = 1728 = 2 \cdot 4 \cdot 8 \cdot 3 \cdot 9$.
3. $x^3 - x = x(x - 1)(x + 1)$ với ba nhân tử nguyên tố cùng nhau, nên các ước sơ cấp là $x$, $x - 1$ và $x + 1$.
:::

::: answer chk:snf-uniqueness
1. Có. Cả hai đều có các ước sơ cấp $2, 3, 4$.
2. Các lũy thừa của $2$ là $8$ và $2$, là các hàng $3$ và $1$ ô. Vậy $c_1(2) = 2$, $c_2(2) = 1$, $c_3(2) = 1$ và $c_1(3) = 1$.
3. $T/3T$ là $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ với nhóm thứ nhất và $\mathbb{Z}/3$ với nhóm thứ hai. Các số chiều $2$ và $1$ trên $\mathbb{F}_3$ khác nhau, nên hai nhóm không đẳng cấu.
:::

::: answer chk:snf-corollaries
1. $\mathbb{Z}/10 \oplus \mathbb{Z}/21$ là cyclic, vì $\gcd(10, 21) = 1$. $\mathbb{Z}/10 \oplus \mathbb{Z}/15$ thì không, vì $\gcd(10, 15) = 5$. $\mathbb{Z} \oplus \mathbb{Z}/2$ thì không, vì $s + t = 2$.
2. Phần xoắn có các ước sơ cấp $2, 4, 3, 9$ và các nhân tử bất biến $6, 36$. Cùng với phần tự do, cần $s + t = 1 + 2 = 3$ phần tử sinh.
3. $F = \mathbb{Z}(1, 0)$ và $F = \mathbb{Z}(1, 1)$. Mỗi môđun tự do hạng $1$, chỉ giao $0 \oplus \mathbb{Z}/2$ tại $0$, và cùng với nó sinh ra $M$.
:::

::: answer chk:snf-abelian
1. $72 = 2^3 \cdot 3^2$. Có $3$ cách chọn phần cấp $8$ và $2$ cách cho phần cấp $9$, nên có $6$ nhóm.
2. $\sigma(6) = 1 + 2 + 3 + 6 = 12$. Mọi thương đều cyclic, vì $6$ không có nhân tử chính phương.
3. Có, với $a = 2$, $b = 2$ và $d = 4$, vì $0 \leq 2 < 4$. Ở đây $\gcd(2, 2, 4) = 2$, nên $d_1 = 2$ và $d_2 = 8/2 = 4$. Thương là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

## Lời giải

::: solution exr:snf-two-by-two
1. $\Delta_1 = 3$ và $\det = 36 - 54 = -18$, nên dạng là $\operatorname{diag}(3, 6)$, và nhóm là $\mathbb{Z}/3 \oplus \mathbb{Z}/6$.
2. $\Delta_1 = 2$ và $\det = 56 - 60 = -4$, nên dạng là $\operatorname{diag}(2, 2)$, và nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
3. $\Delta_1 = 1$ và $\det = 35$, nên dạng là $\operatorname{diag}(1, 35)$, và nhóm là $\mathbb{Z}/35$. Đây là định lý phần dư Trung Hoa: $\mathbb{Z}/5 \oplus \mathbb{Z}/7 \cong \mathbb{Z}/35$.
:::

::: solution exr:snf-z4-z6-z9
1. Các lũy thừa nguyên tố là $4$, rồi $2$ và $3$, rồi $9$. Vậy các ước sơ cấp là $2, 4, 3, 9$, và các nhân tử bất biến là $2 \cdot 3 = 6$ và $4 \cdot 9 = 36$.
2. $\mathbb{Z}/12 \oplus \mathbb{Z}/18$ có các ước sơ cấp $4, 3, 2, 9$, cùng một danh sách. Vậy hai nhóm đẳng cấu theo @thm:snf-uniqueness.
:::

::: solution exr:snf-order-60
$60 = 2^2 \cdot 3 \cdot 5$. Phần cấp $4$ là $\mathbb{Z}/4$ hoặc $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. Vậy có hai nhóm: $\mathbb{Z}/60$, với các ước sơ cấp $4, 3, 5$, và $\mathbb{Z}/2 \oplus \mathbb{Z}/30$, với các ước sơ cấp $2, 2, 3, 5$.
:::

::: solution exr:snf-cyclic-sums
1. $\mathbb{Z}/6 \oplus \mathbb{Z}/35 \cong \mathbb{Z}/210$ là cyclic, vì $\gcd(6, 35) = 1$. $\mathbb{Z}/6 \oplus \mathbb{Z}/9 \cong \mathbb{Z}/3 \oplus \mathbb{Z}/18$ thì không, vì $\gcd(6, 9) = 3$.
2. Cyclic. Các đa thức $x^2 + 1$ và $x - 1$ nguyên tố cùng nhau, nên tổng là $\mathbb{Q}[x]/((x^2 + 1)(x - 1))$ theo @prop:snf-crt-split.
3. Không cyclic. Các nhân tử bất biến là $x - 1, x - 1$, nên $t = 2$, và áp dụng @cor:snf-cyclic-test.
:::

::: solution exr:snf-order-360
$360 = 2^3 \cdot 3^2 \cdot 5$. Phần cấp $8$ có các ước sơ cấp $8$, hoặc $2, 4$, hoặc $2, 2, 2$. Phần cấp $9$ có $9$, hoặc $3, 3$. Điều này cho $6$ nhóm, với các nhân tử bất biến
$$ 360; \quad 3, 120; \quad 2, 180; \quad 6, 60; \quad 2, 2, 90; \quad 2, 6, 30 . $$
Chỉ nhóm đầu tiên là cyclic.
:::

::: solution exr:snf-qx-two
1. $xI - A = \begin{pmatrix} x - 1 & -1 \\ 0 & x - 1 \end{pmatrix}$ có phần tử $-1$, nên $\Delta_1 = 1$, và $\det = (x - 1)^2$. Dạng là $\operatorname{diag}(1, (x - 1)^2)$, và $V_A \cong \mathbb{Q}[x]/((x - 1)^2)$ là cyclic.
2. $xI - A = \begin{pmatrix} x & 1 \\ -1 & x \end{pmatrix}$ có $\Delta_1 = 1$ và $\det = x^2 + 1$. Dạng là $\operatorname{diag}(1, x^2 + 1)$, và $V_A \cong \mathbb{Q}[x]/(x^2 + 1)$.
3. $xI - A = \operatorname{diag}(x - 2, x - 3)$. Các phần tử có ước chung lớn nhất $1$, và $\det = (x - 2)(x - 3)$. Dạng là $\operatorname{diag}(1, (x - 2)(x - 3))$, và $V_A \cong \mathbb{Q}[x]/((x - 2)(x - 3)) \cong \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 3)$. Ma trận là đường chéo, nhưng môđun là cyclic.
:::

::: solution exr:snf-stacked-basis
Ma trận với các cột $(3, 1)$ và $(1, 3)$ có $\Delta_1 = 1$ và $\det = 8$, nên $d_1 = 1$ và $d_2 = 8$. Lấy $e_1 = (1, 3)$ và $e_2 = (0, 1)$. Chúng tạo thành một cơ sở của $\mathbb{Z}^2$, vì $\det \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix} = 1$. Các vectơ $e_1 = (1, 3)$ và $8e_2 = (0, 8)$ nằm trong $N$, vì $(0, 8) = 3 \cdot (1, 3) - (3, 1)$. Ngược lại $(1, 3) = e_1$ và $(3, 1) = 3e_1 - 8e_2$. Vậy $e_1$ và $8e_2$ tạo thành một cơ sở của $N$, và $\mathbb{Z}^2 / N \cong \mathbb{Z}/8$ theo @cor:snf-quotient-of-stacked.
:::

::: solution exr:snf-z3-quotient
Các phần tử có ước chung lớn nhất $\Delta_1 = 2$. Chạy @alg:snf-smith cho $D = \operatorname{diag}(2, 6, 12)$. Vậy $\mathbb{Z}^3 / N \cong \mathbb{Z}/2 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/12$, với các ước sơ cấp $2, 2, 4, 3, 3$. Cấp là $2 \cdot 6 \cdot 12 = 144$, và khai triển theo hàng đầu cho $\det A = 2(-96 + 48) - 4(96 - 120) + 4(24 - 60) = -144$.
:::

::: solution exr:snf-index-p
1. Nhóm $\mathbb{Z}^n / N$ có cấp $p$, nên theo định lý Lagrange, $p$ triệt tiêu mọi phần tử của nó. Vậy $pv \in N$ với mọi $v$, và $p\mathbb{Z}^n \subseteq N$. Một nhóm có cấp nguyên tố là cyclic, nên $\mathbb{Z}^n / N \cong \mathbb{Z}/p$.
2. Theo phần 1 và định lý tương ứng, các nhóm con có chỉ số $p$ tương ứng với các nhóm con có chỉ số $p$ của $\mathbb{Z}^n / p\mathbb{Z}^n = \mathbb{F}_p^n$. Một nhóm con của $\mathbb{F}_p^n$ đóng với phép nhân với các vô hướng $0, 1, \dots, p - 1$, nên nó là một không gian con, và chỉ số $p$ nghĩa là số chiều $n - 1$. Một không gian con như vậy là hạt nhân của một dạng tuyến tính khác không, và hai dạng có cùng hạt nhân khi và chỉ khi dạng này là một bội khác không của dạng kia. Có $p^n - 1$ dạng khác không và $p - 1$ vô hướng khác không, nên có $(p^n - 1)/(p - 1)$ không gian con.
3. Với $n = 2$, số đếm là $p + 1 = \sigma(p)$.
:::

::: solution exr:snf-not-pid
Giả sử $P \begin{pmatrix} 2 & x \end{pmatrix} Q = \begin{pmatrix} d & 0 \end{pmatrix}$ với $P$ là một phần tử khả nghịch của $R$ và $Q$ khả nghịch. Phần tử $d$ là một tổ hợp của $2$ và $x$, nên $d \in (2, x)$. Ngoài ra $\begin{pmatrix} 2 & x \end{pmatrix} = P^{-1} \begin{pmatrix} d & 0 \end{pmatrix} Q^{-1}$, nên $2$ và $x$ là bội của $d$. Vậy $(2, x) = (d)$. Nhưng $d \mid 2$ buộc $d$ là hằng số, $\pm 1$ hoặc $\pm 2$, và khi đó $d \mid x$ buộc $d = \pm 1$. Khi đó $1 \in (2, x)$. Điều này sai: mọi phần tử $2f + xg$ có hệ số tự do chẵn.
:::

::: solution exr:snf-subgroups-q
1. Cho $a_1/b_1, \dots, a_k/b_k$ sinh ra $H \subseteq \mathbb{Q}$, và đặt $b = b_1 \cdots b_k$. Khi đó $H \subseteq \frac{1}{b}\mathbb{Z}$, và $q \mapsto bq$ là một đẳng cấu $\frac{1}{b}\mathbb{Z} \to \mathbb{Z}$. Một nhóm con của $\mathbb{Z}$ là cyclic, nên $H$ là cyclic.
2. Nếu $\mathbb{Q}$ hữu hạn sinh, thì theo phần 1 nó là cyclic, $\mathbb{Q} = \mathbb{Z}q$ với $q \neq 0$. Nhưng $q/2$ không phải là một bội nguyên của $q$.
3. Nếu $nq = 0$ với $n \neq 0$, thì $q = 0$. Vậy $\mathbb{Q}$ không có xoắn. Giả thiết không thỏa là $\mathbb{Q}$ hữu hạn sinh.
:::

::: solution exr:snf-unimodular-row
Đặt $a = \begin{pmatrix} a_1 & \dots & a_n \end{pmatrix}$. Theo @thm:snf-smith, có một phần tử khả nghịch $u$ và một ma trận khả nghịch $Q$ với $uaQ = \begin{pmatrix} d & 0 & \dots & 0 \end{pmatrix}$. Theo @prop:snf-minors, $d \sim \Delta_1 = 1$, nên $d$ khả nghịch. Vậy $a = w \cdot (\text{hàng } 1 \text{ của } Q^{-1})$ với phần tử khả nghịch $w = u^{-1}d$. Nhân hàng đầu của $Q^{-1}$ với $w$. Kết quả có hàng đầu là $a$ và định thức $w \det Q^{-1}$, là một phần tử khả nghịch.

Với $(6, 10, 15)$, ma trận
$$ \begin{pmatrix} 6 & 10 & 15 \\ 1 & 1 & 1 \\ 0 & 1 & 2 \end{pmatrix} $$
dùng được: khai triển theo hàng thứ ba cho $\det = -(6 - 15) + 2(6 - 10) = 9 - 8 = 1$.
:::

::: solution exr:snf-hom-count
1. Một đồng cấu từ một tổng trực tiếp được cho bởi các thu hẹp của nó lên các hạng tử, và các thu hẹp này có thể là bất kỳ đồng cấu nào. Một đồng cấu vào một tổng trực tiếp được cho bởi các tọa độ của nó, và các tọa độ này có thể là bất kỳ đồng cấu nào. Vậy $\operatorname{Hom}(G, H)$ song ánh với các họ ánh xạ $\mathbb{Z}/m_i \to \mathbb{Z}/n_j$. Theo @prop:modh-hom-cyclic, mỗi loại có $\gcd(m_i, n_j)$ ánh xạ.
2. $\gcd(4, 6) \gcd(4, 8) \gcd(6, 6) \gcd(6, 8) = 2 \cdot 4 \cdot 6 \cdot 2 = 96$.
3. Viết $G$ theo các ước sơ cấp của nó. Với $q = p^k$, chỉ các hạng tử có cấp là lũy thừa của $p$ mới cho nhân tử khác $1$. Một hạng tử $\mathbb{Z}/p^e$ cho $p^{\min(k, e)}$. Vậy $|\operatorname{Hom}(\mathbb{Z}/p^k, G)| = p^{c_1 + \dots + c_k}$, trong đó $c_j = c_j(p)$ là số ô trong cột $j$ của @fig:snf-young. Các số đếm với $k = 1, 2, \dots$ cho mọi $c_k(p)$, và chúng cho các ước sơ cấp, như trong chứng minh của @thm:snf-uniqueness. Vậy $G \cong G'$.
:::

::: solution exr:snf-sublattice-count
1. Nếu $\mathbb{Z}^2 / N \cong \mathbb{Z}/n$, thì ánh xạ thương theo sau bởi đẳng cấu là toàn cấu có hạt nhân $N$. Ngược lại, một toàn cấu $f$ có hạt nhân $N$ cho $\mathbb{Z}^2 / N \cong \mathbb{Z}/n$. Nếu $f$ và $g$ là các toàn cấu có cùng hạt nhân $N$, chúng cảm sinh các đẳng cấu $\bar f, \bar g: \mathbb{Z}^2/N \to \mathbb{Z}/n$, và $g = \alpha \circ f$ với tự đẳng cấu $\alpha = \bar g \circ \bar f^{-1}$. Vì $f$ là toàn cấu, các $\alpha$ khác nhau cho các $\alpha \circ f$ khác nhau.
2. Một đồng cấu $f$ được cho bởi $(f(e_1), f(e_2)) = (x, y) \in (\mathbb{Z}/n)^2$, và nó là toàn cấu khi $x$ và $y$ sinh ra $\mathbb{Z}/n$, tức là khi $\gcd(x, y, n) = 1$. Theo định lý phần dư Trung Hoa, số đếm có tính nhân theo $n$. Với $n = p^k$, các cặp không được đồng thời là bội của $p$, điều này còn lại $p^{2k} - p^{2k - 2} = p^{2k}(1 - 1/p^2)$ cặp.
3. $\mathbb{Z}/n$ có $\varphi(n) = n \prod_{p \mid n} (1 - 1/p)$ tự đẳng cấu, mỗi phần tử khả nghịch cho một tự đẳng cấu. Mỗi nhóm con là hạt nhân của đúng $\varphi(n)$ toàn cấu, nên số đếm là $n^2 \prod (1 - 1/p^2) / (n \prod (1 - 1/p)) = n \prod_{p \mid n} (1 + 1/p)$. Với $n = 4$, số này là $4 \cdot 3/2 = 6$, chính là sáu nhóm con của @ex:snf-index-four có thương $\mathbb{Z}/4$.
:::

::: solution exr:snf-smith1861
Smith làm việc với định thức của các ma trận con vuông mỗi cấp, và với các ước chung lớn nhất của chúng. Các bất biến của ma trận theo ông là thương của các ước chung lớn nhất đó, chính là $d_k = \Delta_k / \Delta_{k-1}$ của @prop:snf-minors. Ông chỉ ra rằng một phép đổi unimodular ở mỗi phía đưa ma trận về một dạng đường chéo với các bất biến này. Chứng minh của @thm:snf-smith trong chương này dùng bước Bézout và độ dài $\ell(a)$, nên nó đúng trên mọi miền iđêan chính. Trên $\mathbb{Z}$, hai lập luận có chung một sự kiện: các ước chung lớn nhất của các định thức con không đổi qua các phép đổi hàng và cột khả nghịch.
:::

::: solution exr:snf-frobenius1879
Frobenius gọi các thương $d_k = \Delta_k / \Delta_{k-1}$ là các ước sơ cấp (Elementartheiler) của ma trận. Trong chương này chúng là các nhân tử bất biến, còn các ước sơ cấp là các phần lũy thừa nguyên tố của chúng, như trong công trình của Weierstrass về ma trận đa thức. Frobenius chỉ ra rằng các $\Delta_k$ không đổi qua các phép đổi hàng và cột khả nghịch, nên các ma trận tương đương có cùng các nhân tử bất biến, và rằng dạng đường chéo cho chiều ngược lại. Chứng minh của @thm:snf-uniqueness thay vào đó gắn các bất biến với môđun $R^n / \operatorname{im} A$, cách này cũng bao quát các biểu diễn có cỡ khác nhau.
:::

::: solution exr:snf-kaplansky1949
1. Trên một miền iđêan chính, @thm:snf-smith đưa mọi ma trận về dạng chuẩn Smith, là ma trận đường chéo với $d_1 \mid d_2 \mid \dots$. Vậy một miền iđêan chính là một vành ước sơ cấp.
2. Cho $a, b \in R$. Ma trận $\begin{pmatrix} a & b \end{pmatrix}$ tương đương với $\begin{pmatrix} d & 0 \end{pmatrix}$. Như trong lời giải của @exr:snf-not-pid, $d$ là một tổ hợp của $a$ và $b$, và $a$ và $b$ là bội của $d$. Vậy $(a, b) = (d)$ là iđêan chính.
:::

::: solution exr:snf-compute
1. Dạng chuẩn Smith của ma trận ước chung lớn nhất cỡ $6 \times 6$ là $\operatorname{diag}(1, 1, 2, 2, 2, 4)$. Tích là $32 = 1 \cdot 1 \cdot 2 \cdot 2 \cdot 4 \cdot 2$, tích của $\varphi(1), \dots, \varphi(6)$.
2. Với cỡ $8 \times 8$, dạng là $\operatorname{diag}(1, 1, 2, 2, 2, 2, 4, 12)$, với tích $768 = \varphi(1) \cdots \varphi(8)$. Các nhân tử bất biến đầu giữ nguyên, và các nhân tử cuối thay đổi.
3. Trong một lần chạy với $20000$ ma trận ngẫu nhiên, $19600$ ma trận có $\det A \neq 0$, và $17911$ ma trận trong số đó, khoảng $0.914$, cho thương cyclic. Theo @prop:snf-minors, thương là cyclic khi và chỉ khi bốn phần tử có ước chung lớn nhất $1$. Ước lượng thấp hơn $0.924$ một chút, vì các phần tử nhỏ. Với các phần tử từ $-1000$ đến $1000$, cùng cách đếm cho khoảng $0.925$.
:::
