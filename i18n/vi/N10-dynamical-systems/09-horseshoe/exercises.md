---
title: Bài tập
source: content/N10-dynamical-systems/09-horseshoe/exercises.md
source_hash: "d8653a06"
translator: agent
reviewed_by: ""
---

::: exercise exr:hors-itinerary {level=1}
Cho $p = (0.1, 0.8)$ và cho $f$ là ánh xạ móng ngựa của @def:hors-horseshoe.

1. Tính $f(p)$, $f^2(p)$, $f^3(p)$ và $f^{-1}(p)$, và chứng minh rằng $f^{-1}(p)$ không có nghịch ảnh trong $S$.
2. Ô nào trong bốn ô của @fig:hors-opening chứa $p$? Cho các ký hiệu $s_{-1}$, $s_0$, $s_1$, $s_2$ và $s_3$ của các dải mà $f^k(p)$ đi qua.
3. Chứng minh rằng quỹ đạo thuận của $p$ ở lại trong $S$ mãi mãi, và rằng $f^k(p)$ tiến tới quỹ đạo có chu kỳ $2$ qua $(\frac{3}{10}, \frac{9}{10})$.
:::

::: exercise exr:hors-henon-inverse {level=1}
1. Kiểm tra bằng cách lấy hợp rằng $H^{-1}$ của @eq:hors-henon là ánh xạ ngược của $H$, ở cả hai phía.
2. Kiểm tra rằng $L \circ H = F \circ L$ với $L(x, y) = (ax, ay/b)$ và $F$ của @eq:hors-henon-f, và rằng $L \circ H^{-1} = F^{-1} \circ L$.
3. Với $a = 1.4$ và $b = 0.3$, tính $H(0, 0)$, $H^2(0, 0)$ và $H^{-1}(0, 0)$.
:::

::: exercise exr:hors-henon-fixed {level=1}
1. Chứng minh rằng các điểm bất động của $H$ là các điểm $(x, bx)$ với $a x^2 + (1 - b) x - 1 = 0$, và rằng với $a \ne 0$ chúng tồn tại đúng khi $4a \ge -(1 - b)^2$.
2. Tính chúng với $a = 1.4$ và $b = 0.3$, và so sánh với @ex:hgr-henon.
3. Chứng minh rằng các điểm bất động của $F$ là các điểm $(u, u)$ với $u^2 + (1 - b) u - a = 0$, và tính chúng với $a = 5$ và $b = 0.3$.
:::

::: exercise exr:hors-period-two {level=2}
1. Tìm các điểm của móng ngựa với $f^2(p) = p$, và mã của chúng.
2. Có bao nhiêu điểm với $f^4(p) = p$, bao nhiêu trong số chúng có chu kỳ nguyên tố $4$, và chúng tạo thành bao nhiêu quỹ đạo?
3. Tìm điểm có mã lặp lại $0001$, bằng phương pháp của @ex:hors-period-three.
:::

::: exercise exr:hors-linear-dimension {level=2}
Thay đổi móng ngựa để nó giãn theo thừa số $4$ và co theo thừa số $5$: $V_0 = [0, \frac14] \times [0, 1]$, $V_1 = [\frac34, 1] \times [0, 1]$, và $f(x, y) = (4x, \frac15 y)$ trên $V_0$ và $(4 - 4x, 1 - \frac15 y)$ trên $V_1$.

1. Chứng minh rằng $\Lambda = C' \times C''$, với $C'$ là tập Cantor dựng bằng cách giữ lại hai phần tư ở ngoài và $C''$ là tập dựng bằng cách giữ lại hai phần năm ở ngoài.
2. Một tập Cantor dựng từ $2$ bản sao của chính nó co theo tỉ số $r$ có số chiều đồng dạng $\log 2 / \log(1/r)$. Tính nó cho $C'$ và $C''$, và tổng của chúng.
3. Chứng minh rằng $f$ trên $\Lambda$ vẫn liên hợp với phép dịch hai phía.
:::

::: exercise exr:hors-cat-cones {level=2}
Cho $A$ là ma trận của ánh xạ con mèo, và $F_k$ là các số Fibonacci, $F_0 = 0$, $F_1 = 1$.

