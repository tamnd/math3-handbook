---
title: "Các điều kiện chính quy của ràng buộc"
source: content/C17-convex-analysis/04-fenchel-rockafellar/04-frdl-qualification.md
source_hash: "0d9ba272"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, cho $f = \iota_M$ và $g = \iota_N$ với $M = \{ x_2 = 0 \}$ và $N = \{ x_1 = x_2 \}$. Không hàm nào trong hai hàm liên tục tại một điểm thuộc miền hữu hiệu của hàm kia, nên @thm:frdl-fenchel-rockafellar không áp dụng được. Thế nhưng bài toán đối ngẫu có nghiệm. Với $z = (1, 0)$, $(f + g)^*(z) = \sigma_{\{0\}}(z) = 0$. Ở đây $f^* = \iota_{M^\perp}$ và $g^* = \iota_{N^\perp}$, và $z = (0, 1) + (1, -1)$ với hai phần lần lượt thuộc $M^\perp$ và $N^\perp$. Vậy $f^*(y) + g^*(z - y) = 0$ với $y = (0, 1)$. Lý do là $\operatorname{dom} f - \operatorname{dom} g = M + N$ là cả mặt phẳng. Mục này biến nhận xét đó thành một định lý trên các không gian Banach. Công cụ của nó là định lý Robinson-Ursescu, một định lý ánh xạ mở cho các ánh xạ đa trị lồi.

## Định lý Robinson-Ursescu

Một ánh xạ đa trị $\Phi$ từ $X$ vào $Y$ đặt tương ứng mỗi $x \in X$ với một tập $\Phi(x) \subseteq Y$. Đồ thị của nó là $\{ (x, y) : y \in \Phi(x) \}$, và miền giá trị của nó là $\Phi(X) = \bigcup_x \Phi(x)$. Với $S \subseteq X$, đặt $\Phi(S) = \bigcup_{x \in S} \Phi(x)$. Hình cầu mở bán kính $\delta$ quanh $x$ là $B(x, \delta)$, và $B_Y$ là hình cầu đơn vị mở của $Y$.

::: theorem thm:frdl-robinson-ursescu (Định lý Robinson-Ursescu) {lean="none: Mathlib không có ánh xạ đa trị với đồ thị lồi"}
Cho $X$ và $Y$ là các không gian Banach, và cho $\Phi$ là một ánh xạ đa trị từ $X$ vào $Y$ có đồ thị lồi đóng. Cho $y_0$ thuộc phần trong đại số (@def:csep-core) của miền giá trị $\Phi(X)$, và cho $y_0 \in \Phi(x_0)$. Khi đó $y_0$ là một điểm trong của $\Phi(B(x_0, \delta))$ với mọi $\delta > 0$. Nói riêng, $y_0$ là một điểm trong của $\Phi(X)$.
:::

Đây là **định lý Robinson-Ursescu** [@ursescu1975; @robinson1976]. Ý tưởng của chứng minh như sau: ảnh của một hình cầu qua $\Phi$ là một tập hút lồi, nên bao đóng của nó là một lân cận của $y_0$ theo @thm:csep-core. Sau đó các bước chia đôi bỏ được bao đóng, và đồ thị đóng giữ lại giới hạn.

::: proof
Thay đồ thị $G$ bằng $G - (x_0, y_0)$, rồi thay $\Phi(x)$ bằng $\Phi(\delta x)$. Đồ thị mới vẫn đóng và lồi, nên ta có thể lấy $x_0 = 0$, $y_0 = 0$ và $\delta = 1$. Cho $B$ là hình cầu đơn vị mở của $X$.

Bước 1: co giãn. Nếu $y \in \Phi(x)$ và $0 \le s \le 1$, thì $(s x, s y) = s (x, y) + (1 - s)(0, 0) \in G$. Vậy $s \, \Phi(S) \subseteq \Phi(s S)$ với mọi $S \subseteq X$.

