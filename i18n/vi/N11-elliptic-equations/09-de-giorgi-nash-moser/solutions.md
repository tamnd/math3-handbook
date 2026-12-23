---
title: "Lời giải"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/solutions.md
source_hash: "d8083a7b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:edg-opening
1. $\alpha = \sqrt{a_1 / a_0} \ge 1$. Điều này không mâu thuẫn. Câu cuối nói về ma trận của chứng minh, có giá trị lớn theo hướng của các tia. Ma trận trong câu hỏi là một ma trận khác, và nghiệm của nó trơn hơn.
2. Định lý Meyers cho một $p > 2$ nào đó, và $p$ này phụ thuộc vào $a_0$ và $a_1$. Ở đây $|\nabla u|$ nằm giữa hai bội của $r^{\alpha - 1}$, nên $\nabla u \in L^p(B_1)$ khi và chỉ khi $(1 - \alpha) p < 2$. Giới hạn $\frac{2}{1 - \alpha}$ lớn hơn $2$. Khi $a_1 = 4a_0$, nó là $4$.
3. $G''(p) = (1 + p^2)^{-3/2}$. Bất đẳng thức bên phải đúng với $a_1 = 1$. Bất đẳng thức bên trái sai với mọi $a_0 > 0$, vì $G''(p) \to 0$ khi $|p| \to \infty$.
:::

::: answer chk:edg-bounded
1. Cả hai vế được nhân với $3$. Với $u(2x)$, cả hai vế giữ nguyên: cận trên đúng và trung bình không thay đổi nếu các hình cầu cũng được đổi tỉ lệ.
2. Một bước đi từ $L^2$ tới số mũ $\frac{2n}{n - 2}$, hoặc tới một số mũ hữu hạn bất kỳ khi $n = 2$. Nó không đạt tới cận trên đúng. Ta phải lặp lại bước này, và muốn vậy ta cần bất đẳng thức Caccioppoli cho các hàm mới: $(u - k_j)_+$ ở đây, hoặc các lũy thừa của $u$ trong @sec:edg-harnack.
3. $m_2(u_+, B_R) \le \sqrt\varepsilon$, nên $u \le C \sqrt\varepsilon$ trong $B_{R/2}$. Các giá trị lớn trên một tập nhỏ không còn xuất hiện trong hình cầu nhỏ hơn. @lem:edg-oscillation dùng điều này.
4. Ta cần $f \in L^{q/2}$ với một $q > 3$ nào đó. Điều này có nghĩa là $\frac{sq}{2} < 3$ với một $q > 3$ nào đó, tức là $s < 2$.
:::

::: answer chk:edg-oscillation
1. $|P| = |Q| = 1 - \frac\varepsilon2$, nên vế trái là $(l - k)(1 - \frac\varepsilon2)^2$. Tích phân của $|u'|$ trên $M$ là $l - k$. Hai vế bằng nhau ở giới hạn $\varepsilon \to 0$.
2. Hàm này không thuộc $W^{1,2}(B_R)$, nên nó không thỏa mãn các bất đẳng thức mức. Một bước nhảy có năng lượng vô hạn.
3. $\omega(4^{-j}) \le 2^{-j} \omega(1)$, và $2^{-j} = (4^{-j})^{1/2}$. Số mũ là $\frac12$.
4. Ở chỗ chọn dấu. Nếu $\{ w \le 0 \}$ nhỏ, ta dùng $-w$, và hàm này cũng phải là một nghiệm dưới. Cận của $|u - m|$ ở đầu chứng minh cũng dùng cả hai dấu. Một nghiệm dưới không nhất thiết liên tục.
:::

::: answer chk:edg-harnack
1. Trong các phần 2 và 3. Trong phần 1, thừa số $s - 1$ bằng $0$ khi $s = p = 1$. Ước lượng với $p = 1$ là đúng, nhưng nó cần thêm một bước.
2. Trung bình của $u$ trên $B_{R/2}$ ít nhất là $\frac12$. @eq:edg-weak-harnack với $p = 1$ cho $\inf_{B_{R/2}} u \ge \frac{1}{2C}$.
3. $u = 0$ trong $B_R$. Dùng @eq:edg-harnack với $K = \bar B_r$ với mỗi $r < R$.
4. $u$ là hàm tuyến tính. Thương lớn nhất khi $u = 1 + x$ và $u = 1 - x$, và ở đó nó bằng $\frac{3/2}{1/2} = 3$.
:::

