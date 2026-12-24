---
title: "Biến phân bậc nhất"
source: content/N20-geometric-measure-theory/10-varifolds-allard/03-vrfd-first-variation.md
source_hash: "5cc4b45e"
translator: agent
reviewed_by: ""
---

Một màng xà phòng ở trạng thái cân bằng nếu không có chuyển động nhỏ nào làm diện tích của nó nhỏ đi. Để kiểm tra điều này, ta dịch chuyển không gian bằng một trường vectơ và lấy đạo hàm của diện tích. @fig:vrfd-variation cho thấy một đường cong và ảnh của nó qua một chuyển động nhỏ.

Cho $X \in C_c^1(U; \mathbb{R}^n)$ là một trường vectơ. *Divergence của $X$ dọc theo mặt phẳng $S$* là
$$ \operatorname{div}_S X(x) = \operatorname{tr}(P_S \, DX(x)) = \sum_{i=1}^m \tau_i \cdot DX(x) \tau_i , $$ {#eq:vrfd-divergence}
trong đó $\tau_1, \dots, \tau_m$ là một cơ sở trực chuẩn của $S$. Với $m = n$, đây là divergence thông thường.

::: figure fig:vrfd-variation {fig=n20-vrfd-variation width=0.95}
(a) Một cung và ảnh của nó qua $\varphi_t = \mathrm{id} + tX$, với trường $tX$ được vẽ bằng các mũi tên. (b) Vectơ $\vec H$ của một đường tròn chỉ vào tâm. Một trường chỉ ra ngoài làm đường tròn dài hơn. (c) Với một đoạn thẳng, biến phân bậc nhất chỉ nhìn thấy hai đầu mút, với các vectơ đơn vị chỉ ra ngoài.
:::

::: theorem thm:vrfd-first-variation (Đạo hàm của khối lượng) {lean="none: Mathlib has no varifolds"}
Cho $V$ là một varifold $m$ chiều trong $U$, cho $X \in C_c^1(U; \mathbb{R}^n)$, và cho $K \subset U$ là một tập compact chứa giá của $X$. Với $|t|$ nhỏ, ánh xạ $\varphi_t(x) = x + tX(x)$ là một vi phôi từ $U$ lên chính nó với $\varphi_t(K) = K$, và
$$ \frac{d}{dt} \Big|_{t = 0} \lVert (\varphi_t)_\# V \rVert(K) = \int \operatorname{div}_S X(x) \, dV(x, S) . $$ {#eq:vrfd-first-variation}
:::

::: proof
*Các ánh xạ.* Mở rộng $X$ bằng $0$ ra $\mathbb{R}^n$. Nó thuộc lớp $C^1$ và có một hằng số Lipschitz $L$. Cho $|t| L < 1$. Khi đó $|\varphi_t(x) - \varphi_t(y)| \ge (1 - |t|L) |x - y|$, nên $\varphi_t$ là đơn ánh và đạo hàm của nó khả nghịch. Ảnh của $\mathbb{R}^n$ là mở theo định lý hàm ngược. Nó đóng, vì $|\varphi_t(x)| \to \infty$ khi $|x| \to \infty$. Vậy $\varphi_t$ là một vi phôi của $\mathbb{R}^n$. Nó là ánh xạ đồng nhất ở ngoài giá của $X$, do đó nó đưa giá này lên chính nó. Vậy nó đưa $K$ lên $K$ và $U$ lên $U$.

*Jacobi.* Cho $\tau_1, \dots, \tau_m$ là một cơ sở trực chuẩn của $S$. Khi đó $D\varphi_t \tau_i = \tau_i + t \, DX \tau_i$, và
$$ J_S \varphi_t(x)^2 = \det \big( \delta_{ij} + t (\tau_i \cdot DX \tau_j + \tau_j \cdot DX \tau_i) + t^2 \, DX\tau_i \cdot DX\tau_j \big) = 1 + 2t \operatorname{div}_S X(x) + t^2 R , $$
trong đó $|R|$ có một cận chỉ phụ thuộc vào $n$ và $\sup |DX|$, với $|t| \le 1$. Vậy $J_S \varphi_t(x) = 1 + t \operatorname{div}_S X(x) + t^2 R'$ với $|t|$ nhỏ, và $|R'| \le C$ với mọi $x$ và $S$.

*Khối lượng.* Theo @eq:vrfd-image và $\varphi_t^{-1}(K) = K$, ta có $\lVert (\varphi_t)_\# V \rVert(K) = \int_{K \times \mathbf{G}(n, m)} J_S \varphi_t(x) \, dV$. Đại lượng này là $\lVert V \rVert(K) + t \int \operatorname{div}_S X \, dV$ với sai số không quá $C t^2 \lVert V \rVert(K)$.
:::

Các chuyển động khác $\varphi_t = \mathrm{id} + tX + o(t)$, với $o(t)$ theo chuẩn $C^1$, cho cùng đạo hàm. Vậy luồng của $X$ cũng cho đạo hàm đó.

::: definition def:vrfd-first-variation (Biến phân bậc nhất) {lean="none: Mathlib has no varifolds"}
**Biến phân bậc nhất của một varifold** $V$ là ánh xạ tuyến tính
$$ \delta V(X) = \int \operatorname{div}_S X(x) \, dV(x, S) \qquad \text{với } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:vrfd-delta}
Với $W \subset U$ mở, cho $|\delta V|(W) = \sup \{ \delta V(X) : X \in C_c^1(W; \mathbb{R}^n), \, |X| \le 1 \}$. Biến phân bậc nhất là *bị chặn địa phương* nếu $|\delta V|(W) < \infty$ với mỗi tập mở $W \Subset U$. Nếu $\delta V = 0$ thì $V$ là một **varifold dừng**.
:::

