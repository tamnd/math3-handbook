---
title: Lời giải
source: content/A6-modules/11-artin-wedderburn/solutions.md
source_hash: "64897a34"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:artw-matrix-rings
1. Sáu. Theo @prop:artw-left-ideals, chúng tương ứng với các không gian con của $\mathbb{F}_3^2$: $0$, toàn bộ không gian và $(9 - 1)/2 = 4$ đường thẳng.
2. Các ma trận mà mọi hàng đều có phần tử thứ ba bằng $0$, tức là có cột thứ ba bằng $0$.
3. $\mathbb{Z}/6$ không đơn, vì $(2)$ là một iđêan thực sự khác $0$. $\mathbb{Z}/7$ là một trường, nên nó đơn.
:::

::: answer chk:artw-simple-rings
1. Theo @prop:artw-matrix-ideals, nó là $M_2(n\mathbb{Z})$ với $n$ là ước chung lớn nhất của các phần tử, nên nó là $M_2(3\mathbb{Z})$.
2. $M_3(\mathbb{H})$ đơn theo @thm:artw-matrix-simple. $M_2(\mathbb{Z}/4)$ thì không, vì $M_2(2\mathbb{Z}/4)$ là một iđêan thực sự khác $0$.
3. Nó dùng $m f_m \neq 0$ trong $PX - XP$, và việc đạo hàm của $f$ lấy $\deg f$ lần là một hằng số khác không. Trong đặc số $p$ cả hai đều sai: $\partial^p X - X \partial^p = p \partial^{p-1} = 0$, và $(x^p)' = 0$.
:::

::: answer chk:artw-wedderburn
1. $n = 3$ và $D \cong \mathbb{H}$. Iđêan trái tối tiểu là cột thứ nhất $\mathbb{H}^3$, và $E \cong \mathbb{H}^{\mathrm{op}}$, nên $E^{\mathrm{op}} \cong \mathbb{H}$.
2. $R \cong M_n(D)$, và môđun đơn $D^n$ có số chiều $n \dim_k D = 6$. Khi đó $36 = n^2 \dim_k D = 6n$, nên $n = 6$ và $D = k$.
3. $E = \operatorname{End}_R(R) \cong R^{\mathrm{op}}$, và $M_2(\mathbb{Q})^{\mathrm{op}} \cong M_2(\mathbb{Q})$ qua phép chuyển vị.
:::

::: answer chk:artw-artin-wedderburn
1. Ba: $\mathbb{C}$ có số chiều $1$, và hai môđun cột $\mathbb{C}^3$ của hai nhân tử $M_3(\mathbb{C})$. Hai bản sao của $\mathbb{C}^3$ không đẳng cấu, vì chúng bị linh hóa bởi các nhân tử khác nhau.
2. Theo @cor:artw-closed, $5 = \sum n_i^2$, nên $5 = 1 + 1 + 1 + 1 + 1$ hoặc $5 = 4 + 1$. Đại số đó là $\mathbb{C}^5$ hoặc $\mathbb{C} \times M_2(\mathbb{C})$.
3. Các vành có $r = 1$ trong @thm:artw-artin-wedderburn, tức là các vành $M_n(D)$, các vành Artin đơn.
:::

::: answer chk:artw-nilpotent
1. $(6) = \{0, 6\}$, vì $6^2 = 36 \equiv 0$. $\mathbb{Z}/30 \cong \mathbb{F}_2 \times \mathbb{F}_3 \times \mathbb{F}_5$ là nửa đơn.
2. Với $x \in L$, $xa = 3x$, vì $x E_{12} = 0$ và $x E_{22} = x$. Vậy $La = 3L = L$. Khi đó $e = a/3 = \begin{bmatrix} 0 & 1/3 \\ 0 & 1 \end{bmatrix}$ nằm trong $L$ và $ea = 3e = a$.
3. Không, vì nó không Artin: $(x) \supsetneq (x^2) \supsetneq \dots$. Nó là một miền nguyên, nên nó không có iđêan lũy linh nào khác $0$.
:::

