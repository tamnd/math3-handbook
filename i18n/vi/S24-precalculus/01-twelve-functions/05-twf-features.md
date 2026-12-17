---
title: "Những đặc điểm giúp phân biệt các đồ thị"
source: content/S24-precalculus/01-twelve-functions/05-twf-features.md
source_hash: "a166899a"
translator: agent
reviewed_by: ""
---

Mục này tập hợp các đặc điểm của một đồ thị mà ta dùng trong suốt cuốn sách. Đó là tập xác định và tập giá trị, các không điểm, tính đối xứng, những chỗ hàm số đồng biến, hàm số có nằm giữa hai đường thẳng hay không, và hàm số làm gì ở xa. Sau đó mục này liệt kê các đặc điểm của cả mười hai hàm số cơ bản, và dùng chúng để gọi tên các đồ thị của @fig:twf-opening.

## Hàm số bị chặn

Các giá trị của $\sin x$ không bao giờ rời khỏi dải nằm giữa các đường thẳng $y = -1$ và $y = 1$. Các giá trị của $x^2$ rời khỏi mọi dải, dù rộng đến đâu.

::: definition def:twf-bounded (Hàm số bị chặn)
Một hàm số $f$ bị chặn trên nếu có một số $M$ sao cho $f(x) \le M$ với mọi $x$ thuộc tập xác định của nó. Nó bị chặn dưới nếu có một số $m$ sao cho $f(x) \ge m$ với mọi $x$ thuộc tập xác định của nó. Nó là một **hàm số bị chặn** nếu nó vừa bị chặn trên vừa bị chặn dưới, tức là nếu có một số $M$ sao cho $|f(x)| \le M$ với mọi $x$ thuộc tập xác định của nó.
:::

Đồ thị của một hàm số bị chặn nằm trong một dải nằm ngang, giữa các đường thẳng $y = -M$ và $y = M$. @fig:twf-bounded vẽ hai hàm số bị chặn và một hàm số không bị chặn.

::: figure fig:twf-bounded {fig=s24-twf-bounded width=0.95}
Hàm sin nằm trong dải $-1 \le y \le 1$, và hàm logistic nằm trong dải $0 < y < 1$. Parabol $y = x^2$ rời khỏi dải $-3 \le y \le 3$, và cả mọi dải khác.
:::

::: example ex:twf-bounded-three (Ba hàm số bị chặn)
Theo @sec:twf-waves, $|\sin x| \le 1$ và $|\cos x| \le 1$ với mọi $x$. Theo @sec:twf-exp-log, $0 < L(x) < 1$ với mọi $x$. Vậy $\sin x$, $\cos x$ và hàm logistic bị chặn, cả ba với $M = 1$.
:::

Để chứng minh một hàm số không bị chặn, ta chỉ ra rằng không có số $M$ nào thỏa mãn: với mỗi $M$, ta tìm một $x$ sao cho $|f(x)| > M$.

::: proposition prop:twf-square-unbounded (Hàm bình phương không bị chặn)
Hàm số $x^2$ bị chặn dưới, nhưng không bị chặn trên.
:::

::: proof
Vì $x^2 \ge 0$ với mọi $x$, số $m = 0$ cho thấy $x^2$ bị chặn dưới. Cho $M$ là một số bất kỳ, và đặt $x = |M| + 1$. Khi đó $x \ge 1$, nên $x^2 \ge x = |M| + 1 > M$. Vậy không có số $M$ nào lớn hơn mọi giá trị của $x^2$.
:::

Cùng kiểu chứng minh đó cho thấy $x$, $x^3$, $\sqrt{x}$, $e^x$, $\ln x$, $|x|$ và $\lfloor x \rfloor$ không bị chặn trên, và $\frac{1}{x}$ không bị chặn trên cũng không bị chặn dưới (@exr:twf-unbounded). Trong mười hai hàm số cơ bản, có đúng ba hàm số bị chặn: $\sin x$, $\cos x$ và hàm logistic.

