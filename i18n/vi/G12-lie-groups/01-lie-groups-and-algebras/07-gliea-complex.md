---
title: "Các nhóm phức và các dạng thực"
source: content/G12-lie-groups/01-lie-groups-and-algebras/07-gliea-complex.md
source_hash: "f8a383ce"
translator: agent
reviewed_by: ""
---

A9 đã tìm ra hai đại số Lie thực có cùng một phức hóa (@cor:kill-real-forms). Điều mới ở đây là các nhóm phức, hai đại số đó xem như các tập ma trận trong $\mathfrak{sl}(2, \mathbb{C})$, và một định lý giải thích vì sao các nhóm compact không phải là nhóm phức.

Một ánh xạ trơn giữa các tập mở của $\mathbb{C}^m$ và $\mathbb{C}^n$ là chỉnh hình nếu vi phân của nó tại mỗi điểm là tuyến tính phức.

::: definition def:gliea-complex-lie-group (Nhóm Lie phức)
Một **nhóm Lie phức** là một nhóm Lie $G$ với các bản đồ đến các tập mở của $\mathbb{C}^n$ phủ $G$, sao cho các phép đổi bản đồ, phép nhân và phép nghịch đảo đều chỉnh hình.
:::

::: lean def:gliea-complex-lie-group
:::

Khi đó $\mathfrak{g} = T_eG$ là một không gian vectơ phức. Mỗi $C_g$ chỉnh hình, nên $\operatorname{Ad}(g)$ tuyến tính phức. Theo @eq:gliea-ad, móc $[X, Y]$ tuyến tính phức theo $Y$, và do đó cũng theo $X$. Vậy $\mathfrak{g}$ là một đại số Lie phức.

