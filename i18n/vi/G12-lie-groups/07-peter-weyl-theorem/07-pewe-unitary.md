---
title: "Biểu diễn unita"
source: content/G12-lie-groups/07-peter-weyl-theorem/07-pewe-unitary.md
source_hash: "daf7bba9"
translator: agent
reviewed_by: ""
---

$L^2(G)$ là một tổng của các biểu diễn có số chiều hữu hạn. Điều tương tự đúng với mỗi không gian Hilbert khả li mà một nhóm compact tác động lên bởi các ánh xạ unita.

::: definition def:pewe-unitary (Biểu diễn unita)
Một [biểu diễn unita]{.idx} của $G$ trên một không gian Hilbert $H$ là một đồng cấu từ $G$ vào nhóm các toán tử unita của $H$ sao cho $g \mapsto gv$ liên tục với mỗi $v \in H$.
:::

::: lean def:pewe-unitary
:::

Đòi hỏi tính liên tục theo chuẩn toán tử là quá nhiều. Trong biểu diễn chính quy của đường tròn, cho $a = e^{i\pi/m}$. Khi đó $R_a$ đưa $e^{imt}$ đến số đối của nó, nên $\lVert R_a - I \rVert = 2$, mặc dù $a \to 1$ khi $m \to \infty$.

$H$ là tổng trực giao của các không gian con đóng $H_1, H_2, \dots$ nếu chúng đôi một trực giao và các tổng hữu hạn của các phần tử của chúng trù mật trong $H$. Khi đó mỗi $v \in H$ là một tổng hội tụ $\sum_j v_j$, ở đó $v_j$ là hình chiếu trực giao của $v$ trên $H_j$.

::: lemma lem:pewe-subspace (Các không gian con hữu hạn chiều) {lean="none: chứng minh cần định lý phổ cho các toán tử compact tự liên hợp, mà Mathlib không có"}
Cho $H \ne \{0\}$ là một biểu diễn unita của một nhóm compact $G$. Khi đó $H$ có một không gian con bất biến khác $\{0\}$ và có số chiều hữu hạn.
:::