::: answer chk:artw-group-algebras
1. $x^8 - 1 = \Phi_1 \Phi_2 \Phi_4 \Phi_8$, nên $\mathbb{Q}[C_8] \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i) \times \mathbb{Q}(\zeta_8)$. Trên $\mathbb{R}$ các nghiệm thực $\pm 1$ cho $\mathbb{R}^2$, và $6$ nghiệm còn lại tạo thành $3$ cặp liên hợp, nên $\mathbb{R}[C_8] \cong \mathbb{R}^2 \times \mathbb{C}^3$.
2. Số lớp liên hợp bằng số nhân tử, $4$. $G$ không abel, vì $\mathbb{C}[G]$ không giao hoán.
3. Một lớp là $\{1\}$, nên $\mathbb{C}[G]$ có một nhân tử $\mathbb{C}$. Hai lớp sẽ cho $12 = 1 + n^2$, và $11$ không là số chính phương.
:::

::: answer chk:artw-commutative
1. Trên $\mathbb{Q}$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$ cho $\mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i)$. Trên $\mathbb{C}$ nó tách thành bốn nhân tử tuyến tính, và điều này cho $\mathbb{C}^4$.
2. $x^2 + 1$ bất khả quy trên $\mathbb{F}_3$, vì $-1$ không là số chính phương modulo $3$, nên vành này là trường $\mathbb{F}_9$. Trên $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, nên $x + 1$ là một phần tử lũy linh khác không và vành này không nửa đơn.
3. Khi và chỉ khi $n$ không có nhân tử bình phương. Khi đó $\mathbb{Z}/n$ là một tích các trường $\mathbb{F}_p$. Nếu $p^2 \mid n$, thì $n/p$ là một phần tử lũy linh khác không.
:::

## Bài tập

::: solution exr:artw-q-m2q
1. Các môđun đơn là $\mathbb{Q}$, trên đó $M_2(\mathbb{Q})$ tác động như $0$, và $\mathbb{Q}^2$, trên đó $\mathbb{Q}$ tác động như $0$. Cả hai đều có vành tự đồng cấu $\mathbb{Q}$.
2. ${}_R R = \mathbb{Q} \oplus C_1 \oplus C_2$ với $C_j$ là các cột của $M_2(\mathbb{Q})$, mỗi cột đẳng cấu với $\mathbb{Q}^2$. Số chiều cho $1 + 2 + 2 = 5$.
:::

::: solution exr:artw-m3h
$\dim_{\mathbb{R}} R = 9 \cdot 4 = 36$. Môđun đơn là $S = \mathbb{H}^3$, các cột, với $\dim_{\mathbb{R}} S = 12$. Theo @thm:artw-matrix-simple, $\operatorname{End}_R(S) \cong \mathbb{H}^{\mathrm{op}}$, và $q \mapsto \bar q$ cho $\mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$. Có $36 / 12 = 3$ bản sao, mỗi bản sao ứng với một cột.
:::

::: solution exr:artw-c-c4
$\mathbb{C}[C_4] \cong \mathbb{C}[x]/(x^4 - 1)$, và $x^4 - 1 = (x - 1)(x + 1)(x - i)(x + i)$ có các nghiệm phân biệt, nên @thm:artw-commutative cho $\mathbb{C}^4$. Lũy đẳng là $e = \frac{1}{4}(1 - ix - x^2 + ix^3)$. Khi đó $xe = \frac{1}{4}(i + x - ix^2 - x^3) = ie$, nên $x^k e = i^k e$. Do đó $e \cdot e = \frac{1}{4}(1 - i \cdot i - i^2 + i \cdot i^3) e = \frac{1}{4}(1 + 1 + 1 + 1) e = e$.
:::

::: solution exr:artw-which-simple
$M_3(\mathbb{F}_5)$ và $\mathbb{H}$ là đơn và nửa đơn (@thm:artw-matrix-simple). $\mathbb{Z}/7 \times \mathbb{Z}/7$ là nửa đơn, và không đơn vì có iđêan $\mathbb{Z}/7 \times 0$. $T_2(\mathbb{Q})$ không đơn cũng không nửa đơn, vì $\mathbb{Q} E_{12}$ là một iđêan hai phía lũy linh (@thm:artw-no-nilpotent). $A_1(\mathbb{Q})$ đơn và không nửa đơn, vì nó không Artin (@prop:artw-weyl-simple). $\mathbb{Z}$ không đơn cũng không nửa đơn.
:::

