---
title: Hạt nhân và ảnh
source: content/N7-functional-analysis/03-bounded-operators/06-bop-kernel-range.md
source_hash: "05d4e415"
translator: agent
reviewed_by: ""
---

Cho $T \in B(X, Y)$. Hạt nhân $\ker T = \{ x \in X : T x = 0 \}$ của nó là nghịch ảnh của tập đóng $\{0\}$ qua một ánh xạ liên tục, nên nó là một không gian con đóng của $X$. Ảnh $T(X)$ của nó là một không gian con của $Y$, nhưng không nhất thiết đóng. Trong trường hợp hữu hạn chiều, mọi không gian con đều đóng (@cor:nsp-finite-dim), nên câu hỏi này là mới.

## Ảnh của $V$

Ảnh của $V$ là một không gian các hàm có thêm một đạo hàm so với $L^2[0, 1]$.

::: proposition prop:bop-volterra-range (Ảnh của $V$)
Toán tử $V$ trên $L^2[0, 1]$ là đơn ánh. Ảnh của nó là
$$ R = \{ F : F \text{ liên tục tuyệt đối trên } [0, 1], \ F(0) = 0, \ F' \in L^2[0, 1] \} , $$
và $V^{-1} F = F'$ trên $R$. Ảnh này trù mật trong $L^2[0, 1]$, và nó không đóng.
:::

::: proof
Cho $f \in L^2[0, 1]$, nên $f \in L^1[0, 1]$, và đặt $F = V f$. Theo phần 1 của @thm:ldiff-ftc, $F' = f$ hầu khắp nơi. Vậy $F$ thỏa mãn phần 2 của cùng định lý đó, và nó liên tục tuyệt đối, với $F(0) = 0$ và $F' \in L^2$. Đặc biệt, $V f = 0$ cho $f = 0$ hầu khắp nơi, nên $V$ là đơn ánh. Ngược lại, cho $F \in R$. Theo phần 2 của @thm:ldiff-ftc, $F(x) = \int_0^x F' = V(F')(x)$.

Về tính trù mật, cho $u \in L^2[0, 1]$ và $\varepsilon > 0$. Mở rộng $u$ bằng $0$ lên $\mathbb{R}$. Theo @thm:lsp-dense có một hàm liên tục $g$ với $\lVert u - g \rVert < \varepsilon$ trên $[0, 1]$. Một hàm liên tục trên $[0, 1]$ là giới hạn đều của các đường gấp khúc, nên ta có thể lấy $g$ là một đường gấp khúc. Sau đó thay $g$ trên $[0, \delta]$ bằng đoạn thẳng từ $(0, 0)$ đến $(\delta, g(\delta))$. Việc này thay đổi $g$ nhiều nhất $2 \lVert g \rVert_\infty$ trên một tập có độ dài $\delta$, nên nhiều nhất $2 \lVert g \rVert_\infty \sqrt\delta$ trong $L^2$. Đường gấp khúc mới nằm trong $R$, và với $\delta$ nhỏ nó có khoảng cách không quá $2 \varepsilon$ tới $u$.

Hằng số $1$ không nằm trong $R$. Một hàm liên tục $F$ bằng $1$ hầu khắp nơi thì bằng $1$ ở mọi nơi, nên $F(0) \ne 0$. Một không gian con trù mật mà đóng thì là toàn bộ không gian, nên $R$ không đóng.
:::

::: lean prop:bop-volterra-range
:::

@fig:bop-range cho thấy các hàm của $R$ tiến tới một hàm nằm ngoài $R$ như thế nào. Hàm bậc thang $u = \mathbb{1}_{[1/2, 1]}$ nhảy tại $\frac12$. Hàm dốc $F_n$ bằng $0$ cho đến $\frac12$, tăng tuyến tính lên $1$ tại $\frac12 + \frac1n$, và sau đó luôn bằng $1$. Khi đó $F_n = V f_n$ với $f_n = n \, \mathbb{1}_{[1/2, 1/2 + 1/n]}$, và $\lVert F_n - u \rVert^2 = \int_0^{1/n} (1 - n t)^2 \, dt = 1/(3n)$. Vậy $F_n \to u$ trong $L^2$, trong khi $\lVert f_n \rVert = \sqrt{n} \to \infty$.

