---
title: Hàm lôgarit
source: content/N1-calculus/16-elementary-functions/02-elem-log.md
source_hash: "89053bf7"
translator: agent
reviewed_by: ""
---

Phương trình $e^x = 2$ có nghiệm: $\exp$ liên tục, $\exp 0 = 1 < 2 < e = \exp 1$, và @thm:intermediate-value cho một $x \in (0, 1)$. Vì $\exp$ tăng ngặt, chỉ có một nghiệm như vậy. Giá trị của nó là $x = 0.693147\dots$, và ta gọi nó là $\ln 2$. Mục này biến nghiệm của $e^x = y$ thành một hàm của $y$.

::: definition def:log (Lôgarit tự nhiên)
Hàm **lôgarit tự nhiên** $\ln : (0, \infty) \to \mathbb{R}$ là hàm ngược của $\exp$: với $y > 0$, $\ln y$ là số thực $x$ duy nhất sao cho $\exp x = y$. Vậy
$$ \exp(\ln y) = y \quad\text{với } y > 0, \qquad \ln(\exp x) = x \quad\text{với mọi số thực } x . $$ {#eq:elem-log-inverse}
:::

::: lean def:log
:::

Định nghĩa này hợp lệ. $\exp$ tăng ngặt (@prop:elem-exp-positive), nên nó là đơn ánh, và ảnh của nó là $(0, \infty)$ (@prop:elem-exp-image). Vậy mỗi $y > 0$ bằng $\exp x$ với đúng một $x$. Theo @thm:continuous-inverse, $\ln$ liên tục và tăng ngặt trên $(0, \infty)$. Đồ thị của nó đối xứng với đồ thị của $\exp$ qua đường thẳng $y = x$, như @fig:elem-exp-log cho thấy. Vì $\exp 0 = 1$ và $\exp 1 = e$, ta có $\ln 1 = 0$ và $\ln e = 1$.

Nhiều sách viết $\log$ thay cho $\ln$. Trong sách này, $\ln$ là lôgarit tự nhiên, còn lôgarit theo một cơ số khác thì ghi rõ cơ số, như $\log_{10}$.

## Các quy tắc

Các quy tắc của lôgarit là các quy tắc của $\exp$, đọc theo chiều ngược lại.

::: proposition prop:log-rules (Các quy tắc tính lôgarit)
Với $x, y > 0$ và mọi số nguyên $n$:

1. $\ln(xy) = \ln x + \ln y$;
2. $\ln(1/x) = -\ln x$ và $\ln(x/y) = \ln x - \ln y$;
3. $\ln(x^n) = n \ln x$;
4. $\ln x \le x - 1$, dấu bằng chỉ xảy ra tại $x = 1$.
:::

::: proof
1. Đặt $a = \ln x$ và $b = \ln y$. Theo @thm:exp-add, $\exp(a + b) = \exp a \exp b = xy$. Vậy $a + b$ là số có hàm mũ bằng $xy$, tức là $\ln(xy)$.
2. Theo phần 1, $\ln x + \ln(1/x) = \ln 1 = 0$. Khi đó $\ln(x/y) = \ln x + \ln(1/y) = \ln x - \ln y$.
3. Theo phần 4 của @prop:elem-exp-positive, $\exp(n \ln x) = (\exp \ln x)^n = x^n$.
4. Thay $t = \ln x$ vào $\exp t \ge 1 + t$: $x \ge 1 + \ln x$. Đẳng thức $\exp t = 1 + t$ chỉ xảy ra khi $t = 0$: với $t > 0$, số hạng $t^2/2$ làm $\exp t$ lớn hơn, và với $t < 0$, chứng minh của @prop:elem-exp-positive cho một phần dư dương.
:::

::: lean prop:log-rules
:::

Phần 1 là lý do người ta phát minh ra lôgarit: một bảng lôgarit biến một tích thành một tổng. Chẳng hạn $\ln 6 = \ln 2 + \ln 3 = 0.693147 + 1.098612 = 1.791759$.

## Đạo hàm

::: theorem thm:elem-log-derivative (Đạo hàm của ln)
$\ln$ khả vi trên $(0, \infty)$, và
$$ \ln' x = \frac{1}{x} . $$ {#eq:elem-log-derivative}
:::

::: proof
$\exp$ khả vi và tăng ngặt, với $\exp' = \exp > 0$ tại mọi điểm. Theo @thm:inverse-derivative, hàm ngược $\ln$ khả vi tại mỗi $y = \exp x$, và
$$ \ln' y = \frac{1}{\exp'(x)} = \frac{1}{\exp x} = \frac{1}{y} . $$
:::

