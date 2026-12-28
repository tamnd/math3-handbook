---
title: "Các đa tạp con đối đẳng hướng"
source: content/G16-symplectic-geometry/06-reduction/03-redu-coisotropic.md
source_hash: "a4f9f305"
translator: agent
reviewed_by: ""
---

Mức của một ánh xạ mômen có một hạt nhân trong dạng hạn chế của nó. Trước hết ta nghiên cứu điều này khi không có nhóm. Cho $C$ là một đa tạp con nhúng của đa tạp symplectic $(M, \omega)$ với $\dim M = 2n$, và cho $\omega_C$ là hạn chế của $\omega$ trên $C$. Giả sử $C$ là [[coisotropic-submanifold|đối đẳng hướng]]: $(T_xC)^\omega \subseteq T_xC$ với mỗi $x \in C$. Khi đó hạt nhân của $\omega_C$ tại $x$ là
$$ K_x = (T_xC)^\omega , \qquad \dim K_x = 2n - \dim C = \operatorname{codim} C $$ {#eq:redu-kernel-field}
theo @prop:slin-complement. Vậy hạt nhân có cùng số chiều $r = \operatorname{codim} C$ tại mỗi điểm.

## Các lá

::: proposition prop:redu-coisotropic (Hạt nhân là khả tích) {lean="none: Mathlib has no Frobenius theorem"}
Cho $C$ là một đa tạp con đối đẳng hướng có đối chiều $r$. Các không gian $K_x$ tạo thành một [[distribution-on-manifold|phân bố]] trơn và đối hợp có hạng $r$ trên $C$. Vậy qua mỗi điểm của $C$ có đúng một lá đi qua, một đa tạp con dìm liên thông với các không gian tiếp xúc $K_x$.
:::

::: proof
Ở gần một điểm của $C$ lấy một bản đồ lát cắt của $M$ (@thm:sie-slice-chart). Nó cho các hàm $f_1, \dots, f_r$ có các vi phân độc lập sao cho $C$ là tập $f_1 = \dots = f_r = 0$. Cho $X_i$ là trường Hamilton của $f_i$. Với $x \in C$ và $v \in T_xC$ ta có $\omega(X_i, v) = df_i(v) = 0$. Vậy $X_i(x) \in K_x$. $r$ vectơ $X_i(x)$ là độc lập, nên chúng là một cơ sở của $K_x$. Chúng phụ thuộc trơn vào $x$, và chúng tiếp xúc với $C$ vì $K_x \subseteq T_xC$.

Hàm $\omega(X_j, X_i) = df_j(X_i)$ bằng $0$ trên $C$. Theo @prop:hflw-commutator, trường $[X_i, X_j]$ thỏa mãn $\omega([X_i, X_j], v) = d(\omega(X_j, X_i))(v) = 0$ với $v \in T_xC$. Vậy $[X_i, X_j]$ nằm trong $K$ tại các điểm của $C$. Các trường tiếp xúc với $C$ có móc tiếp xúc với $C$, và có thể tính móc này trong $C$. Vậy $K$ là đối hợp. Các lá tồn tại theo định lý Frobenius toàn cục (@thm:frb-global-frobenius), mà G4 phát biểu không kèm chứng minh.
:::

Nếu $C$ là một mức chính quy của một hàm $H$, thì $r = 1$, và các lá là các quỹ đạo của $X_H$ (@prop:hflw-characteristics). Nếu $C$ là Lagrange, thì $K_x = T_xC$, và các lá là các thành phần của $C$. Với $C = \{ p_1 = \dots = p_r = 0 \}$ trong $\mathbb{R}^{2n}$, các lá là các không gian con afin theo các hướng $q_1, \dots, q_r$.

## Không gian các lá

::: theorem thm:redu-leaf-space (Phép rút gọn của một đa tạp con đối đẳng hướng) {lean="none: Mathlib has no foliations and no symplectic manifolds"}
Cho $C$ là một đa tạp con đối đẳng hướng có đối chiều $r$ trong $(M, \omega)$. Cho $\rho \colon C \to B$ là một phép ngập toàn ánh lên một đa tạp $B$ mà các thớ của nó là các lá của $C$. Khi đó có đúng một $2$-dạng $\omega_B$ trên $B$ với $\rho^*\omega_B = \omega_C$. Nó là symplectic, và $\dim B = \dim M - 2r$.
:::

::: proof
Các thớ là các lá, nên hạt nhân của $d\rho_x$ là $K_x$. Vì $d\rho_x$ là toàn ánh, có nhiều nhất một dạng $\omega_B$.

*Sự tồn tại ở gần một điểm của $C$.* Ta dùng dạng địa phương của một phép ngập (@cor:sie-local-forms). Mỗi điểm của $C$ có một lân cận $W$ với các tọa độ $(u, y)$ mà trong đó $\rho$ là $(u, y) \mapsto u$ và $y$ chạy trong một hình cầu. Các trường $\partial_{y_j}$ nằm trong $K$, nên $i_{\partial_{y_j}}\omega_C = 0$. Theo công thức Cartan (@thm:dfm-cartan)
$$ \mathcal{L}_{\partial_{y_j}}\omega_C = d\,i_{\partial_{y_j}}\omega_C + i_{\partial_{y_j}}d\omega_C = 0 . $$ {#eq:redu-lie-leaf}
Vậy $\omega_C$ không chứa $dy_j$ nào, và các hệ số của nó không phụ thuộc vào $y$. Nó là dạng kéo lùi của một dạng $\beta_W$ trên tập mở $\rho(W)$.

*Các dạng địa phương trùng nhau.* Cho $x$ và $x'$ nằm trong cùng một thớ, phía trên $b \in B$. Thớ là liên thông, nên một đường đi trong thớ nối $x$ với $x'$. Hữu hạn tập như trên phủ đường đi này. Ta xếp chúng, có thể lặp lại, thành $W_1, \dots, W_k$ sao cho $W_i \cap W_{i+1}$ chứa một điểm $y_i$ của đường đi. Tại $y_i$ cả $\beta_{W_i}$ và $\beta_{W_{i+1}}$ đều kéo lùi thành $\omega_C$, và $d\rho$ là toàn ánh. Vậy hai dạng có cùng giá trị tại $b$. Do đó mọi $\beta_W$ với $b \in \rho(W)$ có một giá trị chung tại $b$, và gộp lại chúng là một dạng trơn $\omega_B$.

*Dạng là symplectic.* Từ $\rho^*d\omega_B = d\omega_C = 0$ ta được $d\omega_B = 0$. Ánh xạ $d\rho_x$ đồng nhất $T_bB$ với $T_xC/K_x$, và $\omega_B$ trở thành dạng của @prop:slin-reduction với $W = T_xC$. Vậy nó không suy biến, và số chiều là $2n - 2r$.
:::

Chứng minh cần các thớ liên thông. Cho $M$ là hai bản sao của mặt phẳng với các dạng $\omega_0$ và $2\omega_0$, và cho $C = M$. Khi đó $r = 0$ và các lá là các điểm. Ánh xạ $\rho$ từ $M$ đến một mặt phẳng có hai điểm trong mỗi thớ, và không dạng nào trên mặt phẳng kéo lùi thành cả hai dạng đó. Một thương theo một nhóm không gặp vấn đề này, vì nhóm chuyển thành phần này của một thớ đến thành phần kia và giữ nguyên $\omega$.

::: example ex:redu-cpn-leaves (Trở lại không gian xạ ảnh)
Cho $C = S^{2n+1}$ là mặt cầu đơn vị trong $\mathbb{C}^{n+1}$, tức là mức $\pi$ của $H = \pi\lvert z\rvert^2$. Các lá là các quỹ đạo của $X_H$, tức là các đường tròn $\{ e^{it}z \}$. Chúng là các thớ của phép ngập $S^{2n+1} \to \mathbb{C}P^n$. Vậy @thm:redu-leaf-space cho một dạng symplectic trên $\mathbb{C}P^n$, và đó là dạng $\omega_{\mathrm{FS}}$ của @prop:darb-fubini-study, mà với nó một đường thẳng có diện tích $\pi$. Trong Chương 2 ta đã kiểm tra bằng tay rằng dạng này được xác định tốt, đóng và không suy biến. Bây giờ cả ba điều suy ra từ định lý.
:::

## Khi không có không gian các lá

Định lý giả thiết rằng $B$ và $\rho$ tồn tại. Đây là một điều kiện mạnh. Trong mức $H = 0$ của @ex:hflw-linear-flow, mỗi lá trù mật trong một xuyến $T^3$. Một thớ của một phép ngập là đóng, nên các lá này không phải là các thớ của bất kỳ $\rho$ nào. Các lá cũng có thể đóng mà vẫn gây rắc rối.

::: example ex:redu-two-origins (Một mặt phẳng có hai gốc)
Cho $M = \mathbb{R}^4 \setminus \{0\}$ và $C = \{ p_2 = 0 \} \subset M$. Vậy $C$ là không gian các điểm $(q_1, p_1, q_2) \ne 0$, và các lá là các phần của các đường thẳng theo hướng $q_2$. Phía trên một điểm $(q_1, p_1) \ne (0, 0)$ có một đường thẳng. Phía trên $(0, 0)$ có hai lá, là các nửa đường thẳng $q_2 > 0$ và $q_2 < 0$. Các điểm $(q_1, p_1, 1)$ và $(q_1, p_1, -1)$ nằm trong cùng một lá nếu $(q_1, p_1) \ne 0$, và chúng tiến tới hai nửa đường thẳng khi $(q_1, p_1) \to 0$. Vậy hai nửa đường thẳng không có các lân cận rời nhau trong tập các lá. Tập các lá là một mặt phẳng có hai gốc. Nó không là Hausdorff.
:::

Một nhóm compact tác động tự do loại trừ cả hai tình huống này. Đó là lý do mục tiếp theo có một nhóm trong giả thiết.

::: check chk:redu-coisotropic
1. Cho $C = \{ q_1 = p_1 = 0 \}$ trong $\mathbb{R}^4$. $C$ có là đối đẳng hướng không? Hạt nhân của dạng hạn chế là gì?
2. Cho $C = \mathbb{R}^{2n-1} \times \{0\}$ là siêu mặt $p_n = 0$. Tìm $B$, $\rho$ và $\omega_B$.
3. Cho $C$ là một đa tạp con Lagrange compact và liên thông. $B$ và $\omega_B$ là gì?
:::
