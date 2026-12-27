---
title: "Các mức năng lượng"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/06-hflw-levels.md
source_hash: "18bb98cd"
translator: agent
reviewed_by: ""
---

Một nghiệm của dòng của $H$ ở lại trong một tập mức $\{ H = c \}$ nếu $H$ không phụ thuộc vào thời gian. Trong mục này ta cố định mức và quên hàm đi. Đường đi của các quỹ đạo vẫn còn thấy được.

Một *siêu mặt* $S$ trong $(M, \omega)$ là một đa tạp con nhúng có số chiều $2n - 1$. Với $x \in S$, phần bù $(T_xS)^\omega$ là một đường thẳng, và nó nằm trong $T_xS$. Để thấy điều này, cho $v$ sinh ra đường thẳng đó. Khi đó $T_xS$ là phần bù của $v$, và $\omega(v, v) = 0$.

::: definition def:hflw-characteristic (Các đường đặc trưng) {lean="none: Mathlib has no foliations and no symplectic manifolds"}
Cho $S$ là một siêu mặt trong $(M, \omega)$. Đường thẳng $\ell_x = (T_xS)^\omega \subseteq T_xS$ là hạt nhân của $\omega|_S$ tại $x$. Các đường cong liên thông cực đại trong $S$ tiếp xúc với các đường thẳng này là các đường đặc trưng của $S$. Chúng cùng nhau tạo thành **phân lá đặc trưng của siêu mặt**.
:::

Cho $c$ là một giá trị chính quy của $H$ mà mức $\{ H = c \}$ của nó khác rỗng. Theo @thm:sie-regular-level-set, mức này là một siêu mặt, và ta gọi nó là một *mức chính quy*. Về mặt địa phương, mỗi siêu mặt có dạng này.

::: proposition prop:hflw-characteristics (Các quỹ đạo của một mức) {lean="none: Mathlib has no foliations and no symplectic manifolds"}
Cho $S$ là một mức chính quy của $H$.

1. $X_H$ tiếp xúc với $S$, không có không điểm trên $S$, và sinh ra $\ell_x$ tại mỗi $x \in S$. Vậy các quỹ đạo của $X_H$ trên $S$ là các đường đặc trưng.
2. Cho $K$ là một hàm khác không đổi trên $S$ và có $dK \ne 0$ tại mỗi điểm của $S$. Khi đó $X_K = gX_H$ trên $S$ với một hàm trơn $g$ không có không điểm. Các quỹ đạo của $K$ trên $S$ là cùng những đường cong đó. Số $|g|$ là tỉ số của các tốc độ, và dấu của $g$ cho biết các chiều chuyển động có như nhau hay không.
:::

::: proof
Với $v \in T_xS = \ker dH_x$ ta có $\omega(X_H, v) = dH(v) = 0$. Vậy $X_H(x) \in \ell_x$, và nó khác $0$ vì $dH_x \ne 0$. Một đường cong tích phân cực đại của một trường sinh ra các đường thẳng là một đường cong cực đại tiếp xúc với chúng. Đây là phần 1. Trong phần 2, các dạng $dK_x$ và $dH_x$ có cùng hạt nhân $T_xS$, nên $dK_x = g(x)\,dH_x$ với $g(x) \ne 0$. Hàm $g$ trơn, vì trong một bản đồ nó là một thương của các thành phần với mẫu số khác không. Khi đó trường của $K$ là $gX_H$ tại các điểm của $S$. Theo phần 1 cho cả hai hàm, các quỹ đạo của cả hai là các đường đặc trưng.
:::

@fig:hflw-levels cho thấy điều này trong mặt phẳng. Dòng của $H$ đi qua mỗi điểm của đường tròn với cùng một tốc độ. Dòng của $K$ chạy trên cùng đường tròn đó và chậm ở chỗ các mức của $K$ cách xa nhau.

::: figure fig:hflw-levels {fig=g16-hflw-levels width=0.95}
Hai hàm trên $\mathbb{R}^2$ với mức chung $|z| = 1$, vẽ thành đường tròn nét đậm. Các đường cong mảnh là các mức khác. (a) $H = \frac12|z|^2$ với trường $X_H$ trên đường tròn. (b) $K = (H - \frac12)(1 + \frac12q)$ với trường $X_K = (1 + \frac12q)X_H$ trên đường tròn. Các chiều như nhau, còn độ dài của các mũi tên thì khác nhau.
:::