Bước 2: $\Phi(B)$ là một tập hút lồi. Nó là ảnh của tập lồi $G \cap (B \times Y)$ qua $(x, y) \mapsto y$, nên nó lồi. Cho $y \in Y$. Vì $0 \in \operatorname{core} \Phi(X)$, có $t > 0$ và $x_1$ với $t y \in \Phi(x_1)$. Lấy $s \in (0, 1]$ với $s \lVert x_1 \rVert < 1$. Theo bước 1, $s t y \in \Phi(s x_1) \subseteq \Phi(B)$. Vì $\Phi(B)$ lồi và chứa $0$, nó chứa $\tau y$ với $0 \le \tau \le st$. Vậy $0 \in \operatorname{core} \Phi(B)$.

Bước 3: bao đóng. Tập $C = \overline{\Phi(B)}$ đóng và lồi, và $0 \in \operatorname{core} C$. Vì $Y$ đầy đủ, @thm:csep-core cho $0 \in \operatorname{int} C$: có một $r > 0$ với $r B_Y \subseteq \overline{\Phi(B)}$. Vậy mỗi $w$ với $\lVert w \rVert < r$ có một $y' \in \Phi(x')$ với $\lVert x' \rVert < 1$ và $\lVert w - y' \rVert < r/2$.

Bước 4: chuỗi. Cho $\lVert y \rVert < r/2$ và $w_0 = 2y$. Theo bước 3, lần lượt chọn $y_{k+1} \in \Phi(x_{k+1})$ với $\lVert x_{k+1} \rVert < 1$ và $\lVert w_k - y_{k+1} \rVert < r/2$, và đặt $w_{k+1} = 2 (w_k - y_{k+1})$, sao cho $\lVert w_{k+1} \rVert < r$. Bằng quy nạp ta được
$$ y = \sum_{k=1}^{n} 2^{-k} y_k + 2^{-n-1} w_n \qquad (n \ge 1) . $$
Vì $\lVert w_n \rVert < r$, chuỗi $\sum_k 2^{-k} y_k$ hội tụ về $y$. Vì $X$ đầy đủ, $x = \sum_k 2^{-k} x_k$ hội tụ, và $\lVert x \rVert \le \sum_k 2^{-k} \lVert x_k \rVert < 1$.

Bước 5: giới hạn thuộc đồ thị. Cho $s_n = \sum_{k=1}^n 2^{-k} = 1 - 2^{-n}$. Điểm $s_n^{-1} \sum_{k=1}^n 2^{-k} (x_k, y_k)$ là một tổ hợp lồi của các điểm của $G$, nên nó thuộc $G$. Khi $n \to \infty$, nó tiến tới $(x, y)$, và $G$ đóng. Vậy $y \in \Phi(x)$ với $x \in B$. Do đó $\frac{r}{2} B_Y \subseteq \Phi(B)$, và $0$ là một điểm trong của $\Phi(B)$.
:::

Bước 3 dùng tính đầy đủ của $Y$, thông qua định lý Baire, và bước 4 dùng tính đầy đủ của $X$. Với đồ thị của một toàn ánh tuyến tính bị chặn vào $Y$, định lý là định lý ánh xạ mở (@thm:omap-open-mapping); xem @exr:frdl-open-mapping.

Một trường hợp nhỏ cho thấy vai trò của phần trong đại số. Cho $\Phi(x) = [x^2, \infty)$ trên $X = Y = \mathbb{R}$. Đồ thị là trên đồ thị của $x^2$, và $\Phi(X) = [0, \infty)$. Điểm $y_0 = 1$ thuộc phần trong đại số, và nó là điểm trong của $\Phi(B(0, \delta)) = [0, \infty)$. Điểm $0 \in \Phi(0)$ không thuộc phần trong đại số, và nó không phải là điểm trong của $\Phi(X)$.

## Định lý Attouch-Brezis

Với một tập $S$, viết $\operatorname{cone} S = \bigcup_{\lambda > 0} \lambda S$. [[infimal-convolution|Tích chập infimum]] $f^* \mathbin{\square} g^*$ gọi là chính xác tại $z$ nếu infimum trong $(f^* \mathbin{\square} g^*)(z) = \inf_y \big( f^*(y) + g^*(z - y) \big)$ đạt được, có thể với giá trị $+\infty$.

