---
title: "Các trường Killing"
source: content/G8-riemannian-geometry/12-bochner-method/05-boch-killing.md
source_hash: "0f9963c7"
translator: agent
reviewed_by: ""
---

Với các dạng điều hòa, độ cong xuất hiện với dấu $+$. Với các trường Killing, nó xuất hiện với dấu $-$, và phương pháp này dùng được khi $\operatorname{Ric} \le 0$.

## Công thức

::: lemma lem:boch-killing (Toán tử Laplace thô của một trường Killing)
Một [[killing-field|trường Killing]] $X$ thỏa mãn $\operatorname{div} X = 0$ và
$$ \nabla^*\nabla X = \operatorname{Ric}(X) , \qquad \tfrac12 \Delta|X|^2 = |\nabla X|^2 - \operatorname{Ric}(X, X) . $$ {#eq:boch-killing}
:::

::: proof
Theo @prop:lcc-killing, ánh xạ $v \mapsto \nabla_v X$ phản đối xứng tại mỗi điểm, nên vết của nó bằng $0$. Lấy một khung song song tại $p$. Lấy đạo hàm của $\langle \nabla_{e_i} X, e_j \rangle = -\langle \nabla_{e_j} X, e_i \rangle$ theo hướng $e_i$, và dùng @eq:boch-commute:
$$ \langle \nabla^2_{ii} X, e_j \rangle = -\langle \nabla^2_{ij} X, e_i \rangle = -\langle \nabla^2_{ji} X, e_i \rangle - \langle R(e_i, e_j) X, e_i \rangle . $$
Lấy tổng theo $i$. Vế trái cho $-\langle \nabla^*\nabla X, e_j \rangle$. Tổng thứ nhất ở vế phải là $-e_j(\operatorname{div} X) = 0$, và tổng thứ hai là $-\operatorname{Ric}(e_j, X)$. Công thức cuối là @eq:boch-rough.
:::

Trên $S^2$, trường quay $X = \partial_\theta$ có $|X|^2 = \sin^2\varphi = 1 - z^2$. Tại cực, $X = 0$ và $|\nabla X|^2 = 2$, vì ở đó $\nabla X$ là phép quay một góc $90°$. Mặt khác, $\frac12 \Delta(1 - z^2) = -|\nabla z|^2 - z \Delta z = 3z^2 - 1$, và giá trị tại cực là $2$. Vậy các dấu là đúng.

::: proposition prop:boch-killing-number (Số các trường Killing)
Cho $M$ liên thông. Một trường Killing $X$ được xác định bởi $X_p$ và $(\nabla X)_p$ tại một điểm $p$. Vậy các trường Killing của $M$ tạo thành một không gian có số chiều không quá $n + \frac12 n(n-1) = \frac12 n(n+1)$.
:::

::: proof
Giả sử $X_p = 0$ và $(\nabla X)_p = 0$. Dọc theo một đường trắc địa $\gamma$ xuất phát từ $p$, trường $X$ là một trường Jacobi với $J(0) = 0$ và $J'(0) = \nabla_{\gamma'(0)} X = 0$ (@prop:jac-killing). Vậy $X = 0$ dọc theo $\gamma$, và $X = 0$ gần $p$. Do đó tập các điểm mà tại đó $X$ và $\nabla X$ đều bằng $0$ là mở. Tập này cũng đóng, và $M$ liên thông. Vậy $X = 0$. Cặp $(X_p, (\nabla X)_p)$ nằm trong tích của $T_pM$ với không gian các ánh xạ phản đối xứng của $T_pM$.
:::

Các phép quay của $S^n$ cho $\frac12 n(n+1)$ trường Killing độc lập. Vậy cận này đạt được.

## Độ cong Ricci không dương

::: theorem thm:boch-killing (Định lý Bochner cho các trường Killing)
Cho $M$ là một đa tạp Riemann compact liên thông với $\operatorname{Ric} \le 0$.

