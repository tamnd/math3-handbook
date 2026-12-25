---
title: "Hệ số ma trận"
source: content/G12-lie-groups/07-peter-weyl-theorem/02-pewe-orthogonality.md
source_hash: "56c11e67"
translator: agent
reviewed_by: ""
---

Trong chương này, một nhóm compact là một [[metric-space|không gian metric]] compact $G$ với một cấu trúc nhóm sao cho phép nhân và phép nghịch đảo liên tục. Vậy nó là một [[topological-group|nhóm tôpô]] compact có tôpô đến từ một metric.

- Một nhóm Lie compact là một nhóm compact, vì theo định lý Whitney, nó là một đa tạp con của một $\mathbb{R}^N$ nào đó và lấy khoảng cách từ đó (@prop:pou-compact-embedding).
- Một nhóm con đóng của một nhóm compact là một nhóm compact.
- Tích của vô hạn đếm được đường tròn, với metric $\sum_i 2^{-i}|z_i - w_i|$, và các số nguyên $p$-adic $\mathbb{Z}_p$ là các nhóm compact, và chúng không phải là các nhóm Lie (@ex:gexp-small-subgroups).

Một nhóm như vậy có một độ đo Haar trái. Với một nhóm Lie, đó là @thm:lhaa-haar. Với các nhóm compact khác, ta lấy sự tồn tại và tính duy nhất từ @thm:rmk-haar, mà N6 phát biểu không kèm chứng minh. Ta chuẩn hóa độ đo để tổng khối lượng là $1$, gọi nó là $\mu_G$, và viết $dg$ cho nó. Vậy $\int_G f \, dg$ là trung bình của $f$. Hữu hạn tịnh tiến của một tập mở khác rỗng phủ $G$, nên một tập như vậy có độ đo dương.

Độ đo này không đổi dưới $g \mapsto ga$ và $g \mapsto g^{-1}$. Với $a \in G$, độ đo $A \mapsto \mu_G(Aa)$ bất biến trái với tổng khối lượng $1$, nên nó là $\mu_G$ theo tính duy nhất. Do đó $A \mapsto \mu_G(A^{-1})$ cũng bất biến trái, và nó là $\mu_G$ với cùng lý do.

Một biểu diễn của $G$ trên $V$ là một đồng cấu liên tục $\rho \colon G \to GL(V)$, như trong @def:sutw-representation. Ở đây $V$ là một không gian vectơ phức có số chiều hữu hạn $d_V > 0$. Ta viết $gv$ cho $\rho(g)v$. Một ánh xạ tuyến tính $S \colon V \to V'$ giữa hai biểu diễn là một $G$-ánh xạ nếu $S(gv) = gS(v)$, và $V \cong V'$ nghĩa là có một $G$-ánh xạ song ánh. Trung bình theo $G$ của một tích vô hướng là một tích vô hướng bất biến, theo chứng minh của @thm:lhaa-averaging, vì chứng minh ấy chỉ dùng $\mu_G$. Vậy ta luôn chọn một [[inner-product|tích vô hướng]] bất biến trên $V$, tuyến tính ở vị trí thứ hai. Như trong @cor:lhaa-complete-reducibility, $V$ là một tổng trực giao của các biểu diễn bất khả quy.

Ta cần [[schur-lemma|bổ đề Schur]], với chứng minh của @prop:sutw-schur. Cho $V$ và $V'$ bất khả quy, và cho $S \colon V \to V'$ là một $G$-ánh xạ. Hạt nhân và ảnh của $S$ bất biến, nên $S = 0$ hoặc $S$ là song ánh. Nếu $V = V'$ thì $S$ có một trị riêng $c$. Ánh xạ $S - cI$ là một $G$-ánh xạ có hạt nhân khác không, nên $S = cI$.

## Các phần tử ma trận xem như các hàm

