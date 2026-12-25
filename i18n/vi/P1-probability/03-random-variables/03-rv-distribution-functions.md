---
title: Hàm phân phối
source: content/P1-probability/03-random-variables/03-rv-distribution-functions.md
source_hash: "8791e870"
translator: agent
reviewed_by: ""
---

Một phân phối là một hàm trên mọi tập Borel, và phần lớn các tập Borel rất khó mô tả. Một hàm của một biến thực thì dễ xử lý hơn nhiều: ta có thể vẽ đồ thị của nó, tính toán với nó và lưu nó trong một bảng. Liệu một hàm như vậy có chứa được toàn bộ phân phối không? Xét các nửa đường thẳng $(-\infty, x]$. Xác suất $\mathbb{P}(X \le x)$ của chúng tạo thành một hàm của $x$, và mục này chứng tỏ rằng hàm đó chứa mọi thông tin.

## Định nghĩa và ba ví dụ

::: definition def:distribution-function (Hàm phân phối)
**Hàm phân phối** của một biến ngẫu nhiên $X$ là hàm $F_X : \mathbb{R} \to [0, 1]$ cho bởi
$$ F_X(x) = \mathbb{P}(X \le x) = \mu_X\big((-\infty, x]\big) . $$
Nhiều sách gọi nó là hàm phân phối tích lũy, viết tắt là cdf. Ta viết $F$ thay cho $F_X$ khi chỉ có một biến ngẫu nhiên đang được xét.
:::

::: lean def:distribution-function
:::

Cho $X$ là số lần ra mặt ngửa trong ba lần tung một đồng xu cân đối. Với $x < 0$, biến cố $\{X \le x\}$ là rỗng, nên $F(x) = 0$. Với $0 \le x < 1$, nó là $\{X = 0\}$, nên $F(x) = \frac18$. Với $1 \le x < 2$, nó là $\{X \le 1\}$, có xác suất $\frac18 + \frac38 = \frac48$. Tiếp theo $F(x) = \frac78$ trên $[2, 3)$, và $F(x) = 1$ với $x \ge 3$. @fig:rv-cdf-discrete vẽ đồ thị: một bậc thang nhảy lên tại các giá trị của $X$. Độ lớn của mỗi bước nhảy là xác suất của giá trị đó.

::: figure fig:rv-cdf-discrete {fig=p1-cdf-discrete width=0.8}
Hàm phân phối của số lần ra mặt ngửa trong ba lần tung. Nó nhảy tại 0, 1, 2 và 3 một lượng $\frac18$, $\frac38$, $\frac38$ và $\frac18$. Tại mỗi bước nhảy, giá trị của $F$ là giá trị ở trên (chấm đặc), không phải giá trị ở dưới (chấm rỗng).
:::

Với một điểm $\omega$ đều trên $[0, 1]$ và $X(\omega) = \omega$, ta được $F(x) = \mathbb{P}([0, x]) = x$ với $0 \le x \le 1$, với $F = 0$ ở bên trái và $F = 1$ ở bên phải. Để có một thời gian chờ, lấy cùng điểm $\omega$ đó trong $[0, 1)$ và đặt $T(\omega) = -\ln(1 - \omega)$. Với $t \ge 0$, biến cố $\{T \le t\}$ là $\{1 - \omega \ge e^{-t}\} = [0, 1 - e^{-t}]$, nên
$$ F_T(t) = 1 - e^{-t} \quad (t \ge 0), \qquad F_T(t) = 0 \quad (t < 0) . $$
@fig:rv-cdf-continuous vẽ hai đồ thị đó. Chúng không có bước nhảy, vì không trị riêng lẻ nào có xác suất dương. Ta gọi $T$ là một thời gian chờ với cường độ 1. Chương 6 giải thích vì sao nó mô hình hóa một thời gian chờ không có trí nhớ, chẳng hạn thời gian chờ một tiếng tách của máy đếm Geiger.

::: figure fig:rv-cdf-continuous {fig=p1-cdf-continuous width=1.0}
Hai hàm phân phối không có bước nhảy. (a) Một điểm đều trên $[0, 1]$: $F(x) = x$ trên $[0, 1]$. (b) Thời gian chờ $T$ với $F(t) = 1 - e^{-t}$ khi $t \ge 0$; hàm này tiến dần đến 1 nhưng không bao giờ đạt tới 1.
:::

Ví dụ thứ ba trộn lẫn hai loại trên. Một đèn giao thông xanh trong 1 phút và đỏ trong 2 phút, và bạn đến vào một thời điểm đều trong chu kỳ 3 phút. Nếu đèn xanh, bạn chờ $W = 0$. Nếu đèn đỏ, bạn chờ đến khi đèn chuyển xanh, và thời gian chờ đều trên $[0, 2]$. Vậy $\mathbb{P}(W = 0) = \frac13$, và với $0 \le w \le 2$, bạn chờ không quá $w$ phút khi đèn xanh hoặc khi pha đỏ còn lại không quá $w$ phút:
$$ F_W(w) = \frac13 + \frac{w}{3} \qquad (0 \le w \le 2) . $$
@fig:rv-cdf-mixed cho thấy một bước nhảy $\frac13$ tại 0, sau đó là một đoạn dốc đi lên đến 1 tại $w = 2$.

