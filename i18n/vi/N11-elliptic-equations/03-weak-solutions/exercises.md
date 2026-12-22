---
title: "Bài tập"
source: content/N11-elliptic-equations/03-weak-solutions/exercises.md
source_hash: "c57c6e85"
translator: agent
reviewed_by: ""
---

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $L$ là eliptic đều với các hệ số bị chặn, nếu không nói gì khác.

::: exercise exr:ewk-form {level=1}
Hãy viết bài toán Dirichlet cho $-\Delta u + x \cdot \nabla u + 2u = f$ trong hình cầu $B_1 \subset \mathbb{R}^n$ ở dạng yếu. Hãy tính $a(u, u)$, và chứng tỏ rằng dạng này cưỡng bức trên $H_0^1(B_1)$ khi $n \le 4$.
:::

::: exercise exr:ewk-matrix {level=1}
Hãy tìm $a_0$ và $a_1$ tốt nhất với $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Hãy vẽ elip $A \xi \cdot \xi = 1$. Với độ dốc $|\nabla u|$ cho trước, hướng nào của gradient cho thông lượng lớn nhất?
:::

::: exercise exr:ewk-three-layers {level=1}
Một bức tường gồm $0.1$ m gạch, $0.2$ m xốp và $0.1$ m gạch. Các độ dẫn nhiệt là $0.5$ và $0.04$ W/(m K). Hai mặt có nhiệt độ $20$ và $0$ độ. Hãy tìm thông lượng và nhiệt độ tại các chỗ nối. Một bức tường chỉ bằng gạch với cùng thông lượng dày bao nhiêu?
:::

::: exercise exr:ewk-neumann-line {level=1}
Với những $k$ nào thì $-u'' = x^2 + k$ trên $(0, 1)$ có một nghiệm với $u'(0) = 0$ và $u'(1) = 1$? Hãy dùng @eq:ewk-compatibility, rồi tìm mọi nghiệm.
:::

::: exercise exr:ewk-classical {level=2}
Hãy chứng minh chiều ngược lại của @prop:ewk-classical. Cho $A$ thuộc lớp $C^1$, cho $b$, $c$ và $f$ liên tục, và cho $u \in H^1(U)$ thuộc lớp $C^2$. Nếu $u$ là một nghiệm yếu của $Lu = f$, thì phương trình đúng tại mỗi điểm của $U$.
:::

::: exercise exr:ewk-drift {level=2}
Cho $U$ bị chặn và $b$ thuộc lớp $C^1$ trên $\bar U$ với $\operatorname{div} b \le 2c$ trong $U$. Hãy chứng tỏ rằng $Lu = \ell$ có đúng một nghiệm yếu trong $H_0^1(U)$ với mỗi $\ell \in H^{-1}(U)$, dù $b$ lớn đến đâu. Vì sao một trường với $\operatorname{div} b = 0$ vô hại đối với năng lượng?
:::

::: exercise exr:ewk-dual {level=2}
Cho $U$ bị chặn và $\ell \in H^{-1}(U)$.

1. Hãy chứng minh phần 3 của @prop:ewk-dual: có một $F \in L^2(U; \mathbb{R}^n)$ sao cho $\ell(v) = \int_U F \cdot \nabla v \, dx$ với mọi $v \in H_0^1(U)$.
2. Hãy chứng tỏ rằng trong mọi $F$ như vậy, trường $\nabla w$ có chuẩn nhỏ nhất trong $L^2$, trong đó $-\Delta w = \ell$ và $w \in H_0^1(U)$.
:::

::: exercise exr:ewk-disc {level=2}
Cho $A = k I$ trong đĩa đơn vị và $A = I$ trong phần còn lại của mặt phẳng, với $k > 0$. Hãy tìm một nghiệm yếu của $\operatorname{div}(A \nabla u) = 0$ có dạng $u = \gamma x_1$ trong đĩa và $u = x_1 + \beta \frac{x_1}{|x|^2}$ ở ngoài. Thông lượng trong đĩa lớn gấp bao nhiêu lần thông lượng ở xa? Điều gì xảy ra khi $k \to \infty$?
:::

::: exercise exr:ewk-compact-solution {level=2}
Cho $U$ bị chặn và $N = \{0\}$. Cho $f_k \rightharpoonup f$ yếu trong $L^2(U)$, và cho $u_k, u \in H_0^1(U)$ là các nghiệm yếu của $Lu_k = f_k$ và $Lu = f$. Hãy chứng tỏ rằng $u_k \to u$ theo chuẩn của $H^1(U)$.
:::

::: exercise exr:ewk-mixed {level=2}
Cho $U$ là một miền Lipschitz liên thông, $A$ như trong @eq:ewk-elliptic, và $\Gamma_0 \subset \partial U$ có độ đo mặt dương. Đặt $V = \{ v \in H^1(U) : Tv = 0 \text{ hầu khắp nơi trên } \Gamma_0 \}$.