::: answer chk:edg-boundary
1. Cả hai đều lồi. Phía bên kia của tiếp tuyến, hoặc của đường thẳng chứa cạnh, có một nửa của mỗi đĩa $B_r(x)$. Vậy $\theta = \frac\pi2$ dùng được cho cả hai, với mọi $r$.
2. Tại tâm, nơi $B_r(0) \setminus U$ là một điểm. Theo @exr:esb-point-capacity, các hàm trong $H_0^1(U)$ không nhận thấy điểm này. Nếu $g(0) = 1$ và $g = 0$ trên mặt cầu, thì nghiệm là $u = 0$, và nó không nhận giá trị $1$ tại $0$.
3. Trong khẳng định rằng $\eta w_j$ bằng $0$ ngoài một tập con compact của $U$. Nếu không có điều đó, $w$ có thể nhảy tại $\partial U$, và khi đó nó không thuộc $H^1(B_r)$.
4. Vế trái giữ nguyên. Hàm $u(2x)$ là nghiệm của một phương trình với $4 V(2x)$, nên $\Lambda^{n/4}$ được nhân với $4^{n/4} = 2^{n/2}$. Chuẩn được nhân với $2^{-n/2}$. Vế phải cũng giữ nguyên.
:::

::: answer chk:edg-hilbert
1. Lúc đầu ta chỉ biết $\nabla u \in L^2$. Hàm $\partial_k u$ có thể không có đạo hàm, và khi đó @eq:edg-linearized không có nghĩa.
2. Ở cận của nửa chuẩn Hölder của $v_h$. Cận này sẽ không đều theo $h$, và định lý Arzelà-Ascoli sẽ không cho giới hạn nào.
3. Không. Hàm này thuộc $H^1(B_1)$, và mọi nghiệm đều trơn theo @thm:edg-smooth. Nhưng $|x|$ không có đạo hàm tại $0$.
4. $\nabla u$ liên tục Hölder, $u \in H^2(V)$ với mỗi $V \Subset U$, và $\partial_k u$ là nghiệm của @eq:edg-linearized với một ma trận liên tục. Bước đi tới $C^{1,\gamma}$ cho $\partial_k u$ cần $D^2 G$ liên tục Hölder.
:::

::: answer chk:edg-green
1. $\sqrt{\det A} = 8$ và $(A^{-1} x \cdot x)^{-1/2} = \frac{2}{|x|}$. Vậy $\Phi_A = \frac14 \Phi$, như ta thấy trực tiếp từ $-4 \Delta \Phi_A = -\Delta \Phi$.
2. $G_A(x, y) \to 0$ nếu $x$ tiến tới một điểm biên chính quy, còn $|x - y|^{2 - n}$ không tiến tới $0$. Điều kiện giữ $x$ ở xa biên.
3. $(E^{-2/3})' = \frac23 c$, nên $E$ có dáng điệu như $t^{-3/2}$.
4. Có. Theo @eq:edg-capacity, chuỗi Wiener của $\operatorname{cap}_A$ hội tụ nếu chuỗi của $\operatorname{cap}$ hội tụ, và tiêu chuẩn Wiener đúng cho $A$ theo [@littman1963].
:::

