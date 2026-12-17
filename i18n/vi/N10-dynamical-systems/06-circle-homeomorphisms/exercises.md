---
title: Bài tập
source: content/N10-dynamical-systems/06-circle-homeomorphisms/exercises.md
source_hash: ""
translator: agent
reviewed_by: ""
---

::: exercise exr:rotn-rotation-of-rotation {level=1}
Cho $0 < \varepsilon \le 1/(8\pi)$ và $F(x) = x + \frac14 + \varepsilon \sin 8\pi x$.

1. Chứng minh rằng $F$ là phép nâng của một đồng phôi đường tròn $f$, và $F(x + \frac14) = F(x) + \frac14$.
2. Tính quỹ đạo của $0$, và chứng minh rằng $\rho(F) = \frac14$.
3. Chứng minh rằng $\frac{1}{16}$ không phải là một điểm tuần hoàn của $f$. Suy ra rằng $f$ không liên hợp với phép quay $R_{1/4}$, dù hai ánh xạ có cùng số quay.
:::

::: exercise exr:rotn-sine-lift {level=1}
Cho $F(x) = x + 0.1 \sin 2\pi x$.

1. Chứng minh rằng $F$ là phép nâng của một đồng phôi đường tròn $f$, và tìm các điểm bất động của $f$ trong $[0, 1)$.
2. Tính $F'$ tại các điểm bất động, và xác định điểm bất động nào hút và điểm nào đẩy.
3. Tìm $\rho(F)$, và mô tả $\omega(x)$ với mọi $x$, phù hợp với @prop:rotn-rational-limit.
:::

::: exercise exr:rotn-fixed-point {level=1}
Cho $F$ là một phép nâng của một đồng phôi đường tròn.

1. Chứng minh rằng $\min_x (F(x) - x) \le \rho(F) \le \max_x (F(x) - x)$.
2. Chứng minh rằng nếu $F(x) > x$ với mọi $x$, thì $\rho(F) > 0$. (Gợi ý: $F(x) - x$ có chu kỳ $1$.)
3. Từ phần 2 và định lý giá trị trung gian (@thm:intermediate-value), suy ra rằng $\rho(F) = 0$ kéo theo $F$ có một điểm bất động. Đây là trường hợp $p/q = 0/1$ của @thm:rotn-rational.
:::

::: exercise exr:rotn-arnold-half {level=2}
Cho $F_{\omega, K}$ là họ Arnold @eq:rotn-arnold, với $0 \le K \le 1$.

1. Chứng minh rằng $F_{1/2, K}(0) = \frac12$ và $F_{1/2, K}(\frac12) = 1$, và suy ra rằng $\rho(F_{1/2, K}) = \frac12$.
2. Đặt $S(x) = -x$. Chứng minh rằng $S \circ F_{\omega, K} \circ S = F_{-\omega, K}$, và suy ra rằng $\rho(F_{-\omega, K}) = -\rho(F_{\omega, K})$ và $\rho(F_{1 - \omega, K}) = 1 - \rho(F_{\omega, K})$.
3. Suy ra rằng lưỡi $T_{1/2}$ đối xứng qua đường thẳng $\omega = \frac12$, và $T_{2/3}$ là ảnh gương của $T_{1/3}$.
:::

::: exercise exr:rotn-rotations-conjugate {level=2}
1. Đặt $S(x) = -x$. Chứng minh rằng $S \circ R_\alpha \circ S^{-1} = R_{-\alpha}$.
2. Cho $h$ là một phép đồng phôi của đường tròn có bậc $-1$, và $f$ là một đồng phôi đường tròn. Chứng minh rằng $h \circ f \circ h^{-1}$ là một đồng phôi đường tròn có số quay $-\rho(f)$. (Gợi ý: viết $h = (h \circ S) \circ S$.)
3. Suy ra rằng $R_\alpha$ và $R_\beta$ liên hợp qua một phép đồng phôi nào đó của đường tròn khi và chỉ khi $\beta \equiv \alpha$ hoặc $\beta \equiv -\alpha \pmod 1$.
:::