::: solution exr:artw-m2z-ideals
1. Ước chung lớn nhất của $4, 6, 10$ là $2$, nên @prop:artw-matrix-ideals cho $M_2(2\mathbb{Z})$.
2. Các hàng của $BA$ là các tổ hợp nguyên của các hàng của $A$, nên $L$ là một iđêan trái. Với $A = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix} \in L$, $A E_{21} = \begin{bmatrix} 2 & 0 \\ 0 & 0 \end{bmatrix}$ có hàng $(2, 0) \notin \mathbb{Z}(1, 2)$.
3. Phép rút gọn modulo $n$ từng phần tử là một đồng cấu vành toàn ánh $M_2(\mathbb{Z}) \to M_2(\mathbb{Z}/n)$, với hạt nhân $M_2(n\mathbb{Z})$. Các iđêan của vành đích là $M_2(m\mathbb{Z})/M_2(n\mathbb{Z})$ với $m \mid n$, nên vành đó đơn khi và chỉ khi $n$ nguyên tố.
:::

::: solution exr:artw-r-c3
$\mathbb{R}[C_3] \cong \mathbb{R}[x]/(x^3 - 1)$, và $x^3 - 1 = (x - 1)(x^2 + x + 1)$ với nhân tử thứ hai bất khả quy trên $\mathbb{R}$. Vậy @thm:artw-commutative cho $\mathbb{R} \times \mathbb{C}$. Với $e = \frac{1}{3}(1 + x + x^2)$, $xe = e$ và $e^2 = \frac{1}{3}(1 + x + x^2) e = e$. Lũy đẳng còn lại là $1 - e = \frac{1}{3}(2 - x - x^2)$. Trên $\mathbb{C}$ ba nghiệm phân biệt, nên $\mathbb{C}[C_3] \cong \mathbb{C}^3$, và $\mathbb{Q}[C_3] \cong \mathbb{Q} \times \mathbb{Q}(\zeta_3)$.
:::

::: solution exr:artw-d4-q8
1. $r^2$ thuộc tâm, nên $e_\pm = \frac{1}{2}(1 \pm r^2)$ là các lũy đẳng tâm. Trong $\mathbb{R}[D_4] e_+$, $r^2 = 1$, và vành này là $\mathbb{R}[C_2 \times C_2] \cong \mathbb{R}^4$. Các ma trận $\rho(r)$ và $\rho(s)$ thỏa mãn $\rho(r)^4 = \rho(s)^2 = I$ và $\rho(s)\rho(r)\rho(s)^{-1} = \rho(r)^{-1}$, và $\rho(r)^2 = -I$. Vậy $\rho$ xác định trên $\mathbb{R}[D_4] e_-$. Vì $e_- r^2 = -e_-$, vành này được sinh tuyến tính bởi $e_-$, $e_- r$, $e_- s$, $e_- rs$, nên số chiều của nó không quá $4$. Ảnh của nó chứa $I$, $\rho(r)$, $\rho(s)$ và $\rho(rs) = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, một cơ sở của $M_2(\mathbb{R})$. Vậy $\mathbb{R}[D_4] e_- \cong M_2(\mathbb{R})$.
2. Như trong chứng minh của @thm:artw-sum-of-squares, các tổng lớp tạo thành một cơ sở của tâm. Các lớp là $\{1\}$, $\{r^2\}$, $\{r, r^3\}$, $\{s, sr^2\}$ và $\{sr, sr^3\}$, nên cơ sở là $1$, $r^2$, $r + r^3$, $s + sr^2$, $sr + sr^3$. Tâm của $\mathbb{R}^4 \times M_2(\mathbb{R})$ là $\mathbb{R}^4 \times \mathbb{R} I$, cũng có số chiều $5$.
:::

