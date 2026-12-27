---
title: "Entropy của một mật độ"
source: content/P5-information-theory/10-gaussian-channel/02-gchn-entropy.md
source_hash: "ad737250"
translator: agent
reviewed_by: ""
---

Với một biến ngẫu nhiên có các giá trị $x_1, x_2, \ldots$, entropy là $-\sum_k p(x_k) \log p(x_k)$. Một biến có mật độ nhận mỗi giá trị với xác suất 0, nên tổng này không nói lên điều gì. Ta thay các xác suất bằng mật độ và thay tổng bằng tích phân, rồi sau đó hỏi kết quả có ý nghĩa gì.

Như trước đây, $0 \log 0 = 0$. Khi đó hàm $t \mapsto t \log t$ liên tục với $t \ge 0$.

::: definition def:gchn-differential-entropy (Entropy vi phân) {lean="none: một liên kết mới, chưa có trong Mathlib"}
Cho $X$ có mật độ $f$. Nếu tích phân của $f \, |\log f|$ trên $\mathbb{R}$ hội tụ thì **entropy vi phân** của $X$ là
$$ h(X) = - \int_{-\infty}^{\infty} f(x) \log f(x) \, dx . $$ {#eq:gchn-entropy}
:::

Các mật độ của cuốn sách này liên tục, trừ tại hữu hạn điểm trong mỗi khoảng bị chặn. Theo phần 3 của @prop:rv-density-facts, hai mật độ như vậy của cùng một biến $X$ bằng nhau tại mỗi điểm mà cả hai liên tục. Vậy chúng cho cùng một tích phân, và $h(X)$ chỉ phụ thuộc vào phân phối của $X$.

::: example ex:gchn-three-laws (Ba phân phối)
1. *Phân phối đều trên $[a, b]$.* Ở đây $f = \frac1{b - a}$ trên khoảng này, nên $h(X) = \log(b - a)$. Với khoảng $[0, \frac18]$, giá trị này là $-3$.
2. *Phân phối mũ có trung bình $m$.* Ở đây $f(x) = \frac1m e^{-x/m}$ với $x \ge 0$. Vậy $-\log f(x) = \log m + \frac xm \log e$, và trung bình của đại lượng này là $h(X) = \log m + \log e = \log(em)$. Với $m = 1$, giá trị này là 1.443.
3. *Phân phối chuẩn $\mathcal{N}(\mu, \sigma^2)$ với $\sigma > 0$.* Ở đây $-\log f(x) = \frac12 \log(2 \pi \sigma^2) + \frac{(x - \mu)^2}{2 \sigma^2} \log e$. Trung bình của $(X - \mu)^2$ là $\sigma^2$, nên
$$ h(X) = \frac12 \log(2 \pi \sigma^2) + \frac12 \log e = \frac12 \log(2 \pi e \sigma^2) . $$ {#eq:gchn-normal-entropy}
Với $\sigma = 1$, giá trị này là 2.047.
:::

Entropy âm là điều mới. Đó không phải là một sai sót, và mệnh đề tiếp theo cho thấy giá trị âm từ đâu mà ra.

::: proposition prop:gchn-scaling (Tịnh tiến và co giãn) {lean="none: chưa có trong Mathlib"}
Giả sử $h(X)$ tồn tại, và cho $a \ne 0$ và $b$ là các số thực. Khi đó $h(aX + b)$ tồn tại, và
$$ h(aX + b) = h(X) + \log |a| . $$ {#eq:gchn-scaling}
:::

::: proof
Biến $U = aX + b$ có mật độ $f_U(u) = \frac1{|a|} f\big( \frac{u - b}a \big)$. Đây là phép đổi biến $u = ax + b$ trong các tích phân cho hàm phân phối. Cùng phép đổi biến đó cho
$$ - \int f_U(u) \log f_U(u) \, du = - \int f(x) \big( \log f(x) - \log |a| \big) \, dx = h(X) + \log |a| , $$
vì tích phân của $f$ bằng 1. Khi lấy giá trị tuyệt đối dưới dấu tích phân, phép đổi biến này cho sự hội tụ.
:::

Vậy giá trị của $h$ phụ thuộc vào đơn vị. Một độ dài tính bằng mét có entropy vi phân nhỏ hơn một lượng $\log 100 = 6.644$ so với cùng độ dài đó tính bằng xentimét. Entropy của các chữ cái thì không thay đổi khi ta đổi tên các chữ cái. Do đó $h(X)$ không phải là số bit để mô tả $X$. Số bit đó là vô hạn.

## Entropy vi phân đo điều gì

Ta viết các số thực với hữu hạn chữ số. Vậy hãy xét $X$ sau khi làm tròn. Cắt đường thẳng thành các ô có độ rộng $\Delta$, và gọi $X^\Delta$ là ô chứa $X$. Đây là một biến ngẫu nhiên có tập giá trị hữu hạn hoặc đếm được, và biến này có entropy theo nghĩa của @def:entr-entropy. @fig:gchn-quantization cho thấy một mật độ và phân phối của giá trị làm tròn.

::: figure fig:gchn-quantization {fig=p5-gchn-quantization width=1.0 panels=2}
Bên trái: một mật độ trên $[10, 30]$, được cắt thành các ô có độ rộng 2. Bên phải: phân phối của giá trị làm tròn. Mỗi cột là diện tích của một ô. Chiều cao của cột bằng khoảng 2 lần chiều cao của mật độ, và thừa số 2 này là lý do có số hạng $-\log \Delta$.
:::

::: theorem thm:gchn-quantization (Entropy của một giá trị làm tròn) {lean="none: chưa có trong Mathlib"}
Cho mật độ $f$ của $X$ liên tục trên $[a, b]$ và bằng 0 ở ngoài. Với mỗi $\Delta > 0$, chọn một lưới gồm các ô $[c + k\Delta, \, c + (k + 1)\Delta)$ với $k \in \mathbb{Z}$, trong đó $c$ có thể phụ thuộc vào $\Delta$. Khi đó
$$ H(X^\Delta) = h(X) - \log \Delta + r(\Delta) \qquad \text{với } r(\Delta) \to 0 \text{ khi } \Delta \to 0 . $$ {#eq:gchn-quantization}
:::

::: proof
Đặt $u(t) = -t \log t$. Hàm $u(f(x))$ liên tục trên $[a, b]$, nên $h(X) = \int_a^b u(f(x)) \, dx$ tồn tại. Gọi $K$ là giá trị lớn nhất của $f$, cho $\Delta < b - a$, và gọi $p_k$ là xác suất của ô $k$.

*Các ô bên trong.* Đây là các ô được chứa trong $[a, b]$. Theo định lý giá trị trung bình cho tích phân, $p_k = \Delta f(x_k)$ với một điểm $x_k$ của ô đóng. Do đó
$$ - p_k \log p_k = \Delta \, u(f(x_k)) - p_k \log \Delta . $$
Tổng của $\Delta \, u(f(x_k))$ trên các ô bên trong là một tổng Riemann cho tích phân của $u(f(x))$ trên hợp của các ô này. Ở ngoài hợp này có nhiều nhất hai mảnh của $[a, b]$, mỗi mảnh ngắn hơn $\Delta$. Vậy tổng dần tới $h(X)$ khi $\Delta \to 0$, với mọi cách chọn các lưới, vì $u(f(x))$ bị chặn và liên tục đều trên $[a, b]$.

*Các ô ở hai đầu.* Có nhiều nhất hai ô có xác suất dương mà không phải là ô bên trong. Mỗi ô này có xác suất không vượt quá $K\Delta$. Vậy các số hạng $u(p_k)$ của chúng dần tới 0. Tổng xác suất của các ô bên trong nằm giữa $1 - 2K\Delta$ và 1, nên $-\log \Delta \sum p_k$, lấy trên các ô bên trong, khác $-\log \Delta$ không quá $2K\Delta \, |\log \Delta|$. Đại lượng này cũng dần tới 0. Tổng của tất cả các phần là @eq:gchn-quantization.
:::

Với $\Delta = 2^{-n}$, ta giữ $n$ chữ số nhị phân sau dấu chấm, và entropy vào khoảng $h(X) + n$ bit. Phân phối đều trên $[0, \frac18]$ là trường hợp đơn giản nhất. Ba chữ số đầu tiên luôn bằng 0, còn các chữ số khác là các bit cân đối. Vậy $n \ge 3$ chữ số có entropy $n - 3$, và entropy $-3$ đếm các chữ số đã biết. Định lý cũng cho biết cách đọc một hiệu: nếu $h(X) - h(Y) = 2$ thì $X$ cần nhiều hơn $Y$ khoảng 2 bit tại mỗi độ chính xác đủ mịn.

::: example ex:gchn-temperature (Nhiệt độ với một chữ số thập phân)
Nhiệt độ lúc giữa trưa nằm giữa 10 và 30 độ, với mật độ $f(x) = \frac3{40} \big( 1 - \frac{(x - 20)^2}{100} \big)$. Một chương trình cho $h(X) = 4.1415$. Một nhiệt kế làm tròn đến một phần mười độ. Định lý gợi ý $4.1415 + \log 10 = 7.4634$ bit cho một giá trị. Entropy chính xác của 201 giá trị làm tròn là 7.4635. Nếu nhiệt kế chỉ cho số độ nguyên thì ước lượng là 4.1415, và giá trị chính xác là 4.1492.
:::

## Các mật độ của cuốn sách này

Tích phân @eq:gchn-entropy có thể phân kỳ, tại một đỉnh cao của $f$ hoặc ở rất xa. Ta cố định một lớp mật độ sao cho tích phân này luôn hội tụ. Một hàm trên $\mathbb{R}$ là *liên tục từng khúc* nếu mỗi khoảng bị chặn có nhiều nhất hữu hạn bước nhảy, với các giới hạn hữu hạn từ cả hai phía, và hàm liên tục ở mọi điểm khác.

::: definition def:gchn-tame (Mật độ thuần) {lean="none: một lớp mật độ của cuốn sách này"}
Ta gọi một mật độ $f$ là *thuần* (tame) nếu

1. hàm $f$ liên tục từng khúc,
2. hàm $f$ bị chặn, và
3. mômen bậc hai $\int x^2 f(x) \, dx$ hữu hạn.
:::

::: lemma lem:gchn-tame (Các mật độ thuần có entropy) {lean="none: chưa có trong Mathlib"}
Cho $f$ là một mật độ thuần.

1. Tích phân của $f \, |\log f|$ hội tụ. Vậy $h(X)$ tồn tại với mỗi $X$ có mật độ thuần.
2. Cho $g$ là một hàm dương, liên tục từng khúc, với $|\log g(x)| \le a + b x^2$, trong đó $a$ và $b$ là các số. Khi đó tích phân của $f \, |\log g|$ hội tụ.
:::

::: proof
Phần 2 suy ra từ mômen bậc hai hữu hạn. Với phần 1, cho $f \le K$ với $K \ge 1$. *Các đỉnh.* Ở những điểm mà $f(x) \ge 1$, ta có $0 \le f \ln f \le f \ln K$, và tích phân của phần này không vượt quá $\ln K$.

*Các đuôi.* Cho $0 < f(x) < 1$. Có hai trường hợp. Nếu $f(x) \ge e^{-|x|}$ thì $f \ln \frac1f \le |x| \, f(x)$. Nếu $f(x) < e^{-|x|}$, ta dùng một cận với $0 < t < 1$. Bất đẳng thức $\ln s \le s - 1$ với $s = \frac1{\sqrt t}$ cho $t \ln \frac1t = 2 t \ln s \le 2 \sqrt t$. Vậy $f \ln \frac1f \le 2 e^{-|x|/2}$ trong trường hợp này. Cả hai cận đều có tích phân hữu hạn, vì $|x| \le 1 + x^2$.
:::

Phần 1 của định nghĩa bảo đảm rằng các tích phân trên các khoảng bị chặn tồn tại. Cận của $f$ xử lý các đỉnh, còn mômen bậc hai xử lý các đuôi. Từ đây đến hết cuốn sách, mọi mật độ đều thuần, trừ khi có nói khác. Các mật độ đều, mũ và chuẩn là các mật độ thuần. @exr:gchn-infinite-value xét các mật độ không thuần, và ở đó $h$ có thể bằng $-\infty$.

::: check chk:gchn-entropy
1. Tính $h(X)$ cho phân phối đều trên $[0, 1]$. Giá trị này nói gì về một số được làm tròn với 10 chữ số nhị phân sau dấu chấm?
2. Một biến chuẩn có phương sai $4$. Tính $h(X)$ theo hai cách, bằng @eq:gchn-normal-entropy và bằng @prop:gchn-scaling.
3. Độ dài của các con vít, đo bằng milimét, có mật độ $f$, và $h(X) = -2$. Điều này có thể xảy ra không? Giá trị là bao nhiêu nếu ta đo bằng micrômét?
4. Mật độ $\frac1{x^2}$ trên $[1, \infty)$ vi phạm điều kiện nào trong ba điều kiện của @def:gchn-tame?
:::
