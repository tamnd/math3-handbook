---
title: "Không gian xạ ảnh là riêng"
source: content/G13-schemes/07-proj/05-prj-proper.md
source_hash: "cc25b9c0"
translator: agent
reviewed_by: ""
---

## Chứng minh bằng các điểm chuyển động

::: theorem thm:prj-space-proper (Không gian xạ ảnh là riêng) {lean="none: Mathlib không có không gian xạ ảnh trên một lược đồ"}
Cho $S$ là một lược đồ và $n \ge 0$. Cấu xạ $\mathbb{P}^n_S \to S$ là riêng.
:::

::: proof
Đây là lập luận của @ex:vlc-projective-space. Như ở đó, ta có thể giả sử $S = \operatorname{Spec}\mathbb{Z}$, và cấu xạ có kiểu hữu hạn. Nó là tách theo @prop:prj-separated. Cho $(a_0 : \dots : a_n)$ là một điểm của $\mathbb{P}^n_{\mathbb{Z}}$ với giá trị trong trường các thương của một vành định giá $R$. Theo @thm:vlc-proper, ta phải thác triển nó thành đúng một điểm với giá trị trong $R$. Có nhiều nhất một điểm như vậy, vì cấu xạ là tách.

Gọi $a_i$ là một thành phần có giá trị nhỏ nhất. Khi đó $a_i \ne 0$, và mọi $b_j = a_j/a_i$ nằm trong $R$. Vì $b_i = 1$, vectơ $b$ là unimodular. Cấu xạ $[b]$ của @lem:schm-vector-map thác triển điểm đã cho.
:::

Đây là quy tắc của @sec:prj-opening, bây giờ cho mọi vành định giá (@fig:prj-proper). Đối với $\mathbb{A}^n$ thì điểm $(a_1, \dots, a_n)$ là cố định, ta không được phép chia, và một thành phần với $v(a_i) < 0$ không có giới hạn.

::: figure fig:prj-proper {fig=g13-prj-proper width=0.95}
Phép nâng của điểm $(2/3 : 5/7 : 6)$ trên $\mathbb{Z}_{(3)}$. Các cột cho thấy các giá trị $3$-adic $-1$, $0$ và $1$ của các thành phần. Phép chia cho thành phần có giá trị nhỏ nhất nâng mọi cột lên $1$. Khi đó không giá trị nào âm, và một thành phần là khả nghịch.
:::

## Chứng minh bằng phép khử

Chứng minh thứ hai không dùng các vành định giá. Nó cho thấy trực tiếp rằng ảnh của các tập đóng là đóng, và nó tính các ảnh đó. Ý tưởng là xét một hệ phương trình thuần nhất trên một trường. Hệ này không có không điểm chung nào trong $\mathbb{P}^n$ đúng khi các phương trình sinh ra tất cả các dạng có một bậc nào đó. Đây là một phát biểu về hạng của một ma trận.

Cho $A$ là một vành, $S_\bullet = A[x_0, \dots, x_n]$ và $I$ là một iđêan thuần nhất. Với $m \ge 0$, gọi $N_m$ là số các đơn thức bậc $m$, nên $S_m$ là một $A$-môđun tự do hạng $N_m$. Chọn các phần tử sinh thuần nhất $F_\lambda$ của $I$, hữu hạn hay vô hạn phần tử. Các tích $x^\alpha F_\lambda$ có bậc $m$ với các đơn thức $x^\alpha$ sinh ra $A$-môđun $I \cap S_m$. Các hệ số của chúng là các cột của một ma trận $M_m$ có $N_m$ hàng. Gọi $J_m \subseteq A$ là iđêan sinh bởi các định thức con cấp $N_m$ của $M_m$.

