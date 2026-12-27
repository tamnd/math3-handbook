---
title: Đổi biến
source: content/N1-calculus/11-fundamental-theorem-calculus/05-ftc-substitution.md
source_hash: "caaa8b78"
translator: agent
reviewed_by: ""
---

Quy tắc dây chuyền cho quy tắc tính toán thứ hai. Ở trường phổ thông, đó là quy tắc "đặt $u = g(x)$ và $du = g'(x) \, dx$". Sau đây là định lý đứng sau quy tắc đó.

::: theorem thm:substitution (Đổi biến)
Cho $g$ khả vi trên $[a, b]$ với đạo hàm $g'$ liên tục. Cho $f$ liên tục trên một khoảng $J$ chứa $g([a, b])$. Khi đó
$$ \int_a^b f\big( g(x) \big) \, g'(x) \, dx = \int_{g(a)}^{g(b)} f(u) \, du . $$ {#eq:ftc-substitution}
:::

::: proof
Hàm $g$ liên tục trên $[a, b]$, nên theo định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value) và định lý giá trị trung gian (@thm:intermediate-value), ảnh $g([a, b])$ của nó là một khoảng đóng $[p, q]$ nằm trong $J$. Nếu $p = q$ thì $g$ là hằng, $g' = 0$, và cả hai vế của @eq:ftc-substitution bằng 0. Giả sử $p < q$.

Ta mở rộng $f$ và $g$ lên $\mathbb{R}$, để quy tắc dây chuyền của @thm:chain-rule, vốn được phát biểu trên các khoảng mở, áp dụng được. Đặt $\tilde f(u) = f(p)$ với $u < p$, $\tilde f(u) = f(u)$ với $p \le u \le q$, và $\tilde f(u) = f(q)$ với $u > q$. Hàm này liên tục trên $\mathbb{R}$. Đặt $\tilde g(x) = g(a) + g'(a)(x - a)$ với $x < a$, $\tilde g(x) = g(x)$ trên $[a, b]$, và $\tilde g(x) = g(b) + g'(b)(x - b)$ với $x > b$. Các đạo hàm một phía tại $a$ và $b$ khớp nhau ở hai bên, nên $\tilde g$ khả vi trên $\mathbb{R}$.

Đặt $F(u) = \int_{p}^{u} \tilde f$ với $u \in \mathbb{R}$, theo quy ước về hướng @eq:ri-additivity-any-order. Theo @cor:ftc-continuous trên mỗi khoảng $[-r, r]$, $F$ khả vi trên $\mathbb{R}$ và $F' = \tilde f$. Quy tắc dây chuyền cho, với mỗi $x$ thuộc $[a, b]$,
$$ (F \circ \tilde g)'(x) = \tilde f\big( \tilde g(x) \big) \, \tilde g'(x) = f\big( g(x) \big) \, g'(x) , $$
với đạo hàm một phía tại $a$ và $b$. Vế phải liên tục trên $[a, b]$, nên nó khả tích. Dạng thứ hai (@thm:ftc-second) cho
$$ \int_a^b f\big( g(x) \big) \, g'(x) \, dx = F\big( g(b) \big) - F\big( g(a) \big) = \int_{g(a)}^{g(b)} f(u) \, du , $$
trong đó bước cuối là tính cộng tính ở dạng @eq:ri-additivity-any-order.
:::

::: lean thm:substitution
:::

Định lý không cần $g$ tăng, thậm chí không cần $g$ đơn ánh. Nếu $g$ đi lên rồi quay lại, thì trên phần mà $g$ phủ hai lần, tích phân ở vế phải được lấy hai lần với dấu ngược nhau, và các phần đóng góp này triệt tiêu nhau. Cũng được phép có $g(b) < g(a)$, theo quy ước về hướng.

## Hình ảnh

@fig:ftc-substitution-stretch minh họa quy tắc cho một hàm $g$ tăng. Ánh xạ $u = g(x)$ kéo giãn khoảng $[a, b]$ lên $[g(a), g(b)]$. Một đoạn con ngắn có độ rộng $\Delta x$ gần $x$ được chuyển thành một đoạn con có độ rộng xấp xỉ $g'(x) \Delta x$ gần $g(x)$. Vì vậy một hình chữ nhật có chiều cao $f(g(x))$ trên đoạn con ảnh có diện tích xấp xỉ bằng diện tích một hình chữ nhật có chiều cao $f(g(x)) g'(x)$ trên đoạn con ban đầu. Thừa số $g'(x)$ bù lại sự kéo giãn.

::: figure fig:ftc-substitution-stretch {fig=n1-substitution-stretch width=1}
Phép đổi biến $u = g(x) = x^2/2$ trên $[0, 2]$, với $f(u) = 1 + 0.6u - 0.2u^2$. (a) Miền dưới đồ thị $f(g(x)) \, g'(x)$ trên $[0, 2]$. (b) Miền dưới đồ thị $f$ trên $[g(0), g(2)] = [0, 2]$. Các vạch $x_k = k/4$ cách đều nhau trong (a), và ảnh $u_k = x_k^2/2$ của chúng trong (b) dồn lại gần 0 và giãn ra gần 2. Cả hai miền có diện tích $8/3$.
:::