1. Chứng minh rằng $A^n$ có các hàng $(F_{2n+1}, F_{2n})$ và $(F_{2n}, F_{2n-1})$, và rằng độ dốc của các cạnh của $A^n C$, với góc phần tư $C$, tiến tới $S = (\sqrt5 - 1)/2$.
2. Với chuẩn $\lvert v_1 \rvert + \lvert v_2 \rvert$, chứng minh rằng $\lVert A v \rVert \ge 2 \lVert v \rVert$ với $v$ trong góc phần tư $\{ v_1, v_2 \ge 0 \}$, và rằng $A^{-1}$ biến góc phần tư $\{ v_1 \ge 0 \ge v_2 \}$ vào chính nó với $\lVert A^{-1} v \rVert \ge 2 \lVert v \rVert$.
3. Giải thích phần 2 cho một phép thử bằng nón bất biến giống @prop:hors-cones cho ánh xạ con mèo như thế nào.
:::

::: exercise exr:hors-jacobian {level=2}
1. Chứng minh rằng $\det DH(x, y) = -b$ tại mọi điểm, và rằng $\det DF = -b$ cũng vậy.
2. Tính diện tích của tứ giác $Q$ của Hénon trong @fig:hors-henon-attractor bằng công thức dây giày, và diện tích của $H^5(Q)$.
3. Giải thích tại sao $H$ đảo hướng khi $b > 0$, bằng cách theo dõi các góc của một hình vuông nhỏ.
:::

::: exercise exr:hors-henon-period-two {level=2}
1. Chứng minh rằng $F$ có một quỹ đạo có chu kỳ nguyên tố $2$ đúng khi $4a > 3(1 - b)^2$, và rằng khi đó $u_0 + u_1 = 1 - b$ và $u_0 u_1 = (1 - b)^2 - a$.
2. Tính quỹ đạo với $a = 5$ và $b = 0.3$, và so sánh với kết quả của @alg:hors-periodic ở Mục 9.5.
3. Tính quỹ đạo có chu kỳ $2$ của $H$ với $a = 1.4$ và $b = 0.3$, và kiểm tra rằng nó có chu kỳ $2$.
:::

::: exercise exr:hors-henon-expansive {level=2}
1. Cho $a$ thỏa @eq:hors-threshold. Chứng minh rằng $F$ trên $\Lambda_F$ có tính giãn cách với mọi hằng số $c < 2m$ theo chuẩn max.
2. Tính $2m$ với $a = 5$, $b = 0.3$, và với $a = 10$, $b = 0.3$.
3. Tại sao không thể có một hằng số lớn hơn $2R$?
:::

::: exercise exr:hors-model {level=2}
Lấy mô hình của Mục 9.6 với $\kappa = 2$, $\delta = 0.2$ và $N = 1$.

1. Tìm $n$ nhỏ nhất, rồi $M$, $D_0$, $D_1$, $F(D_0)$ và $F(D_1)$.
2. Tìm điểm bất động của $F$ trong $D_1$ và quỹ đạo của nó qua $f$. Chu kỳ của nó là bao nhiêu?
3. Tìm điểm có chu kỳ $2$ của $F$ có quỹ đạo đi qua $D_0$ và $D_1$.
:::

::: exercise exr:hors-compute {level=2 compute=true}
Dùng các hàm `Orbit`, `Periodic` và `Boxes` của gói `horseshoe` (@alg:hors-periodic, @alg:hors-henon), với $a = 5$ và $b = 0.3$.

1. Tính các quỹ đạo có các mã $0011$, $0111$ và $0001$, và các phần dư của chúng.
2. Đếm các điểm với $F^n(z) = z$ với $n \le 12$, và so sánh với $2^n$. Lặp lại với $b = -0.3$ và $n \le 4$.
3. Chạy `Boxes` với dung sai $0.01$ với $n = 1, 2, 3$, và đếm các hộp và các mã phân biệt. `Orbit` báo gì với $a = 4$?
:::