::: figure fig:rv-cdf-mixed {fig=p1-cdf-mixed width=0.8}
Thời gian chờ $W$ ở một đèn giao thông xanh trong 1 phút và đỏ trong 2 phút. Hàm phân phối nhảy một lượng $\mathbb{P}(W = 0) = \frac13$ tại 0, sau đó tăng theo một đường thẳng đến 1 tại $w = 2$.
:::

## Các tính chất của hàm phân phối

Cả ba đồ thị đều đi lên từ 0 đến 1, và tại mỗi bước nhảy giá trị của hàm nằm ở bậc trên. Các tính chất này đúng với mọi biến ngẫu nhiên. Với một hàm không giảm $F$, giới hạn bên trái và giới hạn bên phải tồn tại tại mọi điểm (N1, Chương 5), và ta viết $F(x-) = \lim_{y \uparrow x} F(y)$.

::: theorem thm:cdf-properties (Các tính chất của hàm phân phối)
Cho $F$ là hàm phân phối của một biến ngẫu nhiên $X$. Khi đó:

1. $F$ không giảm: $x \le y$ kéo theo $F(x) \le F(y)$;
2. $F$ liên tục bên phải: $\lim_{y \downarrow x} F(y) = F(x)$ với mọi $x$;
3. $\lim_{x \to -\infty} F(x) = 0$ và $\lim_{x \to +\infty} F(x) = 1$;
4. $F(x-) = \mathbb{P}(X < x)$, nên bước nhảy của $F$ tại $x$ là $F(x) - F(x-) = \mathbb{P}(X = x)$.
:::

::: proof
1. Nếu $x \le y$ thì $\{X \le x\} \subseteq \{X \le y\}$, và tính đơn điệu của xác suất (@thm:probability-properties) cho $F(x) \le F(y)$.

2. Vì $F$ không giảm nên giới hạn bên phải tồn tại, và nó bằng giới hạn dọc theo dãy $x + \frac1n$. Các biến cố $\{X \le x + \frac1n\}$ giảm khi $n$ tăng, và giao của chúng là $\{X \le x\}$: một số không vượt quá $x + \frac1n$ với mọi $n$ thì không vượt quá $x$. Tính liên tục từ trên (@thm:continuity-of-probability) cho $F(x + \frac1n) \to F(x)$.

3. Các biến cố $\{X \le -n\}$ giảm về $\varnothing$, vì mỗi số thực $X(\omega)$ đều lớn hơn $-n$ khi $n$ đủ lớn. Vậy $F(-n) \to \mathbb{P}(\varnothing) = 0$, và vì $F$ không giảm, $F(x) \to 0$ khi $x \to -\infty$. Tương tự, các biến cố $\{X \le n\}$ tăng lên $\Omega$, và tính liên tục từ dưới cho $F(n) \to 1$.

4. Các biến cố $\{X \le x - \frac1n\}$ tăng, và hợp của chúng là $\{X < x\}$. Tính liên tục từ dưới cho $F(x - \frac1n) \to \mathbb{P}(X < x)$, và giới hạn này là $F(x-)$. Khi đó $\mathbb{P}(X = x) = \mathbb{P}(X \le x) - \mathbb{P}(X < x) = F(x) - F(x-)$.
:::

::: lean thm:cdf-properties
:::

Phần 4 nói rằng $F$ liên tục tại $x$ khi và chỉ khi $\mathbb{P}(X = x) = 0$. Thời gian chờ $T$ có hàm $F$ liên tục, nên mỗi trị riêng lẻ có xác suất 0, giống như điểm đều của Chương 1.

## Xác suất của các khoảng

Hàm phân phối cho xác suất của mọi khoảng, bằng cách lấy hiệu và dùng @thm:cdf-properties. Với $a < b$:
$$ \mathbb{P}(a < X \le b) = F(b) - F(a), \qquad \mathbb{P}(X > a) = 1 - F(a), $$
$$ \mathbb{P}(a \le X \le b) = F(b) - F(a-), \qquad \mathbb{P}(a < X < b) = F(b-) - F(a), $$
$$ \mathbb{P}(a \le X < b) = F(b-) - F(a-) . $$
Công thức thứ nhất đúng vì $\{X \le b\}$ là hợp rời nhau của $\{X \le a\}$ và $\{a < X \le b\}$. Các công thức còn lại suy ra theo cùng cách đó, cùng với phần 4. Khi $F$ liên tục, bốn khoảng có hai đầu mút $a$ và $b$ đều có xác suất $F(b) - F(a)$.

::: example ex:rv-traffic-light (Ví dụ mẫu: đèn giao thông)
Với thời gian chờ $W$ của @fig:rv-cdf-mixed, tìm xác suất để bạn chờ không quá một phút, xác suất để bạn có phải chờ nhưng không quá một phút, và xác suất để bạn chờ hơn 90 giây.

