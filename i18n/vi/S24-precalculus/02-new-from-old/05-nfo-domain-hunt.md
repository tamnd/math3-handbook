---
title: "Đi tìm tập xác định"
source: content/S24-precalculus/02-new-from-old/05-nfo-domain-hunt.md
source_hash: "a1ceac9a"
translator: agent
reviewed_by: ""
---

Một công thức dựng từ nhiều thành phần chỉ xác định ở những chỗ mọi thành phần đều xác định. S17 gọi tập này là [[natural-domain|tập xác định tự nhiên]]. Mục này đưa ra một phương pháp để tìm nó, từng bước một.

## Ba điều kiện

Trong mười hai hàm số cơ bản, chỉ có ba hàm đặt giới hạn lên đầu vào của chúng: hàm nghịch đảo, căn bậc hai và lôgarit. Chín hàm còn lại chấp nhận mọi số. Vì vậy, với mỗi thành phần của một công thức, ta viết ra một điều kiện.

1. Một phân thức $\frac{p}{q}$ cần $q \neq 0$.
2. Một căn bậc chẵn $\sqrt{u}$ hay $\sqrt[4]{u}$ cần $u \ge 0$.
3. Một lôgarit $\ln u$ cần $u > 0$.

Tập xác định là tập các số thỏa mãn đồng thời mọi điều kiện. Mỗi điều kiện là một phương trình hoặc một bất phương trình theo $x$, và bảng xét dấu của S17 giải được chúng. Khi đó câu trả lời là phần chung của một vài [[interval-of-numbers|khoảng]].

::: example ex:nfo-milestone-domain (Một lôgarit chia cho một biểu thức bậc nhất)
Tìm tập xác định của
$$ f(x) = \frac{\ln (4 - x^2)}{x - 1}. $$
Lôgarit cần $4 - x^2 > 0$, tức là $x^2 < 4$, hay $-2 < x < 2$. Phân thức cần $x - 1 \neq 0$, tức là $x \neq 1$. Kết hợp cả hai ta được $-2 < x < 2$ với $x \neq 1$: hai khoảng mở $(-2, 1)$ và $(1, 2)$. @fig:nfo-domain vẽ hai điều kiện và phần chung của chúng trên các trục số.
:::

::: figure fig:nfo-domain {fig=s24-nfo-domain width=0.85}
Tập xác định của $\frac{\ln (4 - x^2)}{x - 1}$ trên các trục số. Trên cùng: lôgarit cần $-2 < x < 2$. Ở giữa: phân thức cần $x \neq 1$. Dưới cùng: cả hai cùng lúc, các khoảng mở từ $-2$ đến 1 và từ 1 đến 2. Các vòng tròn rỗng đánh dấu những số bị loại ra.
:::

::: example ex:nfo-root-fraction (Căn của một phân thức)
Tìm tập xác định của $g(x) = \sqrt{\frac{x - 1}{x + 2}}$. Phân thức cần $x \neq -2$, và căn cần $\frac{x - 1}{x + 2} \ge 0$. Một bảng xét dấu với các số $-2$ và 1 cho:
$$ \begin{array}{c|ccc} & x < -2 & -2 < x < 1 & x > 1 \\ \hline x - 1 & - & - & + \\ x + 2 & - & + & + \\ \hline \frac{x - 1}{x + 2} & + & - & + \end{array} $$
Thương bằng 0 tại $x = 1$, và điều này được phép dưới dấu căn. Vậy tập xác định là $x < -2$ hoặc $x \ge 1$.
:::

::: example ex:nfo-more-domains (Thêm một số tập xác định)
1. $\frac{1}{e^x - 1}$ cần $e^x \neq 1$, tức là $x \neq 0$.
2. $\sqrt{\ln x}$ cần $x > 0$ cho lôgarit và $\ln x \ge 0$ cho căn, nên $x \ge 1$.
3. $\ln (x^2 - 5x + 6)$ cần $(x - 2)(x - 3) > 0$, nên $x < 2$ hoặc $x > 3$.
4. $\frac{\sqrt{x + 3}}{\ln x}$ cần $x \ge -3$ cho căn, $x > 0$ cho lôgarit, và $\ln x \neq 0$, tức là $x \neq 1$. Kết hợp lại: $x > 0$ với $x \neq 1$.
:::

## Đừng rút gọn trước

Tập xác định là một tính chất của công thức đúng như nó được viết. Một bước biến đổi đại số chỉ đúng trên một phần của trục số có thể làm thay đổi nó.

::: pitfall pit:nfo-log-square (Rút gọn có thể làm thay đổi tập xác định)
Các quy tắc lôgarit cho $\ln (x^2) = 2 \ln x$, nhưng chỉ khi $x > 0$. Vế trái xác định với mọi $x \neq 0$, còn vế phải chỉ xác định khi $x > 0$. Tương tự, $\ln (x(x - 1)) = \ln x + \ln (x - 1)$ đúng khi $x > 1$, nhưng vế trái còn xác định khi $x < 0$. Hãy tìm tập xác định từ công thức như nó được cho, và chỉ rút gọn sau đó, trên tập xác định đó.
:::

::: example ex:nfo-solve-domain (Kiểm tra tập xác định cứu một phương trình)
Giải $\ln x + \ln (x - 2) = \ln 3$. Tập xác định cần $x > 0$ và $x > 2$, nên $x > 2$. Trên tập xác định này, vế trái bằng $\ln (x(x - 2))$, nên $x(x - 2) = 3$, tức là $x^2 - 2x - 3 = 0$, với các nghiệm 3 và $-1$. Chỉ có $x = 3$ thuộc tập xác định, nên đó là nghiệm duy nhất. Nghiệm $-1$ thỏa mãn $\ln (x(x - 2)) = \ln 3$, nhưng không thỏa mãn phương trình đã cho.
:::

## Đồ thị có thể nằm ở đâu

Tập xác định cho ta biết phải tìm đồ thị ở đâu. Với $f(x) = \frac{\ln (4 - x^2)}{x - 1}$, toàn bộ đồ thị nằm giữa các đường thẳng $x = -2$ và $x = 2$. Tại $x = 0$ giá trị là $\frac{\ln 4}{-1} \approx -1.39$. Tử số $\ln (4 - x^2)$ bằng 0 tại những chỗ $4 - x^2 = 1$, tức là tại $x = \pm \sqrt{3}$, và đó là các không điểm của $f$. Ở gần $x = 1$, tử số bằng $\ln 3 \neq 0$ còn mẫu số nhỏ, nên $x = 1$ là một tiệm cận đứng. Ở gần $x = \pm 2$, tử số đi xuống không bị chặn. Vậy chỉ trong vài dòng, việc đi tìm tập xác định đã cho phần lớn một hình phác họa, và Chương 12 hoàn thiện những hình phác họa như vậy.

::: check chk:nfo-domain-hunt
1. Tìm tập xác định của $\sqrt{9 - x^2} + \ln x$.
2. Tìm tập xác định của $\frac{1}{\sqrt{x^2 - x - 6}}$.
3. Tìm tập xác định của $\ln (\sin x)$ trên khoảng $0 < x < 4\pi$.
4. $\ln \left(\frac{x}{x - 1}\right)$ và $\ln x - \ln (x - 1)$ có phải là cùng một hàm số không? So sánh tập xác định của chúng.
:::
