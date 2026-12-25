---
title: "Các hình chữ nhật"
source: content/N13-harmonic-analysis/01-maximal-function/07-hmx-strong.md
source_hash: "9118cc6e"
translator: agent
reviewed_by: ""
---

Nếu các biến có thang đo khác nhau, các tập tự nhiên để lấy trung bình không phải là hình cầu mà là các hình chữ nhật có các cạnh dài ngắn khác nhau. Ta lấy các hình chữ nhật mở $R = I_1 \times \dots \times I_n$ với các khoảng mở bị chặn bất kỳ $I_i$, nên các cạnh song song với các trục.

Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, **hàm cực đại mạnh** là
$$ M_s f(x) = \sup_{R \ni x} \frac{1}{|R|} \int_R |f(y)| \, dy . $$ {#eq:hmx-strong-maximal}
Một hình chữ nhật dài và mỏng quanh $x$ không nằm trong hình cầu nào quanh $x$ có độ đo tương đương, nên không có cận nào như @eq:hmx-two-means.

## Từng tọa độ một

Ta lấy trung bình trước theo $y_1$, rồi theo $y_2$, và cứ thế tiếp tục, và dùng định lý cực đại trên đường thẳng ở mỗi bước. Với một hàm Borel $g : \mathbb{R}^n \to [0, \infty]$ cho
$$ M^{(i)} g(x) = \sup_{a < x_i < b} \frac{1}{b - a} \int_a^b g(x_1, \dots, x_{i-1}, t, x_{i+1}, \dots, x_n) \, dt . $$ {#eq:hmx-coordinate}
Đây là hàm cực đại không tâm trên mỗi đường thẳng song song với trục thứ $i$.

::: theorem thm:hmx-strong (Định lý cực đại mạnh) {lean="none: Mathlib không có hàm cực đại mạnh"}
Cho $1 < p < \infty$ và $f \in L^p(\mathbb{R}^n)$. Khi đó
$$ \lVert M_s f \rVert_p \le C_p^n \, \lVert f \rVert_p , \qquad C_p = 2 (2p')^{1/p} . $$ {#eq:hmx-strong-bound}
:::

::: proof
*Một tọa độ.* Hàm $M^{(i)} g$ là hàm Borel. Thật vậy, một khoảng $(a, b)$ quanh $x_i$ là hợp của các khoảng tăng dần có đầu mút hữu tỉ, nên ta có thể chỉ lấy $a < b$ hữu tỉ. Với $a < b$ cố định, tích phân trong @eq:hmx-coordinate là một hàm Borel của các tọa độ khác theo định lý Tonelli, và điều kiện $a < x_i < b$ mô tả một tập Borel. Cận trên đúng của một số đếm được các hàm Borel là hàm Borel.

Trên đường thẳng, hàm cực đại không tâm thỏa mãn cận yếu với hằng số $2$ theo @eq:hmx-uncentred-line. Vậy phép cắt ở độ cao $\frac\alpha2$, như trong phần 3 của @thm:hmx-radon với $2$ thay cho $N_n$, cho $\lVert \widetilde{M} h \rVert_p \le C_p \lVert h \rVert_p$ với $h \in L^p(\mathbb{R})$. Với $h \notin L^p(\mathbb{R})$ vế phải là vô hạn. Áp dụng điều này trên mỗi đường thẳng song song với trục thứ $i$, lấy lũy thừa bậc $p$ và lấy tích phân theo các tọa độ khác. Định lý Tonelli cho $\lVert M^{(i)} g \rVert_p \le C_p \lVert g \rVert_p$ với mỗi hàm Borel $g \ge 0$.

*Mọi tọa độ.* Thay đổi $f$ trên một tập có độ đo không thì không làm đổi trung bình nào trên một hình chữ nhật, nên ta có thể lấy $f$ là hàm Borel. Cho $x \in R = I_1 \times \dots \times I_n$. Với mọi $y_2, \dots, y_n$, trung bình của $|f(y_1, y_2, \dots, y_n)|$ trên $y_1 \in I_1$ không quá $M^{(1)}|f|(x_1, y_2, \dots, y_n)$. Trung bình của cận này trên $y_2 \in I_2$ không quá $M^{(2)} M^{(1)} |f| (x_1, x_2, y_3, \dots, y_n)$. Sau $n$ bước, trung bình của $|f|$ trên $R$ không quá $M^{(n)} \cdots M^{(1)} |f|(x)$. Vậy
$$ M_s f \le M^{(n)} \cdots M^{(1)} |f| , $$ {#eq:hmx-iterate}
và $n$ cận với hằng số $C_p$ cho định lý. Hàm $M_s f$ là hàm Borel, vì $\{M_s f > \alpha\}$ là một hợp các hình chữ nhật mở.
:::

::: corollary cor:hmx-strong-differentiation (Lấy đạo hàm bằng các hình chữ nhật) {lean="none: chứng minh cần định lý cực đại mạnh, mà thư viện này chưa phát biểu"}
Cho $1 < p \le \infty$ và cho $f$ là một hàm đo được trên $\mathbb{R}^n$ sao cho $f \in L^p(K)$ với mỗi tập compact $K$. Với hầu khắp $x$, các trung bình của $f$ trên các hình chữ nhật mở $R \ni x$ có cạnh song song với các trục hội tụ tới $f(x)$ khi đường kính của $R$ tiến tới $0$.
:::

::: proof
Như trong chứng minh của @cor:hmx-differentiation, ta có thể giả sử $f \in L^p(\mathbb{R}^n)$ với $p < \infty$. Cho $\Lambda f(x)$ là giới hạn trên của $\frac{1}{|R|} \int_R |f - f(x)| \, dy$ với $R \ni x$ và $\operatorname{diam} R \to 0$. Với $g \in C_c(\mathbb{R}^n)$ lại có $\Lambda f \le M_s(f - g) + |f - g|$. Theo @thm:hmx-strong và bất đẳng thức Markov, $\{\Lambda f > 2\alpha\}$ nằm trong một tập có độ đo không quá $\alpha^{-p}(C_p^{np} + 1) \lVert f - g \rVert_p^p$. Các $g$ như vậy trù mật trong $L^p(\mathbb{R}^n)$ (@thm:lsp-dense), nên đây là một tập có độ đo không với mỗi $\alpha$.
:::

## Hình vuông đơn vị

Tại $p = 1$ phép lặp không dùng được nữa sau bước thứ nhất, vì $M^{(1)}|f|$ không khả tích. Sự mất mát này là thật. Cho $f = 1_{[0, 1]^2}$. Một trung bình của $f$ trên $I_1 \times I_2$ là tích của hai trung bình của khối $1_{[0, 1]}$, nên $M_s f(x_1, x_2) = m(x_1) \, m(x_2)$ với $m = \widetilde{M} 1_{[0, 1]}$. Theo Mục 1.1, $m = 1$ trên $[0, 1]$, $m(t) = \frac1t$ với $t > 1$ và $m(t) = \frac{1}{1 - t}$ với $t < 0$. Ngoài ra $|\{m > \beta\}| = \frac2\beta - 1$ với $0 < \beta < 1$. Cho $0 < \alpha < 1$. Với $x_2$ cố định có $m(x_2) > \alpha$, tập các $x_1$ với $m(x_1) > \alpha / m(x_2)$ có độ dài $\frac{2 m(x_2)}{\alpha} - 1$. Ta lấy tích phân trên tập mà trên đó $m(x_2) > \alpha$, có độ dài $\frac2\alpha - 1$:
$$ |\{M_s f > \alpha\}| = \frac2\alpha \Big( 1 + 2 \int_1^{1/\alpha} \frac{dt}{t} \Big) - \Big( \frac2\alpha - 1 \Big) = 1 + \frac4\alpha \log \frac1\alpha . $$ {#eq:hmx-square}
Vậy $\alpha \, |\{M_s f > \alpha\}|$ tăng như $4 \log \frac1\alpha$ khi $\alpha \to 0$, trong khi $\lVert f \rVert_1 = 1$. Không có cận yếu kiểu $(1, 1)$. @fig:hmx-strong cho thấy ba trong số các tập này. Ở xa dọc theo một trục chúng trở nên mỏng, nhưng chúng kéo dài tới $\frac1\alpha$.

::: figure fig:hmx-strong {fig=n13-hmx-strong width=0.95}
Hình vuông đơn vị và các tập mà trên đó $M_s 1_{[0,1]^2}$ lớn hơn $\frac12$, $\frac14$ và $\frac18$. Diện tích của chúng là $6.55$, $23.18$ và $67.54$. Biên của mỗi tập gồm bốn cung hypebol và bốn đoạn thẳng có độ dài $1$.
:::

Jessen, Marcinkiewicz và Zygmund đã chứng minh rằng các trung bình trên các hình chữ nhật hội tụ hầu khắp nơi nếu $|f| (\log^+ |f|)^{n-1}$ khả tích trên các tập bị chặn [@jessen1935]. Theo @thm:hmx-llogl, mỗi lôgarit trả giá cho thêm một bước của phép lặp. Ta không chứng minh định lý này.

## Mọi hướng

Nếu các hình chữ nhật cũng được phép xoay thì sao? Với $f \in L^1_{\mathrm{loc}}(\mathbb{R}^2)$ cho $M_a f(x)$ là cận trên đúng của các trung bình của $|f|$ trên mọi hình chữ nhật mở trong mặt phẳng chứa $x$, với các cạnh theo hướng bất kỳ.

::: proposition prop:hmx-all-directions (Các hình chữ nhật theo mọi hướng) {lean="none: Mathlib không có hàm cực đại trên các hình chữ nhật theo mọi hướng"}
Với $1 \le p \le 2$ không có hằng số $C$ nào sao cho $\lVert M_a f \rVert_p \le C \lVert f \rVert_p$ với mọi $f \in L^p(\mathbb{R}^2)$. Thật ra $\lVert M_a f \rVert_p = \infty$ nếu $f$ là hàm chỉ thị của hình tròn đơn vị.
:::

::: proof
Cho $|x| \ge 2$. Xoay mặt phẳng để $x = (|x|, 0)$. Hình chữ nhật mở $(-1, |x| + 1) \times (-1, 1)$ chứa $x$ và hình tròn đơn vị, và diện tích của nó là $2(|x| + 2) \le 4|x|$. Vậy $M_a f(x) \ge \frac{\pi}{4|x|}$. Tích phân của $|x|^{-p}$ trên $\{|x| > 2\}$ là vô hạn với $p \le 2$, theo @prop:cvar-power-integrable và phép đổi tỉ lệ.
:::

Hình tròn không nói gì về $p > 2$. Ở đó câu trả lời vẫn là không, với mỗi $p < \infty$. Chương 12 cho thấy điều này bằng nhiều hình chữ nhật mỏng chồng lên nhau trong một tập nhỏ.

::: check chk:hmx-strong
1. Tìm $M_s 1_{[0, 1]^2}$ và $M_c 1_{[0,1]^2}$ tại điểm $(4, \frac12)$, ở đó $M_c$ là hàm cực đại trên các hình vuông có tâm.
2. Điểm $(\frac52, 3)$ có thuộc tập của @fig:hmx-strong với $\alpha = \frac18$ không? Còn với $\alpha = \frac14$?
3. Chứng minh của @thm:hmx-strong dùng $p > 1$ ở đâu?
:::
