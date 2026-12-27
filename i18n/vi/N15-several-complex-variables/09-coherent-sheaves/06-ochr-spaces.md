---
title: "Điểm kỳ dị và không gian phức"
source: content/N15-several-complex-variables/09-coherent-sheaves/06-ochr-spaces.md
source_hash: "7978021a"
translator: agent
reviewed_by: ""
---

## Các điểm kỳ dị

Các điểm chính quy của một tập giải tích tạo thành một tập con mở và trù mật của tập đó. Bây giờ ta có thể chỉ ra rằng các điểm kỳ dị được cho bởi các phương trình.

::: theorem thm:ochr-singular (Các điểm kỳ dị tạo thành một tập giải tích) {lean="none: dựa trên thm:ochr-cartan"}
Cho $A$ là một tập giải tích trong một đa tạp phức $X$ có số chiều $n$.

1. Tập $\operatorname{Sing} A$ là một tập giải tích trong $X$, và $\dim_x \operatorname{Sing} A < \dim_x A$ với mỗi $x \in \operatorname{Sing} A$.
2. Giả sử $A$ có số chiều thuần $d$ ở gần $x$, và cho $g_1, \dots, g_m$ sinh ra $\mathcal{I}_A$ ở gần $x$. Khi đó với $y \in A$ gần $x$, trong các tọa độ $z_1, \dots, z_n$ ở gần $x$, ta có
$$ \operatorname{rank} \Bigl( \frac{\partial g_i}{\partial z_j}(y) \Bigr) \le n - d , $$ {#eq:ochr-rank}
và đẳng thức xảy ra khi và chỉ khi $y$ là một điểm chính quy của $A$.
:::

::: proof
*Phần 2.* Cho $y \in A$ gần $x$, và gọi $\rho$ là hạng trong @eq:ochr-rank. Ta chọn $\rho$ hàm trong các hàm $g_i$ có các đạo hàm độc lập tuyến tính tại $y$. Theo @prop:hsev-equations, ở gần $y$, các không điểm chung của các hàm này tạo thành một đa tạp con $M$ có số chiều $n - \rho$, và $A \subseteq M$ ở gần $y$. Theo định nghĩa của số chiều, $d = \dim_y A \le n - \rho$. Đây là bất đẳng thức cần chứng minh. Cho $\rho = n - d$. Nếu $A_y \ne M_y$, thì $\dim_y A < \dim_y M = d$ theo phần 3 của @cor:aset-dimension, vì mầm của một đa tạp con là bất khả quy. Điều này sai, nên $A = M$ ở gần $y$, và $y$ là điểm chính quy.

Ngược lại, giả sử $y$ là điểm chính quy. Theo @eq:aset-regular-ideal, có các tọa độ $\zeta_1, \dots, \zeta_n$ ở gần $y$ với $\mathcal{I}(A_y) = (\zeta_{d + 1}, \dots, \zeta_n)$. Theo @thm:ochr-cartan, các $g_i$ sinh ra cùng iđêan đó. Vậy $\zeta_l = \sum_i b_{li}g_i$ ở gần $y$. Các $g_i$ bằng $0$ tại $y$, do đó $d\zeta_l(y) = \sum_i b_{li}(y) \, dg_i(y)$. Có $n - d$ vi phân $d\zeta_l(y)$, và chúng độc lập tuyến tính. Vậy $\rho \ge n - d$.

*Phần 1.* Tập $A$ đóng, và $\operatorname{Reg} A$ mở trong $A$. Vậy một điểm $x \notin A$ có một lân cận không chứa điểm kỳ dị nào. Cho $x \in A$. Cho $A^1, \dots, A^s$ là các tập giải tích trong một lân cận mở $U_0$ của $x$ đại diện cho các thành phần của $A_x$. Theo phần 2 của @cor:aset-dimension, ta có thể chọn chúng sao cho mỗi $A^i$ có số chiều thuần $d_i$, và $A = A^1 \cup \dots \cup A^s$ trong $U_0$. Ta khẳng định rằng ở gần $x$

$$ \operatorname{Sing} A = \bigcup_i \operatorname{Sing} A^i \; \cup \; \bigcup_{i < j} (A^i \cap A^j) . $$ {#eq:ochr-singular-union}

Theo phần 2, ở gần $x$, mỗi $\operatorname{Sing} A^i$ được cho trong $A^i$ bởi các định thức con cỡ $n - d_i$ của ma trận các đạo hàm, nên vế phải là một tập giải tích ở gần $x$. Với $d_i = n$, không có điểm kỳ dị nào.

Cho $y \in A$ gần $x$. Nếu $y$ chỉ thuộc một $A^i$, thì $A = A^i$ ở gần $y$, và $y$ là điểm kỳ dị của $A$ khi và chỉ khi nó là điểm kỳ dị của $A^i$. Vậy cho $y \in A^i \cap A^j$ với $i \ne j$, và giả sử $y$ là điểm chính quy. Khi đó mầm $A_y$ bất khả quy, và nó là hợp của các mầm của các thành phần tại $y$. Vậy $A_y = A^l_y$ với một $l$ nào đó. Một trong hai số $i$ và $j$ khác $l$, và ta giả sử đó là $j$. Khi đó $A^j_y \subseteq A^l_y$. Theo @eq:aset-good-parts và chứng minh của công thức này, có một lân cận $P_j \subseteq U_0$ của $x$ và một đa tạp con liên thông $S_j$ mở trong $A^j$ và trù mật trong $A^j \cap P_j$. Với $y \in P_j$, có các điểm của $S_j$ gần $y$ tùy ý, nên $A^l$ chứa một tập con mở khác rỗng của $S_j$. Theo @lem:aset-identity, $S_j \subseteq A^l$. Vì $A^l$ đóng trong $U_0$, ta được $A^j \cap P_j \subseteq A^l$. Điều này mâu thuẫn với việc các thành phần khác nhau. Vậy $y$ là điểm kỳ dị, và khẳng định được chứng minh.

*Số chiều.* Cho $x \in \operatorname{Sing} A$, và cho $B$ là một thành phần bất khả quy của mầm của $\operatorname{Sing} A$ tại $x$. Vì $B$ bất khả quy, $B \subseteq A^i_x$ với một $i$ nào đó. Tập $S_i$ gồm các điểm chính quy của $A$ và trù mật trong $A^i$ ở gần $x$. Vậy $B \ne A^i_x$, và $\dim B < d_i \le \dim_x A$ theo phần 3 của @cor:aset-dimension.
:::

Đối với cái ô $x^2 = y^2z$, iđêan được sinh bởi $f = x^2 - y^2z$ ở gần mỗi điểm. Các đạo hàm là $(2x, -2yz, -y^2)$, và cả ba bằng $0$ trên $A$ khi và chỉ khi $x = y = 0$. Vậy $\operatorname{Sing} A$ là trục $z$, có số chiều 1.

Phần 2 cần số chiều thuần. Cho $A \subseteq \mathbb{C}^3$ là hợp của mặt phẳng $z = 0$ và đường thẳng $w = v = 0$, với các tọa độ $(z, w, v)$. Iđêan là $(zw, zv)$, và các đạo hàm của các phần tử sinh tạo thành ma trận

$$ \begin{pmatrix} w & z & 0 \\ v & 0 & z \end{pmatrix} . $$ {#eq:ochr-plane-line}

Hạng của ma trận này là 1 tại các điểm chính quy của mặt phẳng, là 2 tại các điểm chính quy của đường thẳng, và là 0 tại $0$. Vậy hạng tại một điểm chính quy phụ thuộc vào thành phần. Đó là lý do vì sao phần 1 cần đến các thành phần.

## Không gian phức

Cho đến nay, các hàm trên một tập giải tích $A$ là các hạn chế của các hàm trên không gian xung quanh. Theo @thm:ochr-cartan, chúng tạo thành một bó tốt $\mathcal{O}_X/\mathcal{I}_A$. Ta cũng có thể dùng các bó iđêan mạch lạc khác, và khi đó bó thương chứa nhiều thông tin hơn tập.

::: lemma lem:ochr-quotient (Môđun trên một thương) {lean="none: dựa trên cor:ochr-calculus"}
Cho $\mathcal{I} \subseteq \mathcal{O}_X$ là một bó iđêan mạch lạc, và cho $\mathcal{F}$ là một bó các môđun trên $\mathcal{O}_X/\mathcal{I}$. Khi đó $\mathcal{F}$ mạch lạc trên $\mathcal{O}_X/\mathcal{I}$ khi và chỉ khi nó mạch lạc trên $\mathcal{O}_X$. Nói riêng, $\mathcal{O}_X/\mathcal{I}$ là một bó mạch lạc trên chính nó.
:::

::: proof
Các lát cắt sinh ra $\mathcal{F}$ trên một trong hai bó vành khi và chỉ khi chúng sinh ra $\mathcal{F}$ trên bó vành kia. Cho $s_1, \dots, s_p \in \mathcal{F}(U)$. Gọi $\mathcal{R}$ là bó các quan hệ của chúng trên $\mathcal{O}_X$, và $\mathcal{R}'$ là bó các quan hệ của chúng trên $\mathcal{O}_X/\mathcal{I}$. Khi đó $\mathcal{I}^{p} = \mathcal{I} \oplus \dots \oplus \mathcal{I} \subseteq \mathcal{R}$ trên $U$, và $\mathcal{R}' = \mathcal{R}/\mathcal{I}^{p}$. Nếu $\mathcal{R}$ có kiểu hữu hạn, thì $\mathcal{R}'$ cũng vậy. Nếu $\mathcal{R}'$ có kiểu hữu hạn, thì ở gần mỗi điểm, các phần tử nâng của các phần tử sinh của $\mathcal{R}'$ cùng với các phần tử sinh của $\mathcal{I}^{p}$ sinh ra $\mathcal{R}$. Khẳng định cuối cùng đúng vì $\mathcal{O}_X/\mathcal{I}$ mạch lạc trên $\mathcal{O}_X$ theo @cor:ochr-calculus.
:::

Mọi thớ của $\mathcal{O}_X/\mathcal{I}$ ở ngoài tập không điểm $V = V(\mathcal{I})$ đều bằng $0$. Một bó $\mathcal{G}$ trên một tập con đóng $V$ của $X$ cũng chính là một bó trên $X$ có các thớ bằng $0$ ở ngoài $V$: ta cho $\mathcal{G}$ các lát cắt $\mathcal{G}(U \cap V)$ trên $U$. Đây là *mở rộng bằng không*. Vậy ta có thể xem $\mathcal{O}_X/\mathcal{I}$ là một bó trên $V$.

::: definition def:ochr-space (Không gian phức) {lean="none: dựa trên lem:ochr-quotient"}
1. Cho $U \subseteq \mathbb{C}^n$ là một tập mở và $\mathcal{I} \subseteq \mathcal{O}_U$ là một bó iđêan mạch lạc. *Mô hình địa phương* của $\mathcal{I}$ là tập $V = V(\mathcal{I})$ cùng với bó vành $\mathcal{O}_V = \mathcal{O}_U/\mathcal{I}$ trên $V$.
2. Một **không gian phức** là một không gian Hausdorff $X$ cùng với một bó $\mathcal{O}_X$ các $\mathbb{C}$-đại số, gọi là *bó cấu trúc* của nó. Mỗi điểm có một lân cận mở đẳng cấu, cùng với bó của nó, với một mô hình địa phương.
3. Một không gian phức là *rút gọn* nếu không vành $\mathcal{O}_{X, x}$ nào có phần tử lũy linh khác $0$.
4. Một *ánh xạ chỉnh hình* $F : X \to Y$ giữa các không gian phức là một ánh xạ liên tục cùng với một đồng cấu $F^{\#} : \mathcal{O}_Y \to F_\ast\mathcal{O}_X$ của các bó $\mathbb{C}$-đại số.
:::

Một đa tạp phức là một không gian phức, với $\mathcal{I} = 0$ trong các bản đồ của nó. Một tập giải tích $A$ trong một đa tạp là một không gian phức rút gọn với $\mathcal{O}_A = \mathcal{O}_X/\mathcal{I}_A$: các vành địa phương của nó không có phần tử lũy linh khác $0$, vì iđêan $\mathcal{I}(A_x)$ bằng căn của chính nó. Ngược lại, theo @cor:ochr-radical, một mô hình địa phương là rút gọn khi và chỉ khi $\mathcal{I} = \mathcal{I}_V$. Theo @lem:ochr-quotient, bó $\mathcal{O}_X$ của một không gian phức mạch lạc trên chính nó. Vậy @cor:ochr-calculus cũng đúng cho các bó mạch lạc các $\mathcal{O}_X$-môđun: chứng minh của nó chỉ dùng hai điều, đó là $\mathcal{O}_X$ mạch lạc và các thớ là các vành Noether.

Các vành $\mathcal{O}_{X, x}$ là các vành thương của $\mathcal{O}_n$. Chúng là các vành địa phương Noether, với $\mathcal{O}_{X, x}/\mathfrak{m}_x = \mathbb{C}$. Vậy một lát cắt $f$ của $\mathcal{O}_X$ có một giá trị $f(x) \in \mathbb{C}$ tại mỗi điểm. Với một ánh xạ chỉnh hình giữa các không gian rút gọn, $F^{\#}$ là phép hợp $g \mapsto g \circ F$. Nói chung, ánh xạ $F^{\#}$ chứa nhiều thông tin hơn $F$, nhưng ở gần mỗi điểm, nó vẫn là một phép hợp.

::: lemma lem:ochr-ambient (Các ánh xạ đến từ không gian xung quanh) {lean="none: dựa trên def:ochr-space"}
Cho $V \subseteq U \subseteq \mathbb{C}^n$ và $V' \subseteq U' \subseteq \mathbb{C}^m$ là các mô hình địa phương, $F : V \to V'$ là một ánh xạ chỉnh hình và $x \in V$. Sau khi thu nhỏ $U$ quanh $x$, có một ánh xạ chỉnh hình $\tilde F : U \to U'$ với $\tilde F = F$ trên $V$ sao cho $F^{\#}$ biến lớp của $g$ thành lớp của $g \circ \tilde F$.
:::

::: proof
Gọi $w_1, \dots, w_m$ là các tọa độ của $\mathbb{C}^m$. Ở gần $x$, lát cắt $F^{\#}(w_i)$ là lớp của một hàm chỉnh hình $\tilde F_i$. Đặt $\tilde F = (\tilde F_1, \dots, \tilde F_m)$. Cho $x' \in V$ gần $x$, và đặt $y' = F(x')$. Đồng cấu giữa các thớ $\varphi : \mathcal{O}_{V', y'} \to \mathcal{O}_{V, x'}$ biến $\mathfrak{m}_{y'}$ vào $\mathfrak{m}_{x'}$. Thật vậy, nếu $g(y') = 0$ và $\varphi(g)$ có giá trị $c \ne 0$ tại $x'$, thì $g - c$ khả nghịch và $\varphi(g - c)$ không khả nghịch. Điều này không thể xảy ra. Vậy $\varphi(w_i - y'_i)$ có giá trị $0$ tại $x'$, tức là $\tilde F_i(x') = y'_i$. Do đó $\tilde F = F$ trên $V$ ở gần $x$, và ta chọn $U$ nhỏ đến mức $\tilde F(U) \subseteq U'$.

Cho $g$ là một mầm tại $y'$ và $r \ge 1$. Khi đó $g = T + h$ với một đa thức $T$ theo các $w_i$ và $h \in \mathfrak{m}_{y'}^r$. Đối với các đa thức, $\varphi(T)$ là lớp của $T \circ \tilde F$. Vậy $\varphi(g)$ và lớp của $g \circ \tilde F$ khác nhau một phần tử của $\mathfrak{m}_{x'}^r$. Điều này đúng với mọi $r$, và $\bigcap_r \mathfrak{m}_{x'}^r = 0$ theo @thm:acmp-krull-intersection. Vậy hai lớp này bằng nhau.
:::

::: example ex:ochr-double-point (Một điểm kép)
Cho $V$ là mô hình địa phương của bó iđêan $(z^2)$ trên $\mathbb{C}$. Tập này là điểm $0$, và vành của nó là
$$ \mathbb{C}\{z\}/(z^2) = \{a + bz : a, b \in \mathbb{C}\} , \qquad z^2 = 0 . $$ {#eq:ochr-double-point}
Một hàm $f$ trên $\mathbb{C}$ cho trên $V$ phần tử $f(0) + f'(0)z$. Vậy $V$ là một điểm nhìn thấy giá trị và đạo hàm cấp một. Một ánh xạ chỉnh hình $V \to \mathbb{C}^m$ được cho bởi $z \mapsto p + vz$, tức là bởi một điểm $p$ và một vectơ $v \in \mathbb{C}^m$.

Các điểm kép xuất hiện trong các thớ. Trên $y \ne 0$, ánh xạ $F(z) = z^2$ có hai điểm đơn. Trên $0$, phương trình $z^2 = 0$ cho vành trong @eq:ochr-double-point, có số chiều 2. Tập các không điểm là một điểm, nhưng vành vẫn đếm được hai.
:::

Với $y \in Y$, *thớ* của một ánh xạ chỉnh hình $F : X \to Y$ là tập $F^{-1}(y)$ cùng với các vành $\mathcal{O}_{X, x}/\mathfrak{m}_y\mathcal{O}_{X, x}$, trong đó các hàm của $\mathfrak{m}_y$ tác động qua $F^{\#}$. Trong các mô hình địa phương, thớ này được cho bởi các phần tử sinh của $\mathcal{I}$ và các hàm $\tilde F_i - y_i$. Trong mục sau, ta đếm bằng các vành này.

::: check chk:ochr-spaces
1. Tìm các điểm kỳ dị của $A = \{zw = 0\} \subseteq \mathbb{C}^2$ bằng @thm:ochr-singular, một lần theo phần 2 và một lần theo @eq:ochr-singular-union.
2. Các bó iđêan $(z)$, $(z^2)$ và $(z^2, zw)$ trên $\mathbb{C}^2$ có cùng tập không điểm. Các mô hình địa phương khác nhau tại những điểm nào? Mô hình nào là rút gọn?
:::