::: exercise exr:hors-lean {level=2 lean=true}
Trong Lean, định nghĩa ánh xạ Hénon và ánh xạ của @eq:hors-henon như các hàm `ℝ × ℝ → ℝ × ℝ` với các tham số `a b : ℝ`. Chứng minh rằng với `b ≠ 0` mỗi ánh xạ là nghịch đảo trái và nghịch đảo phải của ánh xạ kia. Tách cặp bằng `Prod.mk.injEq`, và hoàn tất mỗi tọa độ bằng `field_simp` và `ring`.
:::

::: exercise exr:hors-two-branches {level=3}
Cho $I = [c, d]$, và cho $I_0, I_1 \subset I$ là các khoảng đóng rời nhau, với các ánh xạ afin $g_i$ từ $I_i$ lên $I$ có độ dốc với môđun ít nhất là $\kappa > 1$.

1. Chứng minh rằng tập $K$ các điểm của $I$ có quỹ đạo qua $g = g_0 \cup g_1$ ở lại trong $I_0 \cup I_1$ là compact và không có điểm trong.
2. Chứng minh kết quả tương tự của @lem:hors-tent-itinerary: hành trình là một phép đồng phôi từ $K$ lên $\Sigma_2$.
3. Giải thích điều này hoàn tất chứng minh của @thm:hors-smale-birkhoff trong mô hình như thế nào.
:::

::: exercise exr:hors-cones {level=3}
Hoàn tất chứng minh của @prop:hors-cones: dựng $E^s_p \subset C^s$ từ điều kiện (S), chứng minh rằng nó là một đường thẳng với $Df(p) E^s_p = E^s_{f(p)}$, và chứng minh $\lVert Df^n(p) v \rVert \le \mu^{-n} \lVert v \rVert$ với $v \in E^s_p$.
:::

::: exercise exr:hors-henon-bound {level=3}
Cho $a$ thỏa @eq:hors-threshold, và cho $u$ và $u'$ là các quỹ đạo trong $\Lambda_F$ có các mã $s$ và $s'$ trùng nhau tại các vị trí $\lvert k \rvert \le n$.

1. Chứng minh rằng $e_k = \lvert u_k - u'_k \rvert$ thỏa $e_k \le 2R$ với mọi $k$, và $e_k \le \theta \max(e_{k-1}, e_{k+1})$ với $\lvert k \rvert \le n$.
2. Suy ra $e_k \le 2R \theta^{n + 1 - \lvert k \rvert}$ với $\lvert k \rvert \le n$, và rằng các điểm $(u_0, u_{-1})$ và $(u'_0, u'_{-1})$ cách nhau nhiều nhất $2R\theta^n$.
3. Dùng phần 2 để chứng minh trực tiếp rằng ánh xạ ngược của mã $h$ của @thm:hors-henon liên tục, và chặn đường kính của tập các điểm của $\Lambda_F$ có mã với các ký hiệu cho trước $s_{-n}, \ldots, s_{n-1}$.
:::

::: exercise exr:hors-hyperbolic-limit {level=3}
Dưới các giả thiết của @prop:hors-cones, chứng minh rằng với mỗi $v \in C^u$ với $v \ne 0$ các đường thẳng qua $Df^n(f^{-n}(p)) v$ hội tụ tới $E^u_p$ khi $n \to \infty$, với tốc độ cấp số nhân. Dùng điều này để chứng minh rằng $E^u_p$ phụ thuộc liên tục vào $p$, không cần phần 2 của @thm:hors-hyperbolic.
:::

::: exercise exr:hors-smale-source {level=4 source=smale1965}
Đọc bài báo của Smale về các vi phôi có nhiều điểm tuần hoàn. So sánh móng ngựa của ông với @def:hors-horseshoe. Ông có được phép liên hợp với một phép dịch như thế nào, và ông suy ra điều gì về các điểm tuần hoàn của một vi phôi có một điểm đồng luân hoành?
:::

::: exercise exr:hors-henon-source {level=4 source=henon1976}
Đọc bài báo của Hénon về ánh xạ mang tên ông. So sánh ánh xạ của ông với @eq:hors-henon và các tham số với các tham số của @fig:hors-henon-attractor. Kiểm tra bằng một chương trình ngắn rằng tứ giác của ông được biến vào chính nó, và mô tả điều ông thấy khi phóng to tập hút.
:::
