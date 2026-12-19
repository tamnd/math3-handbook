---
title: Phép lũy thừa
source: content/F3-set-theory/05-ordinal-arithmetic/03-oar-exponentiation.md
source_hash: "e9c8c86f"
translator: agent
reviewed_by: ""
---

Một lũy thừa là một tích lặp lại, với một cận trên nhỏ nhất tại mỗi giới hạn. Các lũy thừa của $\omega$ là quan trọng nhất: các mục tiếp theo viết mỗi số thứ tự thành một tổng các lũy thừa của $\omega$. Mục này định nghĩa các lũy thừa, cho chúng một kiểu thứ tự, và chứng minh các luật của chúng.

## Định nghĩa

::: definition def:oar-exponentiation (Phép lũy thừa số thứ tự)
Với các số thứ tự $\alpha$ và $\beta$, lũy thừa $\alpha^\beta$ được định nghĩa bằng đệ quy trên $\beta$:

1. $\alpha^0 = 1$;
2. $\alpha^{\beta + 1} = \alpha^\beta \cdot \alpha$;
3. với một số thứ tự giới hạn $\lambda$, $\alpha^\lambda = \sup \{\alpha^\beta : \beta < \lambda\}$ nếu $\alpha > 0$, và $0^\lambda = 0$.

Phép toán này là **phép lũy thừa số thứ tự**.
:::

::: lean def:oar-exponentiation
:::

Trường hợp $\alpha = 0$ là đặc biệt trong trường hợp 3. Với cận trên nhỏ nhất, $0^\omega$ sẽ là $\sup \{1, 0, 0, \dots\} = 1$, và định nghĩa đặt nó bằng $0$ thay vào đó, để $0^\beta = 0$ với mỗi $\beta > 0$.

Với số tự nhiên đây là lũy thừa thông thường. Trường hợp 3 cho một bất ngờ đầu tiên:

$$
2^\omega = \sup \{2^n : n < \omega\} = \omega .
$$

Điều tương tự đúng với mỗi số tự nhiên $n \ge 2$: $n^\omega = \omega$. Các lũy thừa của chính $\omega$ thì tăng: $\omega^2 = \omega \cdot \omega$, $\omega^3 = \omega^2 \cdot \omega$, và $\omega^\omega = \sup \{\omega^n : n < \omega\}$. Kiểu của $\mathbb{N} \times \mathbb{N}$ với thứ tự từ điển, mà Chương 3 đặt tên là $\omega^2$, bằng $\omega \cdot \omega$ theo @prop:oar-mul-type. Vậy tên đó cũng là một đẳng thức đúng.

## Lũy thừa như kiểu thứ tự

Kiểu của một lũy thừa là một tập các hàm. Cho $\alpha$ và $\beta$ là các số thứ tự. Một hàm $f : \beta \to \alpha$ có *giá hữu hạn* nếu $f(x) \ne 0$ chỉ với hữu hạn $x \in \beta$. Gọi $F(\beta, \alpha)$ là tập các hàm này. Với $f \ne g$ trong $F(\beta, \alpha)$ tập $\{x : f(x) \ne g(x)\}$ hữu hạn và khác rỗng, nên nó có một phần tử lớn nhất $x$. Đặt