::: pitfall pit:twf-growing-bounded (Tăng không có nghĩa là không bị chặn)
Một hàm số có thể đồng biến trên cả trục số mà vẫn bị chặn. Hàm logistic tăng ở mọi bước mà không bao giờ vượt quá 1. Và một hàm số có thể không bị chặn mà lại tăng chậm: $\ln x$ tăng chậm đến mức để $\ln x = 20$ cần $x = e^{20} \approx 485$ triệu, vậy mà cuối cùng nó vẫn vượt qua mọi cận. Để quyết định một hàm số có bị chặn hay không, hãy hỏi về một dải, chứ đừng hỏi về chiều biến thiên.
:::

## Dáng điệu ở hai đầu

Trong S17, [[end-behaviour|dáng điệu ở hai đầu]] của một đa thức cho biết đồ thị của nó đi lên hay đi xuống ở mỗi đầu. Với mười hai hàm số cơ bản thì có nhiều khả năng hơn. Ở bên phải, khi $x$ lớn lên không bị chặn, một đồ thị có thể làm một trong bốn điều, được vẽ trong @fig:twf-ends.

1. Nó có thể lớn lên không bị chặn, như $x$, $x^2$, $x^3$, $\sqrt{x}$, $e^x$, $\ln x$, $|x|$ và $\lfloor x \rfloor$.
2. Nó có thể tiến gần một đường thẳng nằm ngang $y = c$ với $c \neq 0$, như hàm logistic tiến gần $y = 1$.
3. Nó có thể tiến gần trục $x$, như $\frac{1}{x}$.
4. Nó có thể dao động và không tiến gần đường thẳng nào cả, như $\sin x$ và $\cos x$.

Ta viết $f(x) \to \infty$ khi $x \to \infty$ cho trường hợp thứ nhất, và $f(x) \to c$ khi $x \to \infty$ cho trường hợp thứ hai và thứ ba. Chương 8 làm cho những chữ này chính xác hơn đối với dãy số, và cuốn N1 *Giải tích* làm cho chúng chặt chẽ hoàn toàn.

::: figure fig:twf-ends {fig=s24-twf-ends width=1.0}
Bốn cách một đồ thị kết thúc ở bên phải: lớn lên không bị chặn, tiến gần một đường thẳng nằm ngang, tiến gần trục $x$, hoặc dao động.
:::

Ở bên trái, khi $x$ đi xa vào các số âm, cũng có bốn trường hợp như vậy. Ở đó $x$, $x^3$ và $\lfloor x \rfloor$ giảm không bị chặn, $x^2$ và $|x|$ lớn lên không bị chặn, $e^x$ và hàm logistic tiến gần 0, $\frac{1}{x}$ tiến gần 0 từ phía dưới, và các sóng tiếp tục dao động. Các hàm số $\sqrt{x}$ và $\ln x$ không có đầu bên trái, vì chúng không xác định với $x$ âm. Với $\ln x$, chỗ đáng chú ý là ở gần biên của tập xác định: khi $x$ tiến gần 0 từ bên phải, $\ln x$ giảm không bị chặn.

## Bảng các đặc điểm

Bảng sau liệt kê các đặc điểm của cả mười hai hàm số cơ bản. Cột “khi $x \to \infty$” cho dáng điệu ở đầu bên phải.

| $f(x)$ | tập xác định | tập giá trị | không điểm | đối xứng | bị chặn | khi $x \to \infty$ |
| --- | --- | --- | --- | --- | --- | --- |
| $x$ | mọi $x$ | mọi $y$ | 0 | lẻ | không | $\to \infty$ |
| $x^2$ | mọi $x$ | $y \ge 0$ | 0 | chẵn | không | $\to \infty$ |
| $x^3$ | mọi $x$ | mọi $y$ | 0 | lẻ | không | $\to \infty$ |
| $\frac{1}{x}$ | $x \neq 0$ | $y \neq 0$ | không có | lẻ | không | $\to 0$ |
| $\sqrt{x}$ | $x \ge 0$ | $y \ge 0$ | 0 | không chẵn không lẻ | không | $\to \infty$ |
| $e^x$ | mọi $x$ | $y > 0$ | không có | không chẵn không lẻ | không | $\to \infty$ |
| $\ln x$ | $x > 0$ | mọi $y$ | 1 | không chẵn không lẻ | không | $\to \infty$ |
| $\sin x$ | mọi $x$ | $-1 \le y \le 1$ | $k\pi$ | lẻ | có | dao động |
| $\cos x$ | mọi $x$ | $-1 \le y \le 1$ | $\frac{\pi}{2} + k\pi$ | chẵn | có | dao động |
| $\lvert x \rvert$ | mọi $x$ | $y \ge 0$ | 0 | chẵn | không | $\to \infty$ |
| $\lfloor x \rfloor$ | mọi $x$ | các số nguyên | $0 \le x < 1$ | không chẵn không lẻ | không | $\to \infty$ |
| $L(x)$ | mọi $x$ | $0 < y < 1$ | không có | không chẵn không lẻ | có | $\to 1$ |