::: exercise exr:rotn-tongue-half {level=2}
Đặt $k = K/2\pi$ và $\omega = \frac12 + \delta$, và cho $F = F_{\omega, K}$ là ánh xạ Arnold @eq:rotn-arnold.

1. Chứng minh rằng $F^2(x) - x - 1 = 2\delta + k \sin a - k \sin(a + 2\pi\delta + 2\pi k \sin a)$ với $a = 2\pi x$.
2. Khai triển tới bậc hai theo $\delta$ và $k$, và chứng minh rằng $F^2(x) - x - 1 = 2\delta - 2\pi k \delta \cos a - \pi k^2 \sin 2a$ sai khác các số hạng bậc ba.
3. Từ @eq:rotn-locked suy ra rằng bậc của $\frac12$ có độ rộng $K^2/4\pi$ sai khác các số hạng bậc ba theo $K$. So sánh với độ rộng $0.0195$ tại $K = \frac12$ tìm được bằng @alg:rotn-tongue.
:::

::: exercise exr:rotn-composition {level=2}
Cho $F$ và $G$ là các phép nâng của các đồng phôi đường tròn.

1. Giả sử $F \circ G = G \circ F$. Chứng minh rằng $\rho(F \circ G) = \rho(F) + \rho(G)$. (Gợi ý: $(F \circ G)^n = F^n \circ G^n$, và dùng @eq:rotn-error hai lần.)
2. Cho $F(x) = x + 0.15 (1 - \cos 2\pi x)$ và $G(x) = x + 0.15 (1 + \cos 2\pi x)$. Chứng minh rằng cả hai đều là phép nâng của các đồng phôi đường tròn có số quay $0$, và $\rho(F \circ G) > 0$.
3. $F$ và $G$ của phần 2 có giao hoán không?
:::