Không quá một phút: $\mathbb{P}(W \le 1) = F(1) = \frac13 + \frac13 = \frac23$. Có phải chờ nhưng không quá một phút: $\mathbb{P}(0 < W \le 1) = F(1) - F(0) = \frac23 - \frac13 = \frac13$. Hơn 90 giây: $\mathbb{P}(W > 1.5) = 1 - F(1.5) = 1 - \frac{1 + 1.5}{3} = \frac16$. Kiểm tra trực tiếp kết quả cuối: bạn đến trong nửa phút đầu của pha đỏ, một khoảng thời gian dài 0.5 phút trong chu kỳ 3 phút.
:::

## Hàm phân phối xác định phân phối

Hàm $F_X$ cho xác suất của mọi khoảng. Nó có cho $\mu_X(B)$ với mọi tập Borel $B$ không? Có. Trước hết ta phát biểu định lý của lý thuyết độ đo mà ta cần.

::: theorem thm:rv-uniqueness (Tính duy nhất của một xác suất trên trục số)
Cho $\mu$ và $\nu$ là các độ đo xác suất trên $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ với $\mu((-\infty, x]) = \nu((-\infty, x])$ với mọi $x \in \mathbb{R}$. Khi đó $\mu(B) = \nu(B)$ với mọi tập Borel $B$.
:::

::: lean thm:rv-uniqueness
:::

Ta không chứng minh định lý này ở đây. Nó suy ra từ một kết quả tổng quát về tính duy nhất của độ đo, vì các nửa đường thẳng đóng với phép giao và sinh ra $\mathcal{B}(\mathbb{R})$, và N6 chứng minh đầy đủ kết quả đó. Đây là một sự kiện cùng loại với phần “duy nhất” của @thm:uniform-interval-exists. Billingsley (1995) trình bày chứng minh trong khung cảnh xác suất [@billingsley1995].

::: theorem thm:cdf-determines-distribution (Hàm phân phối xác định phân phối)
Cho $X$ và $Y$ là các biến ngẫu nhiên, có thể trên các không gian xác suất khác nhau. Nếu $F_X(x) = F_Y(x)$ với mọi $x \in \mathbb{R}$ thì $\mu_X = \mu_Y$, tức là $\mathbb{P}(X \in B) = \mathbb{P}(Y \in B)$ với mọi tập Borel $B$.
:::

::: proof
Theo @prop:rv-distribution-is-probability, các phân phối $\mu_X$ và $\mu_Y$ là các độ đo xác suất trên $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$, và $\mu_X((-\infty, x]) = F_X(x) = F_Y(x) = \mu_Y((-\infty, x])$ với mọi $x$. Theo @thm:rv-uniqueness, $\mu_X = \mu_Y$.
:::

::: lean thm:cdf-determines-distribution
:::

Không cần định lý duy nhất, ta vẫn đi được khá xa: các công thức cho khoảng ở trên chứng tỏ bằng tính toán trực tiếp rằng $\mu_X$ và $\mu_Y$ trùng nhau trên mọi khoảng và trên mọi hợp hữu hạn các khoảng rời nhau. @exr:rv-cdf-determines yêu cầu bạn làm điều này. Định lý bổ sung tất cả các tập Borel còn lại.

Có một chiều ngược lại: mọi hàm có các tính chất 1, 2 và 3 của @thm:cdf-properties đều là hàm phân phối của một biến ngẫu nhiên nào đó. Ta chứng minh điều này ở @sec:rv-quantiles bằng hàm phân vị. Như vậy một phân phối trên trục số, một biến ngẫu nhiên khi chỉ xét đến phân phối của nó, và một hàm không giảm, liên tục bên phải, đi từ 0 đến 1, là ba cách nhìn của cùng một đối tượng.

::: pitfall pit:rv-less-or-equal (Nhỏ hơn, hay nhỏ hơn hoặc bằng?)
Khi có một bước nhảy tại $x$, hai số $\mathbb{P}(X \le x)$ và $\mathbb{P}(X < x)$ khác nhau. Với số lần ra mặt ngửa trong ba lần tung, $\mathbb{P}(X \le 1) = \frac12$ nhưng $\mathbb{P}(X < 1) = \frac18$. Vì vậy hãy đọc kỹ từng công thức, và kiểm tra tại các bước nhảy. Một số sách, chủ yếu là sách cũ, định nghĩa $F(x) = \mathbb{P}(X < x)$. Hàm $F$ của họ liên tục bên trái, và các công thức cho khoảng của họ thay đổi ở các đầu mút.
:::

::: check chk:rv-distribution-functions
1. Một biến ngẫu nhiên nhận các giá trị 1, 2 và 4 với các xác suất $\frac12$, $\frac13$ và $\frac16$. Vẽ hàm phân phối của nó, và tìm $F(3)$, $F(4)$ và $F(4-)$.
2. Với thời gian chờ có $F(t) = 1 - e^{-t}$, tìm $\mathbb{P}(1 < T \le 2)$ và số $t$ sao cho $\mathbb{P}(T > t) = \frac12$.
3. Hàm $G(x) = \frac12 + \frac1\pi \arctan x$ có phải là một hàm phân phối không? Hàm $H(x) = \frac12 (1 + \sin x)$ thì sao?
:::