::: figure fig:bop-range {fig=n7-bop-range width=0.7}
Hàm bậc thang $\mathbb{1}_{[1/2, 1]}$, không nằm trong ảnh của $V$, và các hàm dốc $F_n$ thuộc ảnh với $n = 4, 8, 16$. Các hàm dốc tiến tới hàm bậc thang trong $L^2[0, 1]$, với $\lVert F_n - \mathbb{1}_{[1/2, 1]} \rVert = 1/\sqrt{3n}$.
:::

Vậy phương trình $V f = u$ không có nghiệm với hàm bậc thang $u$, và nó có các nghiệm $f_n$ với các $F_n$ ở gần, với chuẩn lớn. Một thay đổi nhỏ trong dữ liệu gây ra một thay đổi lớn trong nghiệm. Một phương trình loại này được gọi là đặt không chỉnh, và các phương trình tích phân loại một, $T f = g$ với một toán tử tích phân $T$, thường đặt không chỉnh.

## Toán tử bị chặn dưới

Ảnh của $M$ trù mật vì cùng lý do. Nếu $u \in L^2[0, 1]$ bằng $0$ trên $[0, \delta]$, thì $u = M (u/x)$, với $|u/x| \le |u|/\delta$. Các hàm $u$ như vậy trù mật, vì $\lVert u - u \, \mathbb{1}_{[\delta, 1]} \rVert \to 0$ khi $\delta \to 0$. Nhưng $1$ không nằm trong ảnh. Vậy ảnh của $M$ không đóng. Trong cả hai ví dụ, một dãy các vectơ đơn vị bị ánh xạ tới gần $0$. Định lý tiếp theo cho thấy đây là trở ngại duy nhất.

Một toán tử $T \in B(X, Y)$ là bị chặn dưới nếu có một $c > 0$ với $\lVert T x \rVert \ge c \lVert x \rVert$ với mọi $x \in X$. Khi đó $T$ là đơn ánh.

::: theorem thm:bop-closed-range (Bị chặn dưới thì có ảnh đóng)
Cho $X$ là một không gian Banach, và cho $T \in B(X, Y)$ bị chặn dưới với hằng số $c$. Khi đó ảnh của $T$ đóng trong $Y$, và $T$ là một toán tử khả nghịch từ $X$ lên ảnh của nó, với $\lVert T^{-1} \rVert \le 1/c$.
:::

::: proof
Cho $T x_n \to y$ trong $Y$. Khi đó $\lVert x_n - x_m \rVert \le c^{-1} \lVert T x_n - T x_m \rVert$, nên $(x_n)$ là một dãy Cauchy trong $X$. Nó hội tụ tới một $x$ nào đó, và $T x = \lim T x_n = y$ do tính liên tục. Vậy $y$ nằm trong ảnh. Nghịch đảo $T^{-1}$ trên ảnh là tuyến tính, và $\lVert T^{-1} y \rVert \le c^{-1} \lVert y \rVert$ với $y = T x$.
:::

::: lean thm:bop-closed-range
:::

Phép dịch phải có $\lVert S x \rVert = \lVert x \rVert$, nên nó bị chặn dưới với $c = 1$. Ảnh $\{ x : x_1 = 0 \}$ của nó là đóng. Toán tử $M$ không bị chặn dưới. Các hàm $f_n = \sqrt{n} \, \mathbb{1}_{[0, 1/n]}$ có $\lVert f_n \rVert = 1$ và $\lVert M f_n \rVert^2 = n \int_0^{1/n} x^2 \, dx = 1/(3 n^2)$. $V$ cũng vậy: với $f_n(x) = \sqrt2 \cos(n \pi x)$, $\lVert f_n \rVert = 1$ và $V f_n = \sqrt2 \sin(n \pi x)/(n \pi)$ có chuẩn $1/(n\pi)$.

Chiều ngược lại của @thm:bop-closed-range đúng khi $Y$ cũng là một không gian Banach. Một toán tử đơn ánh có ảnh đóng thì bị chặn dưới. Chứng minh cần định lý ánh xạ mở của Chương 5. Không có tính đầy đủ thì định lý sai: trên $c_{00}$ với chuẩn của $\ell^2$, ánh xạ $x \mapsto x$ vào $\ell^2$ bảo toàn chuẩn, và ảnh $c_{00}$ của nó không đóng.

::: check chk:bop-kernel-range
1. Tìm hạt nhân và ảnh của phép dịch trái $S^*$ trên $\ell^2$. Chúng có đóng không?
2. $x^{1/2}$ có nằm trong ảnh của $V$ không? Còn $x^{3/4}$ thì sao?
3. $M + I$ có bị chặn dưới không? Còn $M - \frac12 I$ thì sao?
:::