1. Hãy chứng tỏ rằng có một hằng số $C$ sao cho $\lVert v \rVert \le C \lVert \nabla v \rVert$ với mọi $v \in V$. Hãy giả sử điều ngược lại và dùng tính compact.
2. Hãy chứng tỏ rằng với $f \in L^2(U)$ và $h \in L^2(\partial U)$ có đúng một $u \in V$ sao cho $\int_U A \nabla u \cdot \nabla v \, dx = \int_U f v \, dx + \int_{\partial U} h v \, dS$ với mọi $v \in V$. Hàm $u$ thỏa mãn những điều kiện biên nào, nếu nó trơn?
:::

::: exercise exr:ewk-robin {level=3}
Cho $U$ là một miền Lipschitz liên thông, $f \in L^2(U)$ và $h = 0$ trong @eq:ewk-robin.

1. Hãy chứng tỏ rằng @prop:ewk-robin đúng với mọi $\kappa \in L^\infty(\partial U)$ sao cho $\kappa \ge 0$, trừ trường hợp $\kappa = 0$ hầu khắp nơi.
2. Với một hằng số $\kappa > 0$, cho $u_\kappa$ là nghiệm. Hãy chứng tỏ rằng khi $\kappa \to \infty$, $u_\kappa$ hội tụ trong $H^1(U)$ tới nghiệm của bài toán Dirichlet.
:::

