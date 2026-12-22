---
title: "Tích và tích cong"
source: content/G8-riemannian-geometry/01-riemannian-metrics/03-rmet-warped.md
source_hash: "a3627438"
translator: agent
reviewed_by: ""
---

Cho $(B, g_B)$ và $(F, g_F)$ là các đa tạp Riemann. Không gian tiếp xúc của $B \times F$ tại $(b, x)$ là $T_bB \oplus T_xF$, và mêtric tích $g_B \oplus g_F$ có $|(v, w)|^2 = |v|^2 + |w|^2$. Mặt xuyến của @sec:rmet-opening là $S^1 \times S^1$, và mặt trụ là $S^1 \times \mathbb{R}$. Bây giờ ta cho kích thước của $F$ phụ thuộc vào điểm của $B$.

::: definition def:rmet-warped-product (Tích cong)
Cho $f \colon B \to (0, \infty)$ là một hàm trơn. **Tích cong** $B \times_f F$ là đa tạp $B \times F$ với mêtric $g = g_B + f^2 g_F$, tức là $|(v, w)|^2 = |v|^2 + f(b)^2 |w|^2$ tại $(b, x)$. Hàm $f$ gọi là hàm cong.
:::

Tập con $\{ b \} \times F$ là một bản sao của $F$ với mọi độ dài được nhân với $f(b)$. Nó trực giao với $B \times \{ x \}$, một bản sao của $B$.

Ở ngoài trục, mỗi mặt tròn xoay là một tích cong. Gọi $r$ là độ dài dọc theo đường cong sinh và $f(r)$ là khoảng cách đến trục. Khi đó mêtric của mặt là $dr^2 + f(r)^2 d\theta^2$, với $B$ là một khoảng hoặc một đường tròn và $F = S^1$. Độ cong Gauss của nó là $K = -\frac{f''}{f}$ (@prop:gcv-revolution). @fig:rmet-warped cho thấy ba trường hợp.

::: figure fig:rmet-warped {fig=g8-rmet-warped width=1.0}
Ba mêtric $dr^2 + f(r)^2 d\theta^2$. (a) đến (c): các hàm cong $\sin r$, $\sqrt{1 + r^2}$ và $e^{-r}$. (d) đến (f): các mặt tròn xoay có các mêtric này. Mặt cầu có $K = 1$, mặt dây xích có $K = -\frac{1}{(1 + r^2)^2}$, và mặt giả cầu có $K = -1$.
:::

Ta cũng có thể nhân $g$ với một hàm dương. Các mêtric $e^{2u} g$ với $u \in C^\infty(M)$ tạo thành lớp bảo giác của $g$. Chúng đo góc giống như $g$. Trong bản đồ chiếu nổi, mêtric tròn bảo giác với mêtric phẳng, với thừa số $\frac{4}{(1 + u^2 + v^2)^2}$ (@prop:tlie-round-metric).

## Mêtric tròn xoay

Viết $x \in \mathbb{R}^n \setminus \{ 0 \}$ thành $x = r\omega$ với $r = |x|$ và $\omega \in S^{n-1}$, và gọi $ds^2$ là mêtric tròn của $S^{n-1}$. Vi phân $dr \, \omega + r \, d\omega$ của $x$ có hai phần trực giao, nên mêtric phẳng là $dr^2 + r^2 ds^2$.

