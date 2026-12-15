---
title: Tích phân từng phần
source: content/N1-calculus/11-fundamental-theorem-calculus/04-ftc-parts.md
source_hash: "706ec07a"
translator: agent
reviewed_by: ""
---

Qua dạng thứ hai, mỗi quy tắc tính đạo hàm cho một quy tắc tính tích phân. Quy tắc tích cho tích phân từng phần.

::: theorem thm:integration-by-parts (Tích phân từng phần)
Cho $f$ và $g$ khả vi trên $[a, b]$, với $f'$ và $g'$ khả tích trên $[a, b]$. Khi đó
$$ \int_a^b f(x) \, g'(x) \, dx = \big[ f g \big]_a^b - \int_a^b f'(x) \, g(x) \, dx . $$ {#eq:ftc-parts}
:::

::: proof
Quy tắc tích (@thm:derivative-rules) cho $(fg)' = f'g + fg'$ tại mỗi điểm của $[a, b]$, và tại các đầu mút, cùng chứng minh đó đúng cho đạo hàm một phía. Các hàm $f$ và $g$ liên tục (@thm:differentiable-continuous), nên chúng khả tích. Tích của các hàm khả tích là khả tích (@exr:ri-product), nên $f'g$ và $fg'$ khả tích, và theo tính tuyến tính, tổng $(fg)'$ của chúng khả tích. Dạng thứ hai (@thm:ftc-second) áp dụng cho $fg$ cho
$$ \int_a^b f'g + \int_a^b fg' = [fg]_a^b , $$
đó chính là @eq:ftc-parts. Nếu $f'$ và $g'$ liên tục, các tích liên tục và bạn không cần @exr:ri-product.
:::

::: lean thm:integration-by-parts
:::

## Hình ảnh

@fig:ftc-parts-area minh họa quy tắc cho các hàm tăng. Đặt $u = f(x)$ và $v = g(x)$. Khi $x$ chạy từ $a$ đến $b$, điểm $(u, v)$ chạy dọc một đường cong từ $(u(a), v(a))$ đến $(u(b), v(b))$. Tích phân $\int v \, du$ là diện tích dưới đường cong, và $\int u \, dv$ là diện tích bên trái nó. Hai miền này cùng hình chữ nhật nhỏ ở góc lấp đầy hình chữ nhật lớn:
$$ \int v \, du + \int u \, dv = u(b) v(b) - u(a) v(a) . $$
Theo ký hiệu của @eq:ftc-parts, $\int v \, du = \int_a^b g f'$ và $\int u \, dv = \int_a^b f g'$.

::: figure fig:ftc-parts-area {fig=n1-parts-area width=0.7}
Đường cong $v = 0.4 + 0.5u^2$ với $u$ từ $0.6$ đến $2$. Diện tích dưới đường cong là $\int v \, du = 1393/750 \approx 1.8573$, và diện tích bên trái nó là $\int u \, dv = 1946/750 \approx 2.5947$. Tổng của chúng là $4.452 = 2 \cdot 2.4 - 0.6 \cdot 0.58$, tức hình chữ nhật lớn trừ hình chữ nhật nhỏ.
:::

## Cách dùng

Quy tắc chuyển một đạo hàm từ thừa số này sang thừa số kia. Nó có ích khi $f'$ đơn giản hơn $f$, và khi bạn biết một nguyên hàm $g$ của thừa số còn lại. Trong quy tắc, bạn chọn thừa số $g'$ và tìm $g$ bằng một nguyên hàm.

::: example ex:ftc-parts-polynomial (Tích của các đa thức)
Để tính $\int_0^1 x (1 - x)^4 \, dx$, lấy $f(x) = x$ và $g'(x) = (1 - x)^4$, với $g(x) = -(1 - x)^5/5$. Kiểm tra bằng quy tắc dây chuyền: $g'(x) = -\tfrac15 \cdot 5 (1 - x)^4 \cdot (-1) = (1 - x)^4$. Khi đó
$$ \int_0^1 x (1 - x)^4 \, dx = \Big[ -\frac{x (1 - x)^5}{5} \Big]_0^1 + \frac15 \int_0^1 (1 - x)^5 \, dx = 0 + \frac15 \cdot \Big[ -\frac{(1 - x)^6}{6} \Big]_0^1 = \frac{1}{30} . $$
Bạn cũng có thể khai triển $(1 - x)^4$ rồi lấy tích phân năm lũy thừa, nhưng quy tắc ngắn hơn, và với $(1 - x)^{40}$ thì ngắn hơn nhiều.
:::

::: example ex:ftc-parts-recursion (Một hệ thức truy hồi)
Đặt $I_n = \int_0^1 (1 - x^2)^n \, dx$ với $n \ge 0$. Khi đó $I_0 = 1$. Với $n \ge 1$, lấy $f(x) = (1 - x^2)^n$ và $g'(x) = 1$, $g(x) = x$. Khi đó $f'(x) = -2n x (1 - x^2)^{n-1}$, và số hạng biên là $[x (1 - x^2)^n]_0^1 = 0$. Vậy
$$ I_n = 2n \int_0^1 x^2 (1 - x^2)^{n-1} \, dx = 2n \int_0^1 \big( 1 - (1 - x^2) \big) (1 - x^2)^{n-1} \, dx = 2n (I_{n-1} - I_n) . $$
Do đó $(2n + 1) I_n = 2n \, I_{n-1}$, và
$$ I_1 = \tfrac23 , \qquad I_2 = \tfrac45 \cdot \tfrac23 = \tfrac{8}{15} , \qquad I_3 = \tfrac67 \cdot \tfrac{8}{15} = \tfrac{16}{35} . $$
@exr:ftc-wallis-integrals tìm công thức tổng quát, và Chương 12 dùng cùng hệ thức truy hồi này cho tích Wallis.
:::

Ví dụ thứ hai cho thấy một kiểu lập luận hay gặp. Quy tắc trả lại chính tích phân ban đầu, và bạn giải phương trình để tìm nó. Chương 12 dùng kiểu lập luận này cho tích phân của $\exp(x) \sin(x)$.

::: example ex:ftc-parts-sine (Một tích có hàm sin)
Với các hàm $\sin$ và $\cos$ của Chương 16, trong đó $\sin' = \cos$ và $\cos' = -\sin$, lấy $f(x) = x$ và $g'(x) = \sin x$, $g(x) = -\cos x$. Khi đó
$$ \int_0^\pi x \sin x \, dx = \big[ -x \cos x \big]_0^\pi + \int_0^\pi \cos x \, dx = \pi + [\sin x]_0^\pi = \pi . $$
:::

::: pitfall pit:ftc-parts-wrong-choice
Quy tắc không quyết định thừa số nào là $f$ và thừa số nào là $g'$. Trong @ex:ftc-parts-polynomial, cách chọn ngược lại, $f(x) = (1 - x)^4$ và $g'(x) = x$, cho tích phân của $x^2 (1 - x)^3$ ở vế phải, khó hơn tích phân ở vế trái. Nếu tích phân mới khó hơn, hãy quay lại và đổi vai trò hai thừa số.
:::

::: check chk:ftc-parts
1. Tính $\int_0^1 x (1 - x)^3 \, dx$ bằng tích phân từng phần.
2. Dùng hệ thức truy hồi của @ex:ftc-parts-recursion để tìm $I_4$.
3. Cho $f$ và $g$ như trong @thm:integration-by-parts, với $f(a) = f(b) = 0$. Chứng minh rằng $\int_a^b f g' = -\int_a^b f' g$.
:::