::: answer chk:edg-homogenization
1. $A(1 + \chi')$ là một hằng số $c$ khi $e = 1$, nên $\chi' = \frac cA - 1$. Trung bình của $\chi'$ là $0$, nên $c = \big( \int_0^1 \frac{dy}{A} \big)^{-1}$, và $\bar A = c$.
2. Thông lượng $\sigma_\varepsilon$ và $\nabla w_\varepsilon$, và trong phương trình thứ hai là $\tau_\varepsilon$ và $\nabla u_\varepsilon$. Hai tích là cùng một hàm, và hiệu của hai phương trình không chứa nó.
3. $\bar A = 10 \, I$. Trung bình điều hòa là $\frac{200}{101} = 1.98$, và trung bình cộng là $50.5$.
4. Nói chung là không. Nếu có, thì $A(\frac x\varepsilon) \nabla u_\varepsilon$ sẽ hội tụ yếu tới tích của trung bình cộng của $A$ với $\nabla u$. Nhưng giới hạn là $\bar A \nabla u$.
:::

::: answer chk:edg-computing
1. Với $s$ nhỏ, ta có $\arctan s \approx s$, nên $\alpha \approx \frac4\pi \sqrt{b/a}$. Số này lớn hơn $\sqrt{b/a}$ với thừa số $1.27$. Cả hai tiến tới $0$.
2. Nhiệt đi qua hai nửa ô, hết nửa này đến nửa kia, và @ex:ewk-wall cho trung bình điều hòa. Với các lớp, nó là chính xác. Trung bình cộng cho thông lượng quá lớn tại mỗi mặt phân cách, và một sai số cấp $h$.
3. Tâm của các ô trong một hình cầu không chạm tới mép của nó. Trong một hình cầu nhỏ, phần bị thiếu chiếm tỉ lệ lớn hơn. Vì thế dao độ đo được giảm quá nhanh.
4. Ma trận $A = kI$ đối xứng, nên $\bar A_{12} = \bar A_{21}$. Đây là thông lượng trung bình theo hướng thẳng đứng khi $e = e_1$. Cộng $k_{ij} (\chi_j - \chi_i)$ trên mọi mặt nằm ngang và nhân với $h$.
:::

## Bài tập

::: solution exr:edg-hundred
*Phần 1.* $\alpha = \sqrt{1/100} = 0.1$. Bất đẳng thức $|u| \le r^{0.1} \le \frac12$ đúng khi $r \le 2^{-10} = 0.00098$. Vậy một nửa của toàn bộ sự chênh lệch nhiệt độ nằm trong một đĩa có bán kính chỉ bằng một phần nghìn.

*Phần 2.* $\frac4\pi \arctan \frac{1}{10} = 0.1269$.
:::

::: solution exr:edg-threshold
Ở đây $K = C$ và $\beta = 1$, nên ngưỡng là $\frac{1}{Cb}$. Viết $y_k = \frac{1}{Cb} \, b^{-k} z_k$. Khi đó $z_{k+1} = z_k^2$. Tại ngưỡng, $z_0 = 1$ và $y_k = \frac{1}{Cb} \, b^{-k} \to 0$. Với giá trị gấp đôi, $z_k = 2^{2^k}$, và $y_k \to \infty$.
:::

::: solution exr:edg-means
Theo hướng vuông góc với các lớp, trung bình điều hòa là $\frac{2}{1 + 1/9} = 1.8$, và dọc theo các lớp, trung bình cộng là $5$. Bàn cờ có $\sqrt9 = 3$ theo @prop:edg-checkerboard. Theo @eq:edg-means, mỗi cấu trúc có $1.8 \le \bar A e \cdot e \le 5$, và các lớp đạt tới cả hai đầu.
:::

::: solution exr:edg-liouville-bounded
*Phần 2.* Phần 1 là trường hợp $\beta = 0$. Cố định $x$ và $y$, và dùng @eq:edg-holder với $m = 0$ trong $B_R(0)$ với $R$ lớn. Trung bình không vượt quá $K (1 + R)^\beta$, nên $|u(x) - u(y)| \le C K |x - y|^\gamma R^{-\gamma} (1 + R)^\beta \to 0$ khi $R \to \infty$.

*Phần 3.* Cho $\beta \in (0, 1)$. Hàm $r^\beta \cos \theta$ của @prop:edg-sharp-exponent với $a_0 = \beta^2$ và $a_1 = 1$ là một nghiệm trên $\mathbb{R}^n$. Nó không phải là hằng số, và nó không vượt quá $|x|^\beta$.
:::

::: solution exr:edg-sequence-proof
Điều kiện về ngưỡng nói rằng $K y_0^\beta \le b^{-1/\beta}$. Khẳng định đúng khi $j = 0$. Nếu nó đúng với $j$, thì
$$ y_{j+1} \le K b^j \, b^{-j(1 + \beta)/\beta} \, y_0^{1+\beta} = b^{-j/\beta} \, K y_0^\beta \, y_0 \le b^{-(j+1)/\beta} y_0 . $$
Nếu hệ thức truy hồi và điều kiện về ngưỡng đúng với dấu $=$, thì cả hai bất đẳng thức đều là đẳng thức.
:::

::: solution exr:edg-positive-subsolution
*Phần 1.* Hàm $\eta^2 u \ge 0$ thuộc $H_0^1(B_R)$. Nó cho $\int \eta^2 A \nabla u \cdot \nabla u \le -2 \int \eta u \, A \nabla u \cdot \nabla \eta$. Vậy $a_0 \int \eta^2 |\nabla u|^2 \le 2 a_1 \int \eta |\nabla u| \, u |\nabla \eta|$, và bất đẳng thức Cauchy-Schwarz cho điều phải chứng minh.

*Phần 2.* Lấy $\rho$ với $\rho^{2-n} = k$. Với $\varphi \ge 0$ trong $C_c^\infty(B_R)$, tích phân từng phần ngoài $B_\rho$ cho $\int \nabla u_k \cdot \nabla \varphi = -(n - 2) \rho^{1-n} \int_{\partial B_\rho} \varphi \, dS \le 0$. Vậy $u_k$ là một nghiệm dưới. Lấy $\eta = 1$ trên $B_{R/2}$. Khi $k$ lớn, vế phải không phụ thuộc vào $k$. Vế trái ít nhất là
$$ \int_{B_{R/2} \setminus B_\rho} |\nabla |x|^{2-n}|^2 \, dx = (n - 2) \, n \omega_n \big( k - (R/2)^{2-n} \big) \to \infty . $$
:::

::: solution exr:edg-positive-part
*Phần 1.* Theo @lem:esb-truncation, hàm thử thuộc $H_0^1(U)$, và gradient của nó là $h_\varepsilon(u) \nabla \varphi + \frac{1}{\varepsilon} \varphi \, \mathbf{1}_{\{0 < u < \varepsilon\}} \nabla u$. Phần thứ hai cho một số hạng $\ge 0$. Vậy $\int h_\varepsilon(u) \, A \nabla u \cdot \nabla \varphi \, dx \le 0$. Khi $\varepsilon \to 0$, ta có $h_\varepsilon(u) \to \mathbf{1}_{\{u > 0\}}$, và định lý hội tụ trội cho $\int A \nabla u_+ \cdot \nabla \varphi \, dx \le 0$. Nếu $v \ge 0$ thuộc $H_0^1(U)$ và $\varphi_j \to v$ với $\varphi_j \in C_c^\infty(U)$, thì $(\varphi_j)_+ \to v$ trong $H^1(U)$ theo @prop:esb-zero-rules. Sau khi làm trơn, đây là các hàm thử $\ge 0$, nên bất đẳng thức cũng đúng với $v$.

*Phần 2.* $|u| = u_+ + (-u)_+$, và cả hai phần đều thỏa mãn bất đẳng thức theo phần 1.

*Phần 3.* $\min(u, v) = u - (u - v)_+$, và $u - v$ là một nghiệm. Vậy $\min(u, v)$ là một nghiệm trên.
:::

::: solution exr:edg-harnack-line
Thông lượng $c = a u'$ là hằng số. Giả sử $c \ge 0$, nếu không thì lấy đối xứng. Khi đó $u$ tăng. Ta có
$$ u(-\tfrac12) \ge \int_{-1}^{-1/2} \frac{c}{a} \, dx \ge \frac{c}{2 a_1} , \qquad u(\tfrac12) - u(-\tfrac12) = \int_{-1/2}^{1/2} \frac ca \, dx \le \frac{c}{a_0} \le \frac{2 a_1}{a_0} \, u(-\tfrac12) . $$
Có đẳng thức khi $u(-1) = 0$, $a = a_1$ trên $(-1, -\frac12)$ và $a = a_0$ trên $(-\frac12, \frac12)$. Vậy ở đây hằng số tăng như lũy thừa bậc nhất của $\frac{a_1}{a_0}$.
:::

::: solution exr:edg-layers
Gọi $k_h$ là trung bình điều hòa. Với $e = e_1$, lấy $\chi$ chỉ phụ thuộc vào $y_1$ với $\chi' = \frac{k_h}{k} - 1$. Đạo hàm này có trung bình $0$, nên $\chi$ tuần hoàn. Thông lượng $k (e_1 + \nabla \chi) = k_h e_1$ là hằng, và @eq:edg-cell đúng. Vậy $\bar A e_1 = k_h e_1$. Với $j \ge 2$, lấy $\chi = 0$: tích phân của $k(y_1) \, \partial_j \varphi$ trên $Y$ bằng $0$, vì $\varphi$ tuần hoàn theo $y_j$. Vậy $\bar A e_j = \big( \int_0^1 k \, dt \big) e_j$.
:::

::: solution exr:edg-loglog
*Phần 1.* Với $r = |x|$, ta có $u_r = -\frac{1}{rL}$ và
$$ f = -u_{rr} - \frac{n - 1}{r} u_r = \frac{n - 2}{r^2 L} + \frac{1}{r^2 L^2} . $$
Vì $L \ge 1$, ta có $0 \le f \le \frac{n - 1}{r^2 L}$. Khi $n \ge 3$, phép thế $s = L$ cho
$$ \int_{B_1} \frac{dx}{r^n L^{n/2}} = n \omega_n \int_1^\infty s^{-n/2} \, ds < \infty . $$
Khi $n = 2$, ta có $f = \frac{1}{r^2 L^2}$, và $\int_{B_1} f \, dx = 2\pi$. Với $s > \frac n2$, tích phân của $r^{n - 1 - 2s} L^{-2s}$ trên $(0, 1)$ là vô hạn.

*Phần 2.* Năng lượng là $n \omega_n \int_0^1 r^{n-3} L^{-2} \, dr < \infty$. Các hàm $(u - \varepsilon)_+$ bằng $0$ gần $\partial B_1$ và tiến tới $u$ trong $H^1(B_1)$, nên $u \in H_0^1(B_1)$. Cho $\varphi \in C_c^\infty(B_1)$. Ta lấy tích phân từng phần ngoài $B_\varepsilon$. Tích phân trên $\partial B_\varepsilon$ không vượt quá $C \varepsilon^{n-1} \cdot \frac{1}{\varepsilon} \to 0$. Vậy $\int \nabla u \cdot \nabla \varphi \, dx = \int f \varphi \, dx$. Khi $n \ge 3$, ta có $\frac n2 \ge \frac{2n}{n+2}$, nên $f \in H^{-1}(B_1)$ theo @thm:esm-sobolev, và phương trình đúng với mọi $\varphi \in H_0^1(B_1)$.

*Phần 3.* Điều kiện $q > n$. Hàm $u$ không bị chặn, nhưng $f \in L^{q/2}(B_1)$ khi $q = n$. Khi $q = n$, số mũ $\beta = \frac2n - \frac2q$ bằng $0$. Khi đó $y_{j+1} \le C b^j y_j$, và bất đẳng thức này không buộc $y_j \to 0$.
:::

::: solution exr:edg-turn
*Phần 1.* Lấy $\psi \in H_{\mathrm{per}}^1$ thỏa mãn $\int_Y \nabla \psi \cdot \nabla \varphi = \int_Y J\sigma \cdot \nabla \varphi$ với mọi $\varphi \in H_{\mathrm{per}}^1$, và đặt $\rho = J\sigma - \nabla \psi$. Khi đó $\int_Y \rho \cdot \nabla \varphi = 0$. Ta cũng có $\int_Y \rho \cdot J \nabla \varphi = 0$: ta có $\int_Y J\sigma \cdot J \nabla \varphi = \int_Y \sigma \cdot \nabla \varphi = 0$, và $\int_Y \nabla \psi \cdot J \nabla \varphi = 0$ vì các đạo hàm cấp hai giao hoán. Với $\varphi$ trơn, trường $\nabla(\partial_1 \varphi) - J \nabla (\partial_2 \varphi)$ là $\Delta \varphi \, e_1$, nên $\int_Y \rho_1 \Delta \varphi = 0$. Với $\varphi = e^{2\pi i m \cdot y}$, ta thấy rằng mọi hệ số Fourier của $\rho_1$ với $m \ne 0$ bằng $0$. Vậy $\rho_1$ là hằng, và $\rho_2$ cũng vậy theo cùng cách. Hằng số đó là trung bình của $J\sigma$, tức là $J \bar A e$.

*Phần 2.* Theo phần 1, trường $\frac1k (J \bar A e + \nabla \psi) = \frac1k J\sigma = J(e + \nabla \chi_e)$. Tích phân của nó với $\nabla \varphi$ bằng $0$ như trước. Vậy $\psi$ là nghiệm của bài toán trong ô ứng với $\frac1k$ theo hướng $J \bar A e$, và thông lượng trung bình là $\bar B J \bar A e = J e$. Điều này đúng với mọi $e$, nên $\bar B = J \bar A^{-1} J^{-1}$.

*Phần 3.* $\frac1k$ là $\frac{b}{ab}$ trên các ô trắng và $\frac{a}{ab}$ trên các ô đen. Đây là $\frac{1}{ab} k$, tịnh tiến một đoạn $\frac12 e_1$. Một phép tịnh tiến không làm thay đổi thông lượng trung bình, và một thừa số thì đưa được ra ngoài.

*Phần 4.* Một phép quay $90$ độ quanh tâm của một ô vuông giữ nguyên $k$. Vậy $J^{-1} \bar A J = \bar A$. Các ma trận giao hoán với $J$ là $cI + dJ$. Vì $k I$ đối xứng, $\bar A$ cũng đối xứng, và $d = 0$. Bây giờ các phần 2 và 3 nói rằng $\frac1c = \frac{c}{ab}$, và $c = \sqrt{ab}$.
:::

::: solution exr:edg-hole-filling
Cho $x \in B_{R/2}$ và $r \le \frac R2$. Theo @exr:edq-hole trong $B_{R/2}(x)$, ta có $\int_{B_r(x)} |\nabla u|^2 \le C (\frac rR)^{2\alpha} E$ với $E = \int_{B_R} |\nabla u|^2$. Theo @thm:esm-poincare-wirtinger, đổi tỉ lệ sang $B_r(x)$,
$$ J(u, B_r(x)) \le C r^2 \int_{B_r(x)} |\nabla u|^2 \, dx \le C E R^{-2\alpha} \, r^{2 + 2\alpha} . $$
Khi $n = 2$, đây là @eq:esc-campanato với $\gamma = \alpha$. Vậy $u$ liên tục Hölder với số mũ $\alpha$ trong $B_{R/2}$.

Khi $n \ge 3$, ta sẽ cần $r^{2 + 2\alpha} \le C r^{n + 2\gamma}$, và do đó $\alpha > \frac{n - 2}{2}$. Việc lấp lỗ hổng chỉ cho một $\alpha > 0$ nhỏ nào đó. Đây là lý do vì sao trường hợp mặt phẳng dễ hơn, với Morrey cũng vậy.
:::

::: solution exr:edg-removable
Gọi $\xi_k$ là các hàm của @exr:esb-point-capacity: $0 \le \xi_k \le 1$, $\xi_k = 1$ gần $0$, $\nabla \xi_k \to 0$ trong $L^2$, và $\xi_k = 0$ ngoài các hình cầu co lại về $0$.

*Phần 1.* Lấy $\eta \in C_c^\infty(B_1)$ với $\eta = 1$ trên $B_{1/2}$, và đặt $\zeta = \eta (1 - \xi_k)$. Ta dùng hàm thử $\zeta^2 u$, bằng $0$ gần $0$. Như trong @exr:edg-positive-subsolution
$$ \int \zeta^2 |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int u^2 |\nabla \zeta|^2 \, dx \le C \sup u^2 \Big( \int |\nabla \eta|^2 \, dx + \int |\nabla \xi_k|^2 \, dx \Big) . $$
Cho $k \to \infty$. Theo bổ đề Fatou, $\nabla u \in L^2(B_{1/2})$. Với $\varphi \in C_c^\infty(B_{1/2})$, ta có $\int u \, \partial_i ((1 - \xi_k) \varphi) = -\int \partial_i u \, (1 - \xi_k) \varphi$. Vì $u$ bị chặn và $\nabla \xi_k \to 0$ trong $L^2$, giới hạn cho thấy $\nabla u$ là gradient yếu trong $B_{1/2}$.

*Phần 2.* Cho $\varphi \in C_c^\infty(B_1)$. Hàm thử $(1 - \xi_k) \varphi$ cho
$$ \int (1 - \xi_k) \, A \nabla u \cdot \nabla \varphi \, dx = \int \varphi \, A \nabla u \cdot \nabla \xi_k \, dx . $$
Vế phải không vượt quá $C \lVert \nabla u \rVert_{L^2(S)} \lVert \nabla \xi_k \rVert \to 0$, trong đó $S$ là giá của $\varphi$. Vế trái tiến tới $\int A \nabla u \cdot \nabla \varphi \, dx$.

*Phần 3.* Lấy $a_0 = 1$, $a_1 = 100$ và ma trận của @prop:edg-sharp-exponent. Hàm $r^{-1/10} \cos \theta$ là nghiệm của phương trình khi $r > 0$, vì lại có $a_1 (-\alpha)^2 = a_0$. Đối với $\Delta$, một kỳ dị cô lập trong mặt phẳng hoặc có cỡ $\log r$, hoặc có cỡ ít nhất là $\frac1r$; không có gì nằm giữa. Với một ma trận thô, một lũy thừa nhỏ như $r^{-1/10}$ cũng có thể xảy ra.
:::

::: solution exr:edg-half-space
*Phần 1.* Đặt $w = u$ trong $H$ và $w = 0$ ở những chỗ khác. Với $k > 0$ và $\zeta \in C_c^\infty(B_r)$, hàm $\zeta^2 (u - k)_+$ có giá compact trong $H \cap B_r$, vì $u$ liên tục và $u = 0$ trên $\partial H$. Vậy nó là một hàm thử, và chứng minh của @lem:edg-caccioppoli cho @eq:edg-levels với $N = 0$. Với $k = 0$, cho $k \to 0$. Điều này cũng chứng tỏ $w_+ \in H^1(B_\rho)$ với mỗi $\rho < r$. Nếu $M(r) > 0$, thì $\frac{w}{M(r)}$ không vượt quá $1$ trong $B_r$ và bằng $0$ trong một nửa của $B_{r/2}$. @lem:edg-oscillation với $\theta = \frac12$ cho điều phải chứng minh.

*Phần 2.* Nếu $M(1) = 0$, thì $u = 0$ trong $H$ theo @thm:edg-harnack. Nếu không, lấy $\gamma$ với $(1 - \eta)^{-1} = 4^\gamma$. Với $4^j \le r < 4^{j+1}$, ta được $M(r) \ge M(4^j) \ge 4^{j\gamma} M(1) \ge 4^{-\gamma} M(1) \, r^\gamma$. Vậy một nghiệm dương bằng $0$ trên $\partial H$ không thể bị chặn.

*Phần 3.* Hàm $r^\alpha \sin \theta$ với ma trận của @prop:edg-sharp-exponent ứng với $a_0 = \alpha^2$ và $a_1 = 1$.
:::

::: solution exr:edg-degiorgi
*Phần 1.* Đặt $v = u - \eta w$ và $S = \{ \eta > 0, \, u > k \}$. Ngoài $S$ ta có $\nabla v = \nabla u$, và các năng lượng đều hữu hạn. Vậy $a_0 \int_S |\nabla u|^2 \le a_1 \int_S |\nabla v|^2$. Trong $S$ ta có $\nabla u = \nabla w$ và $\nabla v = (1 - \eta) \nabla w - w \nabla \eta$. Do đó
$$ a_0 \int_S |\nabla w|^2 \, dx \le 2 a_1 \int_S (1 - \eta)^2 |\nabla w|^2 \, dx + 2 a_1 \int_S w^2 |\nabla \eta|^2 \, dx . $$
Trên $B_\rho$, tích phân thứ nhất ở vế phải bằng $0$. Chọn $\eta$ với $|\nabla \eta| \le \frac{C}{r - \rho}$.

*Phần 2.* Đặt $\Phi(\rho) = \int_{B_\rho} |\nabla w|^2$ và $W = \int_{B_r} w^2$. Ta lấp lỗ hổng. Với $\vartheta = \frac{C}{C + 1} < 1$, ta được $\Phi(\rho') \le \vartheta \, \Phi(r') + \frac{C W}{(r' - \rho')^2}$ với mọi $\rho \le \rho' < r' \le r$. Lấy $\vartheta < \tau^2 < 1$, $\rho_0 = \rho$ và $\rho_{i+1} = \rho_i + (1 - \tau) \tau^i (r - \rho)$. Các bán kính này tiến tới $r$. Ta dùng bất đẳng thức cho mỗi cặp $\rho_i$, $\rho_{i+1}$, lần lượt từng cặp:
$$ \Phi(\rho) \le \vartheta^m \Phi(r) + \frac{C W}{(1 - \tau)^2 (r - \rho)^2} \sum_{i=0}^{m-1} \Big( \frac{\vartheta}{\tau^2} \Big)^i . $$
Khi $m \to \infty$, ta được $\int_{B_\rho} |\nabla w|^2 \le \frac{C}{(r - \rho)^2} \int_{B_r} w^2$.

*Phần 3.* Hàm $-u$ có cùng tính chất đó đối với $g(x, -p)$. Vậy bất đẳng thức của phần 2 đúng với $u$ và $-u$ tại mọi độ cao. Các chứng minh của @thm:edg-bounded và @lem:edg-oscillation chỉ dùng @eq:edg-levels với các hàm $\eta$ bằng $1$ trên một hình cầu và bằng $0$ ngoài một hình cầu lớn hơn. Với các hàm này, bất đẳng thức đó suy ra từ phần 2, trong đó ta dùng thêm một hình cầu nằm giữa hai hình cầu ấy. Vậy chứng minh của @thm:edg-holder đúng cho $u$ với $N_R = 0$.

*Phần 4.* Ông chứng minh định lý cho mọi hàm thỏa mãn bất đẳng thức của phần 2, với $u$ và với $-u$ và tại mọi độ cao. Nghiệm của các phương trình là ứng dụng của ông. Bất đẳng thức của @lem:edg-isoperimetric cũng có ở đó: ông chặn dưới tích phân của $|\nabla u|$ giữa hai độ cao bằng kích thước của hai tập.
:::

::: solution exr:edg-nash
*Phần 1.* Ta có $|\hat v| \le \lVert v \rVert_{L^1}$, và theo @thm:plch-plancherel, $\int |2 \pi \xi|^2 |\hat v|^2 \, d\xi = \lVert \nabla v \rVert^2$. Vậy
$$ \lVert v \rVert^2 \le \omega_n \rho^n \lVert v \rVert_{L^1}^2 + \frac{1}{4 \pi^2 \rho^2} \lVert \nabla v \rVert^2 . $$
Chọn $\rho^{n+2} = \lVert \nabla v \rVert^2 / \lVert v \rVert_{L^1}^2$. Khi đó $\lVert v \rVert^2 \le C \, \lVert \nabla v \rVert^{2n/(n+2)} \lVert v \rVert_{L^1}^{4/(n+2)}$. Lũy thừa $\frac{n+2}{n}$ của bất đẳng thức này là điều phải chứng minh.

*Phần 2.* Khối lượng $m = \int u \, dx$ không phụ thuộc vào $t$. Với $E = \lVert u(\cdot, t) \rVert^2$, ta được $E' = -2 \int A \nabla u \cdot \nabla u \le -2 a_0 \lVert \nabla u \rVert^2 \le -c \, m^{-4/n} E^{1 + 2/n}$. Vậy $(E^{-2/n})' \ge \frac{2c}{n} m^{-4/n}$, và $E \le C m^2 t^{-n/2}$.

*Phần 3.* Với dữ liệu có cả hai dấu, dùng phần 2 cho phần dương và phần âm. Do tính đối xứng
$$ \Big| \int (S_t g) \, h \, dx \Big| = \Big| \int g \, (S_t h) \, dx \Big| \le \lVert g \rVert \, \lVert S_t h \rVert \le C t^{-n/4} \lVert g \rVert \, \lVert h \rVert_{L^1} . $$
Vậy $\sup |S_t g| \le C t^{-n/4} \lVert g \rVert$. Bây giờ $S_t = S_{t/2} S_{t/2}$, và hai cận kết hợp lại cho lũy thừa $t^{-n/2}$.

*Phần 4.* Ông chặn mômen thứ nhất $\int |x| \, u \, dx$ bằng một bội của $\sqrt t$, và để làm điều đó ông dùng entropy $-\int u \log u \, dx$. Với cận dưới, ông theo dõi một trung bình của $\log(u + \delta)$ với trọng số $e^{-|x|^2}$, sau khi đổi tỉ lệ về $t = 1$. Cầu nối của Moser trong @sec:edg-harnack cũng dùng lôgarit.
:::

::: solution exr:edg-random
Với $40$ cấu trúc cho mỗi kích thước, và $4 \times 4$ ô trong mỗi hạt, chương trình cho

| $m$ | $16$ | $32$ | $64$ |
| --- | --- | --- | --- |
| trung bình | $1.959$ | $1.971$ | $1.969$ |
| độ phân tán | $0.099$ | $0.038$ | $0.019$ |

Các lần tung đồng xu khác cho các chữ số khác. Với $40$ cấu trúc, chính độ phân tán có sai số khoảng $11$ phần trăm. Trung bình hầu như không phụ thuộc vào $m$, và độ phân tán giảm xấp xỉ như $\frac1m$. Lý do là $\bar A_{11}$ là một trung bình trên $m^2$ hạt, và các hạt xa nhau gần như độc lập. Phương sai của một trung bình như vậy có cấp $m^{-2}$, và độ phân tán là căn bậc hai của nó.

Giới hạn là $\sqrt{1 \cdot 4} = 2$. Chứng minh giống chứng minh cho bàn cờ. Nếu ta đổi chỗ hai vật liệu, ta được $4 / k$ thay cho $k$, và một cấu trúc có cùng phân phối xác suất, vì đồng xu cân đối. Một phép quay $90$ độ cũng không thay đổi phân phối này. Vậy giới hạn là $c I$ với $\frac1c = \frac c4$. Các trung bình tính được nhỏ hơn $2$ một chút, vì các trung bình điều hòa tại các mặt làm cho lưới dẫn nhiệt quá kém gần các góc. @ex:edg-cell cho thấy cùng sai số đó ở bàn cờ.
:::

::: solution exr:edg-lean-sequence
Chứng minh là một phép quy nạp. Bước quy nạp cần $2 \cdot 2^k \cdot (2^{-k} y_0)^2 = 2 y_0 \cdot 2^{-k} y_0 \le \frac12 \cdot 2^{-k} y_0$.

```lean
import Mathlib

/-- Fast convergence: the case K = b = 2 and beta = 1. -/
theorem fast_convergence (y : ℕ → ℝ) (h0 : ∀ k, 0 ≤ y k)
    (h : ∀ k, y (k + 1) ≤ 2 * 2 ^ k * y k ^ 2) (hy : y 0 ≤ 1 / 4) (k : ℕ) :
    y k ≤ (1 / 2) ^ k * y 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 : y k ^ 2 ≤ ((1 / 2) ^ k * y 0) ^ 2 := pow_le_pow_left₀ (h0 k) ih 2
    have h2 : (2 : ℝ) ^ k * (1 / 2) ^ k = 1 := by
      rw [← mul_pow]; norm_num
    have h3 : 0 ≤ (1 / 2 : ℝ) ^ k * y 0 := by
      have := h0 0
      positivity
    calc y (k + 1) ≤ 2 * 2 ^ k * y k ^ 2 := h k
      _ ≤ 2 * 2 ^ k * ((1 / 2) ^ k * y 0) ^ 2 := by gcongr
      _ = 2 * (2 ^ k * (1 / 2) ^ k) * y 0 * ((1 / 2) ^ k * y 0) := by ring
      _ = 2 * y 0 * ((1 / 2) ^ k * y 0) := by rw [h2]; ring
      _ ≤ 1 / 2 * ((1 / 2) ^ k * y 0) := by
        apply mul_le_mul_of_nonneg_right _ h3
        linarith
      _ = (1 / 2) ^ (k + 1) * y 0 := by ring
```
:::