## Dùng quy tắc từ trái sang phải

Trong cách dùng thứ nhất, bạn nhận ra vế trái của @eq:ftc-substitution: một hàm của $g(x)$ nhân với đạo hàm $g'(x)$.

::: example ex:ftc-substitution-forward (Nhận ra $g$ và đạo hàm của nó)
1. Trong $\int_0^1 x (1 + x^2)^3 \, dx$, lấy $g(x) = 1 + x^2$, với $g'(x) = 2x$, và $f(u) = u^3/2$. Khi đó
$$ \int_0^1 x (1 + x^2)^3 \, dx = \int_1^2 \frac{u^3}{2} \, du = \Big[ \frac{u^4}{8} \Big]_1^2 = \frac{16 - 1}{8} = \frac{15}{8} . $$
2. Trong $\int_0^2 x \sqrt{1 + x^2} \, dx$, cùng hàm $g$ đó và $f(u) = \sqrt{u}/2$ cho
$$ \int_1^5 \frac{\sqrt{u}}{2} \, du = \Big[ \frac{u^{3/2}}{3} \Big]_1^5 = \frac{5 \sqrt5 - 1}{3} \approx 3.393 . $$
:::

Ký hiệu phổ thông $du = g'(x) \, dx$ là một cách để nhớ thừa số $g'(x)$. Đừng quên đổi cận: $x = a$ trở thành $u = g(a)$.

::: corollary cor:ftc-linear-substitution (Đổi biến tuyến tính)
Cho $f$ liên tục trên một khoảng chứa các điểm $c a + d$ và $c b + d$ cùng mọi điểm nằm giữa chúng, và cho $c \ne 0$. Khi đó
$$ \int_a^b f(c x + d) \, dx = \frac1c \int_{ca + d}^{cb + d} f(u) \, du . $$
Nói riêng, $\int_a^b f(x + d) \, dx = \int_{a + d}^{b + d} f(u) \, du$ (một phép tịnh tiến) và $\int_a^b f(c x) \, dx = \frac1c \int_{ca}^{cb} f(u) \, du$ (một phép co giãn).
:::

::: proof
Áp dụng @thm:substitution cho $g(x) = c x + d$, có $g'(x) = c$, và cho hàm $f/c$.
:::

::: lean cor:ftc-linear-substitution
:::

## Dùng quy tắc từ phải sang trái

Trong cách dùng thứ hai, bạn bắt đầu với $\int_\alpha^\beta f(u) \, du$ và đặt $u = g(x)$ với một hàm $g$ do bạn chọn. Bạn cần $a$ và $b$ sao cho $g(a) = \alpha$ và $g(b) = \beta$, và khi đó @eq:ftc-substitution đọc từ phải sang trái cho $\int_a^b f(g(x)) g'(x) \, dx$.

::: example ex:ftc-substitution-backward (Một phép đổi biến khử căn)
Để tính $\int_0^3 \frac{u}{\sqrt{1 + u}} \, du$, đặt $u = g(x) = x^2 - 1$ trên $[1, 2]$. Khi đó $g(1) = 0$, $g(2) = 3$, $g'(x) = 2x$ và $\sqrt{1 + g(x)} = x$ với $x \ge 1$. Vậy
$$ \int_0^3 \frac{u}{\sqrt{1 + u}} \, du = \int_1^2 \frac{x^2 - 1}{x} \, 2x \, dx = \int_1^2 (2x^2 - 2) \, dx = \Big[ \frac{2x^3}{3} - 2x \Big]_1^2 = \frac{8}{3} . $$
:::

::: pitfall pit:ftc-substitution-domain
Phép đổi biến phải khả vi trên toàn bộ khoảng $[a, b]$. Tích phân $\int_{-1}^1 \frac{dx}{1 + x^2}$ dương, vì hàm dưới dấu tích phân dương. Đặt $x = 1/u$, khi đó về hình thức $dx = -du/u^2$ và $\frac{1}{1 + x^2} = \frac{u^2}{u^2 + 1}$. Cận mới là $u = -1$ và $u = 1$, và phép tính cho
$$ \int_{-1}^{1} \frac{u^2}{1 + u^2} \cdot \Big( -\frac{1}{u^2} \Big) \, du = -\int_{-1}^1 \frac{du}{1 + u^2} , $$
nên tích phân sẽ bằng số đối của chính nó, và sẽ bằng 0. Chỗ sai: $x = 1/u$ không xác định tại $u = 0$, nên không có hàm $g$ khả vi nào trên $[-1, 1]$ biến khoảng này lên $[-1, 1]$ theo cách đó.
:::

::: check chk:ftc-substitution
1. Tính $\int_0^1 x^2 (1 + x^3)^4 \, dx$ với $u = 1 + x^3$.
2. Dùng @cor:ftc-linear-substitution để tính $\int_0^1 (2x + 1)^5 \, dx$.
3. Cho $f$ liên tục trên $[-c, c]$ và lẻ, nghĩa là $f(-x) = -f(x)$. Dùng phép đổi biến $u = -x$ để chứng minh rằng $\int_{-c}^{c} f = 0$.
:::