::: theorem thm:prj-elimination (Ảnh của một tập đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\pi : \mathbb{P}^n_A \to \operatorname{Spec} A$ là phép chiếu. Ảnh của $V_+(I)$ là đóng, và
$$ \pi(V_+(I)) = V\Big( \sum_m J_m \Big) = V(I^{\mathrm{sat}} \cap A) . $$ {#eq:prj-image}
:::

::: proof
Cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$ và $\kappa = \kappa(\mathfrak{p})$. Theo @prop:prj-base-change, thớ của $V_+(I)$ trên $\mathfrak{p}$ là $\operatorname{Proj} T_\bullet$ với $T_\bullet = (S_\bullet/I) \otimes_A \kappa$. Nó là rỗng đúng khi mỗi $x_i$ là lũy linh trong $T_\bullet$ (@lem:prj-radical với $I = 0$). Vì chỉ có hữu hạn $x_i$ và chúng sinh ra $T_\bullet$, điều này có nghĩa là $T_m = 0$ với một $m$ nào đó.

*Các định thức con.* Ta có $T_m = \kappa^{N_m}/(\text{các cột của } M_m)$. Vậy $T_m = 0$ đúng khi $M_m$ có hạng $N_m$ trên $\kappa$, tức là khi có một định thức con cấp $N_m$ không nằm trong $\mathfrak{p}$. Do đó $\mathfrak{p}$ nằm trong ảnh đúng khi mọi $J_m$ được chứa trong $\mathfrak{p}$.

*Các linh hóa tử.* Đặt $Q_m = S_m/(I \cap S_m)$, một $A$-môđun hữu hạn sinh, và gọi $\mathfrak{c}_m \subseteq A$ là linh hóa tử của nó. Theo bổ đề Nakayama, $T_m = Q_m \otimes_A \kappa$ là $0$ đúng khi $(Q_m)_{\mathfrak{p}} = 0$. Vì $Q_m$ hữu hạn sinh, điều này đúng khi và chỉ khi có một $c \in A \setminus \mathfrak{p}$ triệt tiêu $Q_m$, tức là khi $\mathfrak{c}_m \not\subseteq \mathfrak{p}$. Các $x_i$ sinh ra $Q_{m + 1}$ từ $Q_m$, nên $\mathfrak{c}_m \subseteq \mathfrak{c}_{m + 1}$. Hợp của các iđêan này gồm các $c \in A$ với $c\,S_m \subseteq I$ với một $m$ nào đó. Đây là $I^{\mathrm{sat}} \cap A$, vì $S_m$ sinh ra $S_+^m$. Vậy ảnh là $V(I^{\mathrm{sat}} \cap A)$.
:::

*Chứng minh thứ hai của @thm:prj-space-proper.* Cấu xạ là tách và có kiểu hữu hạn, như trước. Cho $S' \to S$ là một cấu xạ và $Z$ là một tập con đóng của $\mathbb{P}^n_{S'}$. Một tập con của $S'$ là đóng nếu giao của nó với mỗi tập $\operatorname{Spec} A$ của một phủ mở afin là đóng. Trên $\operatorname{Spec} A$, tập $Z$ có dạng $V_+(I)$, và ảnh của nó là đóng theo @thm:prj-elimination. Vậy cấu xạ là đóng phổ dụng. $\square$

Iđêan $I^{\mathrm{sat}} \cap A$ cho biết nhiều hơn tập hợp. Phần tử $c \in A$ bằng $0$ trên lược đồ con đóng $\operatorname{Proj} S_\bullet/I$ đúng khi $c/1 \in I_{(i)}$ với mọi $i$, tức là khi $c \in I^{\mathrm{sat}}$ (@eq:prj-sat-test). Vậy nó là iđêan của ảnh theo nghĩa lược đồ (@prop:fpr-image). Với các đa tạp, chứng minh bằng ma trận là @thm:mrat-complete.

::: example ex:prj-image (Hai ảnh)
1. Cho $A = k[a, b, c, d]$ và $I = (ax + by, cx + dy)$ trong $A[x, y]$. Với $m = 1$, ma trận $M_1$ có cỡ $2 \times 2$, và $J_1$ được sinh bởi $ad - bc$. Nếu $ad - bc$ bằng $0$ trong một trường $\kappa(\mathfrak{p})$ thì hai dạng có một không điểm chung trong $\mathbb{P}^1$. Vậy ảnh là $V(ad - bc)$, gồm các ma trận không có nghịch đảo.
2. Cho $A = \mathbb{Z}$ và $I = (x^2 + y^2, x - 3y)$. Ở bậc $2$ các tích là $x^2 + y^2$, $x^2 - 3xy$ và $xy - 3y^2$, và
$$ \det \begin{pmatrix} 1 & 1 & 0 \\ 0 & -3 & 1 \\ 1 & 0 & -3 \end{pmatrix} = 9 + 1 = 10 . $$ {#eq:prj-determinant}
Vậy ảnh được chứa trong $\{ (2), (5) \}$. Trên cả hai số nguyên tố, $(3 : 1)$ là một không điểm, vì $3^2 + 1 = 10$. Trong đường thẳng afin, lược đồ con đóng $3u = 1$ trên $\mathbb{Z}$ có ảnh $\operatorname{Spec}\mathbb{Z} \setminus \{ (3) \}$, và ảnh này không đóng. Bao đóng của nó trong $\mathbb{P}^1$ có một điểm trên $3$, ở vô cực.
:::

::: check chk:prj-proper
1. Nâng điểm $(4 : 6 : 10)$ trên $\mathbb{Z}_{(2)}$ và trên $\mathbb{Z}_{(3)}$. Có một vectơ dùng được cho cả hai không?
2. Cho $I = (tx, y) \subseteq k[t][x, y]$. Tìm $J_1$, $I^{\mathrm{sat}} \cap k[t]$ và ảnh của $V_+(I)$.
3. Vì sao môđun $S_m/(I \cap S_m)$ hữu hạn sinh ngay cả khi $I$ không hữu hạn sinh?
4. Cho $I = (ax^2 + bxy + cy^2, 2ax + by, bx + 2cy)$ trên $\mathbb{Z}[a, b, c]$. Với những điểm nào của $\operatorname{Spec}\mathbb{Z}[a, b, c]$ thì thớ của $V_+(I)$ khác rỗng? Hãy xét riêng đặc số thặng dư $2$.
:::