::: definition def:rmet-rotational (Mêtric tròn xoay)
Cho $n \ge 2$, $0 < b \le \infty$, và cho $f \colon (0, b) \to (0, \infty)$ là một hàm trơn. **Mêtric tròn xoay** với hàm biên dạng $f$ là mêtric
$$ g = dr^2 + f(r)^2 \, ds^2 $$ {#eq:rmet-rotational}
trên hình cầu thủng $\{ x \in \mathbb{R}^n : 0 < |x| < b \}$, trong tọa độ cực.
:::

Với những $f$ nào thì mêtric này mở rộng được thành một mêtric trơn trên toàn bộ hình cầu? Câu trả lời cần một kết quả về các hàm chẵn.

::: lemma lem:rmet-even (Hàm chẵn của khoảng cách)
Cho $\varphi \colon (-b, b) \to \mathbb{R}$ là một hàm trơn và chẵn. Khi đó $x \mapsto \varphi(|x|)$ trơn trên hình cầu $|x| < b$ của $\mathbb{R}^n$, và $\varphi(r) = \varphi(0) + r^2 \chi(r)$ với một hàm trơn chẵn $\chi$.
:::

::: proof
Vì $\varphi'$ lẻ nên $\varphi'(0) = 0$, và $\varphi_1(r) = \int_0^1 \varphi''(rs) \, ds$ trơn và chẵn với $\varphi'(r) = r\varphi_1(r)$. Đặt $\Phi(x) = \varphi(|x|)$. Ta chứng minh bằng quy nạp theo $k$ rằng $\Phi$ thuộc lớp $C^k$ với mỗi $\varphi$ chẵn. Hàm này liên tục. Với $x \ne 0$,
$$ \frac{\partial \Phi}{\partial x_i} = \varphi'(|x|) \frac{x_i}{|x|} = x_i \, \varphi_1(|x|) . $$ {#eq:rmet-even-derivative}
Tại $x = 0$ các đạo hàm riêng bằng $0$, vì $\varphi'(0) = 0$, nên @eq:rmet-even-derivative cũng đúng ở đó. Nếu mệnh đề đúng với $k$, thì $\varphi_1(|x|)$ thuộc lớp $C^k$. Khi đó mọi đạo hàm riêng của $\Phi$ cũng vậy, và $\Phi$ thuộc lớp $C^{k+1}$. Cuối cùng, công thức Taylor cho $\chi(r) = \int_0^1 (1 - s) \varphi''(rs) \, ds$, một hàm trơn và chẵn.
:::

::: proposition prop:rmet-rotational (Tính trơn tại tâm)
Mêtric tròn xoay @eq:rmet-rotational mở rộng được thành một mêtric trơn trên hình cầu $\{ |x| < b \}$ khi và chỉ khi $f$ mở rộng được thành một hàm trơn lẻ trên $(-b, b)$ với $f'(0) = 1$.
:::

::: proof
Cho $x = r\omega \ne 0$ và $v \in \mathbb{R}^n$. Phần xuyên tâm của $v$ là $\frac{x \cdot v}{r}$. Trong mêtric phẳng, phần dọc theo mặt cầu có bình phương $r^2 ds^2(v, v) = |v|^2 - \frac{(x \cdot v)^2}{r^2}$. Vậy với $\varphi(r) = \frac{f(r)^2}{r^2}$,
$$ g_x(v, v) = \frac{(x \cdot v)^2}{r^2} + \varphi(r) \Big( |v|^2 - \frac{(x \cdot v)^2}{r^2} \Big) = \varphi(r) \, |v|^2 + \frac{1 - \varphi(r)}{r^2} (x \cdot v)^2 . $$ {#eq:rmet-cartesian}

Giả sử $f$ lẻ với $f'(0) = 1$. Khi đó $\frac{f(r)}{r} = \int_0^1 f'(rs) \, ds$ trơn, chẵn và bằng $1$ tại $0$. Vậy $\varphi$ mở rộng được thành một hàm trơn chẵn với $\varphi(0) = 1$. Theo @lem:rmet-even, $\varphi(r) = 1 + r^2\chi(r)$, và $\varphi(|x|)$ cùng $\chi(|x|)$ trơn trên hình cầu. Theo @eq:rmet-cartesian, $g_x(v, v) = \varphi(|x|)|v|^2 - \chi(|x|)(x \cdot v)^2$, nên các thành phần của $g$ trơn. Tại $x = 0$, biểu thức này là $|v|^2$, xác định dương.

Ngược lại, giả sử $g$ mở rộng được thành một mêtric trơn, và gọi $e_1, e_2$ là hai vectơ đầu tiên của cơ sở chính tắc. Hàm $\psi(t) = g_{te_1}(e_2, e_2)$, $|t| < b$, trơn và dương. Với $t \ne 0$, @eq:rmet-cartesian cho $\psi(t) = \varphi(|t|)$, nên $\psi$ chẵn. Trên trục kia, $g_{te_2}(e_2, e_2) = 1$ với $t \ne 0$, vì ở đó $e_2$ là vectơ xuyên tâm. Cả hai hàm đều liên tục tại $t = 0$ với giá trị $g_0(e_2, e_2)$, nên $\psi(0) = 1$. Do đó $\tilde{f}(t) = t \sqrt{\psi(t)}$ trơn và lẻ với $\tilde{f}'(0) = 1$, và $\tilde{f}(t) = t \cdot \frac{f(t)}{t} = f(t)$ với $t > 0$.
:::

::: example ex:rmet-cone (Mặt nón)
Cho $f(r) = ar$ với $a > 0$ và $n = 2$. Mêtric $dr^2 + a^2 r^2 d\theta^2$ phẳng, vì với $\alpha = a\theta$ nó là $dr^2 + r^2 d\alpha^2$. Nhưng đường tròn ở khoảng cách $r$ đến tâm có độ dài $2\pi a r$. Với $a < 1$, đây là mặt nón trong $\mathbb{R}^3$ có các đường sinh tạo với trục góc $\arcsin a$. Theo @prop:rmet-rotational, nó chỉ trơn tại $0$ khi $a = 1$, và khi đó nó là mặt phẳng. @fig:rmet-cone còn cho thấy một biên dạng làm tròn đỉnh nón.
:::

::: figure fig:rmet-cone {fig=g8-rmet-cone width=1.0}
Các mặt có mêtric $dr^2 + f(r)^2 d\theta^2$ với $0 \le r \le 2$. (a) $f(r) = \frac{r}{2}$, một mặt nón có các đường sinh tạo với trục góc $30$ độ. (b) $f(r) = r$, đĩa phẳng. (c) Một chỏm trơn với $f'(0) = 1$, kết thúc với độ dốc $f' = \frac12$ của mặt nón.
:::

## Ba mêtric mô hình

Với $k \in \mathbb{R}$, gọi $\mathrm{sn}_k$ là nghiệm của $f'' + kf = 0$ với $f(0) = 0$ và $f'(0) = 1$. Vậy
$$ \mathrm{sn}_k(r) = \frac{\sin \sqrt{k} \, r}{\sqrt{k}} \ (k > 0) , \qquad \mathrm{sn}_0(r) = r , \qquad \mathrm{sn}_k(r) = \frac{\sinh \sqrt{-k} \, r}{\sqrt{-k}} \ (k < 0) . $$ {#eq:rmet-sn}
Mỗi hàm này lẻ và có đạo hàm $1$ tại $0$. Vậy $dr^2 + \mathrm{sn}_k(r)^2 ds^2$ là một mêtric trơn trên một hình cầu quanh $0$ trong $\mathbb{R}^n$, với $b = \frac{\pi}{\sqrt{k}}$ khi $k > 0$ và $b = \infty$ trong các trường hợp còn lại. Với $n = 2$, độ cong của nó là $-\frac{\mathrm{sn}_k''}{\mathrm{sn}_k} = k$ (@thm:egr-orthogonal).

Với $k = 0$, đây là mêtric của $\mathbb{R}^n$. Với $k = 1$, đây là mêtric của $S^n$ bỏ đi một điểm. Thật vậy, ánh xạ $(r, \omega) \mapsto (\sin r \, \omega, \cos r)$ có đạo hàm $(\cos r \, \omega, -\sin r)$ theo $r$, với độ dài $1$, và nó kéo giãn các vectơ tiếp xúc với $S^{n-1}$ theo tỉ số $\sin r$. Với $k = -1$, đây là không gian hyperbolic (@sec:rmet-hyperbolic).

Trong một mêtric tròn xoay, $|v| \ge |dr(v)|$, và dấu bằng xảy ra với $v$ xuyên tâm. Với một đường cong từ $0$ đến $x$, có một thời điểm đầu tiên mà đường cong chạm mặt cầu $r = |x|$. Tính đến thời điểm này, độ dài của nó ít nhất là $|x|$. Vậy đoạn thẳng xuyên tâm là một đường cong ngắn nhất, và $d(0, x) = |x|$. Mỗi điểm của $S^n$ đều có thể làm tâm, nhờ một phép quay. Vậy khoảng cách trên $S^n$ là $\arccos(x \cdot y)$, và với $y = -x$ điều này đúng theo tính liên tục. G4 đã tìm ra công thức này với $n = 2$.

Mặt cầu có hai tâm, $r = 0$ và $r = \pi$. Tổng quát, một mêtric $dr^2 + f(r)^2 ds^2$ trên $0 < r < L$ khép lại thành một mêtric trơn trên một mặt cầu khi và chỉ khi cả $f(r)$ và $f(L - r)$ đều thỏa mãn điều kiện của @prop:rmet-rotational.

::: check chk:rmet-warped
1. Mêtric $dr^2 + \tanh^2 r \, ds^2$ có trơn tại $r = 0$ không?
2. Mêtric $dr^2 + (r + r^2)^2 \, ds^2$ có trơn tại $r = 0$ không?
3. Trên mặt cầu đơn vị, đường tròn gồm các điểm cách một điểm cho trước một khoảng $\frac{\pi}{6}$ có độ dài bằng bao nhiêu?
:::