::: theorem thm:frdl-attouch-brezis (Định lý Attouch-Brezis) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $X$ là một không gian Banach và $f, g \in \Gamma_0(X)$. Giả sử rằng
$$ V = \operatorname{cone} (\operatorname{dom} f - \operatorname{dom} g) $$ {#eq:frdl-attouch-brezis}
là một không gian con tuyến tính đóng của $X$. Khi đó
$$ \inf_{x \in X} \big( f(x) + g(x) \big) = \max_{y \in X^*} \big( -f^*(y) - g^*(-y) \big) , $$
và với mọi $z \in X^*$ ta có $(f + g)^*(z) = (f^* \mathbin{\square} g^*)(z)$, với infimum đạt được.
:::

Giả thiết về @eq:frdl-attouch-brezis là **điều kiện Attouch-Brezis** [@attouchbrezis1986]. Với $V = X$, nó nói rằng $0 \in \operatorname{core} (\operatorname{dom} f - \operatorname{dom} g)$. Nếu $g$ liên tục tại một điểm của $\operatorname{dom} f$, thì $V = X$. Vậy với $A = I$ và các hàm trong $\Gamma_0$, định lý này bao hàm @thm:frdl-fenchel-rockafellar trên một không gian Banach.

Ý tưởng của chứng minh như sau: định lý Robinson-Ursescu, áp dụng cho một ánh xạ dựng từ hai trên đồ thị, chặn trên hàm giá trị trên một hình cầu của $V$. Sau đó @thm:frdl-stability cho một dưới gradient trên $V$, và định lý Hahn-Banach thác triển nó lên $X$.

::: proof
Cho $S = \operatorname{dom} f - \operatorname{dom} g$, một tập con lồi khác rỗng của $V$.

Bước 1: $0 \in S$. Với $s \in S$, $-s \in V$ cho $\lambda > 0$ và $s' \in S$ với $-s = \lambda s'$, và $0 = \frac{1}{1 + \lambda} s + \frac{\lambda}{1 + \lambda} s' \in S$. Vậy có một $x_0$ thuộc $\operatorname{dom} f \cap \operatorname{dom} g$. Ngoài ra $0$ thuộc phần trong đại số của $S$ trong $V$: mỗi $u \in V$ là $\lambda s$ với $s \in S$, nên $t u \in S$ với $0 \le t \le 1/\lambda$.

Bước 2: chặn hàm giá trị trên $V$. Trên không gian Banach $E = X \times \mathbb{R} \times X \times \mathbb{R}$, với chuẩn $\lVert x \rVert + \lvert a \rvert + \lVert w \rVert + \lvert b \rvert$, định nghĩa ánh xạ đa trị vào $V$
$$ \Phi(x, a, w, b) = \{ x - w \} \ \text{nếu } (x, a) \in \operatorname{epi} f \text{ và } (w, b) \in \operatorname{epi} g , \qquad \Phi(x, a, w, b) = \emptyset \ \text{trong trường hợp khác} . $$
Ở đây $V$ là một không gian Banach, vì nó đóng. Đồ thị của $\Phi$ lồi, và nó đóng vì các trên đồ thị đóng (@prop:lcvf-closure). Miền giá trị là $S$, và $0 \in \Phi(x_0, f(x_0), x_0, g(x_0))$. Theo bước 1 và @thm:frdl-robinson-ursescu với $\delta = 1$, có một $\rho > 0$ với tính chất sau: mỗi $u \in V$ với $\lVert u \rVert < \rho$ có dạng $x - w$ với $f(x) \le a < f(x_0) + 1$ và $g(w) \le b < g(x_0) + 1$.

Bước 3: nghiệm đối ngẫu. Cho $v(u) = \inf_x \big( f(x) + g(x - u) \big)$ trên $X$, hàm giá trị của $F(x, u) = f(x) + g(x - u)$. Với $u$ như trong bước 2, $x - u = w$, nên $v(u) \le f(x) + g(w) < f(x_0) + g(x_0) + 2$. Ngoài ra $v = +\infty$ bên ngoài $S$, nên cũng vậy bên ngoài $V$. Cho $p = v(0)$. Nếu $p = -\infty$, đối ngẫu yếu cho giá trị $-\infty$ tại mọi $y$. Giả sử $p$ hữu hạn. Áp dụng phần 2 của @thm:frdl-stability cho hạn chế của $F$ trên $X \times V$, với $U = V$ và $Y = V^*$. Nó cho $\tilde y \in V^*$ với $v(u) \ge p + \langle u, \tilde y \rangle$ với mọi $u \in V$. Theo định lý Hahn-Banach (@thm:hahn-dominated, với cận $\lVert \tilde y \rVert \lVert \cdot \rVert$), $\tilde y$ thác triển được thành một $y \in X^*$. Khi đó $v(u) \ge p + \langle u, y \rangle$ trên $V$, và cả bên ngoài $V$, nơi $v = +\infty$, nên $y \in \partial v(0)$ trong $X$. Theo phần 1 của @thm:frdl-stability, với $U = X$, và theo chứng minh của @thm:frdl-fenchel-rockafellar với $A = I$, ta được $-f^*(y) - g^*(-y) = p$.

Bước 4: công thức tổng. Cho $z \in X^*$, và cho $f_z(x) = f(x) - \langle x, z \rangle$. Khi đó $f_z \in \Gamma_0(X)$, $\operatorname{dom} f_z = \operatorname{dom} f$, và $f_z^*(y) = f^*(y + z)$. Bước 3 áp dụng cho $f_z$ và $g$ cho
$$ -(f + g)^*(z) = \inf_x \big( f_z(x) + g(x) \big) = \max_y \big( -f^*(y + z) - g^*(-y) \big) . $$
Với $y' = y + z$, vế phải là $-\min_{y'} \big( f^*(y') + g^*(z - y') \big)$.
:::