$$
f < g \iff f(x) < g(x) \text{ tại } x \text{ lớn nhất với } f(x) \ne g(x).
$$ {#eq:oar-finite-support}

Đây là một thứ tự tuyến tính ngặt. Hãy so sánh với một số viết bằng các chữ số: chữ số ở hàng cao nhất nơi hai số khác nhau quyết định số nào lớn hơn. Ở đây $\beta$ cho các hàng và $\alpha$ cho các chữ số.

::: proposition prop:oar-finite-support (Lũy thừa như các hàm có giá hữu hạn)
Với các số thứ tự $\alpha$ và $\beta$, tập $F(\beta, \alpha)$ với thứ tự @eq:oar-finite-support là một thứ tự tốt có kiểu $\alpha^\beta$.
:::

::: proof
Một thứ tự tuyến tính đẳng cấu với một số thứ tự là một thứ tự tốt, nên chỉ cần tìm kiểu. Với $\alpha = 0$, tập $F(\beta, 0)$ có một phần tử, hàm rỗng, khi $\beta = 0$, và không có phần tử nào khi $\beta > 0$. Điều này khớp với $0^0 = 1$ và $0^\beta = 0$. Cho $\alpha > 0$. Ta dùng quy nạp trên $\beta$.

1. Tập $F(0, \alpha)$ có một phần tử, và $\alpha^0 = 1$.
2. Một hàm $f \in F(\beta + 1, \alpha)$ là một cặp: giá trị $f(\beta)$ của nó và thu hẹp của nó trên $\beta$. Thứ tự @eq:oar-finite-support so sánh $f(\beta)$ trước rồi đến các thu hẹp. Vậy $F(\beta + 1, \alpha)$ đẳng cấu với $F(\beta, \alpha) \otimes \alpha$, có kiểu $\alpha^\beta \cdot \alpha = \alpha^{\beta + 1}$ theo @prop:oar-mul-type.
3. Cho $\lambda$ là một giới hạn. Với $\gamma < \lambda$, gọi $I_\gamma$ là tập các $f \in F(\lambda, \alpha)$ với $f(x) = 0$ với mỗi $x \ge \gamma$; phép thu hẹp trên $\gamma$ là một đẳng cấu từ $I_\gamma$ lên $F(\gamma, \alpha)$. Tập $I_\gamma$ là một đoạn đầu. Thật vậy, cho $g < f$ với $f \in I_\gamma$, và gọi $x$ là hàng lớn nhất nơi chúng khác nhau. Khi đó $f(x) > g(x) \ge 0$, nên $x < \gamma$, và trên $x$ hàm $g$ bằng $f$, vốn bằng $0$ từ $\gamma$ trở đi. Mỗi $f$ nằm trong một $I_\gamma$ nào đó: giá của nó hữu hạn, nên có một phần tử lớn nhất $m$, và $m + 1 < \lambda$. Theo @lem:oar-union kiểu là $\sup \{\alpha^\gamma : \gamma < \lambda\} = \alpha^\lambda$.
:::

Với $\beta = n$ hữu hạn, một hàm trong $F(n, \omega)$ là một danh sách $(k_0, \dots, k_{n - 1})$ các số tự nhiên, so sánh từ phần tử cuối ngược về. Vậy $\omega^n$ là kiểu của $\mathbb{N}^n$ với thứ tự này. @fig:oar-finite-support vẽ $\omega^3$. Với $\beta = \omega$, tập $F(\omega, \omega)$ chứa các dãy số tự nhiên bằng $0$ từ một chỗ nào đó trở đi, và kiểu của nó là $\omega^\omega$.

::: figure fig:oar-finite-support {fig=f3-oar-finite-support width=0.95}
Số thứ tự $\omega^3$ như các danh sách $(k_0, k_1, k_2)$ các số tự nhiên, so sánh theo $k_2$ trước, rồi $k_1$, rồi $k_0$. Mỗi khối chứa các danh sách có cùng một giá trị của $k_2$; trong một khối, mỗi hàng chứa các danh sách có cùng một giá trị của $k_1$; dọc theo một hàng, $k_0$ tăng dần. Chỉ các giá trị đầu tiên được vẽ.
:::

## Các luật của phép lũy thừa

::: proposition prop:oar-exp-laws (Các luật của phép lũy thừa)
Với mọi số thứ tự $\alpha$, $\beta$ và $\gamma$:

1. $\alpha^1 = \alpha$, $1^\beta = 1$, và $0^\beta = 0$ với $\beta > 0$;
2. $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$;
3. $(\alpha^\beta)^\gamma = \alpha^{\beta \cdot \gamma}$;
4. nếu $\alpha > 1$ và $\beta < \gamma$, thì $\alpha^\beta < \alpha^\gamma$;
5. nếu $\alpha \le \alpha'$, thì $\alpha^\beta \le \alpha'^\beta$;
6. nếu $\alpha > 1$, thì $\beta \le \alpha^\beta$;
7. nếu $\alpha > 0$, thì $\alpha^{\sup S} = \sup \{\alpha^\beta : \beta \in S\}$ với một tập khác rỗng $S$ các số thứ tự.
:::

::: proof
Phần 1 là một phép quy nạp ngắn trên $\beta$. Với phần 4, trường hợp 2 của định nghĩa và phần 4 của @prop:oar-mul-laws cho $\alpha^{\delta + 1} = \alpha^\delta \cdot \alpha > \alpha^\delta \cdot 1 = \alpha^\delta$. Giờ ta chứng minh rằng $\beta < \gamma$ kéo theo $\alpha^\beta < \alpha^\gamma$ bằng quy nạp trên $\gamma$. Nếu $\gamma = \delta + 1$, thì $\beta \le \delta$, và $\alpha^\beta \le \alpha^\delta < \alpha^{\delta + 1}$, theo giả thiết quy nạp khi $\beta < \delta$. Nếu $\gamma$ là một giới hạn, thì $\beta + 1 < \gamma$, và $\alpha^\beta < \alpha^{\beta + 1} \le \alpha^\gamma$.

Phần 7 suy ra từ phần 4 như phần 7 của @prop:oar-add-laws suy ra từ phần 3 của nó; với $\alpha = 1$ cả hai vế là $1$. Phần 6 là một phép quy nạp trên $\beta$: nếu $\beta \le \alpha^\beta$, thì $\beta < \alpha^{\beta + 1}$ theo phần 4, nên $\beta + 1 \le \alpha^{\beta + 1}$; và với một giới hạn $\lambda$, mỗi $\xi < \lambda$ có $\xi \le \alpha^\xi \le \alpha^\lambda$, nên $\lambda \le \alpha^\lambda$. Phần 5 là một phép quy nạp trên $\beta$ dùng các phần 4 và 6 của @prop:oar-mul-laws.

Với phần 2, cố định $\alpha > 0$ và $\beta$, và dùng quy nạp trên $\gamma$. Với $\gamma = 0$ cả hai vế là $\alpha^\beta$. Ở bước kế tiếp,

$$
\alpha^{\beta + \gamma + 1} = \alpha^{\beta + \gamma} \cdot \alpha = \alpha^\beta \cdot \alpha^\gamma \cdot \alpha = \alpha^\beta \cdot \alpha^{\gamma + 1} ,
$$

theo tính kết hợp của phép nhân. Với một giới hạn $\lambda$, số thứ tự $\beta + \lambda$ là cận trên nhỏ nhất của các $\beta + \xi$ với $\xi < \lambda$, theo phần 7 của @prop:oar-add-laws. Khi đó phần 7 của mệnh đề này và phần 8 của @prop:oar-mul-laws cho

$$
\alpha^{\beta + \lambda} = \sup_{\xi < \lambda} \alpha^{\beta + \xi} = \sup_{\xi < \lambda} \alpha^\beta \cdot \alpha^\xi = \alpha^\beta \cdot \sup_{\xi < \lambda} \alpha^\xi = \alpha^\beta \cdot \alpha^\lambda .
$$

Với $\alpha = 0$, cả hai vế của phần 2 bằng $0$ trừ khi $\beta = \gamma = 0$, khi đó cả hai bằng $1$. Phần 3 là một phép quy nạp trên $\gamma$ theo cùng cách đó, với phần 2 ở bước kế tiếp: $(\alpha^\beta)^{\gamma + 1} = \alpha^{\beta \cdot \gamma} \cdot \alpha^\beta = \alpha^{\beta \cdot \gamma + \beta} = \alpha^{\beta \cdot (\gamma + 1)}$.
:::

::: lean prop:oar-exp-laws
:::

Theo các phần 4 và 7, ánh xạ $\beta \mapsto \alpha^\beta$ là một hàm chuẩn tắc với $\alpha > 1$. Một luật của số tự nhiên không còn đúng: $(\alpha \cdot \beta)^\gamma$ không nhất thiết bằng $\alpha^\gamma \cdot \beta^\gamma$. Ta có

$$
(\omega \cdot 2)^2 = \omega \cdot 2 \cdot \omega \cdot 2 = \omega \cdot (2 \cdot \omega) \cdot 2 = \omega \cdot \omega \cdot 2 = \omega^2 \cdot 2 ,
$$

trong khi $\omega^2 \cdot 2^2 = \omega^2 \cdot 4$.

::: check chk:oar-exponentiation
1. Tính $3^\omega$, $3^{\omega + 1}$ và $\omega^{1 + \omega}$.
2. Hàm nào trong $F(3, \omega)$ đại diện cho số thứ tự $\omega^2 \cdot 4 + \omega \cdot 7 + 1$?
3. $(\omega^\omega)^\omega$ bằng $\omega^{\omega^2}$ hay bằng $\omega^{\omega^\omega}$?
:::
