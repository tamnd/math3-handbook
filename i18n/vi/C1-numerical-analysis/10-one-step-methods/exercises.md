---
title: "Bài tập"
source: content/C1-numerical-analysis/10-one-step-methods/exercises.md
source_hash: "30c8580a"
translator: agent
reviewed_by: ""
---

::: exercise exr:osm-by-hand {level=1}
Cho $y' = t - y$, $y(0) = 1$, với nghiệm $y = t - 1 + 2 e^{-t}$.

1. Thực hiện hai bước của phương pháp Euler với $h = 0.5$, và so sánh $y_2$ với $y(1)$.
2. Thực hiện một bước của phương pháp Runge-Kutta cổ điển với $h = 1$. Cho $k_1, \dots, k_4$ và sai số của $y_1$.
:::

::: exercise exr:osm-heun-tableau {level=1}
1. Viết bảng Butcher của phương pháp Heun (@alg:heun-method), và kiểm tra các điều kiện bậc 2 trong @eq:osm-order-conditions. Điều kiện nào của bậc 3 không được thỏa?
2. Chứng minh rằng hàm số gia của nó Lipschitz theo $y$ với $\Lambda = L (1 + \frac{1}{2} h L)$ nếu $f$ Lipschitz với hằng số $L$.
:::

::: exercise exr:osm-midpoint-lte {level=1}
Tính sai số chặt cụt địa phương của phương pháp trung điểm $y_{n + 1} = y_n + h f(t_n + \frac{1}{2} h, y_n + \frac{1}{2} h f(t_n, y_n))$:

1. cho $y' = \lambda y$, đến các số hạng bậc $h^{4}$;
2. cho $y' = 3 t^{2}$ và $t_n = 0$, một cách chính xác.

Các kết quả có phù hợp với bậc 2 không?
:::

::: exercise exr:osm-pendulum-system {level=1}
Viết phương trình con lắc $u'' = -\sin u$, $u(0) = 1$, $u'(0) = 0$ thành một hệ cấp một cùng với giá trị ban đầu của nó. Chứng minh rằng vế phải Lipschitz với $L = 1$ theo chuẩn max, và rằng $E = \frac{1}{2} y_2^{2} - \cos y_1$ không đổi dọc theo các nghiệm.
:::

::: exercise exr:osm-two-stage-order {level=2}
Tìm bậc của phương pháp với $c = (0, \frac{2}{3})$, $a_{21} = \frac{2}{3}$ và $b = (\frac{1}{4}, \frac{3}{4})$. Những điều kiện nào của bậc 3 được thỏa, và điều kiện nào không? Kiểm tra câu trả lời của bạn trên $y' = y$.
:::

::: exercise exr:osm-two-stage-family {level=2}
Tìm mọi phương pháp Runge-Kutta hiện với 2 nấc và bậc 2. Chứng minh rằng không phương pháp nào trong số đó có bậc 3. Những phương pháp nào trong họ này là phương pháp Heun và phương pháp trung điểm?
:::

::: exercise exr:osm-taylor-two {level=2}
Với $y' = t + y^{2}$, $y(0) = 0$:

1. Viết phương pháp Taylor bậc 2.
2. Thực hiện một bước với $h = 0.1$.
3. Nghiệm có khai triển $y = \frac{1}{2} t^{2} + \frac{1}{20} t^{5} + \dots$. So sánh, và giải thích vì sao sai số nhỏ hơn $h^{3}$.
:::

::: exercise exr:osm-implicit-newton {level=2}
Cho $y' = -y^{2}$, $y(0) = 1$, với nghiệm $1/(1 + t)$.

1. Viết phương trình của một bước Euler ẩn với $h = 0.1$, và giải nó chính xác.
2. Thực hiện hai lần lặp của phương pháp Newton từ $z^{(0)} = 1$, và so sánh.
3. Chứng minh rằng hàm số gia của phương pháp Euler ẩn Lipschitz với $\Lambda = L / (1 - hL)$ khi $hL < 1$.
:::

::: exercise exr:osm-discrete-gronwall {level=2}
Một chương trình có điều khiển cỡ bước dùng các bước $h_0, h_1, \dots$ với $t_{n + 1} = t_n + h_n$. Cho $a_{n + 1} \le (1 + h_n \Lambda) a_n + \delta_n$, với mọi số đều $\ge 0$. Chứng minh rằng
$$ a_n \le e^{\Lambda (t_n - t_0)} \Big( a_0 + \sum_{j = 0}^{n - 1} \delta_j \Big) . $$
Với một bước cố định và $\delta_j = C h^{p + 1}$, bất đẳng thức này cho gì, so với @lem:osm-discrete-gronwall?
:::

::: exercise exr:osm-half-steps {level=2}
Cho một phương pháp bậc $p$ có sai số địa phương $C(t_n) h^{p + 1} + O(h^{p + 2})$ với $C$ trơn. Chứng minh ước lượng @eq:osm-half-steps cho kết quả $w$ của hai nửa bước. Sau đó chứng minh rằng $w + (w - y_h)/(2^{p} - 1)$ có sai số địa phương $O(h^{p + 2})$.
:::

::: exercise exr:osm-arenstorf-work {level=2 compute=true}
Giải bài toán Arenstorf @eq:osm-arenstorf trong một chu kỳ bằng gói Go `examples/C1/ode`, và đo sai số $\lvert y(T) - y(0) \rvert$ theo chuẩn max.

