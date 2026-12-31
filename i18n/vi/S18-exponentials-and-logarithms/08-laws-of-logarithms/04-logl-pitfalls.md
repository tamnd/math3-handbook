---
title: Những lỗi hay gặp, và cách tránh chúng
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/04-logl-pitfalls.md
source_hash: "093d8b5f"
translator: agent
reviewed_by: ""
---

Các quy tắc lôgarit ngắn gọn, và chúng trông giống các quy tắc của những phép toán khác. Vì thế rất dễ bịa ra những quy tắc sai. Mỗi quy tắc sai dưới đây có một phản ví dụ, và phần lớn các phản ví dụ dùng lôgarit thập phân, vì các giá trị của nó tại 1, 10 và 100 là 0, 1 và 2.

## Lôgarit của một tổng

::: pitfall pit:logl-sum
“$\log(a + b) = \log a + \log b$.” Điều này sai. Với $a = b = 10$, vế trái là $\log 20 \approx 1.301$, và vế phải là $1 + 1 = 2$. Quy tắc tích nói về $\log(ab)$, không phải về $\log(a + b)$.
:::

Lôgarit biến tích thành tổng. Nó hoàn toàn không có quy tắc nào cho tổng. Số $\log(a + b)$ không phải là một biểu thức đơn giản theo $\log a$ và $\log b$. Nhưng đôi khi một tổng có thể trở thành một tích: $\log(a + b) = \log a + \log\left(1 + \frac{b}{a}\right)$, vì $a + b = a\left(1 + \frac{b}{a}\right)$.

Quy tắc sai và quy tắc đúng chỉ cho cùng một số khi $a + b = ab$. @fig:logl-sum so sánh $\log(x + 2)$ với $\log x + \log 2 = \log(2x)$. Hai đồ thị cắt nhau tại một điểm, $x = 2$, nơi $2 + 2 = 2 \cdot 2$.

::: figure fig:logl-sum {fig=s18-logl-sum width=0.75}
Đồ thị của $y = \log(x + 2)$ và $y = \log x + \log 2$. Chúng chỉ cắt nhau tại $x = 2$. Ở bên trái điểm này quy tắc sai cho một giá trị quá nhỏ, và ở bên phải cho một giá trị quá lớn.
:::

Một lỗi liên quan là viết $\log(ab) = \log a \cdot \log b$. Với $a = b = 10$ vế trái là 2 và vế phải là 1. Lôgarit của một tích là tổng của các lôgarit. Nó chỉ bằng tích của chúng một cách tình cờ, như với $a = b = 100$.

## Bình phương của một lôgarit

Các biểu thức $(\log x)^2$ và $\log(x^2)$ khác nhau. Biểu thức thứ nhất bình phương lôgarit. Biểu thức thứ hai lấy lôgarit của một bình phương, và quy tắc lũy thừa cho $\log(x^2) = 2 \log x$ với $x > 0$. Nhiều sách viết $\log^2 x$ thay cho $(\log x)^2$. Ta không dùng cách viết này, vì nó dễ bị đọc sai.

::: pitfall pit:logl-square
“$(\log x)^2 = 2 \log x$.” Nói chung điều này sai. Với $x = 1000$, $(\log x)^2 = 9$ và $2 \log x = 6$.
:::

Hai biểu thức bằng nhau khi $t = \log x$ thỏa mãn $t^2 = 2t$, tức là khi $t = 0$ hoặc $t = 2$. Điều này có nghĩa là $x = 1$ hoặc $x = 100$. Giữa hai số này, $(\log x)^2 < 2\log x$. Ngoài khoảng đó, $(\log x)^2 > 2\log x$. @fig:logl-square cho thấy hai đồ thị.

::: figure fig:logl-square {fig=s18-logl-square width=0.85}
Đồ thị của $y = (\log x)^2$ và $y = \log(x^2) = 2 \log x$, gần $x = 1$ (bên trái) và đến $x = 400$ (bên phải). Chúng cắt nhau tại $x = 1$ và tại $x = 100$. Bình phương của một lôgarit không bao giờ âm, nhưng $2\log x < 0$ khi $x < 1$.
:::

