---
title: "Phác họa một đồ thị từ các mảnh của nó"
source: content/S24-precalculus/12-ready-for-calculus/01-rfc-sketch.md
source_hash: "c36f85d4"
translator: agent
reviewed_by: ""
---

Một chương trình vẽ đồ thị cho thấy một khung nhìn của một đường cong, và nó không thể cho ta biết vì sao đường cong có hình dạng như vậy. Một bản phác họa bằng tay thu thập một vài sự kiện mà ta chứng minh được, và nối chúng lại bằng một bảng giá trị. Trong mục này ta phác họa $y = x^2 e^{-x}$ và đường elip $\frac{x^2}{9} + \frac{y^2}{4} = 1$.

## Một kế hoạch để phác họa

Để phác họa $y = f(x)$ cho một hàm số dựng từ mười hai hàm số cơ bản của Chương 1, hãy đặt năm câu hỏi.

1. *Tập xác định.* $f$ xác định ở đâu? Dùng ba điều kiện của @sec:nfo-domain-hunt: không có mẫu số bằng 0, không có số âm dưới một căn bậc chẵn, không có lôgarit của một số không dương.
2. *Nghiệm và dấu.* $f(x) = 0$ ở đâu, và $f$ dương hay âm ở đâu? Một [[sign-chart|bảng xét dấu]] của các thừa số trả lời câu hỏi này.
3. *Tính đối xứng.* $f$ là hàm chẵn hay hàm lẻ? Nếu vậy thì chỉ cần làm một nửa công việc.
4. *Hai đầu.* Điều gì xảy ra ở rất xa về bên trái và bên phải, và ở gần những điểm bị thiếu trong tập xác định? Bậc thang tăng trưởng của Chương 8 quyết định thừa số nào thắng.
5. *Bảng giá trị.* Tính các giá trị, tính nhiều hơn ở những chỗ mà bốn câu trả lời đầu còn để lại nghi ngờ, và nối các điểm bằng một đường cong trơn.

Bốn câu hỏi đầu cho ta khung của đồ thị, và bảng giá trị lấp đầy nó.

## Hai đầu và bậc thang tăng trưởng

Bậc thang của Chương 8 nói rằng $\frac{n^k}{b^n} \to 0$ với mọi số nguyên $k \ge 1$ và mọi $b > 1$. Để phác họa, ta cần điều này với mọi số thực $x$ lớn. Ta nói rằng $f(x)$ *dần tới $L$ khi $x$ tăng* nếu với mọi dung sai $\varepsilon > 0$ có một số $X$ sao cho $|f(x) - L| < \varepsilon$ với mọi $x > X$. Đây là định nghĩa của @sec:sql-tends với một số thực $x$ thay cho chỉ số $n$, và N1 nghiên cứu nó một cách đầy đủ.

::: proposition prop:rfc-ends (Lũy thừa thua e mũ x)
Với mọi số tự nhiên $k \ge 1$, $x^k e^{-x}$ dần tới 0 khi $x$ tăng.
:::

::: proof
Cho $x \ge 1$, và cho $n$ là số tự nhiên với $n \le x < n + 1$. Khi đó $x^k < (n + 1)^k$ và $e^{-x} \le e^{-n}$, nên
$$ 0 < x^k e^{-x} < (n + 1)^k e^{-n} = e \cdot \frac{(n + 1)^k}{e^{n+1}}. $$
Theo @prop:sql-ladder với $b = e$, dãy $\frac{m^k}{e^m}$ dần tới 0. Vậy với một $\varepsilon$ cho trước, có một $N$ sao cho $e \cdot \frac{m^k}{e^m} < \varepsilon$ với mọi $m \ge N$. Mọi $x > N$ đều có $n + 1 > N$, và khi đó $x^k e^{-x} < \varepsilon$.
:::

Ở bên trái, với $x \le -1$, ta có $x^2 e^{-x} \ge e^{|x|}$, và đại lượng này vượt qua mọi mức, theo @thm:gsq-size.

## Hai bất đẳng thức từ tiếp tuyến của e mũ x

Giải tích tìm điểm cao nhất của một cái bướu bằng hệ số góc. Ở đây ta tìm nó bằng một bất đẳng thức. Trong S18, @fig:enum-above cho thấy đồ thị của $e^x$ nằm phía trên tiếp tuyến $y = 1 + x$ của nó tại $(0, 1)$, và @prop:enum-above chứng minh điều này tại các điểm $\pm\frac1k$. Ta chứng minh nó với mọi $x$.

::: lemma lem:rfc-exp-line (Đồ thị nằm trên tiếp tuyến)
Với mọi số thực $x$, $e^x \ge 1 + x$, và dấu bằng chỉ xảy ra tại $x = 0$.
:::