1. Mỗi trường Killing là song song. Vậy các trường Killing tạo thành một không gian có số chiều không quá $n$.
2. Nếu $\operatorname{Ric}(v, v) < 0$ với mọi $v \ne 0$ tại một điểm, thì $0$ là trường Killing duy nhất.
3. Trong trường hợp 2, nhóm đẳng cự $\operatorname{Iso}(M)$ là hữu hạn.
:::

::: proof
1. Tích phân của @eq:boch-killing là
$$ \int_M |\nabla X|^2 \, dV_g = \int_M \operatorname{Ric}(X, X) \, dV_g \le 0 . $$ {#eq:boch-killing-integral}
Vậy $\nabla X = 0$. Giá trị tại một điểm xác định một trường song song.

2. Theo phần 1, độ dài $|X|$ là hằng, và cả hai vế của @eq:boch-killing-integral đều bằng $0$. Vậy $\operatorname{Ric}(X, X) = 0$ khắp nơi, và $X_p = 0$ tại điểm đã cho.

3. Ta dùng điều mà Mục 6.8 phát biểu mà không chứng minh: $\operatorname{Iso}(M)$ là một nhóm Lie tác động trơn lên $M$. Một nhóm con một tham số của nó là dòng của một trường $X$ trên $M$. Dòng này gồm các phép đẳng cự, nên $X$ là một trường Killing, và theo phần 2, $X = 0$. Vậy $\operatorname{Iso}(M)$ không có nhóm con một tham số nào ngoài nhóm tầm thường, và số chiều của nó là $0$. Theo @prop:hori-isometry-compact, nó compact. Một không gian compact rời rạc là hữu hạn.
:::

Ba trường hợp được vẽ trong @fig:boch-killing.

::: figure fig:boch-killing {fig=g8-boch-killing width=1.0}
Các đường cong tích phân của các trường Killing. (a) Mặt cầu có một không gian các trường Killing với số chiều $3$. Ở đây vẽ một trường quay. Trường này có hai không điểm, và độ dài của nó thay đổi. (b) Với một mặt xuyến tròn xoay, số chiều là $1$. Độ dài vẫn thay đổi. (c) Với xuyến phẳng, số chiều là $2$. Mọi trường Killing đều song song và có độ dài không đổi.
:::

::: example ex:boch-killing (Bốn mặt)
- Trên $S^2$, các trường Killing là các trường quay (@thm:tlie-killing-sphere). Mỗi trường có một không điểm, nên ngoài trường $0$ ra, không trường nào song song. Ở đây $\operatorname{Ric} > 0$.
- Một mặt xuyến tròn xoay có các trường Killing $c \, \partial_u$ (@ex:tlie-killing-tori). Chúng không song song. Điều này không mâu thuẫn, vì $K$ dương trên nửa ngoài.
- Trên xuyến phẳng, chúng song song, đúng như định lý khẳng định.
- Một mặt compact liên thông $\Sigma$ với $K < 0$ không có trường Killing nào ngoài $0$, và $\operatorname{Iso}(\Sigma)$ hữu hạn. Điều này đúng với mỗi giống $\ge 2$ khi ta lấy một mêtric hyperbolic (@cor:scc-genus), và đúng với mọi mêtric khác có $K < 0$.
:::

Nhóm hữu hạn này có thể lớn, và nó phụ thuộc vào mêtric. Một đa tạp với $\operatorname{Ric} < 0$ vẫn có thể có nhiều phép đẳng cự địa phương: không gian các trường Killing của $\mathbb{H}^n$ có cùng số chiều với không gian đó của $S^n$. Các trường này không đi xuống một thương compact.

::: check chk:boch-killing
1. Chứng minh rằng một đa tạp compact liên thông $M$ với $\operatorname{Ric} \le 0$ và một trường Killing $X \ne 0$ có $\chi(M) = 0$. Bạn có thể dùng khẳng định rằng một trường không có không điểm cho $\chi(M) = 0$.
2. Phần nào của chứng minh sai với $M = \mathbb{H}^n$?
3. Xét một tác động của đường tròn lên $\Sigma_2$ bằng các phép đẳng cự của một mêtric nào đó. Có thể có phần tử nào của đường tròn không tác động như ánh xạ đồng nhất không?
:::
