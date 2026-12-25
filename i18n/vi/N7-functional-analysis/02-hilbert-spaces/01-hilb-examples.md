---
title: Xấp xỉ tốt nhất
source: content/N7-functional-analysis/02-hilbert-spaces/01-hilb-examples.md
source_hash: "edd04d54"
translator: agent
reviewed_by: ""
---

Phần mở đầu hỏi đa thức bậc hai nào gần $f(x) = |x|$ nhất trên $[-1, 1]$. Mục này đưa ra hai câu trả lời, rồi tập hợp các không gian Hilbert của chương.

## Hai đa thức bậc hai tốt nhất

@fig:hilb-opening cho thấy $f$ cùng hai đa thức bậc hai. Đa thức thứ nhất, $q(x) = x^2 + \frac18$, là tốt nhất theo chuẩn sup. Đa thức thứ hai, $p(x) = \frac{3}{16} + \frac{15}{16} x^2$, là tốt nhất theo chuẩn của $L^2[-1, 1]$. Khung bên phải cho thấy các sai số $f - q$ và $f - p$.

::: example ex:hilb-sup-best (Đa thức bậc hai tốt nhất theo chuẩn sup)
Đặt $e = f - q$. Trên $[0, 1]$ ta có $e(x) = x - x^2 - \frac18$, hàm này tăng từ $-\frac18$ tại $x = 0$ lên $\frac18$ tại $x = \frac12$, rồi giảm về $-\frac18$ tại $x = 1$. Vì $e$ là hàm chẵn, $|e| \le \frac18$ trên $[-1, 1]$, và $e$ nhận các giá trị $-\frac18, \frac18, -\frac18, \frac18, -\frac18$ tại $-1, -\frac12, 0, \frac12, 1$.

Giả sử một đa thức $r$ bậc không quá $2$ có $|f - r| < \frac18$ trên $[-1, 1]$. Khi đó $r - q = (f - q) - (f - r)$ cùng dấu với $f - q$ tại năm điểm. Vậy $r - q$ đổi dấu bốn lần, và nó có bốn nghiệm. Một đa thức bậc không quá $2$ có bốn nghiệm là $0$, nhưng $r - q$ khác $0$ tại năm điểm đó. Vậy không có $r$ như thế, và $\lVert f - q \rVert_\infty = \frac18$ là sai số sup nhỏ nhất.
:::

Lập luận này không cho ta một phương pháp dùng được cho các hàm khác. Câu trả lời trong $L^2$ đến từ một phương pháp. Đặt $\lVert g \rVert_2 = \big( \int_{-1}^{1} |g|^2 \big)^{1/2}$. Khi đó $\lVert f - p \rVert_2^2$ là một hàm bậc hai của ba hệ số của $p$, và giá trị nhỏ nhất của nó đạt tại nghiệm của một hệ phương trình tuyến tính. @ex:hilb-best-quadratic giải hệ này, và tìm được
$$ \lVert f - p \rVert_2 = \frac{1}{\sqrt{96}} \approx 0.1021 , \qquad \lVert f - q \rVert_2 = \sqrt{\frac{7}{480}} \approx 0.1208 . $$
Sai số sup của $p$ là $\frac{3}{16} = 0.1875$, tại $x = 0$. Mỗi đa thức bậc hai thắng trong chuẩn của riêng nó. Phương pháp tìm $p$ hiệu quả vì chuẩn của $L^2$ đến từ tích trong $\langle g, h \rangle = \int_{-1}^{1} \overline{g} h$, và $p$ tốt nhất là phép chiếu trực giao của $f$ lên các đa thức bậc hai.

## Không gian Hilbert

