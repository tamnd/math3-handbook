---
title: "Dung lượng của Hofer và Zehnder"
source: content/G16-symplectic-geometry/11-capacities-hofer/03-hofr-hofer-zehnder.md
source_hash: "2e9e1fa9"
translator: agent
reviewed_by: ""
---

Ở cuối Chương 10 ta đã gặp một số gắn với một tập mở: cận trên đúng của các giá trị lớn nhất của những hàm trên tập đó không có quỹ đạo đóng nhanh nào. Mục này biến số đó thành một dung lượng. Nó được định nghĩa trên mọi đa tạp symplectic, và nó nối các dung lượng với các quỹ đạo đóng.

## Các hàm chấp nhận được

Cho $(M, \omega)$ là một đa tạp symplectic có số chiều $2n$, và cho $X_H$ là trường của một hàm trơn $H \colon M \to \mathbb{R}$, với $\iota_{X_H}\omega = dH$.

::: definition def:hofr-hz-capacity (Dung lượng của Hofer và Zehnder) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Cho $U \subseteq M$ là tập mở. Một hàm trơn $H \colon M \to \mathbb{R}$ là *chấp nhận được* đối với $U$ nếu các điều sau đúng.

1. Giá của $H$ là compact và nằm trong $U$.
2. $0 \le H \le m(H)$, trong đó $m(H) = \max H$.
3. $H = m(H)$ trên một tập mở khác rỗng, và $H = 0$ trên một tập con mở khác rỗng của $U$.
4. Nếu một nghiệm $x$ của $x' = X_H(x)$ có $x(T) = x(0)$ với một $T \in (0, 1]$ nào đó, thì nghiệm đó là hằng.

**Dung lượng Hofer-Zehnder** của $U$ là $c_{HZ}(U) = \sup\{ m(H) : H \text{ chấp nhận được đối với } U \}$, với $\sup \emptyset = 0$. Với một tập tùy ý $A \subseteq M$, cho $c_{HZ}(A)$ là cận dưới đúng của $c_{HZ}(U)$ trên mọi tập mở $U \supseteq A$.
:::

Điều kiện 4 cấm các quỹ đạo đóng nhanh, tức là các quỹ đạo khép lại sau một thời gian nhiều nhất là $1$. Các quỹ đạo đóng chậm và các quỹ đạo hằng thì được phép. Nếu $M$ là đa tạp đóng, thì điều kiện 1 không nói gì với $U = M$. Khi đó cần có nửa sau của điều kiện 3, vì nếu không có nó thì một hàm hằng sẽ chấp nhận được với mỗi giá trị. @prop:hofr-hz-monotone chứng tỏ rằng với một tập mở $A$ hai định nghĩa cho cùng một số.

Vậy một dung lượng lớn có nghĩa là các hàm có dao độ lớn vẫn có thể có các quỹ đạo chậm. Ngược lại, mọi hàm vượt quá dung lượng đều có một quỹ đạo nhanh:

::: corollary cor:hofr-fast-orbit (Các hàm vượt quá dung lượng) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Cho $U \subseteq M$ là tập mở, và cho $H$ thỏa mãn các điều kiện từ 1 đến 3 của @def:hofr-hz-capacity với $m(H) > c_{HZ}(U)$. Khi đó $H$ có một nghiệm $x$ không phải là hằng với $x(T) = x(0)$ cho một $T \in (0, 1]$ nào đó.
:::

::: proof
Nếu không thì $H$ chấp nhận được, và $m(H) \le c_{HZ}(U)$.
:::

## Tính đơn điệu và tính bảo giác

::: proposition prop:hofr-hz-monotone (Vận chuyển các hàm chấp nhận được) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Cho $(M, \omega)$ và $(N, \sigma)$ là các đa tạp symplectic có số chiều $2n$, cho $U \subseteq M$ và $V \subseteq N$ là các tập mở, và cho $\varphi \colon U \to N$ là một đơn ánh trơn với $\varphi^*\sigma = \omega$ và $\varphi(U) \subseteq V$. Khi đó $c_{HZ}(U) \le c_{HZ}(V)$.
:::

