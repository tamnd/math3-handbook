---
title: "Nhiệt và sóng trên một tập mở bị chặn bất kỳ"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/06-psv-evolution.md
source_hash: "c2ab9b23"
translator: agent
reviewed_by: ""
---

Cho $U$ bị chặn, mở và khác rỗng, với các $\lambda_k$ và $\varphi_k$ của @thm:psv-eigenfunctions. Ta đặt $U$ vào nước đá: $u_t = \Delta u$ trong $U$ khi $t > 0$, với $u = 0$ trên $\partial U$ và giá trị ban đầu $g \in L^2(U)$. Các tích là $e^{-\lambda_k t} \varphi_k(x)$, và chuỗi là
$$ u(x, t) = \sum_{k=1}^\infty c_k \, e^{-\lambda_k t} \varphi_k(x) , \qquad c_k = \langle g, \varphi_k \rangle . $$ {#eq:psv-heat-series}
Ta cần một chặn cho các đạo hàm của các $\varphi_k$ bên trong $U$. Bước chuyển sang $U \times \mathbb{R}$ cho ta chặn đó.

::: lemma lem:psv-interior (Chặn bên trong) {lean="none: Mathlib has no interior elliptic regularity for weak eigenfunctions"}
Cho $K \subset U$ compact, $0 < \varepsilon < \mathrm{dist}(K, \partial U)$, và cho $\partial^\alpha$ là một đạo hàm theo $x$. Có một hằng số $C$ sao cho với mọi tổng hữu hạn $f = \sum b_k \varphi_k$
$$ \max_K |\partial^\alpha f| \le C \Big( \sum b_k^2 \, e^{2\varepsilon\sqrt{\lambda_k}} \Big)^{1/2} . $$
:::

::: proof
Hàm $h(x, s) = \sum b_k e^{\sqrt{\lambda_k} s} \varphi_k(x)$ điều hòa trong $U \times \mathbb{R}$, và $h(x, 0) = f(x)$. Cho $\rho_\varepsilon$ là một hàm làm trơn xuyên tâm trên $\mathbb{R}^{n+1}$, bằng $0$ ngoài hình cầu bán kính $\varepsilon$. Với $x$ gần $K$ ta có $f(x) = \int h(y, s) \rho_\varepsilon(x - y, -s) \, dy \, ds$ theo @eq:plp-mollified. Đạo hàm $\partial^\alpha$ rơi vào $\rho_\varepsilon$. Theo bất đẳng thức Cauchy-Schwarz, $|\partial^\alpha f(x)|^2$ không vượt quá một hằng số nhân với $\int_{-\varepsilon}^{\varepsilon} \int_U h^2 \, dy \, ds$. Tích phân bên trong bằng $\sum b_k^2 e^{2\sqrt{\lambda_k} s} \le \sum b_k^2 e^{2\varepsilon\sqrt{\lambda_k}}$.
:::

::: proposition prop:psv-heat-general (Nhiệt trên một tập mở bị chặn) {lean="none: needs the Dirichlet eigenfunctions of a bounded open set, which Mathlib does not have"}
Cho $g \in L^2(U)$.

1. Chuỗi @eq:psv-heat-series và mọi chuỗi đạo hàm của nó hội tụ đều trên các tập con compact của $U \times (0, \infty)$. Vậy $u$ thuộc lớp $C^\infty$ ở đó, và $u_t = \Delta u$.
2. Với mỗi $t > 0$, hàm $u(\cdot, t)$ thuộc $V(U)$, với $D(u, u) \le \frac{\lVert g \rVert^2}{2et}$. Khi $t \to 0$ thì $u(\cdot, t) \to g$ trong $L^2(U)$.
3. Ta có $\lVert u(\cdot, t) \rVert \le e^{-\lambda_1 t} \lVert g \rVert$ với mọi $t > 0$.
4. Cho $v \in C^2(U \times (0, \infty))$ thỏa mãn $v_t = \Delta v$, $v(\cdot, t) \in V(U)$ khi $t > 0$, và $v(\cdot, t) \to g$ trong $L^2(U)$ khi $t \to 0$. Giả sử $D(v(\cdot, t), v(\cdot, t))$ bị chặn trên các tập con compact của $(0, \infty)$. Khi đó $v = u$.
:::

Vậy giá trị biên bằng không được nhận theo nghĩa của $V(U)$, và giá trị ban đầu được nhận theo nghĩa của $L^2(U)$. Với một tập gồ ghề, hay với dữ kiện có bước nhảy, ta không thể đòi hỏi hơn.

::: proof
*Phần 1.* Một đạo hàm $\partial_t^j \partial^\alpha$ của các số hạng với $N < k \le M$ là $\partial^\alpha$ của một tổng hữu hạn với $b_k = c_k (-\lambda_k)^j e^{-\lambda_k t}$. Khi $t \ge \tau > 0$, bổ đề chặn nó trên $K$ bởi
$$ C \Big( \sum_{k > N} c_k^2 \, \lambda_k^{2j} e^{-2\lambda_k \tau + 2\varepsilon\sqrt{\lambda_k}} \Big)^{1/2} . $$
Các thừa số đứng sau $c_k^2$ bị chặn, vì $\lambda_k \to \infty$, và $\sum c_k^2 < \infty$. Vậy chặn này tiến tới $0$ khi $N \to \infty$, và được phép lấy đạo hàm từng số hạng.

*Phần 2 và 3.* Ta có $\lambda e^{-2\lambda t} \le \frac{1}{2et}$ với mọi $\lambda > 0$. Vậy $\sum \lambda_k c_k^2 e^{-2\lambda_k t} \le \frac{1}{2et} \sum c_k^2$, và phần 3 của @thm:psv-eigenfunctions áp dụng được. Tiếp theo, $\lVert u(\cdot, t) - g \rVert^2 = \sum c_k^2 (1 - e^{-\lambda_k t})^2$. Mỗi số hạng tiến tới $0$ và không vượt quá $c_k^2$, nên tổng tiến tới $0$. Cuối cùng, $\sum c_k^2 e^{-2\lambda_k t} \le e^{-2\lambda_1 t} \sum c_k^2$.

*Phần 4.* Đặt $a_k(t) = \langle v(\cdot, t), \varphi_k \rangle$. Với một hàm thử $\psi$ trên $U$ và $0 < t_1 < t_2$, ta có thể lấy đạo hàm dưới dấu tích phân, vì $\psi$ bằng $0$ ngoài một tập compact. Cùng với @eq:psv-gradient ta được
$$ \langle v(\cdot, t_2), \psi \rangle - \langle v(\cdot, t_1), \psi \rangle = \int_{t_1}^{t_2} \int_U v \, \Delta\psi \, dx \, dt = -\int_{t_1}^{t_2} D(v(\cdot, t), \psi) \, dt . $$
Cho $\psi$ tiến tới $\varphi_k$ trong $V(U)$. Khi đó $D(v(\cdot, t), \psi)$ tiến tới $D(v(\cdot, t), \varphi_k) = \lambda_k a_k(t)$, đều với $t_1 \le t \le t_2$, vì $D(v, v)$ bị chặn ở đó. Vậy $a_k(t_2) - a_k(t_1) = -\lambda_k \int_{t_1}^{t_2} a_k \, dt$, và $a_k(t) = a_k(0^+) e^{-\lambda_k t}$. Khi $t \to 0$ ta có $a_k(t) \to \langle g, \varphi_k \rangle = c_k$. Vậy $v$ và $u$ có cùng các hệ số với mỗi $t$.
:::

## Một hệ tuyến tính có số chiều vô hạn

Một hệ tuyến tính $c' = Ac$ trong $\mathbb{R}^N$ có nghiệm $e^{tA} c(0)$, và trong một cơ sở gồm các vectơ riêng, nó tách thành các phương trình $c_k' = -\lambda_k c_k$. Phương trình truyền nhiệt cũng như vậy, chỉ khác là có vô hạn tọa độ. Các tọa độ của $u(\cdot, t)$ trong cơ sở $\varphi_1, \varphi_2, \dots$ là $c_k(t) = c_k e^{-\lambda_k t}$. Vậy người ta viết
$$ u(\cdot, t) = e^{t\Delta} g , \qquad e^{t\Delta} \varphi_k = e^{-\lambda_k t} \varphi_k , \qquad e^{(s+t)\Delta} = e^{s\Delta} e^{t\Delta} \quad (s, t \ge 0) . $$ {#eq:psv-semigroup}
Có một điều mới. Các số $-\lambda_k$ không bị chặn dưới, nên $e^{t\Delta}$ chỉ là một toán tử bị chặn khi $t \ge 0$. Nhiệt không thể chạy ngược thời gian.

Khi $t$ lớn, số hạng đầu tiên chiếm ưu thế. Nếu $U$ liên thông và $c_1 \ne 0$ thì $e^{\lambda_1 t} u(\cdot, t) \to c_1 \varphi_1$ trong $L^2(U)$, bất kể giá trị ban đầu là gì. Vậy $\lambda_1$ là tốc độ nguội đi của $U$.

Sóng cũng vận hành theo cách đó. Cho $c = 1$, $g \in V(U)$ và $h \in L^2(U)$, với các hệ số $a_k$ và $b_k$. Với mỗi $t$, chuỗi $u = \sum \big( a_k \cos \sqrt{\lambda_k} t + \frac{b_k}{\sqrt{\lambda_k}} \sin \sqrt{\lambda_k} t \big) \varphi_k$ hội tụ trong $V(U)$, và chuỗi đạo hàm theo $t$ của nó hội tụ trong $L^2(U)$. Mỗi tọa độ giải phương trình $a'' = -\lambda_k a$. Năng lượng
$$ \tfrac12 \lVert u_t \rVert^2 + \tfrac12 D(u, u) = \tfrac12 \sum_{k=1}^\infty ( \lambda_k a_k^2 + b_k^2 ) $$
không phụ thuộc vào $t$. Vậy sóng không tắt dần, và nói chung $u$ không trơn hơn dữ kiện của nó.

::: check chk:psv-evolution
1. Số hạng nào của @eq:psv-heat-series cho tốc độ tắt dần nếu $\langle g, \varphi_1 \rangle = 0$?
2. Phần 3 của @prop:psv-heat-general có sắc không?
3. Vì sao chứng minh của phần 1 không đúng được khi $t = 0$?
:::