::: exercise exr:ewk-weak-coefficients {level=3}
Cho $A_k(x) = 1 + \frac12 \sin(2\pi k x)$ trên $(0, 1)$, và cho $u_k \in H_0^1(0, 1)$ là nghiệm của $-(A_k u_k')' = f$ với $f \in L^2(0, 1)$.

1. Hãy chứng tỏ rằng $A_k \rightharpoonup 1$ yếu trong $L^2(0, 1)$, nhưng $u_k$ hội tụ đều tới nghiệm của $-\frac{\sqrt 3}{2} u'' = f$.
2. Hãy chứng tỏ rằng $u_k$ không hội tụ theo chuẩn của $H^1(0, 1)$, trừ khi $f = 0$.
:::

::: exercise exr:ewk-critical-potential {level=3}
Cho $n \ge 3$, cho $U$ bị chặn, $b = 0$ và $c \in L^{n/2}(U)$, không nhất thiết bị chặn.

1. Hãy chứng tỏ rằng $\int_U |c u v| \, dx \le C \lVert c \rVert_{L^{n/2}(U)} \lVert \nabla u \rVert \, \lVert \nabla v \rVert$ với $u, v \in H_0^1(U)$.
2. Hãy chứng tỏ rằng với mỗi $\varepsilon > 0$ có một $C_\varepsilon$ sao cho $\int_U |c| u^2 \, dx \le \varepsilon \lVert \nabla u \rVert^2 + C_\varepsilon \lVert u \rVert^2$ với $u \in H_0^1(U)$. Suy ra rằng @thm:ewk-fredholm đúng với $L$.
3. Những lũy thừa $c(x) = -|x|^{-s}$ nào trên $B_1$ được phép?
:::

::: exercise exr:ewk-poisson-ratio {level=3}
Cho $U \subset \mathbb{R}^2$ bị chặn, $0 \le \sigma < 1$, và đặt $D^2 u : D^2 v = \sum_{i,j} \partial_{ij} u \, \partial_{ij} v$. Bài toán tấm được tựa là tìm $u \in V = H^2(U) \cap H_0^1(U)$ sao cho
$$ \int_U \big( \sigma \, \Delta u \, \Delta v + (1 - \sigma) \, D^2 u : D^2 v \big) \, dx = \int_U f v \, dx \qquad \text{với mọi } v \in V . $$

1. Hãy chứng tỏ rằng bài toán có đúng một nghiệm với mỗi $f \in L^2(U)$.
2. Cho $U$ là đĩa đơn vị và $f = 1$. Giả sử $u$ trơn trên $\bar U$ và chỉ phụ thuộc vào $r$. Hãy chứng tỏ rằng điều kiện biên tự nhiên là $u_{rr} + \sigma u_r = 0$, và tìm $u$.
3. Với $\sigma = 0.3$, hãy so sánh độ võng tại tâm với độ võng của tấm bị ngàm.
:::

::: exercise exr:ewk-lax-milgram {level=4 source=laxmilgram1954}
Lax và Milgram dùng định lý của họ cho các phương trình parabolic. Cho $L$ như trong @thm:ewk-existence, với $\beta$ lấy từ @lem:ewk-energy.

1. Cho $h > 0$ với $h \beta < 1$. Hãy chứng tỏ rằng với mỗi $f \in L^2(U)$ có đúng một $u \in H_0^1(U)$ sao cho $u + h L u = f$, và rằng $\lVert u \rVert \le \frac{1}{1 - h\beta} \lVert f \rVert$. Ta viết $u = (1 + hL)^{-1} f$.
2. Phương pháp Euler ẩn cho $u_t + L u = 0$ thực hiện $m$ bước có độ lớn $\frac tm$. Hãy chứng tỏ rằng với $m > \beta t$, kết quả $u_m = (1 + \frac tm L)^{-m} u_0$ thỏa mãn $\lVert u_m \rVert \le (1 - \frac{\beta t}{m})^{-m} \lVert u_0 \rVert$. Giới hạn của cận này khi $m \to \infty$ là gì?
3. Cho $U$ bị chặn và $L = -\Delta$. Hãy dùng các hàm riêng của @thm:psv-eigenfunctions để chứng tỏ rằng $\lVert u_m - e^{t\Delta} u_0 \rVert \le \frac 4m \lVert u_0 \rVert$ với mọi $m \ge 1$, $t > 0$ và $u_0 \in L^2(U)$. Ở đây $e^{t \Delta} u_0 = \sum_k e^{-t\lambda_k} (u_0, w_k) \, w_k$ với một cơ sở trực chuẩn gồm các hàm riêng $w_k$.
:::

::: exercise exr:ewk-garding {level=4 source=garding1953}
Bất đẳng thức Gårding là @lem:ewk-energy cho các phương trình cấp bất kỳ. Cho $U$ bị chặn, $m \ge 1$, và cho $a_{\alpha\gamma}$ liên tục trên $\bar U$ với mọi đa chỉ số $\alpha, \gamma$ có cấp $m$. Giả sử $\sum_{\alpha, \gamma} a_{\alpha\gamma}(x) \, \xi^{\alpha + \gamma} \ge a_0 |\xi|^{2m}$ với mọi $x \in \bar U$ và $\xi \in \mathbb{R}^n$, với $a_0 > 0$. Đặt
$$ a(u, v) = \sum_{\alpha, \gamma} \int_U a_{\alpha\gamma} \, \partial^\alpha u \, \partial^\gamma v \, dx , \qquad |u|_m^2 = \sum_{|\alpha| = m} \lVert \partial^\alpha u \rVert^2 . $$

1. Cho các $a_{\alpha\gamma}$ là hằng số. Hãy dùng biến đổi Fourier để chứng tỏ rằng $a(u, u) \ge a_0 |u|_m^2$ với $u \in C_c^\infty(U)$.
2. Hãy chứng tỏ rằng có một $r > 0$ sao cho $a(u, u) \ge \frac{a_0}{2} |u|_m^2$ với mọi $u \in C_c^\infty(U)$ có giá nằm trong một hình cầu bán kính $r$.
3. Hãy chứng tỏ rằng với mỗi $\varepsilon > 0$ có một $C_\varepsilon$ sao cho $\lVert u \rVert_{H^{m-1}(U)}^2 \le \varepsilon |u|_m^2 + C_\varepsilon \lVert u \rVert^2$ với $u \in C_c^\infty(U)$.
4. Hãy chứng minh rằng có một hằng số $C$ sao cho $a(u, u) \ge \frac{a_0}{4} |u|_m^2 - C \lVert u \rVert^2$ với mọi $u \in H_0^m(U)$. Hãy lấy các hàm trơn $\eta_j$ có giá nhỏ và $\sum_j \eta_j^2 = 1$ trên $\bar U$.
:::

::: exercise exr:ewk-fem-order {level=2 compute=true}
Hãy tính các năng lượng $E_m = \lVert \nabla u_\mathcal{T} \rVert^2$ của các nghiệm phần tử hữu hạn của $-\Delta u = 1$ trên các lưới có bước $\frac1m$ với $m = 4, 8, 16, 32, 64$, trước hết trong hình vuông đơn vị, rồi trong miền hình chữ L $(-1, 1)^2 \setminus \big( [0, 1) \times (-1, 0] \big)$. Hãy xem thương của các số gia liên tiếp của $E_m$. Theo phần 2 của @thm:ewk-fem, bạn dự đoán thương nào nếu sai số có đúng cấp $h$? Bạn kết luận gì cho miền hình chữ L?
:::

::: exercise exr:ewk-lean-energy {level=2 lean=true}
Hãy chứng minh trong Lean bất đẳng thức @eq:ewk-young, và bước suy ra @lem:ewk-energy từ bất đẳng thức đó: nếu $a_0 > 0$ và $a_0 G^2 - B G m \le a$ với các số thực, thì $\frac{a_0}{2} G^2 \le a + \frac{B^2}{2 a_0} m^2$.
:::

## Thảo luận

- Một người bạn nói: “Một nghiệm yếu chỉ là một nghiệm gần đúng.” Bạn trả lời thế nào?
- Những điều kiện biên nào thuộc về không gian, và những điều kiện nào suy ra từ phương trình? Hãy dùng dầm và bức tường để tìm ra quy tắc.
- Vì sao việc tính duy nhất đủ để có sự tồn tại là một tin tốt? Điều này sai ở đâu với các phương trình có vô hạn ẩn không có dạng “toán tử đồng nhất cộng toán tử compact”?
- Dự án: hãy dựng một bức tường từ các tấm bằng hai vật liệu, chẳng hạn gỗ và xốp. Hãy đo nhiệt độ tại các chỗ nối bằng một cảm biến rẻ tiền, và tìm thương của hai độ dẫn nhiệt.