1. Dùng RK4 với $20{,}000$ và $40{,}000$ bước cố định. Từ hai sai số và bậc 4, ước lượng số lần tính $f$ để có sai số $10^{-6}$.
2. Dùng `DoPri` với $\mathrm{tol} = 10^{-8}, 10^{-10}, 10^{-11}$, và ghi lại số lần tính và các sai số.
3. So sánh chi phí để có sáu chữ số đúng.
:::

::: exercise exr:osm-order-three {level=3}
Tìm mọi phương pháp Runge-Kutta hiện với 3 nấc, bậc 3, $c_2 = \frac{1}{2}$ và $c_3 = 1$. Chứng minh rằng với $f$ không phụ thuộc vào $y$, phương pháp là công thức Simpson.
:::

::: exercise exr:osm-stage-barrier {level=3}
Chứng minh khẳng định thứ nhất của @prop:osm-butcher-barrier: một phương pháp Runge-Kutta hiện với $s$ nấc có bậc không quá $s$. Nói riêng, không có phương pháp hiện nào với 3 nấc có bậc 4. Sau đó chứng minh rằng một phương pháp với $s$ nấc và bậc $s$ cho $y_{n + 1} = (1 + h + \dots + h^{s}/s!) \, y_n$ trên $y' = y$.
:::

::: exercise exr:osm-trapezoid-energy {level=3}
Cho $A$ là một ma trận thực với $A^{\mathsf T} = -A$, nên các nghiệm của $y' = A y$ có chuẩn Euclid không đổi.

1. Chứng minh rằng phương pháp hình thang giữ đúng $\lvert y_n \rvert_2$, với mọi $h > 0$.
2. Tổng quát hơn, cho $Q(y) = y^{\mathsf T} S y$ với $S$ đối xứng và $S A + A^{\mathsf T} S = 0$. Chứng minh rằng phương pháp hình thang giữ $Q$.
3. Chứng minh rằng phương pháp Euler và RK4 không giữ $\lvert y_n \rvert_2$ cho bộ dao động.
:::

::: exercise exr:osm-step-formula {level=3}
Chứng minh công thức cỡ bước @eq:osm-step-formula từ mô hình $\mathrm{err} \approx C h^{q + 1}$ với $C$ là hằng số. Nếu mô hình đúng chính xác, $\mathrm{err}$ của bước tiếp theo bằng bao nhiêu, và vì sao việc nó nhỏ hơn 1 là tốt? Công thức thay đổi gì nếu một chương trình điều khiển sai số trên một đơn vị bước, $\mathrm{err}/h$, thay cho sai số mỗi bước?
:::

::: exercise exr:osm-rooted-trees {level=4 source=butcher1963}
Một cây có gốc là một cây với một đỉnh được đánh dấu là gốc. Với một cây $\mathsf t$ có $\lvert \mathsf t \rvert$ đỉnh, định nghĩa mật độ $\gamma(\mathsf t)$ bởi $\gamma(\bullet) = 1$ và $\gamma(\mathsf t) = \lvert \mathsf t \rvert \, \gamma(\mathsf t_1) \cdots \gamma(\mathsf t_m)$, trong đó $\mathsf t_1, \dots, \mathsf t_m$ là các cây con phía trên gốc. Định lý Butcher nói rằng phương pháp có bậc $p$ khi và chỉ khi $\Phi(\mathsf t) = 1/\gamma(\mathsf t)$ với mọi cây có không quá $p$ đỉnh, với một trọng số sơ cấp $\Phi(\mathsf t)$ được dựng từ $b$ và $A$.

1. Vẽ 8 cây có gốc có không quá 4 đỉnh và tính mật độ của chúng.
2. Tìm quy tắc dựng $\Phi(\mathsf t)$, và kiểm tra rằng tám phương trình chính là @eq:osm-order-conditions.
3. Đếm số cây có 5 đỉnh.
:::

::: exercise exr:osm-dormand-prince {level=4 source=dormand1980}
Kiểm tra bằng số học hữu tỉ chính xác rằng các trọng số $b$ của @eq:osm-dopri thỏa tám điều kiện của @eq:osm-order-conditions, và $\hat b$ cũng vậy. Sau đó đọc cách Dormand và Prince chọn các hệ số, và giải thích vì sao cặp của họ được thiết kế cho ngoại suy địa phương, khác với cặp cũ hơn của Fehlberg.
:::

## Cùng trao đổi

- Phương pháp Euler trên con lắc thêm năng lượng, nên nó sai về mặt định tính, mặc dù sai số của nó là $O(h)$. Hãy tìm một bài toán khác mà một phương pháp bậc một cho một bức tranh sai về mặt định tính.
- Một người dùng yêu cầu $\mathrm{tol} = 10^{-6}$ và mong có sáu chữ số đúng trong câu trả lời. Hãy giải thích cho người dùng đó dung sai điều khiển cái gì và không điều khiển cái gì.
- Khi nào bạn chọn một phương pháp Taylor tính bằng vi phân tự động thay cho một cặp Runge-Kutta?
- Dự án nhỏ: viết một chương trình vẽ các cỡ bước của `DoPri` trên bài toán Kepler với tâm sai $0.5$, $0.9$ và $0.99$, và liên hệ bước nhỏ nhất với khoảng cách tại điểm cận nhật.
