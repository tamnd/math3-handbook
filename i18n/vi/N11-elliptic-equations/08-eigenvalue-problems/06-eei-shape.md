---
title: "Hình dạng của miền"
source: content/N11-elliptic-equations/08-eigenvalue-problems/06-eei-shape.md
source_hash: "69d6f00e"
translator: agent
reviewed_by: ""
---

## Một biên chuyển động

Một người thợ làm trống mài vành trống đi một chút ở một phía. Âm thay đổi bao nhiêu? Công thức min-max cho ta biết âm cao lên hay trầm xuống. Bây giờ ta tính tốc độ thay đổi.

Cho $U$ bị chặn với biên thuộc lớp $C^\infty$, và cho $V \colon \mathbb{R}^n \to \mathbb{R}^n$ thuộc lớp $C^\infty$. Mỗi điểm $x$ chuyển tới $\Phi_t(x) = x + t V(x)$, và $U_t = \Phi_t(U)$. Với $|t|$ nhỏ, ánh xạ $\Phi_t$ là một vi phôi từ một lân cận của $\bar U$ lên ảnh của nó.

::: proposition prop:eei-hadamard (Công thức biến phân Hadamard)
Cho $\lambda = \lambda_k(U)$ là một trị riêng đơn của $-\Delta$ với giá trị biên bằng không, và cho $\varphi$ là hàm riêng của nó với $\lVert \varphi \rVert = 1$. Khi đó $t \mapsto \lambda_k(U_t)$ có đạo hàm tại $t = 0$, và
$$ \frac{d}{dt} \lambda_k(U_t) \Big|_{t=0} = - \int_{\partial U} (\partial_\nu \varphi)^2 \; V \cdot \nu \, dS . $$ {#eq:eei-hadamard}
:::

::: proof
*Trở về một miền cố định.* Đặt $J_t = \det D\Phi_t > 0$ và $A_t = J_t \, (D\Phi_t)^{-1} (D\Phi_t)^{-\mathsf T}$. Theo @prop:esb-change, ánh xạ $u \mapsto v = u \circ \Phi_t$ biến $H_0^1(U_t)$ lên $H_0^1(U)$, và
$$ \int_{U_t} \nabla u \cdot \nabla \tilde u \, dy = \int_U A_t \nabla v \cdot \nabla \tilde v \, dx , \qquad \int_{U_t} u \tilde u \, dy = \int_U J_t \, v \tilde v \, dx . $$
Vậy $\lambda(t) = \lambda_k(U_t)$ là trị riêng thứ $k$ trong $U$ ứng với ma trận $A_t$ và mật độ $\rho = J_t$. Vì $D\Phi_t = I + t \, DV$, ta có, đều trên $\bar U$,
$$ A_t = I + t A' + O(t^2) , \quad A' = (\operatorname{div} V) I - DV - (DV)^{\mathsf T} , \qquad J_t = 1 + t \operatorname{div} V + O(t^2) . $$
Theo @cor:eei-monotone, $\lambda(t) \to \lambda$ khi $t \to 0$.

*Các hàm riêng hội tụ.* Gọi $v_t \in H_0^1(U)$ là một hàm riêng ứng với $\lambda(t)$ với $\int_U J_t v_t^2 \, dx = 1$ và $\int_U v_t \varphi \, dx \ge 0$. Các hàm này bị chặn trong $H_0^1(U)$. Cho $t_j \to 0$. Một dãy con của $v_{t_j}$ hội tụ yếu trong $H_0^1(U)$ và hội tụ mạnh trong $L^2(U)$ tới một hàm $v$. Giới hạn của các phương trình là $\int \nabla v \cdot \nabla \psi = \lambda \int v \psi$ với mọi $\psi$, và $\lVert v \rVert = 1$. Vì $\lambda$ là đơn, $v = \varphi$ hoặc $v = -\varphi$, và điều kiện về dấu chỉ để lại $v = \varphi$. Vậy $v_t \rightharpoonup \varphi$ trong $H_0^1(U)$ khi $t \to 0$.

*Đạo hàm.* Lấy $\varphi$ làm hàm thử trong phương trình của $v_t$, và lấy $v_t$ làm hàm thử trong phương trình của $\varphi$. Hiệu của hai phương trình là
$$ \int_U (A_t - I) \nabla v_t \cdot \nabla \varphi \, dx = \lambda(t) \int_U (J_t - 1) \, v_t \varphi \, dx + \big( \lambda(t) - \lambda \big) \int_U v_t \varphi \, dx . $$
Chia cho $t$ và cho $t \to 0$. Tích phân cuối cùng hội tụ tới $1$. Vậy đạo hàm tồn tại, và
$$ \lambda'(0) = \int_U \big( A' \nabla \varphi \cdot \nabla \varphi - \lambda \, (\operatorname{div} V) \, \varphi^2 \big) \, dx . $$ {#eq:eei-hadamard-volume}

*Một tích phân trên biên.* Theo @prop:eei-regularity, $\varphi \in C^\infty(\bar U)$. Ta khẳng định rằng hàm dưới dấu tích phân là divergence của
$$ F = \big( |\nabla \varphi|^2 - \lambda \varphi^2 \big) V - 2 (V \cdot \nabla \varphi) \nabla \varphi . $$
Thật vậy,
$$ \operatorname{div} F = \big( |\nabla \varphi|^2 - \lambda \varphi^2 \big) \operatorname{div} V + V \cdot \nabla |\nabla \varphi|^2 - 2 \lambda \varphi \, V \cdot \nabla \varphi - 2 \nabla (V \cdot \nabla \varphi) \cdot \nabla \varphi - 2 (V \cdot \nabla \varphi) \Delta \varphi . $$
Số hạng thứ ba và số hạng cuối cùng triệt tiêu nhau, vì $\Delta \varphi = -\lambda \varphi$. Số hạng thứ tư là $-2 \, DV \, \nabla \varphi \cdot \nabla \varphi - V \cdot \nabla |\nabla \varphi|^2$. Tổng là hàm dưới dấu tích phân. Trên $\partial U$ ta có $\varphi = 0$ và $\nabla \varphi = (\partial_\nu \varphi) \nu$. Vậy $F \cdot \nu = (\partial_\nu \varphi)^2 \, V \cdot \nu - 2 (\partial_\nu \varphi)^2 \, V \cdot \nu$, và định lý divergence cho ta @eq:eei-hadamard.
:::

Đây là **công thức biến phân Hadamard**. Chỉ phần pháp tuyến của $V$ trên biên có vai trò, và điều này là tất yếu: một chuyển động dọc theo biên chỉ thay đổi miền ở cấp hai theo $t$. Trọng số $(\partial_\nu \varphi)^2$ cho biết biên nhạy ở đâu. Ở gần một góc nhỏ hơn $\pi$, trọng số này nhỏ, nên cắt đi một chút ở góc chỉ làm âm thay đổi ít. Ở giữa một cạnh, nó lớn.

::: example ex:eei-disc-grows (Đĩa lớn lên)
Cho $U$ là đĩa đơn vị và $V(x) = x$. Khi đó $U_t$ là đĩa có bán kính $1 + t$, và $\lambda_1(U_t) = \frac{j_{0,1}^2}{(1 + t)^2}$. Đạo hàm tại $0$ là $-2 j_{0,1}^2 = -11.566$. Công thức nói cùng điều đó bằng cách khác:
$$ \int_{\partial U} (\partial_\nu \varphi)^2 \; x \cdot \nu \, dS = 2 \lambda . $$ {#eq:eei-rellich}
Đẳng thức $\lambda_k((1 + t)U) = (1 + t)^{-2} \lambda_k(U)$ khi thay đổi tỉ lệ đúng với mọi $U$, nên @eq:eei-rellich đúng với mọi $U$ và $\lambda$ như trong @prop:eei-hadamard. Một chương trình tính $\varphi$ có thể dùng nó để kiểm tra. Với đĩa, $\partial_\nu \varphi$ là hằng số trên đường tròn, và giá trị của nó là $-\sqrt{\lambda / \pi} = -1.357$. Với một trường $V$ cũng làm thay đổi hình dạng, xem @fig:eei-hadamard.
:::

::: figure fig:eei-hadamard {fig=n11-eei-hadamard width=0.95}
(a) Đĩa đơn vị và các tập $U_t$ với $V(x, y) = \big( \frac14 (1 + x)^2, 0 \big)$, $t = 0.2$ và $0.4$. Các mũi tên chỉ chuyển động của biên. (b) Trị riêng $\lambda_1(U_t)$, được tính bằng các hàm thử nghiệm, và đường thẳng có hệ số góc $-\frac12 j_{0,1}^2 = -2.892$ của @eq:eei-hadamard.
:::

## Hình dạng tốt nhất

Trong mọi màng có cùng diện tích, màng nào có âm trầm nhất? Lấy $V$ sao cho diện tích không đổi ở cấp một, tức là $\int_{\partial U} V \cdot \nu \, dS = 0$. Nếu $U$ là tốt nhất thì đạo hàm @eq:eei-hadamard bằng $0$ với mọi $V$ như vậy. Vậy $(\partial_\nu \varphi)^2$ là hằng số trên $\partial U$. Đĩa có tính chất này, và đĩa chính là câu trả lời. **Bất đẳng thức Faber-Krahn** phát biểu như sau: với mỗi tập mở bị chặn $U \subset \mathbb{R}^2$
$$ \lambda_1(U) \ge \frac{\pi \, j_{0,1}^2}{|U|} = \frac{18.168}{|U|} , $$ {#eq:eei-faber-krahn}
và có đẳng thức với một đĩa. Trong $\mathbb{R}^n$, hình cầu có thể tích $|U|$ có trị riêng đầu tiên nhỏ nhất. Faber và Krahn chứng minh trường hợp của mặt phẳng vào năm 1923 và 1925 [@faber1923; @krahn1925]. Chứng minh thay các tập mức của $\varphi_1$ bằng các hình cầu có cùng thể tích, và nó cần bất đẳng thức đẳng chu với hằng số tốt nhất. Cuốn N20 trình bày bất đẳng thức này. Ta chỉ dùng bất đẳng thức Faber-Krahn cho một nhận xét trong @sec:eei-computing.

Một cận yếu hơn thì ta có ngay ở đây. @lem:emx-volume với $v = \varphi_1$ cho ta $\lVert \varphi_1 \rVert^2 \le C_n^2 \, |U|^{2/n} \, \lVert \nabla \varphi_1 \rVert^2$, nên
$$ \lambda_1(U) \ge \frac{1}{C_n^2 \, |U|^{2/n}} , \qquad \text{với } n = 2 : \quad \lambda_1(U) \ge \frac{8}{|U|} . $$ {#eq:eei-volume}
Với hình vuông đơn vị, giá trị đúng là $19.74$. Ba số $8 < 18.17 < 19.74$ cho thấy một hình vuông gần với một đĩa đến mức nào.

Với trị riêng thứ hai, đĩa không phải là hình dạng tốt nhất. Hai đĩa bằng nhau với tổng diện tích $1$ có $\lambda_2 = \lambda_1 = 2 \pi j_{0,1}^2 = 36.34$, còn một đĩa có diện tích $1$ có $\lambda_2 = \pi j_{1,1}^2 = 46.12$.

::: check chk:eei-shape
1. Hãy kiểm tra @eq:eei-hadamard trên khoảng $(0, l)$ với $V(x) = x$ và $\varphi = \sqrt{2/l} \, \sin \frac{\pi x}{l}$.
2. Trong hình vuông đơn vị, cạnh bên phải chuyển động ra ngoài với tốc độ $1$. Hãy tìm tốc độ thay đổi của $\lambda_1$ từ @eq:eei-hadamard, và so sánh với $\pi^2 (1 + \frac{1}{(1 + t)^2})$.
3. Vì sao @eq:eei-hadamard có thể sai với trị riêng $\lambda_2 = \lambda_3$ của một hình vuông?
4. @eq:eei-volume cho cận nào của $\lambda_1$ khi $n = 1$? Hãy so sánh với giá trị đúng.
:::