Một không gian tích trong là một không gian vectơ có một tích trong, thực như trong A1 (@def:inner-product-space) hoặc phức như trong A2 (@def:cip-hermitian-inner-product). Chuẩn của nó là $\lVert x \rVert = \langle x, x \rangle^{1/2}$, và bất đẳng thức Cauchy-Schwarz $|\langle x, y \rangle| \le \lVert x \rVert \lVert y \rVert$ đúng (@thm:cip-cauchy-schwarz). Một [[hilbert-space|không gian Hilbert]] là một không gian tích trong đầy đủ đối với chuẩn này, như trong N6, Mục 8.7. Các ví dụ của chương này như sau.

1. $\mathbb{K}^n$ với $\langle x, y \rangle = \sum_{k=1}^{n} \overline{x_k} y_k$. Nó đầy đủ, vì mỗi tọa độ của một dãy Cauchy là một dãy Cauchy.
2. $\ell^2$, các dãy vô hướng $x = (x_1, x_2, \ldots)$ có $\sum |x_k|^2 < \infty$, với $\langle x, y \rangle = \sum_{k \ge 1} \overline{x_k} y_k$. Nó đầy đủ theo @thm:bsp-ellp-complete, và chứng minh của định lý đó cũng đúng với vô hướng phức.
3. $L^2(\mu)$ với một độ đo $\mu$, với $\langle f, g \rangle = \int \overline{f} g \, d\mu$. Nó đầy đủ theo @thm:lsp-riesz-fischer. Không gian $\ell^2$ là trường hợp độ đo đếm trên $\{1, 2, \ldots\}$.

Không phải mọi không gian tích trong đều đầy đủ. Không gian $c_{00}$ các dãy hữu hạn, với tích trong của $\ell^2$, trù mật trong $\ell^2$ và không bằng chính không gian đó, nên nó không đầy đủ. @sec:hilb-riesz cho thấy điều gì hỏng trong một không gian như vậy.

## Một không gian các hàm có đạo hàm

