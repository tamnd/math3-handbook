---
title: Định lý đảo, và các sai số nhỏ của mô hình
source: content/C24-control-theory/05-lyapunov-control/03-lyct-converse.md
source_hash: "03942834"
translator: agent
reviewed_by: ""
---

Luật điều khiển $u = 2\theta + 2\theta'$ của Mục 4.7 giữ thanh của @eq:lyct-pendulum thẳng đứng, vì phần tuyến tính của vòng kín là một ma trận Hurwitz. Nhưng mô hình không chính xác: chiếc xe có ma sát, thanh có một khối lượng mà mô hình bỏ qua, và động cơ phản ứng chậm. Luật điều khiển có còn tác dụng với một hệ hơi khác mô hình không? Một hàm Lyapunov trả lời câu hỏi này, và mục này chỉ ra rằng một hàm như vậy tồn tại mỗi khi phần tuyến tính là một ma trận Hurwitz.

## Tính ổn định mũ

Trong mục này $W \subseteq \mathbb{R}^n$ là tập mở với $0 \in W$, và $f \colon W \to \mathbb{R}^n$ là Lipschitz địa phương với $f(0) = 0$, với dòng $\varphi_t$.

::: definition def:lyct-exponential (Tính ổn định mũ) {lean="none: một định nghĩa bằng lời; chưa có kế hoạch gắn với Lean"}
Gốc tọa độ **ổn định mũ** đối với $x' = f(x)$ nếu có các số $C \ge 1$, $\mu > 0$ và $r > 0$ sao cho với mỗi $x$ có $|x| < r$ nghiệm $\varphi_t(x)$ tồn tại với mọi $t \ge 0$ và
$$ |\varphi_t(x)| \le C e^{-\mu t} |x| \qquad (t \ge 0) . $$ {#eq:lyct-exponential}
:::

Tính ổn định mũ kéo theo tính ổn định tiệm cận: với $\varepsilon > 0$ lấy $\delta = \min(r, \varepsilon / C)$. Điều ngược lại sai. Với $x' = -x^3$ nghiệm là
$$ \varphi_t(x) = \frac{x}{\sqrt{1 + 2 x^2 t}} , $$
vì đạo hàm của nó là $-x^3 (1 + 2x^2 t)^{-3/2} = -\varphi_t(x)^3$. Gốc tọa độ ổn định tiệm cận, và thậm chí ổn định tiệm cận toàn cục. Nhưng một cận @eq:lyct-exponential với $x \ne 0$ sẽ cho $\sqrt{1 + 2x^2 t} \ge e^{\mu t} / C$ với mọi $t \ge 0$, mà hàm mũ tăng nhanh hơn căn bậc hai. Vậy không có cận như vậy, với bất kỳ điểm xuất phát $x \ne 0$ nào.

## Ba điều kiện tương đương

::: theorem thm:lyct-converse (Định lý đảo cho tính ổn định mũ) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f \colon W \to \mathbb{R}^n$ thuộc lớp $C^1$ với $f(0) = 0$, và đặt $A = Df(0)$. Các điều sau là tương đương.

1. Gốc tọa độ ổn định mũ đối với $x' = f(x)$.
2. Ma trận $A$ là một ma trận Hurwitz.
3. Có một $r > 0$ với $B_r \subseteq W$, một hàm $V \colon B_r \to \mathbb{R}$ thuộc lớp $C^1$ và các số dương $c_1, c_2, c_3, c_4$ sao cho với mọi $x \in B_r$
$$ c_1 |x|^2 \le V(x) \le c_2 |x|^2 , \qquad \nabla V(x) \cdot f(x) \le -c_3 |x|^2 , \qquad |\nabla V(x)| \le c_4 |x| . $$ {#eq:lyct-converse}
:::

Khẳng định rằng (1) cho một hàm $V$ là một **định lý Lyapunov đảo**. Chứng minh (1) suy ra (3) dựng $V$ từ chính các nghiệm, và đây là bước mở rộng được cho các loại ổn định khác.

::: proof
*(1) suy ra (3).* Cho $C$, $\mu$ và $r_0$ như trong @def:lyct-exponential. Chọn $\varrho > 0$ với $\overline{B}_\varrho \subseteq W$, và gọi $L > 0$ là một cận của chuẩn của $Df$ trên $\overline{B}_\varrho$. Hình cầu này lồi, nên $|f(x) - f(y)| \le L |x - y|$ ở đó, và $|f(x)| \le L |x|$. Đặt $r = \min(r_0, \varrho / C)$. Với $|x| < r$ cận này cho $|\varphi_t(x)| \le C |x| < \varrho$, nên toàn bộ phần quỹ đạo với $t \ge 0$ nằm trong $B_\varrho$. Chọn $T > 0$ với $C^2 e^{-2\mu T} \le \frac12$, và đặt
$$ V(x) = \int_0^T |\varphi_t(x)|^2 \, dt \qquad (x \in B_r) . $$ {#eq:lyct-converse-v}
Theo @thm:dep-differentiable dòng thuộc lớp $C^1$ trên một tập mở chứa $[0, T] \times B_r$, nên hàm dưới dấu tích phân thuộc lớp $C^1$ theo $(t, x)$. Lấy đạo hàm dưới dấu tích phân trên khoảng compact $[0, T]$ cho thấy $V$ thuộc lớp $C^1$, với
$$ \nabla V(x) = 2 \int_0^T D\varphi_t(x)^{\mathsf T} \varphi_t(x) \, dt . $$
Ta tìm bốn hằng số.

- Cận trên. $V(x) \le \int_0^\infty C^2 e^{-2\mu t} |x|^2 \, dt = \frac{C^2}{2\mu} |x|^2$, nên $c_2 = C^2 / (2\mu)$.
- Cận dưới. Dọc theo quỹ đạo, $\frac{d}{dt} |\varphi_t(x)|^2 = 2 \varphi_t(x) \cdot f(\varphi_t(x)) \ge -2L |\varphi_t(x)|^2$. Vậy $|\varphi_t(x)|^2 e^{2Lt}$ không giảm, và $|\varphi_t(x)|^2 \ge e^{-2Lt} |x|^2$. Do đó $V(x) \ge c_1 |x|^2$ với $c_1 = (1 - e^{-2LT}) / (2L)$.
- Đạo hàm. Theo tính chất dòng, $V(\varphi_s(x)) = \int_s^{s+T} |\varphi_t(x)|^2 \, dt$ với $s \ge 0$. Đạo hàm tại $s = 0$ bằng $\nabla V(x) \cdot f(x)$ theo quy tắc dây chuyền, và bằng $|\varphi_T(x)|^2 - |x|^2$ theo định lý cơ bản của giải tích. Vậy $\nabla V(x) \cdot f(x) \le (C^2 e^{-2\mu T} - 1) |x|^2 \le -\frac12 |x|^2$, và $c_3 = \frac12$.
- Gradient. Ma trận $Y(t) = D\varphi_t(x)$ là nghiệm của $Y' = Df(\varphi_t(x)) Y$ với $Y(0) = I$, theo @thm:dep-differentiable. Với một vectơ $v$, hàm $u(t) = |Y(t) v|$ thỏa mãn $u(t) \le |v| + \int_0^t L u(s) \, ds$. Vậy $u(t) \le e^{Lt} |v|$ theo @thm:dep-gronwall, và $\lVert Y(t) \rVert \le e^{Lt}$. Do đó $|\nabla V(x)| \le \int_0^T 2 e^{Lt} C e^{-\mu t} |x| \, dt \le 2 C T e^{LT} |x|$, và $c_4 = 2 C T e^{LT}$.

*(3) suy ra (1).* Đặt $\varrho = r \sqrt{c_1 / c_2}$, cho $|x| < \varrho$, và đặt $v(t) = V(\varphi_t(x))$ chừng nào quỹ đạo còn nằm trong $B_r$. Khi đó $v' \le -c_3 |\varphi_t(x)|^2 \le -(c_3 / c_2) v$, nên $v(t) e^{(c_3/c_2) t}$ không tăng, và
$$ |\varphi_t(x)|^2 \le \frac{v(t)}{c_1} \le \frac{v(0)}{c_1} e^{-(c_3/c_2) t} \le \frac{c_2}{c_1} |x|^2 e^{-(c_3/c_2) t} . $$
Nói riêng $|\varphi_t(x)| \le \sqrt{c_2/c_1} \, |x|$, và số này nhỏ hơn $\sqrt{c_2/c_1} \, \varrho = r$. Vậy quỹ đạo không thể tới mặt cầu $|y| = r$: trước thời điểm đầu tiên $t_1$ mà nó nằm trên mặt cầu đó, cận này đúng; theo tính liên tục, cận cũng đúng tại $t_1$, và khi đó $|\varphi_{t_1}(x)| < r$. Quỹ đạo nằm trong một hình cầu compact bên trong $B_r$, nên nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup. Đây là @eq:lyct-exponential với $C = \sqrt{c_2 / c_1}$ và $\mu = c_3 / (2 c_2)$.

*(1) suy ra (2).* Theo @thm:dep-differentiable, $Y(t) = D\varphi_t(0)$ là nghiệm của $Y' = Df(\varphi_t(0)) Y = AY$ với $Y(0) = I$, vì $\varphi_t(0) = 0$. Vậy $D\varphi_t(0) = e^{tA}$. Với một vectơ thực $v$, $e^{tA} v$ là giới hạn của $\varphi_t(hv) / h$ khi $h \to 0$, nên $|e^{tA} v| \le C e^{-\mu t} |v|$. Với một vectơ phức $w = a + ib$ với $a$ và $b$ thực, ta được $|e^{tA} w| \le C e^{-\mu t} (|a| + |b|) \le \sqrt 2 \, C e^{-\mu t} |w|$. Cho $\lambda$ là một trị riêng của $A$, với một vectơ riêng $w \ne 0$. Khi đó $e^{tA} w = e^{\lambda t} w$, nên $e^{t \operatorname{Re} \lambda} \le \sqrt 2 \, C e^{-\mu t}$ với mọi $t \ge 0$. Do đó $\operatorname{Re} \lambda \le -\mu < 0$. Lập luận này cũng loại trừ các trị riêng nằm trên trục ảo, nơi mà riêng phần tuyến tính không quyết định được tính ổn định tiệm cận.

*(2) suy ra (3).* Theo @thm:lyap-equation có một ma trận đối xứng xác định dương $P$ với $A^{\mathsf T} P + PA = -I$. Đặt $V(x) = x^{\mathsf T} P x$, khi đó $c_1$ và $c_2$ là trị riêng nhỏ nhất và lớn nhất của $P$, và $\nabla V(x) = 2Px$ cho $c_4 = 2 \lVert P \rVert$. Viết $f(x) = Ax + \rho(x)$. Vì $f$ khả vi tại $0$, có một $r > 0$ với $B_r \subseteq W$ và $|\rho(x)| \le |x| / (4 \lVert P \rVert)$ trên $B_r$. Ở đó
$$ \nabla V(x) \cdot f(x) = x^{\mathsf T} (A^{\mathsf T} P + PA) x + 2 x^{\mathsf T} P \rho(x) \le -|x|^2 + \tfrac12 |x|^2 , $$
nên $c_3 = \frac12$.
:::

::: example ex:lyct-converse-pendulum
Với thanh và luật điều khiển $u = 2\theta + 2\theta'$, vòng kín có phần tuyến tính
$$ A = \begin{bmatrix} 0 & 1 \\ -1 & -2 \end{bmatrix} . $$
Viết $P$ với các hàng $(p, q)$ và $(q, s)$. Phương trình $A^{\mathsf T} P + PA = -I$ cho $-2q = -1$, $p - 2q - s = 0$ và $2q - 4s = -1$. Vậy $q = s = \frac12$ và $p = \frac32$. Các trị riêng của $P$ là $1 \pm \frac{\sqrt 2}{2}$, nên gần $0$ chứng minh cho $c_1 = 1 - \frac{\sqrt 2}{2} \approx 0.293$, $c_2 = 1 + \frac{\sqrt 2}{2} \approx 1.707$, $c_3 = \frac12$ và $c_4 = 2 + \sqrt 2 \approx 3.414$. Tốc độ trong (1) là $\mu = c_3 / (2c_2) \approx 0.146$, với $C = \sqrt{c_2 / c_1} = 1 + \sqrt 2$.
:::

## Các sai số nhỏ của mô hình

Cho hệ thực là $x' = f(x) + g(t, x)$, trong đó $g$ là sai số của mô hình. Hàm $V$ của mô hình cũng dùng được cho hệ thực, chừng nào $g$ còn nhỏ so với độ dự trữ trong @eq:lyct-converse.

::: proposition prop:lyct-robust (Tính ổn định mũ vẫn còn khi có sai số nhỏ) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $f$, $V$, $r$ và $c_1, \dots, c_4$ như trong phần (3) của @thm:lyct-converse. Cho $g \colon [0, \infty) \times B_r \to \mathbb{R}^n$ liên tục, với một đạo hàm $D_x g$ liên tục theo $(t, x)$.

1. Nếu $|g(t, x)| \le \gamma |x|$ trên $[0, \infty) \times B_r$ với $\gamma < c_3 / c_4$, thì gốc tọa độ ổn định mũ đối với $x' = f(x) + g(t, x)$, đều theo thời điểm xuất phát: với $t_0 \ge 0$ và $|x(t_0)| < r \sqrt{c_1/c_2}$,
$$ |x(t)| \le \sqrt{c_2/c_1} \, e^{-\mu (t - t_0)} |x(t_0)| \quad (t \ge t_0) , \qquad \mu = \frac{c_3 - \gamma c_4}{2 c_2} . $$
2. Nếu $|g(t, x)| \le \delta$ trên $[0, \infty) \times B_r$ với $\delta < (c_3 / c_4) \, r \sqrt{c_1 / c_2}$, thì mỗi nghiệm có $|x(0)| < r \sqrt{c_1/c_2}$ tồn tại với mọi $t \ge 0$, nằm trong $B_r$, và
$$ \limsup_{t \to \infty} |x(t)| \le \frac{c_4}{c_3} \sqrt{\frac{c_2}{c_1}} \, \delta . $$ {#eq:lyct-ultimate}
:::

::: proof
Đặt $g(t, x) = g(0, x)$ với $t < 0$. Khi đó $f + g$ liên tục và Lipschitz địa phương theo $x$ trên tập mở $\mathbb{R} \times B_r$, nên nghiệm tồn tại và duy nhất theo @thm:exu-maximal. Dọc theo một nghiệm trong $B_r$, đặt $v(t) = V(x(t))$. Khi đó
$$ v' = \nabla V(x) \cdot f(x) + \nabla V(x) \cdot g(t, x) \le -c_3 |x|^2 + c_4 |x| \, |g(t, x)| . $$ {#eq:lyct-robust-rate}

Phần 1. Theo @eq:lyct-robust-rate, $v' \le -(c_3 - \gamma c_4) |x|^2$, với $c_3 - \gamma c_4 > 0$. Chứng minh (3) suy ra (1) trong @thm:lyct-converse, với $c_3$ thay bằng $c_3 - \gamma c_4$ và thời điểm $0$ thay bằng $t_0$, cho khẳng định. Chứng minh đó chỉ dùng bất đẳng thức cho $v'$, không dùng dạng của trường.

Phần 2. Với $\delta = 0$ phần 1 áp dụng được với $\gamma = 0$, nên cho $\delta > 0$. Cố định $\vartheta \in (0, 1)$ với $\delta < \vartheta (c_3 / c_4) r \sqrt{c_1 / c_2}$, và đặt $R = c_4 \delta / (\vartheta c_3)$, khi đó $R \sqrt{c_2/c_1} < r$. Với $|x| \ge R$ ta có $c_4 \delta |x| \le \vartheta c_3 |x|^2$, nên @eq:lyct-robust-rate cho
$$ v' \le -(1 - \vartheta) c_3 |x|^2 \qquad \text{mỗi khi } |x(t)| \ge R . $$ {#eq:lyct-robust-outside}
Đặt $\ell = c_2 R^2$. Một điểm có $V(x) \ge \ell$ thì có $c_2 |x|^2 \ge V(x) \ge \ell$, nên $|x| \ge R$.

*Một tập bẫy.* Cho $\ell \le a < c_1 r^2$, và đặt $K_a = \{ x \in B_r : V(x) \le a \}$. Vì $|x|^2 \le V(x)/c_1 \le a / c_1 < r^2$ trên tập đó, $K_a$ là một tập con compact của $B_r$. Cho một nghiệm thỏa mãn $x(t_1) \in K_a$, và gọi $s_*$ là cận trên đúng của các thời điểm $s \ge t_1$ trong khoảng cực đại của nó sao cho $x(\sigma) \in K_a$ với mọi $\sigma \in [t_1, s]$. Giả sử $s_*$ nhỏ hơn đầu mút phải của khoảng. Khi đó $x(s_*) \in K_a$, vì $K_a$ đóng. Nếu $V(x(s_*)) < a$, thì theo tính liên tục $x(\sigma) \in K_a$ với $\sigma$ gần $s_*$, trái với cách chọn $s_*$. Vậy $V(x(s_*)) = a \ge \ell$, do đó $|x(s_*)| \ge R$, và $v'(s_*) < 0$ theo @eq:lyct-robust-outside. Vậy $v < a$ trên một khoảng sau $s_*$, nơi $x$ cũng nằm trong hình cầu mở $B_r$. Lại có $x(\sigma) \in K_a$ ở đó, trái với cách chọn $s_*$. Vậy nghiệm nằm trong tập compact $K_a$ với $t \ge t_1$, và nó tồn tại với mọi $t$ như vậy theo @thm:exu-blowup.

*Cận.* Cho $|x(0)| < r \sqrt{c_1/c_2}$, khi đó $V(x(0)) < c_1 r^2$. Lấy $a = \max(V(x(0)), \ell)$. Nghiệm nằm trong $K_a$, nên nó tồn tại với mọi $t \ge 0$ và nằm trong $B_r$. Khi $v(t) \ge \ell$, @eq:lyct-robust-outside và $|x|^2 \ge v/c_2$ cho $v' \le -(1 - \vartheta)(c_3/c_2) \ell$. Vậy $v$ tới $\ell$ tại một thời điểm $t_*$ nào đó, và tập bẫy với $a = \ell$ giữ $v(t) \le \ell$ với $t \ge t_*$. Khi đó
$$ |x(t)| \le \sqrt{\ell / c_1} = \sqrt{c_2/c_1} \, R = \frac{c_4}{\vartheta c_3} \sqrt{\frac{c_2}{c_1}} \, \delta \qquad (t \ge t_*) . $$
Điều kiện xuất phát không phụ thuộc vào $\vartheta$, và mỗi $\vartheta < 1$ gần $1$ đều được phép. Cho $\vartheta \to 1$ ta được @eq:lyct-ultimate.
:::

Với thanh của @ex:lyct-converse-pendulum, $c_3 / c_4 = 1/(4 + 2\sqrt 2) \approx 0.146$. Vậy mỗi sai số của mô hình với $|g(t, x)| \le 0.14 |x|$ gần vị trí thẳng đứng hướng lên vẫn để luật điều khiển $u = 2\theta + 2\theta'$ có tác dụng, với một tốc độ mũ. Một sai số khác $0$ tại $0$, chẳng hạn một lực đẩy hằng có độ lớn $\delta$, về lâu dài để thanh ở cách đỉnh không quá khoảng $(c_4/c_3) \sqrt{c_2/c_1} \, \delta = (8 + 6\sqrt 2) \delta \approx 16.5 \, \delta$. Các hằng số của một hàm $V$ toàn phương thường còn cách xa mức tốt nhất có thể; mệnh đề cho một sự bảo đảm, không phải một ước lượng.

## Khi phần tuyến tính bằng 0

Với $x' = -x^3$ đạo hàm tại $0$ bằng $0$, không phải là một ma trận Hurwitz, và gốc tọa độ không ổn định mũ. Vậy phần 1 của @prop:lyct-robust không thể đúng với bất kỳ hàm $V$ nào. Thật vậy, nó sai theo cách mạnh nhất. Cho $\gamma > 0$ và $g(t, x) = \gamma x$, khi đó $|g| \le \gamma |x|$. Hệ bị nhiễu $x' = -x^3 + \gamma x$ có các điểm cân bằng $\pm \sqrt\gamma$, chúng gần $0$ bao nhiêu tùy ý khi $\gamma$ nhỏ. Với $0 < x < \sqrt\gamma$ ta có $x' > 0$, nên các nghiệm đi ra xa $0$, và gốc tọa độ thậm chí không ổn định. Một điểm cân bằng ổn định tiệm cận mà không có sự suy giảm mũ có thể bị phá hủy bởi một sai số nhỏ tùy ý.

## Định lý đảo cho tính ổn định tiệm cận

Định lý đảo cũng đúng cho tính ổn định tiệm cận, nhưng chứng minh khó hơn, vì $\int_0^T |\varphi_t(x)|^2 \, dt$ không nhất thiết có các tính chất cần thiết. Năm 1956 Massera đã chứng minh rằng một trường Lipschitz địa phương có một điểm cân bằng ổn định tiệm cận thì có một hàm Lyapunov trơn $V$ với $\dot V < 0$ ngoài điểm cân bằng, ở gần điểm đó. Khi tính ổn định là toàn cục, $V$ có thể được chọn không bị chặn theo bán kính trên $\mathbb{R}^n$. Kurzweil đã mở rộng kết quả cho các trường chỉ liên tục. Ta phát biểu các kết quả này mà không chứng minh, như Sontag thuật lại chúng trong phần ghi chú cho Chương 5 của ông [@sontag1998, Section 5.10]. Mục 5.5 chỉ dùng chúng như một lý do để đi tìm một hàm $V$.

::: check chk:lyct-converse
1. Với $x' = -x$ trên $\mathbb{R}$, tính $V(x) = \int_0^T \varphi_t(x)^2 \, dt$ và các hằng số $c_1, \dots, c_4$ của @eq:lyct-converse.
2. Kiểm tra rằng $P$ với các hàng $(\frac32, \frac12)$ và $(\frac12, \frac12)$ là nghiệm của $A^{\mathsf T} P + PA = -I$ với ma trận $A$ của @ex:lyct-converse-pendulum.
3. Giải thích mà không tính toán vì sao $x' = -x^3$ không có hàm $V$ thuộc lớp $C^1$ nào có các tính chất của phần (3) của @thm:lyct-converse trên bất kỳ hình cầu nào.
:::