::: proof
Cho $H$ chấp nhận được đối với $U$, với giá compact $S \subseteq U$. Đạo hàm của $\varphi$ khả nghịch, vì $\varphi^*\sigma = \omega$ không suy biến. Vậy $\varphi(U)$ là mở, và $\varphi^{-1} \colon \varphi(U) \to U$ là trơn. Đặt $K = H \circ \varphi^{-1}$ trên $\varphi(U)$ và $K = 0$ trên $N \setminus \varphi(S)$. Tập $\varphi(S)$ là compact và do đó đóng. Hai tập mở này phủ $N$, và trên giao của chúng cả hai định nghĩa đều cho $0$. Vậy $K$ là trơn.

Các điều kiện từ 1 đến 3 đúng với $K$ và $V$. Giá của $K$ là $\varphi(S) \subseteq V$. Hàm này có cùng các giá trị và cùng giá trị lớn nhất với $H$, và các tập mở mà trên đó $H = m(H)$ và $H = 0$ có ảnh là các tập mở. Với điều kiện 4, cho $y$ là một nghiệm của $y' = X_K(y)$ với $y(T) = y(0)$, $0 < T \le 1$, và giả sử $y$ không phải là hằng. Trường $X_K$ bằng $0$ trên tập mở $N \setminus \varphi(S)$. Vậy một nghiệm đi qua một điểm của tập này là hằng, và $y$ ở lại trong $\varphi(S)$. Phép tính ở @eq:hflw-transport trên $\varphi(U)$ cho $\varphi_*X_H = X_K$. Vậy $x = \varphi^{-1} \circ y$ là nghiệm của $x' = X_H(x)$, với $x(T) = x(0)$, và nó không phải là hằng. Điều này không thể xảy ra, vì $H$ chấp nhận được. Vậy $K$ chấp nhận được đối với $V$ với $m(K) = m(H)$.
:::

Nói riêng $c_{HZ}(U) \le c_{HZ}(V)$ nếu $U \subseteq V$. Vậy với một tập mở $A$, cận dưới đúng của @def:hofr-hz-capacity đạt được tại $U = A$, và hai định nghĩa trùng nhau.

::: theorem thm:hofr-hz (Dung lượng của Hofer và Zehnder) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Trên các tập con của $\mathbb{R}^{2n}$, ánh xạ $c_{HZ}$ là một dung lượng symplectic.
:::

::: proof
*Đơn điệu.* Cho $\varphi \colon U_0 \to \mathbb{R}^{2n}$ đặt $A$ vào $B$, với một tập mở $U_0 \supseteq A$. Cho $W \supseteq B$ là tập mở. Khi đó $V = U_0 \cap \varphi^{-1}(W)$ là mở, nó chứa $A$, và $\varphi$ đưa $V$ vào trong $W$. Theo @prop:hofr-hz-monotone $c_{HZ}(A) \le c_{HZ}(V) \le c_{HZ}(W)$. Cận dưới đúng theo $W$ cho $c_{HZ}(A) \le c_{HZ}(B)$.