Ví dụ thứ ba có một chuẩn đo đạo hàm. Gọi $H_0^1$ là tập các hàm $f : [0, 1] \to \mathbb{R}$ liên tục tuyệt đối (@def:ldiff-absolutely-continuous), với $f' \in L^2[0, 1]$ và $f(0) = f(1) = 0$. Trên $H_0^1$ đặt
$$ \langle f, g \rangle = \int_0^1 f'(x) g'(x) \, dx , \qquad \lVert f \rVert = \Big( \int_0^1 f'(x)^2 \, dx \Big)^{1/2} . $$
Tích phân tồn tại, vì $f'$ và $g'$ nằm trong $L^2[0, 1]$.

::: example ex:hilb-h01-tent (Hai hàm của $H_0^1$)
Cho $f(x) = x (1 - x)$. Khi đó $f'(x) = 1 - 2x$ và $\lVert f \rVert^2 = \int_0^1 (1 - 2x)^2 \, dx = \frac13$. Cho $g(x) = \sin \pi x$. Khi đó $g'(x) = \pi \cos \pi x$, nên $\lVert g \rVert^2 = \frac{\pi^2}{2}$, và $\langle f, g \rangle = \int_0^1 \pi (1 - 2x) \cos \pi x \, dx = \frac{4}{\pi}$. Số này gần $\lVert f \rVert \lVert g \rVert = \frac{\pi}{\sqrt6} \approx 1.283$, nên hai hàm gần như cùng hướng.
:::

Chuẩn của $H_0^1$ kiểm soát các giá trị của $f$. Với $f = x(1 - x)$ cận nêu dưới đây cho $\frac14 = f(\frac12) \le \frac{1}{2 \sqrt3} \approx 0.289$.

::: proposition prop:hilb-h01 (Không gian $H_0^1$)
1. Dạng $\langle f, g \rangle = \int_0^1 f' g'$ là một tích trong trên $H_0^1$.
2. Với mỗi $f \in H_0^1$ và $a \in [0, 1]$, $|f(a)| \le \sqrt{a (1 - a)} \, \lVert f \rVert$, và $\int_0^1 f^2 \le \frac16 \lVert f \rVert^2$.
3. $H_0^1$ đầy đủ, nên nó là một không gian Hilbert thực.
:::

::: proof
Theo @thm:ldiff-ftc, mỗi $f \in H_0^1$ thỏa mãn $f(x) = \int_0^x f'$, vì $f(0) = 0$.

1. Dạng này song tuyến tính và đối xứng, và $\langle f, f \rangle \ge 0$. Nếu $\langle f, f \rangle = 0$, thì $f' = 0$ hầu khắp nơi, nên $f(x) = \int_0^x f' = 0$ với mọi $x$.
2. Ta có $f(a) = \int_0^a f'$ và $f(a) = -\int_a^1 f'$. Bất đẳng thức Cauchy-Schwarz trong $L^2$ cho $f(a)^2 \le a \int_0^a f'^2$ và $f(a)^2 \le (1 - a) \int_a^1 f'^2$. Với $0 < a < 1$, chia cận thứ nhất cho $a$ và cận thứ hai cho $1 - a$, rồi cộng lại:
$$ f(a)^2 \Big( \frac1a + \frac{1}{1 - a} \Big) \le \int_0^1 f'^2 , \qquad \text{nên} \qquad f(a)^2 \le a (1 - a) \lVert f \rVert^2 . $$
Tại $a = 0$ và $a = 1$ cả hai vế đều bằng $0$. Lấy tích phân cận này theo $a \in [0, 1]$, với $\int_0^1 a (1 - a) \, da = \frac16$.
3. Cho $(f_n)$ là một dãy Cauchy trong $H_0^1$. Khi đó $(f_n')$ là một dãy Cauchy trong $L^2[0, 1]$, và nó có một giới hạn $g$ theo @thm:lsp-riesz-fischer. Vì $L^2[0, 1] \subseteq L^1[0, 1]$, ta có thể đặt $f(x) = \int_0^x g$. Bất đẳng thức Cauchy-Schwarz cho $|f_n(x) - f(x)| \le \int_0^1 |f_n' - g| \le \lVert f_n' - g \rVert_2$, nên $f_n \to f$ đều, và $f(1) = \lim f_n(1) = 0$. Theo @thm:ldiff-ftc, $f$ liên tục tuyệt đối với $f' = g$ hầu khắp nơi. Vậy $f \in H_0^1$, và $\lVert f_n - f \rVert = \lVert f_n' - g \rVert_2 \to 0$.
:::

::: lean prop:hilb-h01
:::

Cận tại điểm trong phần 2 là tốt nhất: @sec:hilb-riesz tìm, với mỗi $a$, một hàm đạt dấu bằng.

## Từ $\mathbb{C}^n$ đến số chiều vô hạn

Trong $\mathbb{C}^n$ mỗi không gian con đều đóng, mỗi phiếm hàm tuyến tính đều bị chặn, và mỗi danh sách trực chuẩn đều mở rộng được thành một cơ sở trực chuẩn. Trong số chiều vô hạn, các không gian con đóng, các phiếm hàm bị chặn và các hệ trực chuẩn đầy đủ thế chỗ cho chúng, và một vectơ trở thành tổng của một chuỗi. A2, Mục 14.6 đã hứa hẹn bước này. Định lý phổ của nó xuất hiện ở Chương 10.

::: check chk:hilb-examples
1. Tìm $\lVert x \rVert$ trong $\ell^2$ với $x = (2^{-k})_{k \ge 1}$, và $\langle x, y \rangle$ với $y = (1, 0, 0, \ldots)$.
2. Tìm $\lVert f \rVert$ trong $H_0^1$ với $f(x) = x$ trên $[0, \frac12]$ và $f(x) = 1 - x$ trên $[\frac12, 1]$. Kiểm tra cận của phần 2 của @prop:hilb-h01 tại $a = \frac12$.
3. Vì sao $f(x) = x$ không nằm trong $H_0^1$?
:::