::: solution exr:artw-center-mnd
Cho $A$ thuộc tâm. Từ $A E_{ij} = E_{ij} A$ với mọi $i, j$, các phần tử của $A$ ngoài đường chéo bằng $0$ và các phần tử trên đường chéo bằng nhau, nên $A = cI$. Từ $A (dI) = (dI) A$, $c$ giao hoán với mỗi $d \in D$. Ngược lại, một $cI$ như vậy thuộc tâm. Với các trường, một đẳng cấu $M_n(D) \cong M_m(D')$ biến tâm $D$ lên tâm $D'$, nên $D \cong D'$. So sánh số chiều trên tâm cho $n^2 = m^2$.
:::

::: solution exr:artw-q-c3c3
Theo @alg:artw-blocks, $C_3 \times C_3$ có $8$ phần tử cấp $3$, nên $a_3 = 8/2 = 4$. $C_9$ có $2$ phần tử cấp $3$ và $6$ phần tử cấp $9$, nên $a_3 = 1$ và $a_9 = 6/6 = 1$. Vành thứ nhất có $5$ nhân tử đơn và vành thứ hai có $3$, nên chúng khác nhau theo tính duy nhất trong @thm:artw-artin-wedderburn. Trên $\mathbb{C}$ cả hai nhóm đều abel cấp $9$, nên cả hai đại số đều là $\mathbb{C}^9$.
:::

::: solution exr:artw-brauer-fails
1. Với $A \in R$, $A E_{11} = a_{11} E_{11}$ và $A E_{13} = a_{11} E_{13}$, vì $A$ là tam giác trên. Vậy cả hai đường thẳng đều là iđêan trái, và chúng tối tiểu vì có số chiều $1$.
2. $\mathbb{Q} E_{11} = R E_{11}$ với $E_{11}^2 = E_{11}$, và $R(1 - E_{11})$ là một phần bù. Với $L = \mathbb{Q} E_{13}$, $L^2 = 0$. Theo lập luận ở đầu @sec:artw-nilpotent, một iđêan trái có phần bù có dạng $Re$ với $e^2 = e \in L$, nên $e = e^2 = 0$. Vậy $L$ không có phần bù. Đường thẳng thứ nhất thỏa mãn $L^2 \neq 0$, như @lem:artw-brauer đòi hỏi, và đường thẳng thứ hai cho thấy không thể bỏ điều kiện này.
:::

::: solution exr:artw-weyl-char-p
Bằng quy nạp, $\partial X^m - X^m \partial = m X^{m-1}$. Với $m = p$ biểu thức này bằng $0$, nên $X^p$ giao hoán với $\partial$ và với $X$, và nó thuộc tâm. Trên $k[x]$, $X^p$ là phép nhân với $x^p$, khác $0$, nên $X^p \neq 0$ trong $A$. Trên $k[x]/(x^p)$ các toán tử xác định, vì $\frac{d}{dx}(x^p g) = x^p g'$, và $X^p$ tác động như $0$. Vậy iđêan hai phía $A X^p$ tác động như $0$ ở đó, trong khi $1$ thì không. Do đó $A X^p \neq A$.
:::

::: solution exr:artw-central-idempotents
Cho $I$ là một iđêan hai phía và $e_i$ là phần tử đơn vị của $R_i$. Khi đó $e_i I \subseteq I \cap R_i$, một iđêan hai phía của $R_i$, nên nó là $0$ hoặc $R_i$. Vì $x = \sum e_i x$, $I = \prod_{i \in S} R_i$ với $S = \{i : e_i I \neq 0\}$. Một lũy đẳng tâm $e$ có các thành phần $e e_i$ thuộc tâm và lũy đẳng trong vành đơn $R_i$, nên $R_i e e_i$ là $0$ hoặc $R_i$. Trong trường hợp thứ hai, $e_i = r e e_i$ với một $r$ nào đó, và $e e_i = e_i (e e_i) = r (e e_i)^2 = r e e_i = e_i$, vì $R_i$ có phần tử đơn vị $e_i$. Vậy $e e_i$ là $0$ hoặc $e_i$. Do đó $e = \sum_{i \in S} e_i$, và nó không là tổng của hai lũy đẳng tâm trực giao khác không khi và chỉ khi $|S| = 1$.
:::

::: solution exr:artw-dim8
1. Theo @cor:artw-closed, $8 = \sum n_i^2$ với $n_i \leq 2$. Điều này cho $\mathbb{C}^8$, $\mathbb{C}^4 \times M_2(\mathbb{C})$ và $M_2(\mathbb{C})^2$.
2. Môđun tầm thường cho một nhân tử $\mathbb{C}$ của $\mathbb{C}[G]$, và $M_2(\mathbb{C})^2$ không có nhân tử như vậy. Một nhóm abel $G$ cho một đại số giao hoán $\mathbb{C}[G]$, nên đại số đó là $\mathbb{C}^8$, trường hợp này xảy ra với $C_8$, $C_4 \times C_2$ và $C_2^3$.
:::

::: solution exr:artw-end-infinite
Hạng của $gf$ và của $fg$ không quá hạng của $f$, và hạng của một tổng không quá tổng các hạng, nên $I$ là một iđêan hai phía. Nó chứa phép chiếu lên $\langle v_1 \rangle$, và nó không chứa ánh xạ đồng nhất. Đặt $J_m = \{f : f(W_m) = 0\}$, một iđêan trái vì $(gf)(W_m) = 0$. Ánh xạ linh hóa $W_m$ và là đồng nhất trên các $v_j$ còn lại thuộc $J_m$ nhưng không thuộc $J_{m+1}$. Vậy $J_0 \supsetneq J_1 \supsetneq \dots$ không dừng.
:::

::: solution exr:artw-wedderburn1908
1. Cho $I^a = 0$ và $J^b = 0$. Một tích của $a + b - 1$ phần tử của $I \cup J$ có ít nhất $a$ thừa số trong $I$ hoặc ít nhất $b$ thừa số trong $J$. Vì $I$ và $J$ là các iđêan hai phía, tích đó nằm trong $I^a$ hoặc $J^b$, nên $(I + J)^{a + b - 1} = 0$. Khi đó một iđêan lũy linh $N$ có số chiều lớn nhất chứa mọi iđêan lũy linh.
2. Nếu $(I/N)^m = 0$, thì $I^m \subseteq N$ và $I^{mt} = 0$ với $N^t = 0$, nên $I \subseteq N$. Theo nhận xét sau @thm:artw-no-nilpotent, khi đó $A/N$ không có iđêan trái lũy linh nào khác $0$. Vì $A/N$ hữu hạn chiều, nó là vành Artin, và @thm:artw-no-nilpotent áp dụng được.
3. $N = k E_{12}$ là một iđêan hai phía với $N^2 = 0$. Mỗi phần tử của một iđêan lũy linh là lũy linh, và một ma trận tam giác trên lũy linh có đường chéo bằng $0$, nên nó nằm trong $k E_{12}$. Do đó $N$ là iđêan lũy linh lớn nhất, và $A/N \cong k \times k$, đường chéo.
:::

::: solution exr:artw-artin1927
1. Dây chuyền dừng, nên $Ra^m = Ra^{m+1}$ và $a^m = ra^{m+1}$ với một $r$ nào đó. Khi đó $(1 - ra)a^m = 0$, và $a^m \neq 0$, nên $ra = 1$. Ngoài ra $r \neq 0$ có một nghịch đảo trái $s$, nên $s = s(ra) = a$, và $a$ là một phần tử khả nghịch.
2. Một iđêan trái lũy linh gồm các phần tử lũy linh, nên nó bằng $0$. Theo @thm:artw-no-nilpotent và @thm:artw-artin-wedderburn, $R \cong \prod M_{n_i}(D_i)$. Mỗi $n_i = 1$, vì $E_{12}$ là một phần tử lũy linh khác không trong $M_n(D)$ với $n \geq 2$.
3. $\mathbb{Z}$ không Artin, vì $(2) \supsetneq (4) \supsetneq \dots$.
:::

::: solution exr:artw-compute
1. Chẳng hạn $n = 8$ cho $1, 1, 2, 4$ và $(2, 3)$, $n = 12$ cho $1, 1, 2, 2, 2, 4$ và $(2, 5)$, và $n = 24$ cho $1, 1, 2, 2, 2, 4, 4, 8$ và $(2, 11)$. Ở đây $a$ là $1$ hoặc $2$, số nghiệm thực của $x^n - 1$.
2. Trên $\mathbb{Q}$ có $d(n)$ nhân tử, bằng số các ước, và trên $\mathbb{R}$ có $a + (n - a)/2$ nhân tử. Hai số này chỉ bằng nhau khi $n = 1, 2, 3, 4, 6$, các $n$ có $\varphi(d) \leq 2$ với mỗi $d \mid n$.
3. Các số $a_d$ với $d = 1, 2, 4, 8, 16$ là $(1, 1, 1, 1, 1)$ với $C_{16}$, $(1, 3, 2, 2, 0)$ với $C_8 \times C_2$, $(1, 3, 6, 0, 0)$ với $C_4 \times C_4$, $(1, 7, 4, 0, 0)$ với $C_4 \times C_2^2$ và $(1, 15, 0, 0, 0)$ với $C_2^4$. Chúng đều khác nhau, nên tính duy nhất trong @thm:artw-artin-wedderburn phân biệt các vành này.
:::

::: solution exr:artw-lean
Thể hiện `IsSimpleRing.matrix` cho kết quả trên mỗi vành đơn, và một trường là vành đơn.

```lean
example : IsSimpleRing (Matrix (Fin 2) (Fin 2) ℚ) := inferInstance
```
:::
