---
title: Đổi cơ số
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/03-logl-change-base.md
source_hash: "f4887ae5"
translator: agent
reviewed_by: ""
---

Một máy tính khoa học có hai phím lôgarit: $\log$ cho cơ số 10 và $\ln$ cho cơ số $e$. Làm sao tính $\log_2 10$ hay $\log_3 50$ bằng nó? Ta đổi cơ số.

## Công thức

Giả sử $y = \log_2 10$. Khi đó $2^y = 10$. Lấy lôgarit thập phân của cả hai vế, và dùng quy tắc lũy thừa ở vế trái: $y \log 2 = \log 10 = 1$. Vậy $y = \frac{1}{\log 2} \approx 3.3219$. Các bước như vậy dùng được cho mọi cặp cơ số. Phép **đổi cơ số** viết một lôgarit theo cơ số này bằng các lôgarit theo cơ số khác.

::: theorem thm:logl-change (Công thức đổi cơ số)
Cho $a$ và $b$ là các số dương, cả hai đều khác 1, và cho $x > 0$. Khi đó
$$ \log_b x = \frac{\log_a x}{\log_a b}. $$
:::

::: proof
Đặt $y = \log_b x$, nên $b^y = x$. Cả hai vế đều dương, nên ta có thể lấy lôgarit cơ số $a$ của chúng. Hai số bằng nhau có lôgarit bằng nhau, và quy tắc lũy thừa (@thm:logl-power) cho
$$ y \log_a b = \log_a x. $$
Vì $b \ne 1$, $\log_a b \ne 0$: số duy nhất có lôgarit bằng 0 là 1. Vậy ta có thể chia cho $\log_a b$, và $y = \dfrac{\log_a x}{\log_a b}$.
:::

Với $a = 10$ hoặc $a = e$, công thức cho mọi lôgarit từ các phím của máy tính bỏ túi:
$$ \log_b x = \frac{\log x}{\log b} = \frac{\ln x}{\ln b}. $$

::: example ex:logl-calculator (Lôgarit bằng máy tính bỏ túi)
Tính $\log_3 50$ và $\log_{1.05} 2$ đến ba chữ số thập phân.

$\log_3 50 = \frac{\ln 50}{\ln 3} \approx \frac{3.9120}{1.0986} \approx 3.561$. Kiểm tra: $3^{3.561} \approx 50.0$. Tiếp theo, $\log_{1.05} 2 = \frac{\log 2}{\log 1.05} \approx \frac{0.30103}{0.021189} \approx 14.207$. Vậy một khoản tiền tăng 5 % một năm sẽ tăng gấp đôi trong hơn 14 năm một chút. Chương 10 quay lại câu hỏi này.
:::

## Hai cơ số đổi chỗ cho nhau

Lấy $x = a$ trong công thức đổi cơ số. Vì $\log_a a = 1$, ta được một quy tắc ngắn.

::: proposition prop:logl-swap (Đổi chỗ cơ số và số)
Cho $a$ và $b$ là các số dương, cả hai đều khác 1. Khi đó
$$ \log_b a = \frac{1}{\log_a b}, \qquad \text{nên} \qquad \log_a b \cdot \log_b a = 1. $$
:::

::: proof
Theo @thm:logl-change với $x = a$, $\log_b a = \frac{\log_a a}{\log_a b} = \frac{1}{\log_a b}$. Nhân cả hai vế với $\log_a b$ để được dạng thứ hai.
:::

Chẳng hạn, $\log_8 2 = \frac{1}{\log_2 8} = \frac13$. Điều này khớp với $8^{1/3} = 2$.

::: example ex:logl-four-nine (Hai lôgarit trông khác nhau)
Chứng tỏ rằng $\log_4 9 = \log_2 3$.

Đổi sang cơ số 2: $\log_4 9 = \frac{\log_2 9}{\log_2 4} = \frac{2 \log_2 3}{2} = \log_2 3$. Ở đây $\log_2 9 = \log_2 3^2 = 2\log_2 3$ theo quy tắc lũy thừa.
:::

## Mọi đồ thị lôgarit là một đồ thị

Cố định cơ số $a$. Với mọi cơ số $b$ khác, công thức đổi cơ số cho
$$ \log_b x = c \cdot \log_a x, \qquad \text{với hằng số } c = \frac{1}{\log_a b}. $$
Vậy đồ thị của $y = \log_b x$ là đồ thị của $y = \log_a x$ giãn theo phương thẳng đứng với hệ số $c$. Nếu $b$ nằm giữa 0 và 1, thì $\log_a b < 0$ khi $a > 1$, và hệ số $c$ âm: phép giãn đi kèm với phép đối xứng qua trục $x$. @fig:logl-bases cho thấy bốn cơ số.

::: figure fig:logl-bases {fig=s18-logl-bases width=0.75}
Đồ thị của $y = \log_2 x$, $y = \ln x$, $y = \log x$ và $y = \log_{1/2} x$. Tất cả đều đi qua $(1, 0)$. Mỗi đồ thị là đồ thị của $y = \log x$ giãn theo phương thẳng đứng: với các hệ số $3.32$, $2.30$, 1 và $-3.32$.
:::

@fig:logl-ratio cho thấy tỉ số không đổi. Vì lý do này, một nhà khoa học làm việc với một cơ số luôn có thể chuyển sang cơ số khác bằng một phép nhân. Các nhà khoa học máy tính hay dùng cơ số 2, các kỹ sư dùng cơ số 10, và các nhà toán học dùng cơ số $e$.

::: figure fig:logl-ratio {fig=s18-logl-ratio width=0.85}
Tỉ số $\frac{\log_2 x}{\log x}$ tại các điểm $x = 0.25, 0.5, 2, 4, 8$ và 16. Các độ cao thay đổi, nhưng tỉ số luôn bằng $\frac{1}{\log 2} \approx 3.32$. Tại $x = 1$ cả hai độ cao đều bằng 0.
:::

::: proposition prop:logl-flip (Cơ số và nghịch đảo của nó)
Cho $b > 0$ với $b \ne 1$, và cho $x > 0$. Khi đó $\log_{1/b} x = -\log_b x$.
:::

::: proof
Theo công thức đổi sang cơ số $b$ và @prop:logl-reciprocal,
$$ \log_{1/b} x = \frac{\log_b x}{\log_b \frac{1}{b}} = \frac{\log_b x}{-1} = -\log_b x. $$
:::

Vậy đồ thị của $y = \log_{1/2} x$ là ảnh đối xứng của đồ thị của $y = \log_2 x$ qua trục $x$, như @fig:logl-bases cho thấy.

::: check chk:logl-change-base
1. Tính $\log_7 100$ đến ba chữ số thập phân bằng máy tính bỏ túi, và kiểm tra đáp số bằng phím $x^y$.
2. Tính $\log_{27} 3$ và $\log_9 27$ mà không dùng máy tính.
3. Chứng tỏ rằng $\log_{25} x = \frac12 \log_5 x$ với mọi $x > 0$.
4. Rút gọn $\log_2 5 \cdot \log_5 8$.
:::
