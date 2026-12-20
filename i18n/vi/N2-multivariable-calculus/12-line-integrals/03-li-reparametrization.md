---
title: Đổi tham số
source: content/N2-multivariable-calculus/12-line-integrals/03-li-reparametrization.md
source_hash: "88001cbf"
translator: agent
reviewed_by: ""
---

Một đường cong là một ánh xạ, nhưng trong hầu hết các bài toán, ta quan tâm đến đường mà nó vạch ra và chiều mà nó chạy. Đường tròn $(\cos t, \sin t)$ với $0 \le t \le 2\pi$ và đường tròn $(\cos 2u, \sin 2u)$ với $0 \le u \le \pi$ vạch ra cùng một đường theo cùng một chiều, với tốc độ khác nhau. Mục này cho thấy một tích phân đường không nhìn thấy tốc độ. Nó chỉ nhìn thấy chiều thông qua một dấu.

## Tham số hóa lại

Nhắc lại từ @def:reparametrization rằng một phép tham số hóa lại của $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là một đường cong $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi$, trong đó $\varphi \colon [c, d] \to [a, b]$ là một song ánh thuộc lớp $C^1$ với $\varphi'(u) \ne 0$ với mọi $u$. Vì $\varphi'$ liên tục và không bao giờ bằng 0, nó có cùng một dấu trên toàn bộ $[c, d]$.

- Nếu $\varphi' > 0$, thì $\varphi$ tăng, $\varphi(c) = a$ và $\varphi(d) = b$. Ta nói $\varphi$ giữ chiều.
- Nếu $\varphi' < 0$, thì $\varphi$ giảm, $\varphi(c) = b$ và $\varphi(d) = a$. Ta nói $\varphi$ đảo chiều.

Đường cong ngược $-\boldsymbol{\gamma}$ của @sec:li-integrals là phép tham số hóa lại với $\varphi(t) = a + b - t$, phép này đảo chiều. Với một đường cong trơn từng khúc, $\varphi$ biến các điểm phân hoạch của $\boldsymbol{\delta}$ thành các điểm phân hoạch của $\boldsymbol{\gamma}$, và $\boldsymbol{\delta}$ cũng trơn từng khúc.

::: theorem thm:line-integral-reparametrization (Tích phân đường và phép tham số hóa lại)
Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ trơn từng khúc, cho $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi$ là một phép tham số hóa lại, và cho $\mathbf{F}$ và $f$ liên tục trên một tập mở chứa vết.