## Thương của hai lôgarit

::: pitfall pit:logl-quotient
“$\frac{\log a}{\log b} = \log \frac{a}{b}$” và “$\frac{\log a}{\log b} = \log a - \log b$.” Cả hai đều sai. Với $a = 100$ và $b = 10$, $\frac{\log a}{\log b} = \frac21 = 2$, nhưng $\log \frac{a}{b} = \log 10 = 1$.
:::

Thương $\frac{\log a}{\log b}$ có một ý nghĩa, nhưng là một ý nghĩa khác: theo công thức đổi cơ số, nó bằng $\log_b a$. Vậy $\frac{\log 100}{\log 10} = \log_{10} 100 = 2$, và $\frac{\log 8}{\log 2} = \log_2 8 = 3$. Cũng vậy, quy tắc lũy thừa không thể giản ước một lôgarit trong một thương: $\frac{\log 8}{\log 2}$ bằng 3, không phải 4.

| Biểu thức | Bằng | Lý do |
|:--|:--|:--|
| $\log(ab)$ | $\log a + \log b$ | quy tắc tích |
| $\log \frac{a}{b}$ | $\log a - \log b$ | quy tắc thương |
| $\log a^r$ | $r \log a$ | quy tắc lũy thừa |
| $\frac{\log a}{\log b}$ | $\log_b a$ | đổi cơ số |
| $\log(a + b)$, $(\log a)^2$ | không có dạng đơn giản | không có |

## Dấu và tập xác định

Các quy tắc đúng với các số dương. Nếu quên điều kiện này, ta có thể đưa ra những phát biểu sai. Biểu thức $\log(x^2)$ xác định với mọi $x \ne 0$, nhưng $2 \log x$ chỉ xác định khi $x > 0$.

::: proposition prop:logl-abs (Lôgarit của một bình phương)
Với mọi số thực $x \ne 0$ và mọi cơ số $b$, $\log_b(x^2) = 2 \log_b |x|$.
:::

::: proof
Vì $x^2 = |x|^2$ và $|x| > 0$, quy tắc lũy thừa cho $\log_b(x^2) = \log_b |x|^2 = 2 \log_b |x|$.
:::

@fig:logl-abs cho thấy sự khác biệt. Đồ thị của $y = \log(x^2)$ có hai nhánh, mỗi nhánh ở một phía của trục $y$, và phép đối xứng qua trục $y$ biến nó thành chính nó. Đồ thị của $y = 2 \log x$ chỉ là nhánh bên phải.

::: figure fig:logl-abs {fig=s18-logl-abs width=0.75}
Đồ thị của $y = \log(x^2)$ có hai nhánh, với $x < 0$ và với $x > 0$. Đồ thị của $y = 2\log x$ (nét đậm) chỉ là nhánh bên phải. Hai hàm số bằng nhau khi $x > 0$ và không bằng nhau ở bất kỳ đâu khác.
:::

Cũng cần cẩn thận như vậy khi ta gộp các lôgarit. Với $x > 3$, $\log x + \log(x - 3) = \log\left(x(x - 3)\right)$. Vế phải còn xác định khi $x < 0$, còn vế trái thì không. Vậy phương trình $\log x + \log(x - 3) = 1$ và phương trình $\log\left(x(x-3)\right) = 1$ không có cùng các nghiệm. Phương trình thứ hai cho $x^2 - 3x - 10 = 0$, nên $x = 5$ hoặc $x = -2$. Chỉ $x = 5$ là nghiệm của phương trình thứ nhất. Chương 9 giải những phương trình như vậy, và luôn kiểm tra tập xác định ở cuối.

::: check chk:logl-pitfalls
1. $\log 2 + \log 3 = \log 5$ có đúng không? Hãy cho vế phải đúng.
2. Tính $(\log 0.01)^2$ và $\log(0.01^2)$.
3. Tính $\frac{\log 81}{\log 3}$ và $\log \frac{81}{3}$ đến ba chữ số thập phân. Số nào là số tự nhiên, và vì sao?
4. Với những $x$ nào thì $\log(x^2) = 2 \log x$ đúng?
:::