::: definition def:pewe-matrix-coefficient (Hệ số ma trận)
Cho $V$ là một biểu diễn của một nhóm compact $G$ với một tích vô hướng bất biến. Với $v, w \in V$, hàm
$$ \varphi_{v,w} \colon G \to \mathbb{C} , \qquad \varphi_{v,w}(g) = \langle v, gw \rangle $$ {#eq:pewe-coefficient}
là một **hệ số ma trận của một biểu diễn**, cụ thể là của $V$. Không gian sinh bởi mọi $\varphi_{v,w}$ với $v, w \in V$ là $\mathcal{M}(V) \subseteq C(G)$. Một tổng các hệ số ma trận của hữu hạn biểu diễn là một **hàm biểu diễn**, và $\mathcal{R}(G)$ là tập tất cả các hàm đó.
:::

::: lean def:pewe-matrix-coefficient
:::

Nếu $e_1, \dots, e_d$ là một cơ sở trực chuẩn của $V$ thì $\varphi_{e_i, e_j}(g) = \langle e_i, ge_j \rangle$ là phần tử $(i, j)$ của ma trận của $g$. $d^2$ phần tử này sinh ra $\mathcal{M}(V)$. $\mathcal{M}(V)$ cũng là không gian sinh bởi các hàm $g \mapsto \ell(gw)$ với các dạng tuyến tính $\ell$. Vậy nó không phụ thuộc vào tích vô hướng, và $\mathcal{M}(V) = \mathcal{M}(V')$ nếu $V \cong V'$.

::: proposition prop:pewe-algebra (Các hàm biểu diễn) {lean="none: thư viện này có các hệ số ma trận, nhưng không có đại số do chúng sinh ra"}
$\mathcal{R}(G)$ là một đại số các hàm liên tục. Nó chứa các hằng số, và cùng với $f$ nó chứa $\bar f$, $f(ag)$ và $f(ga)$ với $a \in G$, và $f(g^{-1})$. Mỗi $f \in \mathcal{R}(G)$ là một hệ số ma trận $\langle v, gw \rangle$ của một biểu diễn.
:::

::: proof
Ta bắt đầu với khẳng định cuối: $\sum_i \langle v_i, gw_i \rangle$ là hệ số của $(v_i)$ và $(w_i)$ trong tổng trực giao của các biểu diễn. Các tích là các hệ số của [[tensor-product|tích tensor]], $\langle v, gw \rangle\langle v', gw' \rangle = \langle v \otimes v', g(w \otimes w') \rangle$. Biểu diễn tầm thường $\mathbb{C}$ cho các hằng số. Trong một cơ sở trực chuẩn, cho $g$ tác động lên $\mathbb{C}^d$ bởi ma trận liên hợp $\bar g$. Đây là biểu diễn liên hợp $\overline V$, và các phần tử ma trận của nó là liên hợp của các phần tử ma trận của $V$. Tiếp theo, $\langle v, agw \rangle = \langle a^{-1}v, gw \rangle$ và $\langle v, gaw \rangle = \langle v, g(aw) \rangle$. Cuối cùng, $\langle v, g^{-1}w \rangle = \langle gv, w \rangle = \overline{\langle w, gv \rangle}$.
:::

::: example ex:pewe-circle-coefficients (Đường tròn)
$S^1$ giao hoán, nên theo bổ đề Schur, mỗi $g$ tác động lên một $V$ bất khả quy bởi một vô hướng, và $d_V = 1$. Theo @thm:gexp-continuous-smooth, các đồng cấu liên tục $S^1 \to GL(1, \mathbb{C})$ là trơn. Chúng nâng lên thành $t \mapsto e^{ct}$, và $e^{2\pi c} = 1$ cho $c = im$ với $m \in \mathbb{Z}$. Vậy các biểu diễn bất khả quy là $z \mapsto z^m$. Các hàm biểu diễn là các đa thức lượng giác $\sum_{|m| \le N} c_me^{imt}$.
:::

## Tính trực giao

Ta dùng tích vô hướng $\langle f, h \rangle = \int_G \overline{f(g)}\,h(g) \, dg$ trên $L^2(G)$, với chuẩn $\lVert f \rVert$. Chuẩn cực đại của một hàm liên tục là $\lVert f \rVert_\infty$, và $\lVert f \rVert \le \lVert f \rVert_\infty$.

::: theorem thm:pewe-orthogonality (Tính trực giao của các hệ số ma trận) {lean="none: thư viện này có các hệ số ma trận, nhưng không có tính trực giao của chúng"}
Cho $V$ và $V'$ là các biểu diễn bất khả quy của một nhóm compact $G$.

1. Nếu $V \not\cong V'$ thì $\mathcal{M}(V)$ và $\mathcal{M}(V')$ trực giao trong $L^2(G)$.
2. Với $v, w, v', w' \in V$
$$ \int_G \overline{\langle v, gw \rangle} \, \langle v', gw' \rangle \, dg = \frac{\langle v', v \rangle\langle w, w' \rangle}{d_V} . $$ {#eq:pewe-orthogonality}
:::

::: proof
Cho $v, w \in V$ và $v', w' \in V'$. Ánh xạ tuyến tính $A \colon V \to V'$, $Ax = \langle w, x \rangle w'$, có trung bình
$$ \tilde A = \int_G gAg^{-1} \, dg , \qquad gAg^{-1}x = \langle w, g^{-1}x \rangle \, gw' = \langle gw, x \rangle \, gw' . $$ {#eq:pewe-mean-map}
Tính bất biến trái cho $a\tilde Aa^{-1} = \tilde A$ với $a \in G$, nên $\tilde A$ là một $G$-ánh xạ. Vì $\langle gw, v \rangle = \overline{\langle v, gw \rangle}$, tích phân trong @eq:pewe-orthogonality là $\langle v', \tilde Av \rangle$. Nếu $V \not\cong V'$ thì $\tilde A = 0$. Nếu $V = V'$ thì $\tilde A = cI$. Lấy vết, ta được $c \, d_V = \operatorname{tr} A = \langle w, w' \rangle$. Vậy tích phân là $c\langle v', v \rangle$, đúng như khẳng định.
:::

Vậy với một cơ sở trực chuẩn $e_i$ của $V$, $d_V^2$ hàm $\sqrt{d_V} \, \langle e_i, ge_j \rangle$ trực chuẩn, và $\dim\mathcal{M}(V) = d_V^2$. Một phần tử ma trận đơn lẻ có trung bình bình phương $1/d_V$, và phải như vậy: $d_V$ phần tử của một cột có các bình phương giá trị tuyệt đối với tổng $1$.

::: example ex:pewe-su2-entries (Các phần tử ma trận của $SU(2)$)
Cho $SU(2)$ tác động lên $\mathbb{C}^2$, với $g = \begin{pmatrix} a & b \\ -\bar b & \bar a \end{pmatrix}$ và $|a|^2 + |b|^2 = 1$. Định lý nói rằng $a$, $b$, $\bar a$ và $\bar b$ đôi một trực giao, và trung bình của $|a|^2$ là $\frac12$.
:::

## Đặc trưng

Đặc trưng của $V$ là $\chi_V(g) = \operatorname{tr}(g|_V) = \sum_i \langle e_i, ge_i \rangle$, như trong @def:sutw-character. Nó là một hàm lớp, nghĩa là $\chi_V(xgx^{-1}) = \chi_V(g)$, và $\chi_V(e) = d_V$. Ta có $\chi_{V \oplus V'} = \chi_V + \chi_{V'}$, $\chi_{V \otimes V'} = \chi_V\chi_{V'}$ và $\chi_V(g^{-1}) = \overline{\chi_V(g)}$, đặc trưng của $\overline V$. Cho $V^G$ là không gian các vectơ mà $G$ giữ cố định.

Cho $\widehat G$ là tập các lớp đẳng cấu của các biểu diễn bất khả quy của $G$. Ta chọn một biểu diễn từ mỗi lớp. Một tổng trên $V \in \widehat G$ là một tổng trên các biểu diễn này.

::: corollary cor:pewe-characters (Đặc trưng) {lean="none: Mathlib chỉ có tính trực giao của các đặc trưng cho các nhóm hữu hạn"}
Cho $G$ là một nhóm compact.

1. $\langle \chi_V, \chi_{V'} \rangle$ là $1$ với $V = V'$ và là $0$ với $V \ne V'$ trong $\widehat G$.
2. Một biểu diễn $U$ của $G$ là tổng của $m_V = \langle \chi_V, \chi_U \rangle$ bản sao của $V$, trên mọi $V \in \widehat G$. Nói riêng, $\dim U^G = \int_G \chi_U \, dg$.
3. Hai biểu diễn có cùng đặc trưng thì đẳng cấu.
4. $\int_G |\chi_U|^2 \, dg = \sum_V m_V^2$. Vậy $U$ bất khả quy đúng khi trung bình này là $1$.
:::

::: proof
1\. Theo @eq:pewe-orthogonality, $\langle \chi_V, \chi_V \rangle = \sum_{i,j} |\langle e_j, e_i \rangle|^2/d_V = 1$, và trường hợp kia là phần 1 của định lý.

2\. Viết $U$ thành một tổng các biểu diễn bất khả quy, và cho $m_V$ là số các biểu diễn trong đó đẳng cấu với $V$. Khi đó $\chi_U = \sum_V m_V\chi_V$, và phần 1 cho $m_V$. Với biểu diễn tầm thường $V = \mathbb{C}$, số $m_V$ là $\dim U^G$, vì một biểu diễn bất khả quy không tầm thường không có vectơ cố định nào ngoài $0$.

3\. Các số $m_V$ chỉ phụ thuộc vào $\chi_U$.

4\. Điều này suy ra từ $\chi_U = \sum_V m_V\chi_V$ và phần 1. Một tổng các bình phương của các số nguyên không âm là $1$ chỉ khi một số trong đó là $1$ và các số khác là $0$.
:::

::: example ex:pewe-adjoint (Biểu diễn phụ hợp của $SU(2)$)
$SU(2)$ tác động lên phức hóa $\mathfrak{sl}(2, \mathbb{C})$ của đại số Lie của nó. Qua $SU(2) \to SO(3)$, đây là tác động của $SO(3)$ lên $\mathbb{C}^3$, nên $\chi(g) = \operatorname{tr} g$ là số thực. Theo @ex:lhaa-trace, trung bình của $\chi^2$ là $1$. Vậy biểu diễn phụ hợp bất khả quy.
:::

::: pitfall pit:pewe-irreducible
Trên các số thực, phần 4 sai. Nhóm $SO(2)$ tác động lên $\mathbb{R}^2$ không có đường thẳng bất biến, nhưng trung bình của $(2\cos t)^2$ là $2$. Trên $\mathbb{C}$, không gian này là tổng của hai đường thẳng, với các đặc trưng $e^{it}$ và $e^{-it}$.
:::

Từ Chương 6, ta dùng danh sách cho các nhóm quay. Theo @thm:sutw-irreducible, với mỗi $m \ge 0$, $SU(2)$ có một biểu diễn bất khả quy $V_m$ có số chiều $m + 1$, và không có biểu diễn bất khả quy nào khác. Nó gồm các đa thức thuần nhất bậc $m$, nên $-I$ tác động lên nó bởi $(-1)^m$. Vậy $\widehat{SO(3)}$ gồm các $V_{2l}$ với $l \ge 0$, có số chiều $2l + 1$. Một phép xoay góc $\theta$ có ở đó đặc trưng
$$ \chi_{2l}(\theta) = 1 + 2\cos\theta + \dots + 2\cos l\theta = \frac{\sin(2l + 1)\frac\theta2}{\sin\frac\theta2} . $$ {#eq:pewe-chi}

::: check chk:pewe-orthogonality
1. Cho $G$ giao hoán và compact. @thm:pewe-orthogonality nói gì?
2. Vì sao $\int_G \varphi \, dg = 0$ với mỗi hệ số ma trận của một biểu diễn bất khả quy không tầm thường?
3. Một biểu diễn $U$ có $\int_G |\chi_U|^2 \, dg = 3$. Nó có bao nhiêu phần bất khả quy, và có hai phần nào đẳng cấu không?
:::