1. Nếu $\varphi$ giữ chiều, thì $\int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$.
2. Nếu $\varphi$ đảo chiều, thì $\int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = -\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$. Nói riêng, $\int_{-\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = -\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$.
3. Trong cả hai trường hợp, $\int_{\boldsymbol{\delta}} f \, ds = \int_{\boldsymbol{\gamma}} f \, ds$.
:::

::: proof
Chỉ cần chứng minh định lý cho một khúc trơn, rồi cộng các khúc lại. Vậy cho $\boldsymbol{\gamma}$ thuộc lớp $C^1$ trên $[a, b]$. Theo quy tắc dây chuyền, $\boldsymbol{\delta}'(u) = \boldsymbol{\gamma}'(\varphi(u)) \, \varphi'(u)$, nên
$$ \int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = \int_c^d \mathbf{F}(\boldsymbol{\gamma}(\varphi(u))) \cdot \boldsymbol{\gamma}'(\varphi(u)) \, \varphi'(u) \, du . $$
Đặt $g(t) = \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$, một hàm liên tục trên $[a, b]$. Tích phân là $\int_c^d g(\varphi(u)) \, \varphi'(u) \, du$, và theo quy tắc đổi biến (@thm:substitution) nó bằng $\int_{\varphi(c)}^{\varphi(d)} g(t) \, dt$.

Nếu $\varphi$ giữ chiều, các cận là $a$ và $b$, và ta được $\int_a^b g(t) \, dt = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$. Nếu $\varphi$ đảo chiều, các cận là $b$ và $a$, và ta được $\int_b^a g(t) \, dt = -\int_a^b g(t) \, dt$. Điều này chứng minh phần 1 và phần 2.

Với phần 3, hàm dưới dấu tích phân là $f(\boldsymbol{\gamma}(\varphi(u))) \, \lVert \boldsymbol{\gamma}'(\varphi(u)) \rVert \, |\varphi'(u)|$, với giá trị tuyệt đối của $\varphi'$. Nếu $\varphi' > 0$, phép đổi biến cho $\int_a^b f(\boldsymbol{\gamma}(t)) \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$. Nếu $\varphi' < 0$, thì $|\varphi'| = -\varphi'$, và phép đổi biến cho $-\int_b^a$ của cùng hàm đó, cũng chính là $\int_a^b$.
:::

::: lean thm:line-integral-reparametrization
:::

Vậy tích phân đường của một trường vectơ phụ thuộc vào vết và vào một chiều, mà ta gọi là một định hướng của đường cong. Tích phân đường của một hàm chỉ phụ thuộc vào vết. @fig:li-reversal cho thấy lý do. Khi chiều thay đổi, mỗi vectơ vận tốc quay ngược lại và mỗi tích vô hướng $\mathbf{F} \cdot \boldsymbol{\gamma}'$ đổi dấu, nhưng tốc độ $\lVert \boldsymbol{\gamma}' \rVert$ giữ nguyên.

::: figure fig:li-reversal {fig=n2-reversal width=0.85}
Trường quay $\mathbf{F}(x, y) = (-y, x)$ dọc theo nửa trên của đường tròn đơn vị, đi theo hai chiều. Tại ba điểm, vận tốc (ngắn, màu đen) và trường (dài, có màu) xuất phát từ đường cong. Ở bên trái, đường cong chạy ngược chiều kim đồng hồ từ $(1, 0)$ đến $(-1, 0)$, mỗi vận tốc chỉ dọc theo $\mathbf{F}$, và tích phân đường bằng $\pi$. Ở bên phải, cùng nửa đường tròn đó chạy theo chiều kim đồng hồ, mỗi vận tốc chỉ ngược với $\mathbf{F}$, và tích phân đường bằng $-\pi$.
:::

::: example ex:li-speed-free (Tốc độ không quan trọng)
Cho $\mathbf{F}(x, y) = (-y, x)$ và cho $\boldsymbol{\delta}(u) = (\cos u^2, \sin u^2)$ với $0 \le u \le \sqrt{\pi}$. Đường cong này chạy dọc theo nửa trên đường tròn với tốc độ $2u$, chậm lúc đầu và nhanh lúc cuối. Khi đó $\boldsymbol{\delta}'(u) = 2u(-\sin u^2, \cos u^2)$ và $\mathbf{F}(\boldsymbol{\delta}(u)) \cdot \boldsymbol{\delta}'(u) = 2u$, nên
$$ \int_{\boldsymbol{\delta}} \mathbf{F} \cdot d\mathbf{r} = \int_0^{\sqrt{\pi}} 2u \, du = \pi , $$
cùng giá trị như với $(\cos t, \sin t)$, $0 \le t \le \pi$, trong @fig:li-reversal.
:::

## Đường đi có định hướng và tổng

Nhờ @thm:line-integral-reparametrization, ta có thể cho một đường cong bằng vết và chiều của nó, và không cần đặt tên cho một tham số. “Đoạn thẳng từ $\mathbf{p}$ đến $\mathbf{q}$” nghĩa là một phép tham số hóa bất kỳ theo chiều đó. Ta dùng $\boldsymbol{\gamma}(t) = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$ với $0 \le t \le 1$. “Đường tròn đơn vị, ngược chiều kim đồng hồ” nghĩa là $(\cos t, \sin t)$ với $0 \le t \le 2\pi$, hoặc một phép tham số hóa bất kỳ chạy một vòng theo cùng chiều. Với một đường cong đóng, đôi khi ta viết $\oint_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$ để chỉ rằng đường cong là đóng.

Theo @prop:li-rules, tích phân dọc theo một đường đi gồm nhiều khúc bằng tổng các tích phân dọc theo các khúc, mỗi khúc với chiều riêng của nó. Một đường đi chạy dọc theo một khúc rồi quay lại dọc theo chính khúc đó không đóng góp gì, theo phần 2 của định lý.

::: example ex:li-square (Quanh một hình vuông)
Cho $\boldsymbol{\gamma}$ chạy ngược chiều kim đồng hồ quanh biên của hình vuông $[0, 1]^2$, và cho $\mathbf{F}(x, y) = (-y, x)$. Bốn cạnh và tích phân của chúng như sau.

- Cạnh dưới, $(t, 0)$ với $0 \le t \le 1$: $\mathbf{F} = (0, t)$ và $\boldsymbol{\gamma}' = (1, 0)$, nên tích phân bằng 0.
- Cạnh phải, $(1, t)$ với $0 \le t \le 1$: $\mathbf{F} = (-t, 1)$ và $\boldsymbol{\gamma}' = (0, 1)$, nên tích phân bằng 1.
- Cạnh trên, từ $(1, 1)$ đến $(0, 1)$, là đường cong ngược của $(t, 1)$ với $0 \le t \le 1$. Trên $(t, 1)$, $\mathbf{F} = (-1, t)$ và vận tốc là $(1, 0)$, nên tích phân bằng $-1$, và trên cạnh trên nó bằng $+1$.
- Cạnh trái, từ $(0, 1)$ đến $(0, 0)$, đường cong ngược của $(0, t)$. Trên $(0, t)$, $\mathbf{F} = (-t, 0)$ và vận tốc là $(0, 1)$, nên tích phân bằng 0.

Tổng bằng 2, gấp đôi diện tích của hình vuông. @sec:li-winding và chương sau giải thích điều này.
:::

::: pitfall pit:li-not-reparametrization
Hai đường cong có cùng vết không phải lúc nào cũng là phép tham số hóa lại của nhau. Đường cong $(\cos t, \sin t)$ với $0 \le t \le 4\pi$ chạy hai vòng quanh đường tròn, và tích phân đường của $(-y, x)$ dọc theo nó bằng $4\pi$, không phải $2\pi$. Ánh xạ $t \mapsto 2t$ từ $[0, 2\pi]$ đến $[0, 4\pi]$ không làm cho hai đường cong bằng nhau. Quy tắc “tích phân chỉ phụ thuộc vào vết và chiều” dành cho các đường cong chạy một lần dọc theo vết của chúng.
:::

::: check chk:li-reparametrization
1. Cho $\boldsymbol{\gamma}$ là đoạn thẳng từ $(0, 0)$ đến $(1, 1)$ và $\mathbf{F}(x, y) = (y^2, x)$. Dùng @ex:li-two-paths để tìm tích phân đường dọc theo đoạn thẳng từ $(1, 1)$ đến $(0, 0)$.
2. Tích phân đường của $f(x, y) = x^2$ theo độ dài cung dọc theo đoạn thẳng từ $(1, 0)$ đến $(0, 1)$ có bằng tích phân dọc theo đoạn thẳng từ $(0, 1)$ đến $(1, 0)$ không?
3. Cho $\boldsymbol{\gamma}$ là một đường cong đóng. Một điểm xuất phát khác trên cùng đường cong đóng đó, với cùng chiều, cho cùng một tích phân đường. Vì sao?
:::
