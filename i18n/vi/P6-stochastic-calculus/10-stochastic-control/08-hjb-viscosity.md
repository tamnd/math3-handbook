---
title: "Nghiệm nhớt"
source: content/P6-stochastic-calculus/10-stochastic-control/08-hjb-viscosity.md
source_hash: "c8654421"
translator: agent
reviewed_by: ""
---

Một hàm giá trị không nhất thiết trơn. Hãy lái điểm $X_s = x + \int_0^s u_r \, dr$, với $\lvert u \rvert \le 1$, ra khỏi khoảng $(-1, 1)$ càng nhanh càng tốt. Mọi điều khiển đều có $\lvert X_s - x \rvert \le s$, nên việc thoát ra cần thời gian ít nhất $1 - \lvert x \rvert$, và điều khiển $u = \operatorname{sgn}(x)$ (với $u = 1$ tại $x = 0$) đạt thời gian đó. Vậy thời gian thoát nhỏ nhất là
$$ v(x) = 1 - \lvert x \rvert , $$
và hàm này có một điểm gãy tại $0$. Nguyên lý quy hoạch động với chi phí tức thời $1$, $v(x) = \inf_u (h + v(X_h))$ với $h$ nhỏ, dẫn một cách hình thức tới $\min_{\lvert u \rvert \le 1} u v'(x) + 1 = 0$, tức là
$$ \lvert v'(x) \rvert - 1 = 0 \quad \text{trên } (-1, 1) , \qquad v(\pm 1) = 0 . $$ {#eq:hjb-eikonal}
Hàm $1 - \lvert x \rvert$ thỏa mãn phương trình trừ tại $0$. Nhiều hàm khác cũng vậy, chẳng hạn $\lvert x \rvert - 1$ và mọi hàm răng cưa có các độ dốc $\pm 1$ và có giá trị $0$ tại $\pm 1$. Không có hàm $C^1$ nào thỏa mãn phương trình tại mọi điểm: đạo hàm của nó sẽ liên tục và nhận giá trị trong $\{-1, 1\}$, do đó là hằng số, và một hàm bậc nhất có độ dốc $\pm 1$ không thể triệt tiêu ở cả hai đầu. N9 Chương 9 gặp cùng vấn đề này với phương trình eikonal (@ex:phj-zigzag). Một khái niệm nghiệm chọn ra được hàm giá trị phải cho phép có điểm gãy, nhưng không phải mọi điểm gãy. Ý tưởng của Crandall và Lions [@crandalllions1983] là thử hàm đó bằng các hàm trơn tiếp xúc với nó.

