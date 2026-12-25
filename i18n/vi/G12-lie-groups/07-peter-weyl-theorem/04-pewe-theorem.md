---
title: "Định lý Peter-Weyl"
source: content/G12-lie-groups/07-peter-weyl-theorem/04-pewe-theorem.md
source_hash: "cd663ec9"
translator: agent
reviewed_by: ""
---

Đến đây, ta chưa biết một nhóm compact có biểu diễn bất khả quy nào ngoài biểu diễn tầm thường hay không. Các không gian riêng của các toán tử $T_k$ sẽ cho đủ các biểu diễn như vậy. Trước hết, ta chứng minh rằng mỗi hàm trong một không gian riêng như thế là một hệ số ma trận.

::: lemma lem:pewe-finite (Các không gian hàm hữu hạn chiều) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $F$ là một không gian các hàm liên tục trên $G$, có số chiều hữu hạn, với $R_aF \subseteq F$ với mọi $a \in G$. Khi đó mỗi $f \in F$ là một hệ số ma trận của một biểu diễn của $G$ trên $F$.
:::

::: proof
Ánh xạ $a \mapsto R_ah$ liên tục theo chuẩn cực đại, nên $a \mapsto R_a|_F$ là một biểu diễn. Nó là unita đối với tích vô hướng của $L^2(G)$, tích này xác định dương trên các hàm liên tục. Dạng tuyến tính $h \mapsto h(e)$ trên $F$ là $h(e) = \langle v, h \rangle$ với một $v \in F$ nào đó. Do đó
$$ f(g) = (R_gf)(e) = \langle v, R_gf \rangle . $$ {#eq:pewe-evaluation}
:::

Với một nhóm compact, **định lý Peter-Weyl** có ba phần.

::: theorem thm:pewe-peter-weyl (Peter-Weyl) {lean="none: chứng minh cần định lý phổ cho các toán tử compact tự liên hợp, mà Mathlib không có"}
Cho $G$ là một nhóm compact.

1. $\mathcal{R}(G)$ trù mật trong $C(G)$ theo chuẩn cực đại.
2. $\mathcal{R}(G)$ trù mật trong $L^2(G)$.
3. Với mỗi $g \ne e$ trong $G$, có một biểu diễn bất khả quy của $G$ mà trên đó $g$ không tác động như ánh xạ đồng nhất.
:::

::: proof
1\. Cho $f \in C(G)$ và $\varepsilon > 0$. Theo @lem:pewe-narrow, có một hàm thực liên tục $k$ với $k(g^{-1}) = k(g)$ và $\lVert k * f - f \rVert_\infty \le \varepsilon$. Toán tử $T_k$ compact và tự liên hợp (@lem:pewe-compact). Cho $\lambda_1, \lambda_2, \dots$ là các trị riêng khác nhau của nó ngoài $0$, có hữu hạn hoặc vô hạn trị riêng, với các không gian riêng $E_1, E_2, \dots$. Theo @thm:cst-spectral, mỗi $E_j$ có số chiều hữu hạn, và
$$ f = f_0 + \sum_j f_j , \qquad T_kf_0 = 0 , \quad f_j \in E_j , $$ {#eq:pewe-expansion}
ở đó chuỗi hội tụ trong $L^2(G)$.

Không gian $E_j$ gồm các hàm liên tục, vì $f_j = \lambda_j^{-1}\,k * f_j$. Nó bất biến dưới mỗi $R_a$, vì $T_k$ giao hoán với $R_a$. Vậy $E_j \subseteq \mathcal{R}(G)$ theo @lem:pewe-finite.

Cho $s_n = f_0 + f_1 + \dots + f_n$. Khi đó $T_ks_n = \lambda_1f_1 + \dots + \lambda_nf_n$ thuộc $\mathcal{R}(G)$. Ta không khẳng định rằng $s_n$ hội tụ đều. Nhưng phần 1 của @prop:pewe-convolution cho
$$ \lVert k * f - T_ks_n \rVert_\infty = \lVert k * (f - s_n) \rVert_\infty \le \lVert k \rVert\,\lVert f - s_n \rVert \to 0 . $$
Vậy $\lVert f - T_ks_n \rVert_\infty \le 2\varepsilon$ với $n$ lớn. Nếu chỉ có hữu hạn trị riêng, lấy $s_n$ cuối cùng.

2\. $C(G)$ trù mật trong $L^2(G)$ theo @thm:rmk-cc-dense, và $\lVert \cdot \rVert \le \lVert \cdot \rVert_\infty$.

3\. Giả sử $g$ tác động như ánh xạ đồng nhất trên mỗi biểu diễn bất khả quy. Khi đó nó cũng tác động như vậy trên mỗi biểu diễn, và $\varphi(g) = \varphi(e)$ với mọi $\varphi \in \mathcal{R}(G)$. Theo phần 1, ta được $f(g) = f(e)$ với mọi $f \in C(G)$. Khoảng cách đến $e$ là một hàm liên tục, nên $g = e$.
:::

Mỗi hàm biểu diễn là một tổng các hệ số của các biểu diễn bất khả quy. Vậy $\mathcal{R}(G)$ là tổng của các không gian $\mathcal{M}(V)$ trên $V \in \widehat G$. Theo @thm:pewe-orthogonality, các không gian này đôi một trực giao. Phần 2 nói rằng tổng của chúng trù mật trong $L^2(G)$ (@fig:pewe-blocks).

::: figure fig:pewe-blocks {fig=g12-pewe-blocks width=0.95}
Không gian $L^2(G)$ như một dãy các khối vuông, một khối cho mỗi $V \in \widehat G$, có cạnh $d_V$. Các ô vuông nhỏ của một khối là các hàm $\sqrt{d_V} \, \langle e_i, ge_j \rangle$. Bên trên: $G = U(1)$. Bên dưới: $G = SU(2)$ với $V_0, V_1, V_2, V_3, \dots$.
:::

::: example ex:pewe-circle-theorem (Đường tròn)
Với $G = U(1)$, các hàm biểu diễn là các đa thức lượng giác (@ex:pewe-circle-coefficients). Vậy định lý nói rằng các đa thức này trù mật trong các hàm liên tục có chu kỳ $2\pi$, và trong $L^2$. Đây là định lý Weierstrass (@cor:sw-trigonometric), và nó là lý do của tính đầy đủ của các hàm $e^{imt}$ (@thm:hilb-trig-complete).
:::

::: example ex:pewe-p-adic (Các số nguyên $p$-adic)
Với $a \in \mathbb{Z}$ và $n \ge 0$, ánh xạ $x \mapsto e^{2\pi iax/p^n}$ là một đồng cấu $\mathbb{Z}_p \to U(1)$, ở đó $x$ được tính theo môđun $p^n$. Các hàm này sinh ra các hàm là hằng trên các lớp kề của các nhóm con $p^n\mathbb{Z}_p$. Chúng là tất cả các biểu diễn bất khả quy, vì một biểu diễn thêm nữa sẽ trực giao với một không gian con trù mật. Mỗi biểu diễn của $\mathbb{Z}_p$ là tầm thường trên một $p^n\mathbb{Z}_p$ nào đó.
:::

::: remark rem:pewe-matrix-groups (Các nhóm ma trận)
Cho $G$ là một nhóm con đóng của $U(n)$. Các phần tử của ma trận $g$ là các hệ số của $\mathbb{C}^n$, và chúng tách các điểm của $G$. Theo @prop:pewe-algebra, $\mathcal{R}(G)$ là một đại số có các hằng số và các liên hợp. Vậy @thm:sw-complex cho ngay phần 1. Chứng minh của ta không cần các ma trận cho trước.
:::

::: check chk:pewe-theorem
1. Chứng minh dùng ở đâu việc trị riêng $0$ bị loại ra?
2. Cho $G$ vô hạn. Chứng minh rằng $G$ có vô hạn biểu diễn bất khả quy đôi một không đẳng cấu.
3. Cho $f \in C(G)$ trực giao với mọi hệ số ma trận. $f$ là gì?
:::