::: proof
Với $x \le -1$, vế phải nhiều nhất là 0 còn vế trái dương. Cho $x > -1$. Với mọi số nguyên $n \ge 1$, số $r = \frac{x}{n}$ lớn hơn $-1$, nên bất đẳng thức Bernoulli @prop:dbl-bernoulli cho
$$ \left(1 + \frac{x}{n}\right)^n \ge 1 + n \cdot \frac{x}{n} = 1 + x. $$
Khi $n$ tăng, vế trái dần tới $e^x$, lãi kép liên tục của @def:enum-continuous với lãi suất $x$. S18 đã chứng minh điều này với $x > 0$, và N1 chứng minh nó với mọi $x$. Giới hạn của các số đều lớn hơn hoặc bằng $1 + x$ thì chính nó cũng lớn hơn hoặc bằng $1 + x$, nên $e^x \ge 1 + x$. Với $x \ne 0$ và $x > -2$, áp dụng điều này cho $\frac{x}{2}$, khi đó cả hai vế đều dương, rồi bình phương: $e^x \ge \left(1 + \frac{x}{2}\right)^2 = 1 + x + \frac{x^2}{4} > 1 + x$. Với $x \le -2$, bất đẳng thức là ngặt theo dòng đầu tiên.
:::

::: lemma lem:rfc-log-bounds (Các cận của lôgarit)
Với mọi $x > -1$,
$$ \frac{x}{1 + x} \le \ln(1 + x) \le x, $$
và dấu bằng chỉ xảy ra tại $x = 0$.
:::

::: proof
Đặt $y = \ln(1 + x)$, khi đó $e^y = 1 + x$. @lem:rfc-exp-line cho $1 + x \ge 1 + y$, đó chính là bất đẳng thức bên phải. Thay $x$ bởi $-y$, nó cho $\frac{1}{1 + x} = e^{-y} \ge 1 - y$, nên $y \ge 1 - \frac{1}{1 + x} = \frac{x}{1 + x}$. Dấu bằng ở mỗi bước đòi hỏi $y = 0$, tức là $x = 0$.
:::

## Đồ thị của x bình phương nhân e mũ trừ x

::: example ex:rfc-milestone (Bản phác họa cột mốc)
Phác họa $f(x) = x^2 e^{-x}$.

*Tập xác định.* Toàn bộ đường thẳng số.

*Nghiệm và dấu.* Vì $e^{-x} > 0$ nên $f(0) = 0$ và $f(x) > 0$ với mọi $x \ne 0$. Đồ thị chạm trục $x$ tại gốc tọa độ và nằm phía trên trục ở mọi chỗ khác.

*Tính đối xứng.* $f(-1) = e$ và $f(1) = \frac1e$, nên $f$ không chẵn cũng không lẻ.

*Hai đầu.* Theo @prop:rfc-ends, trục $x$ là một tiệm cận ngang ở bên phải. Ở bên trái, $f(x)$ vượt qua mọi mức.

*Bảng giá trị.* Ở bên phải, đồ thị bắt đầu tại 0, đi lên, rồi quay xuống về phía 0, nên nó có một điểm cao nhất. Bảng giá trị tìm thấy điểm đó gần $x = 2$.

| $x$ | $-1$ | $-0.5$ | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(x)$ | 2.718 | 0.412 | 0 | 0.152 | 0.368 | 0.502 | 0.541 | 0.513 | 0.448 | 0.293 | 0.089 | 0.021 |

@fig:rfc-pieces thể hiện khung và bản phác họa hoàn chỉnh.
:::

::: figure fig:rfc-pieces {fig=s24-rfc-pieces width=1}
(a) Khung của bản phác họa $y = x^2 e^{-x}$: một nghiệm tại gốc tọa độ, không có điểm nào dưới trục, một đoạn đi lên dốc ở bên trái và một đoạn đi xuống chậm về phía trục ở bên phải. (b) Bảng giá trị, được nối bằng một đường cong trơn, với điểm cao nhất ở bên phải tại $(2, 0.541)$.
:::

Bảng giá trị gợi ý một cái bướu tại $x = 2$, nhưng một bảng giá trị không thể loại trừ một điểm cao hơn tại $x = 1.97$. Hai bổ đề giải quyết điều này.

::: proposition prop:rfc-hump (Xuống, lên, xuống)
Hàm số $f(x) = x^2 e^{-x}$ nghịch biến với $x \le 0$, đồng biến với $0 \le x \le 2$ và nghịch biến với $x \ge 2$. Vậy với $x \ge 0$, giá trị lớn nhất của nó là $f(2) = \frac{4}{e^2} = 0.541\ldots$
:::

::: proof
Với $s < t \le 0$, ta có cả $t^2 < s^2$ và $e^{-t} < e^{-s}$, nên $f(t) < f(s)$.