Cho $O \subseteq \mathbb{R}^N$ là một tập mở, và cho $\mathbb{S}^N$ là tập các ma trận đối xứng cỡ $N \times N$, với thứ tự $A \le A'$ khi $A' - A$ nửa xác định dương. Cho $F : O \times \mathbb{R} \times \mathbb{R}^N \times \mathbb{S}^N \to \mathbb{R}$ liên tục và *eliptic suy biến*: $F(z, s, p, A) \le F(z, s, p, A')$ mỗi khi $A \ge A'$. Phương trình là $F(z, w, Dw, D^2 w) = 0$.

::: definition def:hjb-viscosity-solution (Nghiệm nhớt)
Một hàm liên tục $w : O \to \mathbb{R}$ là một *nghiệm dưới nhớt* của $F = 0$ nếu, với mọi $z_0 \in O$ và mọi $\varphi \in C^2(O)$ sao cho $w - \varphi$ có một cực đại địa phương tại $z_0$,
$$ F\big( z_0, w(z_0), D\varphi(z_0), D^2 \varphi(z_0) \big) \le 0 . $$
Nó là một *nghiệm trên nhớt* nếu, với mọi $z_0$ và $\varphi$ sao cho $w - \varphi$ có một cực tiểu địa phương tại $z_0$, biểu thức trên có giá trị $\ge 0$. Một **nghiệm nhớt** là một hàm vừa là nghiệm dưới nhớt vừa là nghiệm trên nhớt.
:::

Nếu $\varphi(z_0) = w(z_0)$, thì $w - \varphi$ có một cực đại địa phương tại $z_0$ có nghĩa là đồ thị của $\varphi$ chạm đồ thị của $w$ từ phía trên tại $z_0$. Các đạo hàm của $w$, vốn có thể không tồn tại, được thay bằng các đạo hàm của hàm thử.

Dấu của $F$ quan trọng: $w$ có thể là nghiệm của $F = 0$ mà không là nghiệm của $-F = 0$. Phương trình @eq:hjb-hjb được viết với dấu làm cho nó eliptic suy biến: với $z = (t, x)$, $N = n + 1$ và hàm Hamilton $H$ của Mục 10.3,
$$ -\partial_t w - H(x, \nabla w, D^2 w) = 0 . $$ {#eq:hjb-hjb-viscosity}
Ở đây $F(z, s, p, A) = -p_0 - H(x, p', A')$, trong đó $p_0$ là thành phần của $p$ theo thời gian, $p'$ là phần còn lại, và $A'$ là khối của $A$ ứng với các biến không gian. Vết $\operatorname{tr}(\sigma \sigma^{\top} A')$ tăng theo $A'$, nên $H$ tăng theo $A'$, và $F$ eliptic suy biến. Dưới @eq:hjb-bounded, $H$ liên tục, vì $U$ compact. Vì hàm $F$ này không dùng các đạo hàm cấp hai theo thời gian, đối với @eq:hjb-hjb-viscosity ta lấy các hàm thử trong $C^{1, 2}((0, T) \times \mathbb{R}^n)$; ngoài ra định nghĩa vẫn như cũ. Với bài toán thoát, cùng quy tắc này cho $F(x, s, p) = -\min_{\lvert u \rvert \le 1} u p - 1 = \lvert p \rvert - 1$, tức là @eq:hjb-eikonal.

::: proposition prop:hjb-consistency (Nghiệm cổ điển là nghiệm nhớt)
Cho $w \in C^2(O)$ thỏa mãn $F(z, w(z), Dw(z), D^2 w(z)) = 0$ với mọi $z \in O$. Khi đó $w$ là một nghiệm nhớt. Điều tương tự đúng cho @eq:hjb-hjb-viscosity trên $(0, T) \times \mathbb{R}^n$, với $w$ và các hàm thử thuộc $C^{1, 2}$.
:::

::: proof
Giả sử $w - \varphi$ có một cực đại địa phương tại $z_0$. Hàm $w - \varphi$ thuộc $C^2$, nên $Dw(z_0) = D\varphi(z_0)$ và $D^2 w(z_0) - D^2 \varphi(z_0) \le 0$, theo các điều kiện cấp một và cấp hai của cực đại. Vậy $D^2 \varphi(z_0) \ge D^2 w(z_0)$, và tính eliptic suy biến cho
$$ F\big( z_0, w(z_0), D\varphi(z_0), D^2 \varphi(z_0) \big) \le F\big( z_0, w(z_0), Dw(z_0), D^2 w(z_0) \big) = 0 . $$
Tại một cực tiểu địa phương, các bất đẳng thức đổi chiều. Với @eq:hjb-hjb-viscosity, giả sử $w - \varphi$ có một cực đại địa phương tại $(t_0, x_0)$. Hàm $s \mapsto (w - \varphi)(s, x_0)$ thuộc $C^1$ và có một cực đại địa phương tại $t_0$, nên $\partial_t w = \partial_t \varphi$ ở đó, và $x \mapsto (w - \varphi)(t_0, x)$ thuộc $C^2$ và có một cực đại địa phương tại $x_0$, nên $\nabla w = \nabla \varphi$ và $D^2 w \le D^2 \varphi$ ở đó. Vì $H$ tăng theo đối số ma trận của nó, giá trị của $F$ tại các đạo hàm của $\varphi$ không quá giá trị của $F$ tại các đạo hàm của $w$, và giá trị sau bằng $0$.
:::

Ngược lại, một nghiệm nhớt thuộc $C^{1, 2}$ là một nghiệm cổ điển (@exr:hjb-classical). Vậy khái niệm mới mở rộng khái niệm cũ.

::: example ex:hjb-kink (Một điểm gãy đạt và một điểm gãy không đạt)
Hàm $w(x) = 1 - \lvert x \rvert$ là một nghiệm nhớt của $\lvert w' \rvert - 1 = 0$ trên $(-1, 1)$. Ngoài điểm $0$, nó trơn và thỏa mãn phương trình, nên chứng minh của @prop:hjb-consistency áp dụng được ở gần các điểm như vậy. Tại $0$, cho $\varphi \in C^2$ sao cho $w - \varphi$ có một cực đại địa phương tại $0$ và $\varphi(0) = w(0) = 1$. Khi đó $-\lvert x \rvert \le \varphi(x) - \varphi(0)$ ở gần $0$. Lần lượt chia cho $x > 0$ và $x < 0$, rồi lấy giới hạn khi $x \to 0$, ta được $-1 \le \varphi'(0) \le 1$. Vậy $\lvert \varphi'(0) \rvert - 1 \le 0$, đúng như điều một nghiệm dưới cần có. Nếu $w - \varphi$ có một cực tiểu địa phương tại $0$, cũng các bước đó sẽ cho $\varphi'(0) \le -1$ và $\varphi'(0) \ge 1$, và điều này không thể xảy ra. Vậy không có hàm thử nào chạm từ phía dưới tại $0$, và điều kiện của nghiệm trên đúng ở đó mà không cần kiểm tra gì.

Hàm $\lvert x \rvert - 1$ cũng thỏa mãn phương trình ngoài điểm $0$, nhưng nó không phải là nghiệm nhớt. Hàm thử $\varphi(x) = -1 - x^2$ chạm nó từ phía dưới tại $0$, vì $(\lvert x \rvert - 1) - \varphi(x) = \lvert x \rvert + x^2 \ge 0$, và $\lvert \varphi'(0) \rvert - 1 = -1 < 0$.
:::

@fig:hjb-viscosity cho thấy cả hai trường hợp.

::: figure fig:hjb-viscosity {fig=p6-hjb-viscosity width=0.95 panels=2}
(a) Hàm $1 - \lvert x \rvert$ (nét đậm) trên $[-1, 1]$ cùng các hàm thử $1 + p x + x^2$ với $p = -0.5$, $0$ và $0.75$ (nét mảnh), chạm nó từ phía trên tại $0$; độ dốc của chúng tại $0$ thuộc $[-1, 1]$. (b) Hàm $\lvert x \rvert - 1$ (nét đậm) cùng hàm thử $-1 - x^2$ (nét mảnh), chạm nó từ phía dưới tại $0$ với độ dốc $0$, trong khi phương trình đòi hỏi độ dốc $\pm 1$.
:::

Tên gọi này xuất phát từ một cách thứ hai để chọn ra hàm giá trị. Thêm một nhiễu nhỏ vào bài toán thoát: $dX = u \, ds + \sqrt{\varepsilon} \, dB$. Khi đó hàm giá trị $v_\varepsilon$ trơn và là nghiệm của $\frac{\varepsilon}{2} v_\varepsilon'' - \lvert v_\varepsilon' \rvert + 1 = 0$, một phương trình có số hạng cấp hai nhỏ $\frac{\varepsilon}{2} v''$; trong cơ học chất lỏng, số hạng này là độ nhớt. Khi $\varepsilon \to 0$, $v_\varepsilon \to 1 - \lvert x \rvert$ đều (@exr:hjb-noisy-exit), và không dần tới một hàm răng cưa nào khác. Crandall và Lions chứng minh rằng các giới hạn loại này là nghiệm nhớt [@crandalllions1983]; đó là nguồn gốc của tên gọi.

Với các bài toán của Mục 10.3, hàm giá trị luôn là một nghiệm nhớt, và là nghiệm nhớt duy nhất bị chặn và liên tục đều. Ta phát biểu hai kết quả này; Fleming và Soner [@flemingsoner2006, Chapter V] và Pham [@pham2009, Chapter 4] chứng minh chúng.

::: theorem thm:hjb-value-viscosity (Hàm giá trị là một nghiệm nhớt, chỉ phát biểu)
Giả sử @eq:hjb-bounded. Khi đó $v$ bị chặn và liên tục đều trên $[0, T] \times \mathbb{R}^n$, và nó là một nghiệm nhớt của @eq:hjb-hjb-viscosity trên $(0, T) \times \mathbb{R}^n$.
:::

::: theorem thm:hjb-comparison (Nguyên lý so sánh, chỉ phát biểu)
Giả sử @eq:hjb-bounded. Cho $w_1$ là một nghiệm dưới nhớt và $w_2$ là một nghiệm trên nhớt của @eq:hjb-hjb-viscosity trên $(0, T) \times \mathbb{R}^n$, cả hai bị chặn và liên tục đều trên $[0, T] \times \mathbb{R}^n$, và $w_1(T, \cdot) \le w_2(T, \cdot)$. Khi đó $w_1 \le w_2$. Nói riêng, $v$ là nghiệm nhớt bị chặn và liên tục đều duy nhất thỏa mãn $v(T, \cdot) = g$.
:::

Chứng minh của @thm:hjb-value-viscosity đi theo các bước trong chứng minh của @prop:hjb-derivation, với hàm thử ở vị trí của $v$ và với nguyên lý @eq:hjb-dpp áp dụng tại điểm tiếp xúc. Chứng minh của @thm:hjb-comparison nhân đôi các biến: nó xét giá trị lớn nhất của $w_1(t, x) - w_2(s, y) - (\lvert t - s \rvert^2 + \lvert x - y \rvert^2)/(2 \delta)$. Phần khó, định lý của Crandall và Ishii về các đạo hàm cấp hai, có trong bài tổng quan của Crandall, Ishii và Lions [@crandallishiilions1992].

Cùng phương trình này, ghép với một phương trình Fokker-Planck cho mật độ của những người chơi, mô tả các trò chơi trường trung bình, do Huang, Malhamé và Caines [@huangmalhamecaines2006] cùng Lasry và Lions [@lasrylions2007] đưa ra. Mỗi người trong số nhiều người chơi nhỏ giải một bài toán điều khiển có các chi phí phụ thuộc vào phân phối của mọi trạng thái, và trong một cân bằng, phân phối này chính là phân phối mà các điều khiển tối ưu tạo ra. Dưới điều kiện đơn điệu của Lasry và Lions, cân bằng là duy nhất. Cardaliaguet, Delarue, Lasry và Lions [@cardaliaguetdelaruelasrylions2019] giải phương trình chủ, một phương trình trên không gian các độ đo xác suất. Nhờ nó, họ chứng minh, dưới một số điều kiện trơn thêm, rằng các cân bằng Nash của các trò chơi có $N$ người chơi hội tụ tới cân bằng đó. Khi điều kiện đơn điệu không đúng, một trò chơi trường trung bình có thể có nhiều cân bằng. Khi $N$ tăng, các cân bằng Nash của các trò chơi có $N$ người chơi chọn ra những cân bằng nào trong số đó? Tính đến 2026-12-29, câu hỏi này nói chung vẫn còn mở. Nó chỉ được giải quyết trong một số lớp đặc biệt, chẳng hạn một trò chơi tuyến tính bậc hai [@delaruefoguentchuendom2020] và một trò chơi có hai trạng thái [@cecchindaiprafischerpelino2019]. Quyển dự kiến N35 Trò chơi trường trung bình sẽ trình bày chúng.

::: check chk:hjb-viscosity
1. Hàm $w(x) = 1 - \lvert x \rvert$ có phải là một nghiệm nhớt của $1 - \lvert w' \rvert = 0$ trên $(-1, 1)$ không? Hãy thử tại $0$.
2. Chứng minh rằng $w(x) = -\lvert x \rvert$ là một nghiệm nhớt của $\lvert w' \rvert - 1 = 0$ trên $\mathbb{R}$, còn $w(x) = \lvert x \rvert$ thì không.
:::