::: lean thm:elem-log-derivative
:::

Cùng với quy tắc dây chuyền (@thm:chain-rule), với một hàm khả vi $f$ có $f > 0$, ta có
$$ (\ln f)' = \frac{f'}{f} . $$ {#eq:elem-log-diff}
Chẳng hạn $(\ln(1 + x^2))' = 2x/(1 + x^2)$. Thương $f'/f$ là tốc độ biến thiên *tương đối* của $f$. Với $f = \exp$, nó bằng 1 tại mọi điểm: hàm mũ tăng thêm cùng một tỉ lệ của chính nó trên mỗi đơn vị của $x$.

## Lôgarit là một diện tích

Chương 11 đã gặp hàm $L(x) = \int_1^x dt/t$ với $x > 0$, và thấy rằng nó có các quy tắc của một lôgarit. Bây giờ ta chứng minh rằng nó chính là hàm $\ln$ của ta.

::: proposition prop:elem-log-integral (Lôgarit là một tích phân)
Với mọi $x > 0$,
$$ \ln x = \int_1^x \frac{dt}{t} . $$ {#eq:elem-log-integral}
:::

::: proof
Hàm $1/t$ liên tục trên $(0, \infty)$. Theo @thm:ftc-first, $L(x) = \int_1^x dt/t$ khả vi và $L'(x) = 1/x$. Theo @thm:elem-log-derivative, ta cũng có $\ln' x = 1/x$. Vậy $(L - \ln)' = 0$ trên khoảng $(0, \infty)$, và theo @prop:zero-derivative-constant, $L - \ln$ là một hằng số. Tại $x = 1$, cả hai đều bằng 0, nên hằng số đó bằng 0.
:::

::: lean prop:elem-log-integral
:::

Vậy $\ln 2$ là diện tích dưới hypebol $y = 1/t$ giữa $t = 1$ và $t = 2$, như trong @fig:elem-log-area. Quy tắc $\ln 3 = \ln 2 + \ln \tfrac32$ nói rằng diện tích từ 1 đến 3 bằng diện tích từ 1 đến 2 cộng với diện tích từ 2 đến 3. Việc diện tích từ 2 đến 3 bằng diện tích từ 1 đến $\tfrac32$ là một tính chất của hypebol: phép đổi biến $t = 2s$ (@thm:substitution) biến diện tích này thành diện tích kia.

::: figure fig:elem-log-area {fig=n1-log-area width=0.8}
Diện tích dưới $y = 1/t$ từ $t = 1$ đến $t = 2$ là $\ln 2 = 0.693147$ (tô đậm), và từ $t = 2$ đến $t = 3$ là $\ln \tfrac32 = 0.405465$ (tô nhạt). Cộng lại, chúng bằng $\ln 3 = 1.098612$.
:::

::: remark rem:elem-two-routes (Hai con đường đến cùng các hàm)
Nhiều sách đi theo hướng ngược lại. Họ định nghĩa $\ln x$ bằng @eq:elem-log-integral, chứng minh các quy tắc của nó từ tích phân, và định nghĩa $\exp$ là hàm ngược của $\ln$. Theo @prop:elem-log-integral, cả hai con đường cho cùng hai hàm; @exr:elem-log-integral-route yêu cầu bạn đi theo con đường thứ hai. Con đường chuỗi không cần tích phân, và cùng phương pháp đó cho $\sin$ và $\cos$ ở Mục 5. Con đường tích phân không cần chuỗi, nhưng nó không dẫn thẳng tới hàm sin như vậy.
:::

Hàm lôgarit tăng không bị chặn, nhưng tăng chậm. Vì $\ln(2^n) = n \ln 2$, nó chỉ đạt 100 tại $x = e^{100} \approx 2.7 \times 10^{43}$. @fig:elem-log-area cũng cho thấy vì sao nó không bị chặn: diện tích dưới $1/t$ từ $2^{k}$ đến $2^{k+1}$ bằng $\ln 2$ với mọi $k$, nhờ phép đổi biến $t = 2^k s$, và tổng của các mảnh này lớn lên không giới hạn.

::: check chk:elem-log
1. Rút gọn $\ln(e^3 \sqrt e)$ và $\exp(2 \ln 3)$.
2. Tìm đạo hàm của $\ln(\ln x)$ với $x > 1$.
3. Giải phương trình $e^{2x} - 3 e^x + 2 = 0$. (Đặt $u = e^x$.)
:::