*Bảo giác.* Cho $\lambda > 0$, cho $U$ là tập mở, và cho $H$ chấp nhận được đối với $U$. Đặt $H_\lambda(x) = \lambda^2H(x/\lambda)$. Khi đó $\nabla H_\lambda(x) = \lambda\nabla H(x/\lambda)$, vậy
$$ X_{H_\lambda}(x) = \lambda X_H(x/\lambda) . $$ {#eq:hofr-scaled-field}
Nếu $x$ là nghiệm của $x' = X_H(x)$, thì $y = \lambda x$ là nghiệm của $y' = \lambda X_H(y/\lambda) = X_{H_\lambda}(y)$, và ngược lại. Vậy các nghiệm của hai hệ tương ứng với nhau với cùng thời gian, và $H_\lambda$ chấp nhận được đối với $\lambda U$ với $m(H_\lambda) = \lambda^2m(H)$. Do đó $c_{HZ}(\lambda U) \ge \lambda^2c_{HZ}(U)$, và với $1/\lambda$ ta được đẳng thức. Các tập mở chứa $\lambda A$ là các tập $\lambda U$ với $U \supseteq A$, nên quy tắc này đúng với mỗi tập $A$.

*Hình trụ.* Cho $H$ chấp nhận được đối với $Z(1)$, và giả sử $m(H) > \pi$. Khi đó @thm:nsqz-periodic áp dụng được với $m = m(H)$. Nó cho một nghiệm với $x(1) = x(0)$ mà không phải là hằng. Điều này mâu thuẫn với điều kiện 4 khi $T = 1$. Vậy $c_{HZ}(Z(1)) \le \pi$.

*Hình cầu.* Cho $0 < m < \pi$. Chọn $w > 0$ với $\pi - 3w > m$ và $\pi > 4w$, và cho $g$ là hàm của @eq:nsqz-profile với $a = \pi$. Độ dốc của nó nằm trong $(-1, 0]$, nó bằng $m$ với $u \le w$, và nó bằng $0$ với $u \ge \pi - w$. Cho $G(z) = g(\pi|z|^2)$. Giá của nó là hình cầu compact $\{ \pi|z|^2 \le \pi - w \} \subset B^{2n}(1)$, nó bằng $m$ gần $0$, và nó bằng $0$ trên lớp vỏ mà $\pi - w < \pi|z|^2 < \pi$. Theo @eq:nsqz-radial-orbits mỗi nghiệm là $z(t) = e^{-2\pi ig'(u)t}z(0)$ với $u = \pi|z(0)|^2$. Nếu nó không phải là hằng, thì $g'(u) \ne 0$ và $z(0) \ne 0$. Với $0 < T \le 1$ số $g'(u)T$ nằm trong $(-1, 0)$, nên nó không phải là số nguyên, và $z(T) \ne z(0)$. Vậy $G$ chấp nhận được, và $c_{HZ}(B^{2n}(1)) \ge m$. Do đó
$$ \pi \le c_{HZ}(B^{2n}(1)) \le c_{HZ}(Z(1)) \le \pi . $$ {#eq:hofr-hz-normalized}
:::

Chứng minh chỉ cần định lý về các quỹ đạo đóng cho hình trụ. Trường hợp $n = 1$ cũng được bao gồm, vì @thm:nsqz-periodic đúng với $n \ge 1$. Với $n = 1$ ta còn biết nhiều hơn. Năm 1993 Siburg chứng minh rằng dung lượng của Hofer và Zehnder của một mặt liên thông là diện tích của nó [@siburg1993].

Theo @prop:hofr-ellipsoid dung lượng của Hofer và Zehnder của $E(a, b)$ với $a \le b$ là $a$. Đây là chu kỳ ngắn nhất của một quỹ đạo Reeb trên biên của nó. Vậy hàm trong @cor:hofr-fast-orbit và dòng trên biên thấy cùng một số. Trong @sec:hofr-orbits mối liên hệ này đi theo chiều ngược lại: một dung lượng hữu hạn cho các quỹ đạo đóng.

@fig:hofr-transport cho thấy phép vận chuyển của @prop:hofr-hz-monotone. Một ánh xạ symplectic đưa các mức của một hàm chấp nhận được đến các mức của một hàm chấp nhận được mới, và nó mang theo các quỹ đạo.

::: figure fig:hofr-transport {fig=g16-hofr-transport width=0.95}
(a) Sáu đường tròn mức của hàm xuyên tâm chấp nhận được $G$ trên đĩa $B^2(1)$. Hàm này là hằng trên đĩa nét đứt ở trong và bằng $0$ ở ngoài đường tròn nét đứt ngoài cùng. (b) Ảnh của chính các đường tròn này và của các đường tròn nét đứt dưới ánh xạ $(q, p) \mapsto (q, p + \frac12q^2)$, một ánh xạ giữ nguyên diện tích. Sáu đường cong nét liền là các mức của $K = G \circ \varphi^{-1}$, và mỗi đường là một quỹ đạo của $K$.
:::

::: check chk:hofr-hofer-zehnder
1. Cho $n = 1$ và $H(z) = g(\pi|z|^2)$ với $g(u) = \frac12(2 - u)$ với $u$ gần $1$. Tìm chu kỳ nhỏ nhất của quỹ đạo của $H$ trên đường tròn $\pi|z|^2 = 1$.
2. Chứng tỏ rằng $c_{HZ}(U) \ge c_{HZ}(V)$ sai với $U = B^2(1)$ và $V = B^2(2)$, và tìm cả hai số.
3. Điều kiện nào của @def:hofr-hz-capacity không được thỏa mãn với hàm $H = 1$ trên một mặt đóng?
:::