Hãy đọc cột đối xứng. Các hàm số lẻ là $x$, $x^3$, $\frac{1}{x}$ và $\sin x$. Các hàm số chẵn là $x^2$, $\cos x$ và $|x|$. Năm hàm số còn lại không chẵn không lẻ, dù hàm logistic có tính đối xứng qua phép quay nửa vòng của @prop:twf-logistic.

Sáu hàm số đồng biến trên toàn bộ tập xác định: $x$, $x^3$, $\sqrt{x}$, $e^x$, $\ln x$ và $L(x)$. Các hàm số $x^2$ và $|x|$ nghịch biến khi $x \le 0$ và đồng biến khi $x \ge 0$. Hàm nghịch đảo nghịch biến trên mỗi nhánh trong hai nhánh của nó. Hàm phần nguyên không bao giờ giảm. Các sóng lên xuống mãi mãi.

## Gọi tên một đồ thị

Để gọi tên một đồ thị, hãy tìm những đặc điểm mà chỉ một trong mười hai hàm số có. Vài câu hỏi sau giúp làm việc này nhanh chóng:

1. Đồ thị có chỉ xác định ở một phía của trục $y$ không? Nếu có thì nó là $\sqrt{x}$ hoặc $\ln x$, và $\ln x$ nhận giá trị âm.
2. Đồ thị có nhảy bậc, hay có hai nhánh không? Nếu có thì nó là $\lfloor x \rfloor$ hoặc $\frac{1}{x}$.
3. Nó có dao động không? Nếu có thì nó là $\sin x$ hoặc $\cos x$, và giá trị tại 0 cho biết là hàm nào.
4. Nó có nằm trong một dải và đồng biến không? Nếu có thì nó là hàm logistic.
5. Với các hàm số còn lại, hãy dùng tính đối xứng, điểm gấp và hình dạng gần gốc tọa độ.

::: example ex:twf-opening (Mười hai đồ thị ở đầu chương)
Trong @fig:twf-opening, các đồ thị (a) và (k) dao động. Đồ thị (a) đi qua gốc tọa độ, nên nó là $\sin x$, còn (k) có đỉnh nằm trên trục $y$, nên nó là $\cos x$. Các đồ thị (c) và (j) chỉ nằm ở bên phải trục $y$. Đồ thị (c) nhận giá trị âm và cắt trục $x$ ở xa gốc tọa độ, nên nó là $\ln x$, còn (j) là $\sqrt{x}$. Đồ thị (h) nhảy bậc, nên nó là $\lfloor x \rfloor$, còn (e) có hai nhánh, nên nó là $\frac{1}{x}$. Đồ thị (f) đồng biến và nằm giữa 0 và 1: nó là hàm logistic. Đồ thị (i) đồng biến, nằm phía trên trục $x$ và cắt trục $y$ tại 1: nó là $e^x$. Đồ thị (d) có một điểm gấp, nên nó là $|x|$. Trong ba đồ thị cuối, (g) là hàm chẵn, nên nó là $x^2$. Các đồ thị (b) và (l) là hàm lẻ. Đồ thị (b) nằm ngang tại gốc tọa độ, nên nó là $x^3$, còn (l) là đường thẳng $y = x$.
:::

::: check chk:twf-features
1. Những hàm số nào trong mười hai hàm số cơ bản bị chặn dưới nhưng không bị chặn trên?
2. Những hàm số nào trong mười hai hàm số nhận mọi giá trị thực?
3. Gọi tên hàm số cơ bản có các đặc điểm sau: tập xác định là mọi $x$, nó là hàm số chẵn, nó không bị chặn, và đồ thị của nó có một điểm gấp.
4. Hàm số $\frac{1}{1 + x^2}$ có bị chặn không? Cho một dải chứa đồ thị của nó.
:::