Vậy có một $y$ cho $(f + g)^*(z) = f^*(y) + g^*(z - y)$; khi $(f + g)^*(z) = +\infty$, mọi $y$ đều cho đẳng thức này. Khi không có điều kiện nào, @cor:lcvf-sum-conjugate chỉ cho $(f + g)^* = \operatorname{cl} (f^* \mathbin{\square} g^*)$.

## Khi không gian con không đóng

Không thể bỏ giả thiết $V$ đóng. Trong $\ell^2$, cho
$$ M = \{ x : x_{2n} = 0 \text{ với mọi } n \} , \qquad N = \{ x : x_{2n} = 2^{-n} x_{2n-1} \text{ với mọi } n \} , $$
là hai không gian con đóng, $f = \iota_M$ và $g = \iota_N$. Khi đó $M \cap N = \{0\}$ và $(f + g)^* = 0$. Các linh hóa tử là $M^\perp = \{ z : z_{2n-1} = 0 \}$ và $N^\perp = \{ z : z_{2n-1} = -2^{-n} z_{2n} \}$, nên $f^* \mathbin{\square} g^* = \iota_{M^\perp + N^\perp}$. Cho $z_{2n-1} = 2^{-n}$ và $z_{2n} = 0$. Nếu $z = a + b$ với $a \in M^\perp$ và $b \in N^\perp$, thì $b_{2n-1} = 2^{-n}$ và $b_{2n} = -1$ với mọi $n$, và dãy này không thuộc $\ell^2$. Vậy $(f + g)^*(z) = 0 < +\infty = (f^* \mathbin{\square} g^*)(z)$. Ở đây $V = M + N$ trù mật, vì $M^\perp \cap N^\perp = \{0\}$, nhưng không đóng: điểm có $x_{2n} = 1/n$ và $x_{2n-1} = 0$ sẽ đòi hỏi phần thuộc $N$ có các tọa độ lẻ $2^n / n$. Bao đóng của $f^* \mathbin{\square} g^*$, hàm chỉ của một tập trù mật, bằng $0$, đúng như @cor:lcvf-sum-conjugate đòi hỏi.