Các nhóm $GL(n, \mathbb{C})$, $SL(n, \mathbb{C})$, $O(n, \mathbb{C})$ và $Sp(2n, \mathbb{C})$ là các nhóm phức. Tổng quát hơn, cho $G$ là một nhóm con đóng của $GL(n, \mathbb{C})$ có đại số Lie $\mathfrak{g}$ là một không gian con phức của $M(n, \mathbb{C})$. Các ánh xạ $X \mapsto he^X$, với $h \in G$ và $X$ gần $0$ trong $\mathfrak{g}$, là các ánh xạ ngược của các bản đồ. Một phép đổi bản đồ là $X \mapsto \log(h'^{-1}he^X)$. Nó chỉnh hình, vì $\exp$ là một chuỗi lũy thừa và $\log$ là ánh xạ ngược của nó ở gần $I$. Lập luận đó cũng dùng được cho phép nhân và phép nghịch đảo. Với $U(n)$, đại số Lie không phải là một không gian con phức: nếu cả $X$ và $iX$ đều phản Hermite thì $X = 0$.

::: definition def:gliea-real-form (Dạng thực)
Cho $\mathfrak{h}$ là một đại số Lie phức. Một **dạng thực** của $\mathfrak{h}$ là một đại số Lie con thực $\mathfrak{g}$ với $\mathfrak{h} = \mathfrak{g} \oplus i\mathfrak{g}$ như một không gian vectơ thực.
:::

::: lean def:gliea-real-form
:::

Khi đó $X + iY \mapsto X + iY$ là một đẳng cấu từ [[complexification|phức hóa]] $\mathfrak{g}_{\mathbb{C}}$ đến $\mathfrak{h}$. Chẳng hạn, $\mathfrak{u}(n)$ là một dạng thực của $\mathfrak{gl}(n, \mathbb{C})$, vì
$$ X = \tfrac12 (X - X^*) + i \cdot \tfrac{1}{2i} (X + X^*) , $$ {#eq:gliea-skew-hermitian}
và cả $X - X^*$ và $\frac1i(X + X^*)$ đều phản Hermite. $\mathfrak{gl}(n, \mathbb{R})$ là một dạng thực khác của cùng đại số đó.

::: proposition prop:gliea-two-real-forms (Hai dạng thực của $\mathfrak{sl}(2, \mathbb{C})$) {lean="none: thư viện này có định nghĩa của dạng thực, nhưng không có kết quả này"}
$\mathfrak{su}(2)$ và $\mathfrak{sl}(2, \mathbb{R})$ là các dạng thực của $\mathfrak{sl}(2, \mathbb{C})$, và chúng không đẳng cấu với nhau. Các dạng Killing của chúng có ký số $(0, 3)$ và $(2, 1)$.
:::

::: proof
Phần thực và phần ảo của một ma trận phức có vết $0$ thì có vết $0$, nên $\mathfrak{sl}(2, \mathbb{R})$ là một dạng thực. Nếu $\operatorname{tr} X = 0$ thì cả hai phần trong @eq:gliea-skew-hermitian có vết $0$, và tổng là trực tiếp vì $\mathfrak{su}(2) \cap i\mathfrak{su}(2) = 0$. Vậy $\mathfrak{su}(2)$ là một dạng thực.

Một cơ sở của một dạng thực $\mathfrak{g}$ là một cơ sở phức của $\mathfrak{h}$, và trong cơ sở đó $\operatorname{ad} X$ có cùng ma trận cho cả hai. Vậy [[killing-form|dạng Killing]] của $\mathfrak{g}$ là thu hẹp của dạng Killing của $\mathfrak{sl}(2, \mathbb{C})$. Theo @prop:kill-sl-n, đó là $\kappa(X, Y) = 4\operatorname{tr}(XY)$. Với $X$ trong đại số thứ nhất và trong đại số thứ hai,
$$ \begin{aligned} X &= \begin{pmatrix} ix & y + iz \\ -y + iz & -ix \end{pmatrix} , & \kappa(X, X) &= -8(x^2 + y^2 + z^2) ; \\ X &= \begin{pmatrix} x & y + z \\ y - z & -x \end{pmatrix} , & \kappa(X, X) &= 8(x^2 + y^2 - z^2) . \end{aligned} $$
Các đại số Lie thực đẳng cấu với nhau có các dạng Killing cùng ký số (@prop:kill-iso). @fig:gliea-real-forms cho thấy hai dạng này.
:::

::: figure fig:gliea-real-forms {fig=g12-gliea-real-forms width=1.0}
Các tập mức của dạng Killing trong các tọa độ $x, y, z$ của chứng minh. (a) $\mathfrak{su}(2)$: $\kappa = -8$ là một mặt cầu, và không có tập mức nào với giá trị lớn hơn $0$. (b) $\mathfrak{sl}(2, \mathbb{R})$: $\kappa = 8$ là một mặt hyperboloid một tầng, $\kappa = -8$ có hai tầng, và $\kappa = 0$ là mặt nón nằm giữa chúng.
:::

@exr:gliea-sl2-real-forms cho thấy không có dạng thực nào khác, sai khác một đẳng cấu. Các nhóm khác nhau theo cùng cách: $SU(2)$ compact còn $SL(2, \mathbb{R})$ thì không. Một dạng thực compact sẽ là công cụ chính của Chương 10.

::: proposition prop:gliea-compact-complex (Các nhóm phức compact là abel) {lean="none: chứng minh cần biểu diễn phụ hợp của một nhóm Lie, mà Mathlib không có"}
Một nhóm Lie phức compact liên thông là abel.
:::

::: proof
Cho $G$ là một nhóm như vậy, cho $X \in \mathfrak{g}$ và đặt $D = \operatorname{ad} X$. Với $z \in \mathbb{C}$, $\operatorname{ad}(zX) = zD$. Vậy @thm:gliea-ad cho
$$ f(z) = \operatorname{Ad}(\exp zX) = e^{zD} = \sum_{k=0}^\infty \frac{z^k}{k!} D^k . $$
Các giá trị $f(z)$ nằm trong tập compact $\operatorname{Ad}(G)$. Vậy có một hằng số $M$ chặn giá trị tuyệt đối của mọi phần tử ma trận của $f(z)$, với mọi $z$. Trên đường tròn $z = re^{i\theta}$, chuỗi hội tụ đều, và ta có thể lấy tích phân từng số hạng:
$$ \frac{1}{2\pi} \int_0^{2\pi} f(re^{i\theta}) \, e^{-i\theta} \, d\theta = rD . $$
Vậy các phần tử của $rD$ có giá trị tuyệt đối không quá $M$ với mỗi $r > 0$, và $D = 0$. Do đó $\mathfrak{g}$ abel, và $G$ abel theo @cor:gliea-center.
:::

Với $n \ge 2$, $U(n)$ compact, liên thông và không abel. Vậy không cách chọn bản đồ nào làm cho nó thành một nhóm Lie phức. Đường tròn có số chiều lẻ $1$. Xuyến $\mathbb{C}/(\mathbb{Z} + i\mathbb{Z})$ là một nhóm Lie phức compact.

::: check chk:gliea-complex
1. Có phải $\{ X \in \mathfrak{sl}(2, \mathbb{C}) : X \text{ là tam giác trên} \}$ là một dạng thực của $\mathfrak{sl}(2, \mathbb{C})$ không?
2. Dạng thực nào của $\mathfrak{gl}(1, \mathbb{C}) = \mathbb{C}$ là đại số Lie của $U(1)$? $\mathbb{C}$ có bao nhiêu dạng thực như các tập con, và bao nhiêu sai khác một đẳng cấu?
3. Chứng minh của @prop:gliea-compact-complex hỏng ở chỗ nào với $SL(2, \mathbb{C})$?
:::