Nếu $\delta V$ bị chặn địa phương thì nó mở rộng lên $C_c(U; \mathbb{R}^n)$ nhờ tính trù mật, và @thm:hcov-vector-riesz biểu diễn nó bằng một độ đo vectơ. Hữu ích nhất là trường hợp độ đo này có hàm mật độ đối với độ đo trọng lượng.

::: definition def:vrfd-mean-curvature (Độ cong trung bình suy rộng) {lean="none: Mathlib has no varifolds"}
Cho $\vec H \colon U \to \mathbb{R}^n$ là khả tích địa phương đối với $\lVert V \rVert$. Nếu
$$ \delta V(X) = - \int \vec H \cdot X \, d\lVert V \rVert \qquad \text{với mọi } X \in C_c^1(U; \mathbb{R}^n) , $$ {#eq:vrfd-mean-curvature}
thì $\vec H$ là **độ cong trung bình suy rộng** của $V$. Cho $\Lambda \ge 0$. Varifold $V$ có *độ cong trung bình bị chặn bởi $\Lambda$* nếu nó có một $\vec H$ như vậy với $|\vec H| \le \Lambda$ hầu khắp nơi đối với $\lVert V \rVert$.
:::

Vectơ $\vec H$ là duy nhất, sai khác một tập có độ đo không đối với $\lVert V \rVert$. Định nghĩa nói rằng $\delta V$ không có phần nào khác. Điều kiện độ cong trung bình bị chặn bởi $\Lambda$ tương đương với bất đẳng thức
$$ |\delta V(X)| \le \Lambda \int |X| \, d\lVert V \rVert \qquad \text{với mọi } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:vrfd-bounded-curvature}
Thật vậy, @eq:vrfd-bounded-curvature cho $|\delta V|(W) \le \Lambda \lVert V \rVert(W)$ với $W$ mở. Vậy độ đo của @thm:hcov-vector-riesz liên tục tuyệt đối đối với $\lVert V \rVert$, và hàm mật độ của nó không quá $\Lambda$ theo @thm:hcov-differentiation. Trong các chứng minh, ta ưa dùng @eq:vrfd-bounded-curvature hơn. Nó chuyển được qua giới hạn, và nó không nói $\vec H$ chỉ theo hướng nào.

## Các mặt trơn