## Trong hữu hạn chiều

Trên $\mathbb{R}^n$ ta có thể bỏ tính đóng, và điều kiện được đặt trên các phần trong tương đối (@def:cvxs-relative-interior). Với một hàm đa diện, tức là một hàm có trên đồ thị là một tập đa diện (@def:cvxs-polyhedron), chỉ riêng miền hữu hiệu là đủ.

::: proposition prop:frdl-relative-interior (Phần trong tương đối và hàm đa diện) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f, g \colon \mathbb{R}^n \to (-\infty, +\infty]$ chính thường và lồi. Giả sử một trong hai điều sau đúng:

1. $\operatorname{ri} \operatorname{dom} f \cap \operatorname{ri} \operatorname{dom} g \ne \emptyset$;
2. $g$ là một hàm đa diện, và $\operatorname{ri} \operatorname{dom} f \cap \operatorname{dom} g \ne \emptyset$.

Khi đó $\inf (f + g) = \max_y \big( -f^*(y) - g^*(-y) \big)$.
:::

::: proof
Phần 1. Lấy $x_0 \in \operatorname{ri} \operatorname{dom} f \cap \operatorname{ri} \operatorname{dom} g$, rồi tịnh tiến sao cho $x_0$ về $0$. Việc này cộng $-\langle x_0, y \rangle$ vào $f^*(y)$ và $\langle x_0, y \rangle$ vào $g^*(-y)$, nên tổng của chúng không đổi. Khi đó $L_f = \operatorname{aff} \operatorname{dom} f$ và $L_g = \operatorname{aff} \operatorname{dom} g$ là các không gian con tuyến tính. Chọn một cơ sở $e_1, \dots, e_k$ của $L_f$ với các điểm $\pm e_i$ thuộc $\operatorname{dom} f$. Bao lồi của $0$ và các điểm này chứa $B(0, \rho) \cap L_f$ với một $\rho > 0$ nào đó. Theo tính lồi, trên bao lồi đó $f$ không vượt quá giá trị lớn nhất của nó tại $0$ và các điểm $\pm e_i$. Làm tương tự với $g$, sao cho $f \le K$ trên $B(0, \rho) \cap L_f$ và $g \le K$ trên $B(0, \rho) \cap L_g$. Ánh xạ tuyến tính $(a, b) \mapsto a - b$ từ $L_f \times L_g$ lên $V = L_f + L_g$ có một nghịch đảo phải tuyến tính $R$, với $\lVert R u \rVert \le c \lVert u \rVert$. Với $u \in V$ có $c \lVert u \rVert < \rho$, viết $R u = (a, b)$. Khi đó $u = a - b$ và $v(u) \le f(a) + g(a - u) = f(a) + g(b) \le 2K$. Ngoài ra $v = +\infty$ bên ngoài $\operatorname{dom} f - \operatorname{dom} g \subseteq V$. Bây giờ bước 3 của chứng minh của @thm:frdl-attouch-brezis áp dụng được nguyên văn. Thác triển của $\tilde y$ từ $V$ lên $\mathbb{R}^n$ là $\tilde y \circ P$, với $P$ là phép chiếu trực giao lên $V$.

Phần 2. Trước hết lấy $h \colon \mathbb{R}^m \to (-\infty, +\infty]$ chính thường và lồi, và một tập đa diện $Q = \{ z : M z \le c \}$ với $\operatorname{ri} \operatorname{dom} h \cap Q \ne \emptyset$. Ta chứng minh rằng $\inf_Q h = \max_w \big( -h^*(w) - \sigma_Q(-w) \big)$, trong đó $\sigma_Q$ là hàm liên hợp của $\iota_Q$. Khi đó $p = \inf_Q h < +\infty$; cho $p$ hữu hạn, vì trường hợp $p = -\infty$ là tầm thường. Viết $L = \operatorname{aff} \operatorname{dom} h = \{ z : E z = e \}$, và cho $Q_1 = Q \cap L$, một tập đa diện với $\inf_{Q_1} h = p$.