::: proof
Với $k \in C(G)$ và $v \in H$, cho $\pi(k)v \in H$ là vectơ với
$$ \langle u, \pi(k)v \rangle = \int_G k(g)\,\langle u, gv \rangle \, dg \qquad \text{với mọi } u \in H . $$ {#eq:pewe-integrated}
Nó tồn tại theo @thm:hilb-riesz-frechet, vì sau khi lấy liên hợp, tích phân tuyến tính theo $u$, và giá trị tuyệt đối của nó nhiều nhất là $\lVert k \rVert_\infty\lVert u \rVert\,\lVert v \rVert$. Vậy $\lVert \pi(k)v \rVert \le \lVert k \rVert_\infty\lVert v \rVert$. Phép thế $g \to a^{-1}g$ cho $a\,\pi(k)v = \pi(L_ak)v$.

Cố định $v$ với $\lVert v \rVert = 1$. Có một lân cận của $e$ mà trên đó $\operatorname{Re}\langle v, gv \rangle > \frac12$. Lấy một hàm liên tục $k \ge 0$ có tích phân $1$, triệt tiêu bên ngoài lân cận này. Khi đó $\operatorname{Re}\langle v, \pi(k)v \rangle \ge \frac12$, nên $\pi(k)v \ne 0$. Theo @thm:pewe-peter-weyl, có $\varphi \in \mathcal{R}(G)$ với $\lVert k - \varphi \rVert_\infty < \frac12$. Khi đó $\lVert \pi(k)v - \pi(\varphi)v \rVert < \frac12$, và $\pi(\varphi)v \ne 0$.

Viết $\varphi(g) = \langle p, gq \rangle$ với $p, q$ trong một biểu diễn $U$. Khi đó $L_a\varphi$ là $g \mapsto \langle ap, gq \rangle$. Vậy các vectơ $\pi(\psi)v$, ở đó $\psi(g) = \langle p', gq \rangle$ với $p' \in U$, tạo thành một không gian con bất biến của $H$. Số chiều của nó nhiều nhất là $\dim U$, và nó chứa $\pi(\varphi)v \ne 0$.
:::

::: theorem thm:pewe-unitary (Các biểu diễn unita của các nhóm compact) {lean="none: chứng minh cần định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $H$ là một biểu diễn unita của một nhóm compact $G$ trên một không gian Hilbert khả li.

1. $H$ là tổng trực giao của hữu hạn hoặc đếm được không gian con bất biến bất khả quy có số chiều hữu hạn.
2. Với $V \in \widehat G$, số các không gian con này đẳng cấu với $V$ là số chiều của không gian $\operatorname{Hom}_G(V, H)$ gồm các $G$-ánh xạ $V \to H$. Vậy nó không phụ thuộc vào cách chọn tổng.
:::

::: proof
1\. Cho $S$ là tổng của mọi không gian con bất biến hữu hạn chiều của $H$. Bao đóng của $S$ bất biến, và phần bù trực giao của nó cũng vậy. Nếu phần bù này không phải là $\{0\}$, nó sẽ chứa một không gian con bất biến hữu hạn chiều $\ne \{0\}$ theo @lem:pewe-subspace. Đây là một mâu thuẫn, nên $S$ trù mật.

$H$ khả li, nên có một dãy $s_1, s_2, \dots$ trong $S$ trù mật trong $H$. Mỗi $s_n$ nằm trong một không gian con bất biến hữu hạn chiều $F_n$. Cho $E_0 = \{0\}$ và $E_n = F_1 + \dots + F_n$. Phần bù trực giao của $E_{n-1}$ trong $E_n$ là một không gian con bất biến có số chiều hữu hạn, nên nó là một tổng trực giao của các không gian con bất khả quy (@sec:pewe-orthogonality). Tất cả các không gian con này với $n = 1, 2, \dots$ đôi một trực giao, và các tổng hữu hạn của chúng chứa mỗi $s_n$.

2\. Cho $H_1, H_2, \dots$ là các không gian con ấy, và cho $T \colon V \to H$ là một $G$-ánh xạ. Hợp thành của nó với phép chiếu lên $H_j$ là một $G$-ánh xạ. Theo bổ đề Schur, hợp thành này là $0$ nếu $H_j \not\cong V$, và là tích $c_jS_j$ của một số và một phép đẳng cự cố định $S_j \colon V \to H_j$ nếu $H_j \cong V$. Vậy $\lVert Tv \rVert^2 = \sum_j |c_j|^2\lVert v \rVert^2$. Nếu có hữu hạn $j$ như vậy thì các số $c_j$ là tùy ý, và số chiều là số các chỉ số đó. Nếu có vô hạn thì các $S_j$ độc lập tuyến tính, và số chiều là vô hạn.
:::

Ta gọi số này là bội của $V$ trong $H$.

::: example ex:pewe-regular (Biểu diễn chính quy)
Cố định $V \in \widehat G$ và $v \in V$. Hàm $\varphi_{v,w}$ thỏa mãn $R_a\varphi_{v,w} = \varphi_{v,aw}$. Vậy $w \mapsto \varphi_{v,w}$ là một $G$-ánh xạ từ $V$ vào $L^2(G)$. Với một cơ sở trực chuẩn $e_1, \dots, e_d$ của $V$, các ảnh ứng với $v = e_1, \dots, e_d$ là các hàng của khối của $V$ trong @fig:pewe-blocks. Chúng trực giao, và mỗi hàng đẳng cấu với $V$. Vậy $V$ có bội $d_V$ trong biểu diễn chính quy.
:::

Với các nhóm không compact, định lý sai. Nhóm $\mathbb{R}$ tác động lên $L^2(\mathbb{R})$ bởi $(R_ah)(x) = h(x + a)$. Một không gian con bất biến hữu hạn chiều $\ne \{0\}$ sẽ chứa một vectơ riêng chung $h$ của các $R_a$, vì các toán tử này giao hoán. Các trị riêng của một toán tử unita có giá trị tuyệt đối $1$, nên $|h|$ sẽ là hằng số hầu khắp nơi. Nhưng một hằng số khác $0$ không thuộc $L^2(\mathbb{R})$.

::: check chk:pewe-unitary
1. Biểu diễn tầm thường xuất hiện bao nhiêu lần trong $L^2(G)$, và nó ở đâu?
2. Cho $U(1)$ tác động lên $L^2(\mathbb{R}^2)$ bởi phép quay. Mô tả không gian mọi $f$ với $f(R_t^{-1}x) = e^{imt}f(x)$, ở đó $R_t$ là phép xoay góc $t$.
3. Chứng minh của @lem:pewe-subspace dùng ở đâu việc $G$ compact?
:::