Bây giờ cho $0 < s < t$, và so sánh $f(t)$ với $f(s)$ thông qua
$$ \ln\frac{f(t)}{f(s)} = 2\ln\frac{t}{s} - (t - s). $$
Đặt $u = \frac{t - s}{s} > 0$, khi đó $\frac{t}{s} = 1 + u$ và $\frac{u}{1 + u} = \frac{t - s}{t}$. Theo @lem:rfc-log-bounds, với các bất đẳng thức ngặt vì $u \ne 0$,
$$ \frac{t - s}{t} < \ln\frac{t}{s} < \frac{t - s}{s}. $$
Nếu $t \le 2$, bất đẳng thức bên trái cho $2\ln\frac{t}{s} > \frac{2}{t}(t - s) \ge t - s$, nên $f(t) > f(s)$. Nếu $s \ge 2$, bất đẳng thức bên phải cho $2\ln\frac{t}{s} < \frac{2}{s}(t - s) \le t - s$, nên $f(t) < f(s)$. Trường hợp $s = 0$ đúng vì $f(0) = 0 < f(t)$.
:::

Vậy đồ thị đi xuống từ phía trên bên trái, chạm trục tại điểm thấp nhất $(0, 0)$ của nó, leo lên tới $(2, 0.541)$ rồi chìm dần về phía trục. N1 tìm những điểm như vậy bằng hệ số góc: tại đỉnh của một cái bướu trơn, hệ số góc bằng 0.

## Đường elip

Đường elip của Chương 4 không phải là đồ thị của một hàm số, nhưng các câu hỏi đó vẫn dùng được.

::: example ex:rfc-ellipse (Đường elip từ các mảnh của nó)
Phác họa $\frac{x^2}{9} + \frac{y^2}{4} = 1$.

*Đường cong có thể nằm ở đâu.* Vì $\frac{y^2}{4} \ge 0$ nên mọi điểm đều có $\frac{x^2}{9} \le 1$, do đó $|x| \le 3$. Tương tự, $|y| \le 2$.

*Nghiệm.* $y = 0$ cho $x = \pm 3$, và $x = 0$ cho $y = \pm 2$: bốn đỉnh.

*Tính đối xứng.* Phương trình không thay đổi khi thay $x$ bởi $-x$, hoặc $y$ bởi $-y$. Vậy chỉ cần phần tư có $x \ge 0$, $y \ge 0$.

*Bảng giá trị.* Trong phần tư đó, $y = \frac23\sqrt{9 - x^2}$:

| $x$ | 0 | 1 | 2 | 2.5 | 3 |
|---|---|---|---|---|---|
| $y$ | 2 | 1.886 | 1.491 | 1.106 | 0 |

Các giá trị lúc đầu giảm chậm và giảm nhanh ở gần $x = 3$, nơi đường cong trở nên thẳng đứng. Các tiêu điểm ở $(\pm c, 0)$ với $c^2 = 9 - 4 = 5$, nên $c = \sqrt5 = 2.236$. @fig:rfc-ellipse thể hiện kết quả.
:::

::: figure fig:rfc-ellipse {fig=s24-rfc-ellipse width=0.65}
Đường elip $\frac{x^2}{9} + \frac{y^2}{4} = 1$ trong hình chữ nhật bao của nó. Các chấm đậm lấy từ bảng giá trị, các chấm nhạt là ảnh đối xứng của chúng qua các trục, và các dấu chéo đánh dấu các tiêu điểm $(\pm\sqrt5, 0)$.
:::

::: pitfall pit:rfc-window (Một khung nhìn, hay một bảng giá trị, có thể che giấu hình dạng)
Trong một khung nhìn với $-10 \le x, y \le 10$, đồ thị của $x^2 e^{-x}$ là một bức tường gần trục $y$ và một đường phẳng ở bên phải: cái bướu quá thấp để nhìn thấy. Một bảng giá trị tại các số nguyên cũng có thể đánh lừa: $\sin(\pi x)$ bằng 0 tại mọi số nguyên, nhưng bằng 1 tại $x = \frac12$. Hãy tìm khung trước, rồi chọn khung nhìn và bảng giá trị dựa vào nó.
:::

::: check chk:rfc-sketch
1. Tìm tập xác định, các nghiệm và dấu của $f(x) = x e^{-x}$, và cho biết điều gì xảy ra ở cả hai đầu.
2. $g(x) = x^2 e^{-x^2}$ là hàm chẵn, hàm lẻ hay không phải cả hai? Điều đó giúp tiết kiệm gì khi phác họa?
3. Tại $x = 30$, số nào lớn hơn: $x^5$ hay $e^x$? Số nào thắng khi $x$ tăng?
4. Phác họa $\frac{x^2}{16} + y^2 = 1$: cho biết hình chữ nhật bao, các đỉnh và các tiêu điểm của nó.
:::
