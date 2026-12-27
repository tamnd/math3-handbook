---
title: "Bài tập"
source: content/N24-integral-equations/07-singular-equations/exercises.md
source_hash: "2d2298cd"
translator: agent
reviewed_by: ""
---

::: exercise exr:siec-second-kind {level=1}
Cho $\Gamma$ là đường tròn đơn vị.

1. Giải $\varphi + 2S\varphi = \tau$.
2. Giải $\varphi + 2S\varphi = \operatorname{Re} \tau$.
3. Với những số $b$ nào thì $\varphi + bS\varphi = f$ có đúng một nghiệm trong $L^2(\Gamma)$ với mỗi $f$? Với một $b$ như thế, chuẩn của nghịch đảo là bao nhiêu?
:::

::: exercise exr:siec-excluded {level=1}
Bài tập này cho thấy vì sao phải loại trừ $a^2 = b^2$. Cho $\Gamma$ là đường tròn đơn vị, và xét $\varphi + S\varphi = f$.

1. Tìm mọi nghiệm trong $L^2(\Gamma)$ với $f = \tau$.
2. Chỉ ra rằng không có nghiệm nào với $f = \frac1\tau$.
3. Cho $f = \tau + \frac\varepsilon\tau$ với một số nhỏ $\varepsilon \neq 0$. Giải $(1 + \delta)\varphi + S\varphi = f$ với $\delta > 0$. Điều gì xảy ra với nghiệm nếu $\delta \to 0$ và $\varepsilon$ cố định?
:::

::: exercise exr:siec-first-density {level=1}
1. Tính $T \big( \frac{t}{\sqrt{1 - t^2}} \big)$ theo hai cách: bằng $\frac{t}{t - x} = 1 + \frac{x}{t - x}$, và bằng @prop:siec-chebyshev.
2. Tính $T \big( \frac{t^2}{\sqrt{1 - t^2}} \big)$ và $T \big( \frac{t^3}{\sqrt{1 - t^2}} \big)$.
3. Dùng phần 2 để tìm mọi nghiệm của $T\varphi = x^2$ trong $\mathcal{L}$.
:::

::: exercise exr:siec-constant-density {level=1}
1. Tính $T1$ trên $(-1, 1)$. Hàm này có dáng điệu thế nào ở các đầu mút?
2. Dùng @eq:siec-hilbert-norm để tìm $\displaystyle \int_{-1}^1 \Big( \log \frac{1 - x}{1 + x} \Big)^2 \sqrt{1 - x^2} \, dx$.
:::

::: exercise exr:siec-hilbert-kernel {level=2}
Trong bài tập này, các tích phân lấy trên đường tròn, với nhân của @eq:siec-hilbert-kernel.