Với một mặt trơn, dấu trong @eq:vrfd-mean-curvature cho vectơ thông thường. Cho $M \subset U$ là một đa tạp con đóng tương đối lớp $C^2$, có thể có biên $\partial M$. Cho $\tau_1, \dots, \tau_m$ là các trường tiếp xúc lớp $C^1$ ở gần $x \in M$, trực chuẩn tại mỗi điểm. *Vectơ độ cong trung bình* là
$$ \vec H = \Big( \sum_{i=1}^m D_{\tau_i} \tau_i \Big)^\perp , $$ {#eq:vrfd-smooth-curvature}
trong đó $\perp$ chỉ phần trực giao với $T_xM$. *Đối pháp tuyến ngoài* (outer conormal) $\nu$ tại một điểm của $\partial M$ là vectơ đơn vị tiếp xúc với $M$, trực giao với $\partial M$, và chỉ ra ngoài $M$.

::: proposition prop:vrfd-smooth (Biến phân bậc nhất của một mặt trơn) {lean="none: Mathlib has no varifolds"}
Với $V = \mathbf{v}(M)$ và $X \in C_c^1(U; \mathbb{R}^n)$, ta có
$$ \delta V(X) = - \int_M \vec H \cdot X \, d\mathcal{H}^m + \int_{\partial M} X \cdot \nu \, d\mathcal{H}^{m-1} . $$ {#eq:vrfd-smooth}
:::

::: proof
Cả hai vế đều tuyến tính theo $X$. Nhờ một phân hoạch đơn vị, ta có thể giả sử giá của $X$ nằm trong ảnh của một bản đồ $g \colon G \to M$ lớp $C^2$. Ở đây $G$ là mở trong $\mathbb{R}^m$ hoặc trong nửa không gian $u_m \ge 0$. Viết $X = X^T + X^\perp$ với phần tiếp xúc và phần trực giao với $M$. Cả hai thuộc lớp $C^1$ trên $M$.

*Phần pháp tuyến.* Từ $X^\perp \cdot \tau_i = 0$ ta được $\tau_i \cdot D_{\tau_i} X^\perp = - X^\perp \cdot D_{\tau_i} \tau_i$. Tổng theo $i$ là $\operatorname{div}_{T_xM} X^\perp = - X \cdot \vec H$. Đặc biệt, $\vec H$ không phụ thuộc vào cách chọn các trường $\tau_i$.

*Phần tiếp xúc.* Cho $g_{ij} = \partial_i g \cdot \partial_j g$, cho $(g^{ij})$ là ma trận nghịch đảo và $\gamma = \sqrt{\det(g_{ij})}$. Viết $X^T = \sum_i a_i \partial_i g$ với các hàm $a_i$ lớp $C^1$ và có giá compact trong $G$. Divergence dọc theo mặt phẳng tiếp xúc là
$$ \sum_{i, j} g^{ij} \, \partial_i X^T \cdot \partial_j g = \sum_i \partial_i a_i + \sum_k a_k \sum_{i,j} g^{ij} \, \partial_i \partial_k g \cdot \partial_j g = \sum_i \partial_i a_i + \sum_k a_k \frac{\partial_k \gamma}{\gamma} , $$
vì $\partial_k g_{ij} = \partial_i \partial_k g \cdot \partial_j g + \partial_j \partial_k g \cdot \partial_i g$ và $\partial_k \log \gamma = \frac12 \sum_{i,j} g^{ij} \partial_k g_{ij}$. Vậy tích phân trên $M$ là $\int_G \sum_i \partial_i(\gamma a_i) \, du$. Nó bằng $0$ nếu $G$ là mở trong $\mathbb{R}^m$. Trong nửa không gian, nó là $- \int_{\{u_m = 0\}} \gamma a_m \, du'$. Ở đó đối pháp tuyến ngoài là $\nu = - (g^{mm})^{-1/2} \sum_j g^{mj} \partial_j g$, nên $X \cdot \nu = - a_m (g^{mm})^{-1/2}$. Phần tử diện tích của $\partial M$ là $\gamma \sqrt{g^{mm}} \, du'$ theo quy tắc Cramer. Tích của chúng là $- \gamma a_m \, du'$.
:::

::: example ex:vrfd-circle (Một đường tròn và một đoạn thẳng)
*Đường tròn.* Cho $M$ là đường tròn bán kính $R$ quanh $0$ trong mặt phẳng. Với $\tau = (-\sin \frac{s}{R}, \cos \frac{s}{R})$ tại độ dài cung $s$, đạo hàm của $\tau$ là $\vec H = - \frac{x}{R^2}$. Nó chỉ vào tâm và có độ dài $\frac1R$. Để thử, lấy một trường $X$ bằng $x$ ở gần đường tròn. Khi đó $\operatorname{div}_S X = 1$, nên $\delta \mathbf{v}(M)(X) = 2\pi R$. Vế kia của @eq:vrfd-mean-curvature là $\int_M \frac{x}{R^2} \cdot x \, d\mathcal{H}^1 = 2\pi R$. Đây cũng là đạo hàm của độ dài $2\pi R(1 + t)$. Gói `varifolds` làm cùng phép thử đó với một đa giác có $2000$ đỉnh.

*Đoạn thẳng.* Cho $M$ là đoạn thẳng từ $a$ tới $b$ với vectơ đơn vị $\tau = \frac{b - a}{|b - a|}$. Ở đây $\vec H = 0$, còn $\nu = \tau$ tại $b$ và $\nu = -\tau$ tại $a$. Vậy
$$ \delta \mathbf{v}(M)(X) = X(b) \cdot \tau - X(a) \cdot \tau . $$ {#eq:vrfd-segment}
Trong một tập mở $U$ không chứa $a$ và $b$, đoạn thẳng là dừng. Trong $\mathbb{R}^2$ thì không, và nó cũng không có độ cong trung bình suy rộng: $\delta \mathbf{v}(M)$ có các khối lượng điểm tại $a$ và $b$, còn $\lVert \mathbf{v}(M) \rVert$ thì không có.
:::

::: example ex:vrfd-rays (Các tia và các nửa mặt phẳng có trọng số)
Cho $u_1, \dots, u_k$ là các vectơ đơn vị khác nhau trong $\mathbb{R}^n$, cho $\theta_i > 0$, và cho $V$ là tổng của các varifold $\mathbf{v}(\{ s u_i : s > 0 \}, \theta_i)$. Theo @eq:vrfd-segment, $\delta V(X) = - X(0) \cdot \sum_i \theta_i u_i$. Vậy $V$ là dừng khi và chỉ khi
$$ \sum_i \theta_i u_i = 0 . $$ {#eq:vrfd-balance}
Ba tia với góc $120°$ và hai đường thẳng cắt nhau có tính chất này. Một mạng gồm các đoạn thẳng có trọng số là dừng ở ngoài các đầu mút của nó khi và chỉ khi @eq:vrfd-balance đúng tại mỗi nút trong.

Trong $\mathbb{R}^3$, thay mỗi tia bằng nửa mặt phẳng $\{ s u_i + t e_3 : s > 0, \, t \in \mathbb{R} \}$ với $u_i \perp e_3$. Theo @eq:vrfd-smooth, biến phân bậc nhất là $- \int_{\mathbb{R}} X(t e_3) \cdot \sum_i \theta_i u_i \, dt$. Ba nửa mặt phẳng với các góc $120°$ là dừng. Không cần chọn mật độ $\theta$ hay định hướng nào trên cạnh chung, vì nó là một tập có độ đo không.
:::

::: example ex:vrfd-zigzag-variation (Biến phân bậc nhất của các đường răng cưa)
Tại mỗi điểm trong $2k - 1$ điểm góc bên trong của $Z_k$, hai vectơ đơn vị dọc theo các cạnh trực giao với nhau, nên tổng của chúng có độ dài $\sqrt2$. Do đó $|\delta \mathbf{v}(Z_k)|(\mathbb{R}^2) = (2k - 1) \sqrt2 + 2$, và đại lượng này không bị chặn. Giới hạn $V$ của @eq:vrfd-zigzag còn tệ hơn. Các ma trận $P_{S_+}$ và $P_{S_-}$ có tổng $1$, tức ma trận đơn vị. Vậy
$$ \delta V(X) = \frac{1}{\sqrt2} \int_0^1 (\partial_1 X_1 + \partial_2 X_2)(s, 0) \, ds . $$
Đạo hàm $\partial_2 X_2$ đi ngang qua đoạn thẳng và có thể lớn trong khi $|X| \le 1$. Vậy $\delta V$ không bị chặn địa phương.
:::

::: pitfall pit:vrfd-perpendicular (Vectơ này có trực giao với mặt không?)
Với một mặt trơn, $\vec H$ trực giao với mặt phẳng tiếp xúc. Với một varifold khả trường, điều này có thể sai. Lấy $\theta = e^{x}$ trên đường thẳng $\mathbb{R}$, với $m = n = 1$. Khi đó $\delta V(X) = \int X' e^x \, dx = - \int X e^x \, dx$, nên $\vec H = 1$, một vectơ tiếp xúc. Với các varifold *nguyên* có độ cong trung bình suy rộng, Brakke chứng minh rằng $\vec H$ trực giao với mặt hầu khắp nơi [@brakke1978]. Ta không dùng kết quả này. Mọi chứng minh dưới đây đều làm việc với @eq:vrfd-bounded-curvature.
:::

::: check chk:vrfd-first-variation
1. Tính $\operatorname{div}_S X$ cho một trường hằng $X = e$, và cho $X = \zeta e$ với một hàm $\zeta$.
2. Một đoạn thẳng có số bội $2$ trên nửa trái và $1$ trên nửa phải. Tìm biến phân bậc nhất của nó tại điểm chính giữa.
3. Mặt cầu đơn vị trong $\mathbb{R}^3$ có $\vec H = -2x$. Với một trường chỉ vào trong hình cầu, $\delta V(X)$ có dấu gì?
:::