Vậy sự tồn tại của một quỹ đạo đóng trên $S$ là một tính chất của $S$ chứ không phải của $H$. Chu kỳ thì phụ thuộc vào $H$.

## Thể tích trên một mức

::: proposition prop:hflw-level-volume (Thể tích bất biến) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Cho $S$ là một mức chính quy của $H$. Có đúng một dạng $\sigma_S$ bậc $2n - 1$ trên $S$ sao cho $\omega^n = dH \wedge \sigma$ tại các điểm của $S$ với mỗi dạng $\sigma$ ở gần $S$ có thu hẹp là $\sigma_S$. Nó khác $0$ tại mọi điểm. Nếu $S$ compact, thì dòng của $X_H$ trên $S$ tồn tại với mọi thời điểm và giữ nguyên $\sigma_S$.
:::

::: proof
Chọn một mêtric Riemann trên $M$. Ở gần $S$, trường $Y = \nabla H/|\nabla H|^2$ thỏa mãn $dH(Y) = 1$. Vì $dH \wedge \omega^n = 0$, quy tắc tích của $i_Y$ cho $\omega^n = dH \wedge i_Y\omega^n$. Vậy $\sigma = i_Y\omega^n$ là một cách chọn. Với các vectơ $v_2, \dots, v_{2n}$ trong $T_xS = \ker dH_x$ và một dạng $\sigma$ bất kỳ bậc $2n - 1$ ta có
$$ (dH \wedge \sigma)(Y, v_2, \dots, v_{2n}) = \sigma(v_2, \dots, v_{2n}) . $$ {#eq:hflw-level-form}
Vậy $\omega^n = dH \wedge \sigma$ tại $x$ xác định thu hẹp $\sigma_S$ của $\sigma$ trên $T_xS$. Nếu $v_2, \dots, v_{2n}$ là một cơ sở của $T_xS$, thì cùng với $Y$ nó là một cơ sở của $T_xM$. Vậy vế trái khác $0$, và $\sigma_S$ khác $0$ tại mọi điểm. Ngược lại, @eq:hflw-level-form cho thấy mỗi $\sigma$ có thu hẹp $\sigma_S$ thỏa mãn phương trình, vì cả hai vế là $2n$-dạng.

Cho $S$ compact. Trường $X_H$ trên $S$ là đầy đủ (@thm:vff-compact-complete). Ở gần $S$ và với $|t|$ nhỏ, dòng $\varphi_t$ giữ nguyên $\omega^n$ và $H$. Vậy $\omega^n = dH \wedge \varphi_t^*\sigma$, và tính duy nhất cho $\varphi_t^*\sigma_S = \sigma_S$. Khi đó điều này đúng với mọi $t$, nhờ phép hợp thành.
:::

Trên một mức trong $\mathbb{R}^{2n}$, thể tích này là diện tích thông thường của siêu mặt chia cho $|\nabla H|$, sai khác hệ số $n!$.

::: corollary cor:hflw-recurrence (Sự hồi quy trên một mức) {lean="none: Mathlib has recurrence for measure-preserving maps, but no invariant volume on a level"}
Cho $S$ là một mức chính quy compact của $H$ với dòng $\varphi_t$, cho $U \subseteq S$ mở và khác rỗng, và cho $T > 0$. Khi đó có một số nguyên $k \ge 1$ với $\varphi_{kT}(U) \cap U \ne \emptyset$.
:::

::: proof
Ta định hướng $S$ bằng $\sigma_S$. Các tập $\varphi_{jT}(U)$, $j = 0, 1, 2, \dots$, đều có cùng thể tích, và thể tích này dương. Thể tích của $S$ hữu hạn. Vậy có hai tập cắt nhau, chẳng hạn ứng với $i < j$. Áp dụng $\varphi_{-iT}$ cho một điểm chung, và lấy $k = j - i$.
:::

Đây là định lý Poincaré cho một mức. Trong @thm:hmec-poincare-recurrence, C8 có định lý này cho các tập mở bị chặn của $\mathbb{R}^{2n}$, và cùng lập luận đó cho thấy hầu như mọi điểm quay lại gần chính nó. Nhưng quay lại gần thì yếu hơn khép lại.

## Có một quỹ đạo đóng không?

Mỗi mức chính quy compact có chứa một quỹ đạo đóng không? Trong số chiều $2$ thì có, vì một mức compact là một hợp hữu hạn của các đường tròn không chứa không điểm nào của $X_H$. Trong số chiều $4$, ví dụ tiếp theo cho thấy một đa tạp đóng có thể có một mức không có quỹ đạo đóng nào.

::: example ex:hflw-linear-flow (Một mức không có quỹ đạo đóng)
Trên $T^4 = \mathbb{R}^4/\mathbb{Z}^4$ với các tọa độ $x_1, \dots, x_4$ cho
$$ \omega = dx_2 \wedge dx_1 + (dx_3 - \sqrt2\,dx_2) \wedge (dx_4 - \sqrt3\,dx_2) , \qquad v = (0, 1, \sqrt2, \sqrt3) . $$ {#eq:hflw-irrational-form}
Các hệ số là hằng, nên $\omega$ đóng. Hơn nữa $\omega^2 = 2\,dx_2 \wedge dx_1 \wedge dx_3 \wedge dx_4 \ne 0$, nên $\omega$ là symplectic. Các dạng $dx_3 - \sqrt2\,dx_2$ và $dx_4 - \sqrt3\,dx_2$ bằng $0$ trên $v$, và $dx_2(v) = 1$. Do đó $i_v\omega = dx_1$.

Cho $H = \frac{1}{2\pi}\sin 2\pi x_1$. Khi đó $X_H = \cos(2\pi x_1)\,v$. Mức $H = 0$ gồm hai xuyến $T^3$, cho bởi $x_1 = 0$ và $x_1 = \frac12$, và trên chúng $X_H$ lần lượt là $v$ và $-v$. Một quỹ đạo đóng với chu kỳ $T > 0$ sẽ cho $Tv \in \mathbb{Z}^4$. Khi đó $T$ và $\sqrt2\,T$ là số nguyên, và điều này là không thể vì $\sqrt2$ vô tỉ. Vậy mức chính quy compact này không có quỹ đạo đóng nào. Thật ra mỗi quỹ đạo trù mật trong xuyến của nó, theo @prop:larn-weyl.
:::

Với $\omega_0$ và cùng hàm đó, các quỹ đạo trên mức là đóng: khi đó $X_H$ là một bội của trường tọa độ của tọa độ ghép cặp với $x_1$. Vậy dạng symplectic là quan trọng, chứ không chỉ mức. Trong $\mathbb{R}^{2n}$ mọi dạng đóng đều khớp và cách dựng này là không thể. Ở đó câu hỏi khó hơn. Năm 2003 Ginzburg và Gürel đã đưa ra một hàm thuộc lớp $C^2$ trên $\mathbb{R}^4$, là một ánh xạ riêng, với một mức chính quy không có quỹ đạo đóng nào [@ginzburggurel2003]. Vậy với các hàm thuộc lớp $C^2$ cần có một điều kiện trên $S$. Chương 8 nghiên cứu các siêu mặt có một dạng tiếp xúc, và Chương 11 chỉ ra rằng với các hàm trơn trên $\mathbb{R}^{2n}$, nhiều mức ở gần một mức chính quy compact có một quỹ đạo đóng.

::: check chk:hflw-levels
1. Cho $H = \pi|z|^2$ trên $\mathbb{R}^{2n}$. Các đường đặc trưng của mặt cầu $|z| = r$ là gì, và các chu kỳ đối với $H$ và đối với $H^2$ là bao nhiêu?
2. Cho $S$ là một mức chính quy compact của $H$, và cho $X_H$ có chu kỳ $1$ trên toàn bộ $S$. Điều này có đúng với mỗi $K$ như trong @prop:hflw-characteristics không?
3. Với $n = 1$, chứng tỏ rằng $\sigma_S(X_H) = -1$. Vậy $|\int_S\sigma_S|$ là gì nếu $S$ là một đường tròn?
:::