1. Tìm mọi nghiệm của $\displaystyle \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi \varphi(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma = \sin 2s$.
2. Thay vế phải bằng $\sin^2 s$, rồi bằng $\sin^2 s - \frac12$. Điều gì thay đổi?
3. Giải $\displaystyle \varphi(s) + \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi \varphi(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma = \sin 2s$. Có bao nhiêu nghiệm?
:::

::: exercise exr:siec-commutator-powers {level=2}
Cho $\Gamma$ là một đường cong kín thuộc lớp $C^2$ có 0 ở miền trong.

1. Tìm nhân của $[a, S]$ với $a(\tau) = \tau$. Chỉ ra rằng $[\tau, S]\varphi$ là một hằng số, và tìm hằng số này. So sánh với @eq:siec-commutator-t.
2. Cho $a(\tau) = \tau^m$ với $m \ge 1$. Chỉ ra rằng ảnh của $[a, S]$ có số chiều không vượt quá $m$, và tìm ảnh này khi $\Gamma$ là đường tròn đơn vị.
3. Làm lại phần 1 với $a(\tau) = \frac1\tau$.
:::

::: exercise exr:siec-two-regularizers {level=2}
Cho $A$ là một toán tử bị chặn trên một không gian Banach $X$, và cho $B$ là một toán tử chính quy hóa của $A$.

1. Chỉ ra rằng hai toán tử chính quy hóa của $A$ sai khác nhau một toán tử compact.
2. Chỉ ra rằng $B + K$ là một toán tử chính quy hóa của $A$ với mỗi toán tử compact $K$.
3. Cho $B'$ là một toán tử bị chặn mà ta chỉ biết rằng $B'A - I$ là compact. Chỉ ra rằng $B'$ là một toán tử chính quy hóa. *Gợi ý: So sánh $B'$ với $B$.*
4. Chỉ ra rằng $B$ là một toán tử Fredholm với $\operatorname{ind} B = -\operatorname{ind} A$, nếu đã biết $\operatorname{ind}(BA) = \operatorname{ind} B + \operatorname{ind} A$. Kiểm tra điều này với hai toán tử trong @ex:siec-solvability.
:::

::: exercise exr:siec-one-end {level=2}
1. Tìm nghiệm của $T\varphi = 1$ bị chặn ở gần $x = 1$, bằng @eq:siec-bounded-right.
2. Tìm nghiệm bị chặn ở gần $x = -1$, và nghiệm có $\int_{-1}^1 \varphi \, dt = 0$.
3. Tìm nghiệm của $T\varphi = x^2$ bị chặn ở gần $x = 1$. *Gợi ý: @exr:siec-first-density.*
4. Với những số $c$ nào thì $T\varphi = x^2 + c$ có một nghiệm bị chặn ở gần cả hai đầu mút? Tìm nghiệm ấy.
:::

::: exercise exr:siec-lift {level=2}
Một cánh có hình dạng $y = w(x)$ và góc $\alpha$, như trong @eq:siec-wing. Cho $w'(\cos\theta) = \sum_{n \ge 0} c_n \cos n\theta$ là một tổng hữu hạn.

1. Chỉ ra rằng $C_L = 2\pi \big( \alpha - c_0 - \frac12 c_1 \big)$.
2. Tính lực nâng với $w(x) = \beta(x - x^3)$. Với $\alpha$ nào thì nghiệm cũng bị chặn ở mép trước, và khi đó lực nâng là bao nhiêu?
3. Lực nâng đặt tại điểm $x_* = \int x \gamma \, dx \big/ \int \gamma \, dx$. Chỉ ra rằng $x_* = -\frac12$ với tấm phẳng. Điểm này ở sau mép trước một phần tư bề rộng.
4. Chỉ ra rằng với mỗi $w$, tích phân $\int \big( x + \frac12 \big) \gamma(x) \, dx$ không phụ thuộc vào $\alpha$.
:::

::: exercise exr:siec-log-outside {level=2}
1. Chỉ ra rằng với $|x| > 1$,
$$ -\frac1\pi \int_{-1}^1 \frac{\log|x - t|}{\sqrt{1 - t^2}} \, dt = \log 2 - \log \big( |x| + \sqrt{x^2 - 1} \big) . $$ {#eq:siec-log-outside}
*Gợi ý: Lấy đạo hàm, và dùng @eq:plem-inverse-root.*
2. Số hạng đầu ở khoảng cách $d = x - 1$ là gì khi $d \to 0$? So sánh với dáng điệu của thế vị trên dải.
3. Tại $x > 1$ nào thì thế vị bằng 0? Tính dung lượng của elip có các tiêu điểm $\pm 1$ và đi qua điểm này. Vì sao kết quả không phải là tình cờ?
:::

::: exercise exr:siec-capacity {level=2}
Theo @eq:layr-ellipse-capacity, elip có các bán trục $a$ và $b$ có dung lượng $\frac{a + b}{2}$.

1. Cho $a = h$ và $b \to 0$. Bạn được dung lượng nào và độ dài ngoại lệ nào cho khoảng?
2. Viết mật độ cân bằng @eq:layr-ellipse-equilibrium dưới dạng một mật độ theo $x = a\cos t$: cộng các điện tích trên nửa trên và trên nửa dưới của elip ứng với cùng một $dx$. Kết quả là gì với mỗi $b$?
3. Một dải có độ dài 4 và bề dày $2b$, và ta lấy một elip làm mặt cắt ngang của nó. Phương trình $S_0\psi = 1$ có giải được không? Tổng điện tích là bao nhiêu khi $b$ nhỏ?
:::

::: exercise exr:siec-finite-end {level=2}
Điểm kỳ dị cũng có thể nằm ở một đầu mút của khoảng. Với $\varphi$ có đạo hàm liên tục Hölder trên $[0, 1]$, ta định nghĩa
$$ \operatorname{FP} \int_0^1 \frac{\varphi(t)}{t^2} \, dt = \lim_{\varepsilon \to 0} \bigg( \int_\varepsilon^1 \frac{\varphi(t)}{t^2} \, dt - \frac{\varphi(0)}{\varepsilon} + \varphi'(0) \log\varepsilon \bigg) . $$ {#eq:siec-finite-end}

1. Chỉ ra rằng giới hạn này tồn tại, và tính nó với $\varphi = 1$ và với $\varphi(t) = 1 + t$.
2. Đặt $t = 2u$. Với $\varphi = 1$, so sánh phần hữu hạn của tích phân mới trên $[0, \frac12]$ với giá trị cũ. Phần hữu hạn này được định nghĩa như trong @eq:siec-finite-end, với cùng hai số hạng và với cận trên $\frac12$. Làm lại với $\varphi(t) = t$.
3. Cho $\varphi$ như trong @def:siec-finite-part với $x = 0$. Chỉ ra rằng phần hữu hạn trên $(-1, 1)$ là tổng của các phần hữu hạn trên $(-1, 0)$ và $(0, 1)$. Ở đây phần thứ nhất là tích phân của $\varphi(-t)$ trên $(0, 1)$.
:::

::: exercise exr:siec-not-onto {level=3}
Định lý của Mục 7.5 cần không gian $\mathcal{L}$. Ở đây ta xét $T$ trên không gian nhỏ hơn $L^2(-1, 1)$.

1. Chỉ ra rằng $T$ là một toán tử bị chặn trên $L^2(-1, 1)$. *Gợi ý: Dùng @prop:plem-line.*
2. Chỉ ra rằng $T$ là đơn ánh trên $L^2(-1, 1)$, và không có $\varphi \in L^2(-1, 1)$ nào với $T\varphi = 1$.
3. Chỉ ra rằng $T\varphi = f$ có một nghiệm trong $L^2(-1, 1)$ với mỗi đa thức $f$ thỏa mãn $\int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0$.
4. Chỉ ra rằng các đa thức này trù mật trong $L^2(-1, 1)$. Vậy ảnh của $T$ trù mật và không đóng, và $T$ không phải là một toán tử Fredholm trên $L^2(-1, 1)$.
:::

::: exercise exr:siec-power {level=3}
Cho $0 < |\mu| < 1$ và $\rho(t) = \big( \frac{1 - t}{1 + t} \big)^\mu$ trên $(-1, 1)$.

1. Chỉ ra rằng
$$ T\rho = \cot(\pi\mu) \, \rho - \frac{1}{\sin \pi\mu} . $$ {#eq:siec-power}
*Gợi ý: Xét $F(z) = \big( \frac{z - 1}{z + 1} \big)^\mu$ ở ngoài $[-1, 1]$, như trong @ex:plem-root.*
2. Cho $\lambda \ne 0$ là số thực. Tìm một nghiệm của $\varphi + \lambda T\varphi = 1$ có dạng $C\rho$ với $|\mu| < \frac12$.
3. Tìm một nghiệm thứ hai với một $\mu$ khác, và từ đó tìm một nghiệm của $\varphi + \lambda T\varphi = 0$.
4. Những hàm nào trong các hàm này thuộc $L^2(-1, 1)$? Điều gì xảy ra với nghiệm trong phần 2 ở các đầu mút?
:::

::: exercise exr:siec-two-intervals {level=3 compute=true}
Cho $0 < a < b$. Ta giải phương trình Carleman trên hai khoảng: $\varphi$ là một mật độ trên $J = [-b, -a] \cup [a, b]$ với
$$ -\frac1\pi \int_J \log|x - t| \, \varphi(t) \, dt = f(x) \qquad (x \in J) , $$ {#eq:siec-two-pieces}
và mật độ này có thể tăng ở bốn đầu mút như nghịch đảo của một căn bậc hai.

1. Viết một chương trình: trên mỗi khoảng trong hai khoảng, dùng một tổng của $n$ đa thức Chebyshev chia cho căn, như trong @alg:siec-symm. Nhân giữa hai khoảng là trơn. Tính tổng điện tích $Q$ với $f = 1$, với $(a, b) = (1, 2)$, $(\frac12, 1)$ và $(1, 3)$.
2. Như với một khoảng, dung lượng là $c = e^{-\pi/Q}$. Từ các con số, đoán một công thức cho $c$.
3. Chứng minh công thức ấy. *Gợi ý: Với $f = 1$, mật độ là hàm chẵn. Đặt $s = t^2$.*
4. Chỉ ra rằng phương trình có đúng một nghiệm với $f = 1$ và với $f(x) = x$ nếu $b^2 - a^2 \ne 4$. Điều gì xảy ra với hai nghiệm này khi $b^2 - a^2 = 4$? Thử chương trình ở gần $a = 1$, $b = \sqrt5$. *Gợi ý: Tách một mật độ thành phần chẵn và phần lẻ.*
:::

::: exercise exr:siec-hilbert-schmidt {level=3}
1. Cho $\Gamma$ là một đường cong kín thuộc lớp $C^2$ và $a$ là một hàm Lipschitz trên $\Gamma$. Chỉ ra rằng $[a, S]$ là một toán tử Hilbert-Schmidt trên $L^2(\Gamma)$.
2. Cho $\Gamma$ là đường tròn đơn vị và $a = \sum_k a_k t^k$ với $\sum_k |a_k| < \infty$. Chỉ ra rằng tổng của $\lVert [a, S]e_n \rVert^2$ trên một cơ sở trực chuẩn $(e_n)$ là
$$ \lVert [a, S] \rVert_{\mathrm{HS}}^2 = 4 \sum_{k \in \mathbb{Z}} |k| \, |a_k|^2 . $$ {#eq:siec-hs-norm}
3. Tìm một hàm liên tục $a$ trên đường tròn đơn vị sao cho $[a, S]$ là compact và không phải là một toán tử Hilbert-Schmidt.
:::

::: exercise exr:siec-one-zero {level=4}
Cho $\Gamma$ là đường tròn đơn vị, cho $a$ và $b$ liên tục, và cho $t_0 \in \Gamma$ với $a(t_0)^2 = b(t_0)^2$. Chỉ ra rằng $A = aI + bS$ không phải là một toán tử Fredholm trên $L^2(\Gamma)$. Chính xác hơn: nếu ảnh của $A$ đóng, thì hạt nhân của $A$ và phần bù trực giao của ảnh đều vô hạn chiều. Bạn có thể đi theo các bước sau.

1. Cho $a(t_0) + b(t_0) = 0$. Với $\varepsilon > 0$, tìm $\eta \in L^2(\Gamma)$ với $\lVert \eta \rVert = 1$ và bằng 0 tại các điểm có $|a + b| \ge \varepsilon$. Đặt $v_n = t^n\eta$. Chỉ ra rằng $Sv_n - v_n \to 0$ trong $L^2(\Gamma)$ khi $n \to \infty$, và $\limsup \lVert Av_n \rVert \le \varepsilon$.
2. Giả sử ảnh đóng và hạt nhân hữu hạn chiều. Chỉ ra rằng $\lVert Au \rVert \ge c\lVert u \rVert$ với một số $c > 0$ nào đó và với mọi $u$ thuộc phần bù trực giao của hạt nhân. Tìm một mâu thuẫn với $v_n$.
3. Làm lại với $a(t_0) - b(t_0) = 0$.
4. Chỉ ra rằng $A^*$ sai khác $\bar a I + \bar b S$ một toán tử compact, và hoàn tất chứng minh.
:::

::: exercise exr:siec-flap {level=2 compute=true}
Một tấm phẳng có một cánh tà ở mép sau: hệ số góc là $w'(x) = 0$ với $x < c$ và $w'(x) = -\delta$ với $c < x < 1$, trong đó $\delta$ là một góc nhỏ.

1. Đặt $\theta_c = \arccos c$. Chỉ ra rằng $C_L = 2\pi\alpha + 2\delta(\theta_c + \sin\theta_c)$.
2. Cánh tà chiếm 20 phần trăm bề rộng. Chia lực nâng do cánh tà cho lực nâng mà ta được nếu cả tấm phẳng quay một góc $\delta$.
3. Tính lực nâng bằng @alg:siec-airfoil với $c = \frac12$, $\alpha = 0$, $\delta = 1$ và $n = 8, 16, \ldots, 256$. Tại bước nhảy, dùng trung bình $w'(c) = -\frac\delta2$ của hai giá trị. So sánh các sai số với bảng ở sau thuật toán, và giải thích sự khác nhau.
:::

::: exercise exr:siec-algebra-lean {level=2 lean=true}
Phần 1 của @thm:siec-constant chỉ dùng đại số. Cho $R$ là một vành giao hoán, cho $\mathcal{A}$ là một đại số trên $R$, và cho $S \in \mathcal{A}$ với $S^2 = 1$. Cho $a, b \in R$, và giả sử $a^2 - b^2$ có nghịch đảo trong $R$. Chứng minh trong Lean rằng $a + bS$ có nghịch đảo trong $\mathcal{A}$.
:::

## Cùng trao đổi

1. Một người bạn nói: “Phương trình của cánh có vô hạn nghiệm, nên toán học là vô dụng. Kỹ sư chọn câu trả lời mà mình muốn.” Bạn sẽ trả lời thế nào? Toán học nói điều gì, và thí nghiệm thêm vào điều gì?
2. Ta đã gặp ba phương trình loại một: $S\varphi = f$ trên một đường cong kín, $T\varphi = f$ trên một khoảng, và phương trình có lôgarit. Các giá trị đo được của $f$ có sai số. Trong những phương trình nào thì bạn tin vào nghiệm?
3. Một tích phân phần hữu hạn của một hàm dương có thể âm. Vậy gọi nó là tích phân có đúng không? Nó giữ những quy tắc nào của tích phân, và mất những quy tắc nào?
