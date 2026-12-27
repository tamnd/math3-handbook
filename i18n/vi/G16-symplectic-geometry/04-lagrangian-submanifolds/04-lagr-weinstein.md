---
title: "Định lý lân cận của Weinstein"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/04-lagr-weinstein.md
source_hash: "2bec319a"
translator: agent
reviewed_by: ""
---

Định lý Darboux nói rằng mọi điểm của các đa tạp symplectic có cùng số chiều trông như nhau. Bây giờ ta thay điểm bằng một đa tạp con Lagrange $L$. Mô hình là $L$ với vai trò lát cắt không của phân thớ đối tiếp xúc của chính nó.

::: theorem thm:lagr-weinstein (Định lý lân cận Weinstein) {lean="none: Mathlib has no symplectic manifolds and no tubular neighborhood theorem"}
Cho $L$ là một đa tạp con Lagrange compact của $(M, \omega)$. Khi đó có một lân cận mở $V$ của lát cắt không trong $T^*L$, một lân cận mở $U$ của $L$ trong $M$, và một vi phôi $\Phi \colon V \to U$ với
$$ \Phi^*\omega = -d\lambda , \qquad \Phi(x, 0) = x \quad (x \in L) . $$ {#eq:lagr-weinstein}
:::

Đây là **định lý lân cận Weinstein** [@weinstein1971]. Chứng minh có bốn bước.

1. Tìm một phần bù $N$ của $TL$ trong các không gian tiếp xúc của $M$ dọc theo $L$.
2. Dùng $\omega$ để đồng nhất $N$ với $T^*L$. Khi đó một lân cận ống là một ánh xạ $\Phi_0$ từ một phần của $T^*L$ đến $M$.
3. Kiểm tra rằng $\Phi_0^*\omega$ và $-d\lambda$ trùng nhau tại các điểm của lát cắt không.
4. Sửa $\Phi_0$ bằng phương pháp Moser.

::: proof
*Bước 1.* Chọn một mêtric Riemann $g$ trên $M$ (@thm:tlie-metric-exists). Tại mỗi $x \in L$, @prop:slin-polar-structure tạo ra từ $g_x$ và $\omega_x$ một cấu trúc phức $J_x$ trên $T_xM$ tương thích với $\omega_x$. Nó phụ thuộc trơn vào $g_x$. Trong một khung của $TM$ là khung symplectic đối với $\omega$ (@thm:darb-darboux cho một khung như vậy ở gần mỗi điểm), ta thấy $J_x$ trơn theo $x$. Đặt $N_x = J_x(T_xL)$.

Ta chỉ ra rằng $T_xM = T_xL \oplus N_x$. Cho $u \in T_xL$ và $J_xu \in T_xL$. Khi đó $\omega(u, J_xu) = 0$, vì $L$ là Lagrange. Nhưng $\omega(u, J_xu) > 0$ với $u \ne 0$, nên $u = 0$. Các số chiều là $n + n = 2n$. Một khung trơn của $TL$ cho khung trơn $J_xu_1, \dots, J_xu_n$ của $N$. Vậy $N$ là một phần bù của $TL$ như trong @thm:darb-tubular. Vì $J_x$ giữ nguyên $\omega$, mỗi $N_x$ cũng là một không gian con Lagrange.

*Bước 2.* Xét ánh xạ tuyến tính $N_x \to T_x^*L$, $v \mapsto \omega(\cdot, v)|_{T_xL}$. Nếu $v$ thuộc hạt nhân, thì $v \in (T_xL)^\omega = T_xL$, nên $v = 0$ theo bước 1. Cả hai không gian có số chiều $n$, nên ánh xạ này là một đẳng cấu. Cho $j_x \colon T_x^*L \to N_x$ là nghịch đảo của nó:
$$ \omega(u, j_x\alpha) = \alpha(u) \qquad (u \in T_xL ,\; \alpha \in T_x^*L) . $$ {#eq:lagr-identification}
Các ánh xạ $j_x$ trơn theo $x$. Với ánh xạ $E$ của @thm:darb-tubular, đặt $\Phi_0(x, \alpha) = E(x, j_x\alpha)$. Nó là một vi phôi từ một lân cận $V_0$ của lát cắt không trong $T^*L$ lên một lân cận của $L$, và $\Phi_0(x, 0) = x$.

*Bước 3.* Không gian tiếp xúc của $T^*L$ tại $(x, 0)$ là $T_xL \oplus T_x^*L$, và ở đó $d\Phi_0(u, \alpha) = u + j_x\alpha$. Dạng $-d\lambda = \sum dq_i \wedge dp_i$ lấy giá trị $\beta(u) - \alpha(v)$ trên $(u, \alpha)$ và $(v, \beta)$. Mặt khác,
$$ \omega(u + j_x\alpha, v + j_x\beta) = \omega(u, v) + \omega(u, j_x\beta) - \omega(v, j_x\alpha) + \omega(j_x\alpha, j_x\beta) = \beta(u) - \alpha(v) . $$ {#eq:lagr-agree}
Số hạng đầu và số hạng cuối là $0$, vì $T_xL$ và $N_x$ là Lagrange. Vậy hai dạng trùng nhau trên toàn bộ $T_{(x, 0)}(T^*L)$.

*Bước 4.* Áp dụng @thm:darb-neighborhood cho đa tạp $V_0$, đa tạp con compact $L$ của nó và các dạng $-d\lambda$ và $\Phi_0^*\omega$. Định lý này cho một vi phôi $\varphi$ giữa hai lân cận của lát cắt không với $\varphi^*(\Phi_0^*\omega) = -d\lambda$ và $\varphi(x, 0) = (x, 0)$. Ánh xạ $\Phi = \Phi_0 \circ \varphi$ có các tính chất trong định lý.
:::

Các bước 1 đến 3 là đại số tuyến tính với một tham số. Phương pháp Moser nằm ở bước 4, bên trong @thm:darb-neighborhood. Tính compact được dùng ở đó và trong lân cận ống.

Định lý trả lời câu hỏi mở đầu của chương này. Nếu $L \subset M$ và $L' \subset M'$ là các đa tạp con Lagrange compact và $h \colon L \to L'$ là một vi phôi, thì nâng $\hat h$ là một vi phôi symplectic $T^*L \to T^*L'$. Vậy có những lân cận nào đó của $L$ và $L'$ vi phôi symplectic với nhau, qua một ánh xạ mở rộng $h$. Một đa tạp con Lagrange không có bất biến địa phương nào, ngoài chính đa tạp mà nó là. Nói riêng, mọi đường cong đóng nhúng trên mọi mặt có một dạng diện tích trông như nhau ở gần chúng.

::: example ex:lagr-torus-neighborhood (Một lân cận tường minh của một xuyến tích)
Trên $T^*T^n = T^n \times \mathbb{R}^n$ với các tọa độ $t_j$ modulo $1$ và $p_j$, cho
$$ \Phi(t, p) = z , \qquad z_j = \sqrt{\frac{a_j + p_j}{\pi}}\;e^{-2\pi it_j} , \qquad p_j > -a_j . $$ {#eq:lagr-torus-neighborhood}
Trong tọa độ cực $dq \wedge dp = r\,dr \wedge d\theta = d(\frac12r^2) \wedge d\theta$. Ở đây $\frac12r_j^2 = \frac{a_j + p_j}{2\pi}$ và $\theta_j = -2\pi t_j$. Vậy $\Phi^*\omega_0 = \sum_j -dp_j \wedge dt_j = \sum_j dt_j \wedge dp_j$. Lát cắt không đi đến $T(a_1, \dots, a_n)$. Số $|p_j|$ là diện tích của hình vành khăn nằm giữa đường tròn $j$ và ảnh của nó. Ánh xạ kết thúc tại $p_j = -a_j$, nơi đường tròn co lại thành một điểm.
:::

@fig:lagr-neighborhood cho thấy một trong $n$ nhân tử. Định lý không nói gì về kích thước của lân cận. Với xuyến $T(a, a)$ trong $\mathbb{C}^2$, kích thước $a$ là một bất biến thực sự, như @sec:lagr-area-class cho thấy.

::: figure fig:lagr-neighborhood {fig=g16-lagr-neighborhood width=0.95}
Một lân cận của một đường tròn Lagrange, hay một nhân tử của một lân cận của một xuyến tích. (a) Phần $|p| \le \frac{a}{2}$ của phân thớ đối tiếp xúc $T^*S^1$ dưới dạng một hình chữ nhật, với $t = 0$ và $t = 1$ được dán vào nhau. Đường ở giữa là lát cắt không. (b) Ảnh của nó dưới ánh xạ $\Phi$ của ví dụ, một hình vành khăn quanh đường tròn $\pi|z|^2 = a$. Mọi ô nhỏ trong cả hai hình có cùng diện tích. Một ô và ảnh của nó được tô nền.
:::

## Phân thớ pháp

::: corollary cor:lagr-normal (Phân thớ pháp) {lean="none: Mathlib has no symplectic manifolds"}
Cho $L$ là một đa tạp con Lagrange của $(M, \omega)$, compact hoặc không. Ánh xạ
$$ T_xM/T_xL \to T_x^*L , \qquad [v] \mapsto \omega(\cdot, v)|_{T_xL} $$
là một đẳng cấu với mỗi $x \in L$. Vậy [[normal-bundle|phân thớ pháp]] của $L$ đẳng cấu với $T^*L$, và với $TL$.
:::

::: proof
Ánh xạ được định nghĩa đúng, vì $\omega$ bằng không trên $T_xL$. Nó là đơn ánh, vì $(T_xL)^\omega = T_xL$, và các số chiều bằng nhau. Nó trơn theo $x$. Một mêtric Riemann trên $L$ cho đẳng cấu $T^*L \cong TL$.
:::

Đây là một điều kiện mạnh đối với phép nhúng. Phân thớ pháp của một đa tạp con tổng quát có thể là bất cứ gì, nhưng ở đây đa tạp $L$ xác định nó. Trong @sec:lagr-self-intersection ta rút ra các con số từ điều này.

## Các đa tạp con đẳng hướng

Có một phiên bản cho một đa tạp con đẳng hướng compact $L$ có số chiều $k < n$. Khi đó $TL \subset (TL)^\omega$, và các thương $(T_xL)^\omega/T_xL$ là các không gian vectơ symplectic có số chiều $2n - 2k$. Chúng tạo thành *phân thớ pháp symplectic* của $L$, và đây là dữ kiện mới. Ta chỉ phát biểu kết quả, cũng của Weinstein [@cannasdasilva2001, Section 9.2]. Cho $L$ và $L'$ là các đa tạp con đẳng hướng compact của các đa tạp symplectic có số chiều bằng nhau. Cho $h \colon L \to L'$ là một vi phôi nâng được lên thành một đẳng cấu của các phân thớ pháp symplectic. Khi đó $h$ mở rộng thành một vi phôi symplectic giữa các lân cận của $L$ và $L'$. Với $k = 0$ đây là định lý Darboux, và với $k = n$ phân thớ này bằng không và ta có @thm:lagr-weinstein.

::: check chk:lagr-weinstein
1. Ở bước nào chứng minh dùng việc $\omega$ bằng không trên $TL$? Nêu mọi chỗ.
2. Vì sao dấu trong @eq:lagr-identification là quan trọng? Điều gì xảy ra ở bước 3 với $\omega(j_x\alpha, u) = \alpha(u)$?
3. Xuyến $T(a, b)$ và xuyến $T(1, 1)$ có các lân cận vi phôi symplectic với nhau. Hãy cho một vi phôi symplectic giữa các lân cận với $|p_j| < \min(a, b, 1)$.
4. Dải Möbius có thể là một lân cận của một đường cong đóng trên một mặt có dạng diện tích không? Phát biểu nào của mục này loại trừ điều đó?
:::
