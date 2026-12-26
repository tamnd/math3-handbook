---
title: "Biến phân bậc nhất"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/07-isop-first-variation.md
source_hash: "864673c0"
translator: agent
reviewed_by: ""
---

Một hình cầu có chu vi nhỏ nhất trong các tập có cùng thể tích. Một câu hỏi khác là những tập nào *tới hạn*: một thay đổi nhỏ bảo toàn thể tích không làm thay đổi chu vi ở bậc nhất. Ta dời một tập bằng một trường và tìm đạo hàm.

Với một ma trận khả nghịch $M$, gọi $\operatorname{cof} M = \det M \cdot M^{-T}$ là ma trận các phần phụ đại số. Nếu $M$ biến một mảnh nhỏ của một mặt phẳng có pháp tuyến đơn vị $\nu$ thành một mảnh khác thì $|\operatorname{cof} M \, \nu|$ là nhân tử cho diện tích.

::: lemma lem:isop-image (Chu vi của một ảnh)
Cho $P(E) < \infty$. Cho $\Phi \colon \mathbb{R}^n \to \mathbb{R}^n$ là một vi phôi lớp $C^1$ với $\det D\Phi > 0$ và là ánh xạ đồng nhất ở ngoài một tập compact. Khi đó
$$ P(\Phi(E)) = \int_{\partial^*E} |\operatorname{cof} D\Phi \; \nu_E| \, d\mathcal{H}^{n-1} . $$ {#eq:isop-image}
:::

::: proof
Cho $Y \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ với $|Y| \le 1$, và đặt $Z = \det D\Phi \, (D\Phi)^{-1} (Y \circ \Phi)$. Trường này liên tục và có giá compact. Cho $\varphi \in C_c^1(\mathbb{R}^n)$ và $\psi = \varphi \circ \Phi^{-1}$. Khi đó $\nabla \varphi = D\Phi^T \, (\nabla \psi) \circ \Phi$. Vậy theo phép đổi biến (@thm:cvar-change-of-variables), ta có
$$ \int Z \cdot \nabla \varphi \, dx = \int \big( (Y \cdot \nabla \psi) \circ \Phi \big) \det D\Phi \, dx = \int Y \cdot \nabla \psi \, dy = - \int \psi \operatorname{div} Y \, dy = - \int \varphi \, d \, dx $$
với $d = (\operatorname{div} Y) \circ \Phi \, \det D\Phi$. Lấy $\varphi = \rho_\varepsilon(x - \cdot)$. Ta thấy $\operatorname{div} (Z * \rho_\varepsilon) = d * \rho_\varepsilon$. Khi $\varepsilon \to 0$, các trường $Z * \rho_\varepsilon$ và các divergence của chúng hội tụ đều đến $Z$ và $d$, và mọi giá nằm trong cùng một tập compact. Vậy công thức Gauss-Green cho $Z * \rho_\varepsilon$, sau khi qua giới hạn, cho
$$ \int_{\Phi(E)} \operatorname{div} Y \, dy = \int_E d \, dx = \int_{\partial^*E} Z \cdot \nu_E \, d\mathcal{H}^{n-1} = \int_{\partial^*E} (Y \circ \Phi) \cdot (\operatorname{cof} D\Phi \; \nu_E) \, d\mathcal{H}^{n-1} . $$ {#eq:isop-moved-field}
Cận trên đúng của vế trái trên các $Y$ là $P(\Phi(E))$. Mọi $\eta \in C_c(\mathbb{R}^n; \mathbb{R}^n)$ với $|\eta| \le 1$ là một giới hạn đều của các trường $Y \circ \Phi$ loại này: hãy làm trơn $\eta \circ \Phi^{-1}$. Vậy theo @eq:hcov-variation-sup, cận trên đúng của vế phải là biến phân toàn phần của độ đo vectơ $(\operatorname{cof} D\Phi \; \nu_E) \, \mathcal{H}^{n-1} \llcorner \partial^*E$. Đó là vế phải của @eq:isop-image.
:::

Với $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$, đặt $\Phi_t(x) = x + t X(x)$. Nếu $|t| \sup \lVert DX \rVert < 1$ thì $x \mapsto y - t X(x)$ là một ánh xạ co với mỗi $y$. Vậy $\Phi_t$ là một song ánh, và nó thỏa mãn các giả thiết của @lem:isop-image.

::: theorem thm:isop-first-variation (Biến phân bậc nhất của chu vi)
Cho $P(E) < \infty$ và $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$, và viết $\operatorname{div}_E X = \operatorname{div} X - \nu_E \cdot DX \, \nu_E$ trên $\partial^*E$. Khi đó
$$ \frac{d}{dt} P(\Phi_t(E)) \Big|_{t=0} = \int_{\partial^*E} \operatorname{div}_E X \, d\mathcal{H}^{n-1} . $$ {#eq:isop-first-variation}
Nếu $|E| < \infty$ thì
$$ \frac{d}{dt} |\Phi_t(E)| \, \Big|_{t=0} = \int_{\partial^*E} X \cdot \nu_E \, d\mathcal{H}^{n-1} . $$ {#eq:isop-volume-variation}
:::

::: proof
Với một ma trận $M$, ta có $\det(I + tM) = 1 + t \operatorname{tr} M + O(t^2)$ và $(I + tM)^{-T} = I - t M^T + O(t^2)$, đều theo $M$ trong một tập bị chặn. Vậy với $M = DX$, ta có
$$ |\operatorname{cof}(I + tM) \, \nu| = \big| \nu + t (\operatorname{tr} M \; \nu - M^T \nu) + O(t^2) \big| = 1 + t (\operatorname{tr} M - \nu \cdot M \nu) + O(t^2) . $$ {#eq:isop-cofactor}
Độ đo $\mathcal{H}^{n-1}(\partial^*E) = P(E)$ hữu hạn. Lấy tích phân và dùng @eq:isop-image. Với thể tích, $|\Phi_t(E)| = \int_E \det(I + t DX)$ có đạo hàm $\int_E \operatorname{div} X$, và @cor:fper-gauss-green cho @eq:isop-volume-variation.
:::

Số $\operatorname{div}_E X$ là *divergence tiếp tuyến*. Nó bỏ đi độ giãn theo hướng pháp tuyến, vì độ giãn này không làm thay đổi diện tích.

Cho $0 < |E| < \infty$ và $P(E) < \infty$. Ta gọi $E$ là *tới hạn* đối với bài toán đẳng chu nếu $\int_{\partial^*E} \operatorname{div}_E X = 0$ với mọi $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ thỏa mãn $\int_{\partial^*E} X \cdot \nu_E = 0$.

::: corollary cor:isop-critical (Nhân tử)
Cho $0 < |E| < \infty$ và $P(E) < \infty$.

1. Giả sử $P(E) \le P(\Phi(E))$ với mọi ánh xạ $\Phi = \mathrm{id} + X$ thỏa mãn $|\Phi(E)| = |E|$ mà $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ và $|X| + \lVert DX \rVert$ đủ nhỏ. Khi đó $E$ tới hạn.
2. Tập $E$ tới hạn khi và chỉ khi có một số $\lambda$ với
$$ \int_{\partial^*E} \operatorname{div}_E X \, d\mathcal{H}^{n-1} = \lambda \int_{\partial^*E} X \cdot \nu_E \, d\mathcal{H}^{n-1} \qquad \text{với mọi } X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n) . $$ {#eq:isop-critical}
3. Nếu $E$ tới hạn và bị chặn thì $\lambda = \frac{(n-1) P(E)}{n |E|}$.
:::

::: proof
Theo @thm:isop-inequality, $P(E) > 0$. Vậy có một trường $Y$ với $\int_{\partial^*E} Y \cdot \nu_E = 1$.

*Phần 1.* Cho $\int_{\partial^*E} X \cdot \nu_E = 0$. Thể tích $F(s, t)$ của ảnh của $E$ qua $\mathrm{id} + sX + tY$ là một đa thức theo $s$ và $t$ ở gần $0$, với $\partial_s F = 0$ và $\partial_t F = 1$ tại $0$. Theo @thm:bder-implicit-function, có một hàm $t(s)$ thuộc lớp $C^1$ với $t(0) = 0$, $t'(0) = 0$ và $F(s, t(s)) = |E|$. Vậy $X_s = sX + t(s) Y$ là $sX + o(s)$ trong chuẩn $C^1$. Theo @eq:isop-image và @eq:isop-cofactor, chu vi của ảnh qua $\mathrm{id} + X_s$ có đạo hàm $\int \operatorname{div}_E X$ tại $s = 0$. Chu vi này nhỏ nhất tại $s = 0$, nên đạo hàm bằng $0$.

*Phần 2.* Nếu $E$ tới hạn thì đặt $\lambda = \int_{\partial^*E} \operatorname{div}_E Y$, và dùng định nghĩa cho trường $X - \big( \int_{\partial^*E} X \cdot \nu_E \big) Y$. Chiều ngược lại là rõ ràng.

*Phần 3.* Lấy $X(x) = x$ ở gần bao đóng của $E$. Khi đó $\operatorname{div}_E X = n - 1$, và $\int_{\partial^*E} x \cdot \nu_E = n |E|$.
:::

## Độ cong trung bình hằng

Cho $E$ bị chặn và mở với biên thuộc lớp $C^2$. Khi đó pháp tuyến ngoài có một mở rộng $N$ thuộc lớp $C^1$ trên một lân cận của $\partial E$ với $|N| = 1$. Từ $|N|^2 = 1$ ta được $N \cdot DN \, w = 0$ với mọi vectơ $w$. Vậy $\operatorname{div} N = \operatorname{div}_E N$ trên $\partial E$. Đó là tổng của các độ cong chính của $\partial E$. Ở đây ta gọi nó là $H$. Với hình cầu bán kính $r$, ta có thể lấy $N = \frac{x}{|x|}$, nên $H = \frac{n-1}{r}$. Với $X = \eta N$ và $\eta \in C_c^1$, các số hạng có $\nabla \eta$ triệt tiêu nhau, và
$$ \operatorname{div}_E (\eta N) = \eta H + \nabla \eta \cdot N - (N \cdot N)(\nabla \eta \cdot N) = \eta H . $$ {#eq:isop-curvature}
Nếu $E$ tới hạn thì $\int_{\partial E} \eta (H - \lambda) = 0$ với mọi $\eta$. Vậy $H = \lambda$: *biên của một tập tới hạn có độ cong trung bình hằng*. Các nhà vật lý biết điều này từ bong bóng xà phòng. Áp suất trong một bong bóng là hằng, và nó cân bằng với sức căng của màng.

Những tập nào tới hạn? Hợp của hai hình cầu có cùng bán kính và có bao đóng rời nhau là tới hạn với $\lambda = \frac{n-1}{r}$, nhưng chu vi của nó không phải là nhỏ nhất. Ta phát biểu hai định lý mà không chứng minh.

- *Alexandrov*: một tập mở bị chặn, liên thông trong $\mathbb{R}^n$ có biên liên thông, thuộc lớp $C^2$ và có độ cong trung bình hằng thì là một hình cầu [@alexandrov1962].
- *Delgadino và Maggi*: xét các tập có thể tích hữu hạn và chu vi hữu hạn. Trong số đó, các tập tới hạn đúng là các hợp hữu hạn của những hình cầu rời nhau có cùng bán kính [@delgadinomaggi2019]. Các hình cầu có thể chạm nhau.

Định lý thứ hai không giả thiết chút tính trơn nào. Vậy tập có chu vi hữu hạn là một đối tượng đủ tổng quát để đặt câu hỏi này, và câu trả lời không có gì bất ngờ.

::: check chk:isop-first-variation
1. Tìm cả hai đạo hàm trong @thm:isop-first-variation cho hình cầu $B(0, r)$ và một trường với $X(x) = x$ ở gần hình cầu.
2. Hình vành khăn $\{1 < |x| < 2\}$ trong mặt phẳng có tới hạn không?
3. Hai hình cầu rời nhau có bán kính $1$ và $2$. Nêu một trường cho thấy hợp của chúng không tới hạn.
:::