Lấy $z_0 \in \operatorname{ri} \operatorname{dom} h \cap Q$ và $z_1 \in \operatorname{ri} Q_1$, điểm này tồn tại theo @sec:cvxs-hulls. Với $t > 0$ nhỏ, điểm $z_t = (1 - t) z_0 + t z_1$ thuộc $L$ và nằm gần $z_0$, nên thuộc $\operatorname{ri} \operatorname{dom} h$. Theo nguyên lý đoạn thẳng (@lem:cvxs-segment) trong $\operatorname{aff} Q_1$, nó thuộc $\operatorname{ri} Q_1$. Phần 1 áp dụng cho $h$ và $\iota_{Q_1}$ cho $w$ với $-h^*(w) - \sigma_{Q_1}(-w) = p$. Cả hai số hạng đều hữu hạn.

Bây giờ $\sigma_{Q_1}(-w) = s$ là giá trị hữu hạn của bài toán quy hoạch tuyến tính cực đại hóa $\langle -w, z \rangle$ với ràng buộc $M z \le c$ và $E z = e$. Viết nó ở dạng chuẩn với $z = z^+ - z^-$ và một vectơ bù. Khi đó @thm:lpsx-duality cho $\lambda \ge 0$ và $\mu$ với $M^{\mathsf T} \lambda + E^{\mathsf T} \mu = -w$ và $\langle c, \lambda \rangle + \langle e, \mu \rangle = s$. Đặt $w' = w + E^{\mathsf T} \mu$. Vì $E z = e$ trên $\operatorname{dom} h$, ta được $h^*(w') = h^*(w) + \langle e, \mu \rangle$. Với $M z \le c$, $\langle z, -w' \rangle = \langle M z, \lambda \rangle \le \langle c, \lambda \rangle$, nên $\sigma_Q(-w') \le \langle c, \lambda \rangle$. Do đó
$$ -h^*(w') - \sigma_Q(-w') \ge -h^*(w) - \langle e, \mu \rangle - \langle c, \lambda \rangle = -h^*(w) - s = p , $$
và đối ngẫu yếu làm cho đây là một đẳng thức.

Bây giờ cho $h(x, t) = f(x) + t$ trên $\mathbb{R}^n \times \mathbb{R}$ và $Q = \operatorname{epi} g$. Khi đó $\operatorname{ri} \operatorname{dom} h = \operatorname{ri} \operatorname{dom} f \times \mathbb{R}$ gặp $Q$, và $\inf_Q h = \inf (f + g)$. Ngoài ra $h^*(y, \tau) = f^*(y) + \iota_{\{1\}}(\tau)$ và $\sigma_Q(-y, -1) = \sup_x \big( {-\langle x, y \rangle} - g(x) \big) = g^*(-y)$. Vậy nghiệm đối ngẫu $(y, 1)$ cho $-f^*(y) - g^*(-y) = \inf (f + g)$.
:::

Phần 1 không dùng tính đóng, vì @thm:frdl-stability không cần tính đóng. Trong phần 2, cấu trúc đa diện thay cho $\operatorname{ri} \operatorname{dom} g$, thông qua đối ngẫu của quy hoạch tuyến tính và tính đóng của các nón hữu hạn sinh (@prop:cvxs-cone-closed).

::: check chk:frdl-qualification
Trong $\mathbb{R}^2$, cho $f = \iota_{\{ x_2 = 0 \}}$ và $g = \iota_{\{ x_2 \ge x_1^2 \}}$, và cho $z = (1, 0)$. (a) Tính $(f + g)^*(z)$, và chứng minh rằng $(f^* \mathbin{\square} g^*)(z) = 0$ không đạt được. (b) Giả thiết nào của @thm:frdl-attouch-brezis và của @prop:frdl-relative-interior không đúng?
:::
