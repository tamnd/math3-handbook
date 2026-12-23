---
title: "Thủ thuật Weyl"
source: content/G12-lie-groups/04-lie-correspondence/08-lcor-unitary-trick.md
source_hash: "23604005"
translator: agent
reviewed_by: ""
---

Bước đi từ $\mathfrak{sl}(2, \mathbb{R})$ đến $\mathfrak{sl}(2, \mathbb{C})$ trong chứng minh vừa rồi cũng dùng được cho các dạng thực khác. Với dạng compact $\mathfrak{su}(n)$, nó nối các biểu diễn của một nhóm compact với các biểu diễn của một nhóm phức. Weyl đã dùng điều này vào năm 1925.

Một biểu diễn $\Phi \colon SL(n, \mathbb{C}) \to GL(V)$ trên một không gian phức hữu hạn chiều là chỉnh hình nếu các phần tử của $\Phi(g)$ là các hàm chỉnh hình của các phần tử của $g$, theo nghĩa của @def:gliea-complex-lie-group. Điều này xảy ra đúng khi $d\Phi_I$ tuyến tính phức: vi phân tại $g$ là $gZ \mapsto \Phi(g) \, d\Phi_I(Z)$.

::: proposition prop:lcor-unitary-trick (Các biểu diễn của $SU(n)$ và của $SL(n, \mathbb{C})$) {lean="none: chứng minh cần phép lấy tích phân các đồng cấu đại số Lie, mà thư viện này chưa phát biểu"}
Cho $n \ge 2$, và cho $V$ là một không gian vectơ phức hữu hạn chiều. Phép thu hẹp và phép lấy vi phân cho các song ánh giữa:

- các biểu diễn chỉnh hình của $SL(n, \mathbb{C})$ trên $V$;
- các biểu diễn liên tục của $SU(n)$ trên $V$;
- các biểu diễn tuyến tính phức của $\mathfrak{sl}(n, \mathbb{C})$ trên $V$;
- các biểu diễn tuyến tính thực của $\mathfrak{su}(n)$ trên $V$.

Bốn biểu diễn tương ứng với nhau có cùng các không gian con bất biến. Mỗi biểu diễn thuộc bốn loại này là một tổng trực tiếp của các biểu diễn bất khả quy.
:::

::: proof
*Các đại số.* Theo @eq:gliea-skew-hermitian, mỗi $Z \in \mathfrak{sl}(n, \mathbb{C})$ là $X + iY$ với $X, Y \in \mathfrak{su}(n)$ duy nhất. Vậy một biểu diễn tuyến tính thực $\varphi$ của $\mathfrak{su}(n)$ có đúng một mở rộng tuyến tính phức $\varphi_{\mathbb{C}}(X + iY) = \varphi(X) + i\varphi(Y)$. Nó giữ móc Lie, vì hai vế của $\varphi_{\mathbb{C}}([Z, Z']) = [\varphi_{\mathbb{C}}(Z), \varphi_{\mathbb{C}}(Z')]$ là song tuyến tính phức và bằng nhau với $Z, Z' \in \mathfrak{su}(n)$. Vậy nó là một biểu diễn của $\mathfrak{sl}(n, \mathbb{C})$.

*Các nhóm.* Nhóm $SU(n)$ đơn liên (@thm:gsub-pi1-classical). Vậy phép lấy vi phân là một song ánh từ các biểu diễn trơn của $SU(n)$ đến các biểu diễn của $\mathfrak{su}(n)$ (@thm:lcor-integrate), và mỗi biểu diễn liên tục đều trơn (@thm:gexp-continuous-smooth). Theo @thm:gsub-polar, $SL(n, \mathbb{C})$ vi phôi với tích của $SU(n)$ và một không gian vectơ thực. Vậy nó cũng đơn liên. Do đó mỗi $\varphi_{\mathbb{C}}$ tích phân được thành một biểu diễn $\Phi$ của $SL(n, \mathbb{C})$, và biểu diễn này chỉnh hình vì $\varphi_{\mathbb{C}}$ tuyến tính phức. Thu hẹp của $\Phi$ lên $SU(n)$ có vi phân $\varphi$. Vậy bốn tập song ánh với nhau.