::: exercise exr:rotn-pruefer-zeros {level=2}
Cho $p > 0$ và $Q$ liên tục có chu kỳ $T > 0$, và cho $F$ là ánh xạ Prüfer của $(p y')' + Q y = 0$ trong @sec:rotn-homeomorphisms.

1. Gọi $N(t)$ là số không điểm của một nghiệm $y \ne 0$ trong $(0, t]$. Chứng minh rằng $N(nT)/n \to \rho(F)$ khi $n \to \infty$, và giới hạn này như nhau với mọi nghiệm.
2. Tìm $\rho(F)$ khi $p = 1$ và $Q = c^2$ là một hằng số dương, từ các không điểm của $\sin(ct)$.
3. Chứng minh rằng $\rho(F) = 0$ khi $Q \le 0$. (Gợi ý: từ $(p y')' = -Q y$ chứng minh rằng một nghiệm $y \ne 0$ có nhiều nhất một không điểm.)
:::

::: exercise exr:rotn-three-gaps {level=2}
Cho $\rho = \sqrt2 - 1 = [0; 2, 2, 2, \ldots]$, với các mẫu số của phân số hội tụ $1, 2, 5, 12, \ldots$.

1. Tính $\| \rho \|$, $\| 2\rho \|$ và $\| 5\rho \|$ tới bốn chữ số.
2. Với $2 \le N \le 7$, liệt kê độ dài của các cung bị cắt ra bởi $j\rho \bmod 1$, $0 \le j < N$. Kiểm tra @prop:rotn-three-distance, và kiểm tra rằng độ dài ngắn nhất là $\| q\rho \|$ với $q_k$ lớn nhất nhỏ hơn $N$.
3. Chứng minh rằng $0.2426 = \| \rho \| - \| 2\rho \|$ và $\| 5\rho \| = \| \rho \| - 2 \| 2\rho \|$. Giải thích đồng nhất thức thứ hai bằng hệ thức truy hồi $q_2 = 2q_1 + q_0$ và dấu của $q_k \rho - p_k$ trong @prop:rotn-closest-returns.
:::

::: exercise exr:rotn-inverse {level=2}
Cho $f$ là một đồng phôi đường tròn có phép nâng $F$.

1. Chứng minh rằng $F^{-1}$ là một phép nâng của $f^{-1}$ và $\rho(F^{-1}) = -\rho(F)$.
2. Chứng minh rằng $\rho(F^{-k}) = -k \rho(F)$ với mọi $k \ge 1$, và $\rho(f^{-1}) = -\rho(f)$ trên đường tròn.
3. Chứng minh rằng $f$ và $f^{-1}$ có cùng các điểm tuần hoàn, và kiểm tra rằng điều này phù hợp với @thm:rotn-rational.
:::

::: exercise exr:rotn-staircase-compute {level=2 compute=true}
Dùng hàm `Tongue` của gói `rotation` (@alg:rotn-tongue).

1. Tính độ rộng của bậc của $p/q$ tại $K = 1$ với mọi phân số $p/q$ trong $(0, 1)$ có $q \le 8$, và cộng thêm các bậc của $0$ và $1$ bên trong $[0, 1]$, mỗi bậc có độ rộng $K/2\pi$. Các bậc với $q \le 5$ lấp đầy bao nhiêu phần của $[0, 1]$, và các bậc với $q \le 8$ thì sao?
2. Làm lại với $K = \frac12$.
3. So sánh hai tổng khi $q$ tăng với các kết quả của Świątek và Arnold được trích dẫn trong @sec:rotn-staircase.
:::

::: exercise exr:rotn-lean {level=2 lean=true}
Mathlib biểu diễn một phép nâng của một ánh xạ đường tròn bậc $1$ bằng kiểu `CircleDeg1Lift`, số tịnh tiến của nó bằng `CircleDeg1Lift.translationNumber`, và phép tịnh tiến theo $\alpha$ bằng `CircleDeg1Lift.translate (Multiplicative.ofAdd α)`. Hãy chứng minh trong Lean rằng phép tịnh tiến theo $\alpha$ có số tịnh tiến $\alpha$, và lũy thừa bậc $n$ của nó có số tịnh tiến $n\alpha$. Chứng minh thêm rằng một liên hợp của nó qua một phép nâng khả nghịch có số tịnh tiến $\alpha$.
:::

::: exercise exr:rotn-semiconjugate-rho {level=3}
Cho $F$ và $G$ là các phép nâng của các đồng phôi đường tròn, và cho $H \colon \mathbb{R} \to \mathbb{R}$ liên tục và không giảm với $H(x + 1) = H(x) + 1$ và $H \circ F = G \circ H$.

1. Chứng minh rằng $|H(x) - x - H(0)| < 1$ với mọi $x$.
2. Chứng minh rằng $\rho(F) = \rho(G)$. Đây là bước trong chứng minh của @prop:rotn-denjoy-example dùng @prop:rotn-conjugacy cho một ánh xạ chỉ đơn điệu.
3. Kết quả có còn đúng không nếu $H$ liên tục với $H(x + 1) = H(x) + 1$ nhưng không đơn điệu?
:::

::: exercise exr:rotn-rational-alternate {level=3}
Cho $f$ là một vi phôi đường tròn $C^1$ với $\rho(f) = p/q$ tối giản. Giả sử $f$ có hữu hạn điểm tuần hoàn, và $(f^q)'(x) \ne 1$ tại mỗi điểm đó.

1. Chứng minh rằng $(f^q)'$ nhận cùng một giá trị tại mọi điểm của một quỹ đạo tuần hoàn.
2. Đặt $g(x) = F^q(x) - x - p$ với phép nâng $F$ có $\rho(F) = p/q$. Chứng minh rằng các không điểm của $g$ trong $[0, 1)$ là các điểm tuần hoàn, và dấu của $g'$ đổi luân phiên từ một không điểm sang không điểm tiếp theo.
3. Suy ra rằng các quỹ đạo tuần hoàn hút và đẩy của $f$ xen kẽ nhau quanh đường tròn, và số quỹ đạo mỗi loại bằng nhau. Kiểm tra điều này trên @fig:rotn-periodic.
:::

::: exercise exr:rotn-order {level=3}
Hãy chứng minh trường hợp hữu tỉ của @prop:rotn-order. Cho $\rho(F) = p/q$ tối giản, và $F^q(x) = x + p$.

1. Chứng minh rằng $F^{n + q}(x) = F^n(x) + p$ với mọi $n$, nên mọi điểm $F^n(x) + m$ đều bằng một điểm $F^j(x) + m'$ nào đó với $0 \le j < q$.
2. Cho $y = F^{j}(x)$, $0 < k < q$ và $m \in \mathbb{Z}$. Chứng minh rằng $F^k(y) \ne y + m$. Chứng minh rằng $F^k(y) < y + m$ kéo theo $F^{qk}(y) < y + qm$, và suy ra rằng $kp < qm$. Chứng minh tương tự rằng $F^k(y) > y + m$ kéo theo $kp > qm$.
3. Suy ra @eq:rotn-order với $\le$ thay cho $<$. Suy ra rằng các điểm $x_j = \pi(F^j(x))$, $0 \le j < q$, nằm trên đường tròn theo thứ tự vòng của các điểm $jp/q \bmod 1$.
:::

::: exercise exr:rotn-poincare-limit {level=3}
Cho $f$ là một đồng phôi đường tròn có số quay vô tỉ $\rho$, và cho $h$ là phép nửa liên hợp của @thm:rotn-poincare. Gọi $E$ là hợp các phần trong của những thớ $h^{-1}(t)$ là cung, và gọi $\Omega$ là phần bù của $E$.

1. Chứng minh rằng $f(E) = E$, và $E$ là hợp của đếm được khoảng lang thang.
2. Cho $x \in \mathbb{S}$ và $y \in \Omega$. Chứng minh rằng $y \in \omega(x)$. (Gợi ý: $h$ không hằng trên bất kỳ cung mở $U$ nào quanh $y$, nên $h(U)$ chứa một cung mở, và quỹ đạo thuận của $h(x)$ dưới $R_\rho$ trù mật.)
3. Chứng minh rằng $\omega(x) \subseteq \Omega$, để $\omega(x) = \Omega$ với mọi $x$.
4. Chứng minh rằng $\Omega$ đóng, không có điểm cô lập, và hoặc là cả đường tròn hoặc có phần trong rỗng.
:::

::: exercise exr:rotn-denjoy-source {level=4 source=denjoy1932}
Bài báo của Denjoy về các đường cong xác định bởi phương trình vi phân trên mặt xuyến [@denjoy1932] chứa cả định lý lẫn ví dụ của ông.

1. Tìm điều kiện về đạo hàm mà dưới đó Denjoy chứng minh rằng ánh xạ trở về không có khoảng lang thang. So sánh nó với giả thiết của @thm:rotn-denjoy.
2. Tìm cách ông dựng một ví dụ $C^1$ có một khoảng lang thang. Ông chọn độ dài của các cung được chèn vào như thế nào, và ông làm cho đạo hàm liên tục ra sao?
3. Denjoy làm việc với dòng trên mặt xuyến, không phải với ánh xạ đường tròn. Hãy chuyển một trong các phát biểu của ông về các đường cong tích phân thành một phát biểu về các quỹ đạo của ánh xạ trở về.
:::

::: exercise exr:rotn-arnold-source {level=4 source=arnold1961}
Bài báo của Arnold về các mẫu số nhỏ và các ánh xạ của đường tròn lên chính nó [@arnold1961] nghiên cứu họ $x \mapsto x + \omega + \varepsilon \sin 2\pi x$ và phép liên hợp giải tích với một phép quay.

1. Tìm hình vẽ các miền trong mặt phẳng tham số nơi số quay hữu tỉ. Arnold nói gì về hình dạng của chúng gần $\varepsilon = 0$?
2. Tìm điều kiện về số quay mà dưới đó ông chứng minh rằng một ánh xạ giải tích gần một phép quay thì liên hợp giải tích với phép quay đó. Liên hệ điều kiện này với các liên phân số của @sec:rotn-link-t1.
3. Arnold cũng chứng minh rằng với $\varepsilon$ nhỏ, hầu hết các $\omega$ cho một số quay vô tỉ. "Hầu hết" theo nghĩa nào?
:::