*Các không gian con bất biến.* Cho $W \subseteq V$ là một không gian con. Nếu một nhóm liên thông giữ $W$ thì đại số của nó cũng vậy, bằng cách lấy đạo hàm của $t \mapsto F(\exp tX)w$. Nếu đại số giữ $W$ thì các ảnh của ánh xạ mũ cũng vậy, và chúng sinh ra nhóm. Và $\varphi$ giữ $W$ đúng khi $\varphi_{\mathbb{C}}$ cũng vậy, vì $W$ là một không gian con phức. Đại số $\mathfrak{sl}(n, \mathbb{C})$ nửa đơn (@ex:kill-semisimple), nên theo @thm:ssla-weyl các biểu diễn của nó là tổng của các biểu diễn bất khả quy. Theo phần đầu của bước này, điều đó cũng đúng với ba loại kia.
:::

Weyl đã đi theo chiều ngược lại. Với một nhóm compact, ta có được một tích vô hướng bất biến bằng một phép lấy trung bình trên nhóm, và điều này cho các phần bù của các không gian con bất biến. Mệnh đề mang chúng sang $\mathfrak{sl}(n, \mathbb{C})$. Tên gọi “thủ thuật unita” chỉ bước này.

::: example ex:lcor-su2-reps (Các biểu diễn của $SU(2)$ và $SO(3)$)
Cho $V_m$ là không gian các đa thức thuần nhất bậc $m$ của hai biến $z_1, z_2$, có số chiều $m + 1$. Nhóm $SL(2, \mathbb{C})$ tác động bởi $(gf)(z) = f(g^{-1}z)$, và tác động này chỉnh hình. Theo @prop:lcor-unitary-trick, không gian $V_m$ bất khả quy dưới $SU(2)$ đúng khi nó bất khả quy dưới $\mathfrak{sl}(2, \mathbb{C})$.

Thật vậy, biểu diễn này bất khả quy. Các ma trận đường chéo $\operatorname{diag}(a, a^{-1})$ tác động lên $z_1^jz_2^{m - j}$ bởi $a^{m - 2j}$, và các số này khác nhau với một $a$ thích hợp. Vậy một không gian con bất biến khác không $W$ chứa một đơn thức. Phần tử $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ của đại số tác động bởi $-z_2\partial/\partial z_1$, và chuyển vị của nó tác động bởi $-z_1\partial/\partial z_2$. Chúng dẫn từ một đơn thức đến mọi đơn thức khác. Vậy $W = V_m$. Theo @thm:sltw-classification, đây là mọi biểu diễn bất khả quy của $\mathfrak{sl}(2, \mathbb{C})$, và do đó của $SU(2)$.

Phần tử $-1 \in SU(2)$ tác động lên $V_m$ bởi $(-1)^m$. Theo @cor:lcor-descend, biểu diễn $V_m$ đến từ $SO(3)$ đúng khi $m$ chẵn. Vậy các biểu diễn phức bất khả quy của $SO(3)$ có các số chiều $1, 3, 5, \dots$, mỗi số chiều một biểu diễn.
:::

::: pitfall pit:lcor-holomorphic (Chỉ các biểu diễn chỉnh hình)
Nhóm $SL(2, \mathbb{C})$ có nhiều biểu diễn hơn nếu ta không đòi hỏi chúng chỉnh hình. Ánh xạ $g \mapsto \bar g$ là một biểu diễn như vậy trên $\mathbb{C}^2$. Trên $SU(2)$, nó đẳng cấu với $g \mapsto g$, nhưng trên $SL(2, \mathbb{C})$ thì không, vì các vết $\overline{\operatorname{tr} g}$ và $\operatorname{tr} g$ là các hàm khác nhau.
:::

::: check chk:lcor-unitary-trick
1. Những bước nào của chứng minh cần $SU(n)$ và $SL(n, \mathbb{C})$ đơn liên?
2. Mệnh đề có đúng với $U(1)$ và $\mathbb{C}^\times$ thay cho $SU(n)$ và $SL(n, \mathbb{C})$, đối với hai nhóm, không?
3. Những $V_m$ nào là biểu diễn của $SO(3)$ có số chiều nhỏ hơn $6$?
:::
