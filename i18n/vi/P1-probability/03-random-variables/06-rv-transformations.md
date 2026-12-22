---
title: Hàm của một biến ngẫu nhiên
source: content/P1-probability/03-random-variables/06-rv-transformations.md
source_hash: "a7317723"
translator: agent
reviewed_by: ""
---

Một xưởng đo chiều dài $X$ của một chi tiết theo xentimét, còn bản báo cáo ghi nó theo milimét, tức là $10X$. Một nhà vật lý biết tốc độ $V$ của một hạt và muốn biết năng lượng $\frac12 m V^2$ của nó. Trong cả hai trường hợp, một biến ngẫu nhiên mới $Y = g(X)$ được tạo ra từ một biến ngẫu nhiên cũ, và ta muốn tìm phân phối của $Y$ từ phân phối của $X$.

## Biến mới là một biến ngẫu nhiên

Câu hỏi đầu tiên là $g(X)$ có phải là một biến ngẫu nhiên hay không. Với $Y = g(X)$, biến cố $\{Y \le y\}$ là $\{X \in B\}$ với $B = g^{-1}((-\infty, y])$, tức là [[preimage]] của một nửa đường thẳng. Vậy chỉ cần mỗi tập $B$ như thế là một tập mà trên đó $\mathbb{P}(X \in B)$ có nghĩa.

::: proposition prop:rv-function-of-rv (Hàm của một biến ngẫu nhiên)
Cho $X$ là một biến ngẫu nhiên và $g : \mathbb{R} \to \mathbb{R}$. Nếu $g$ liên tục, hoặc đơn điệu, thì $g(X)$ là một biến ngẫu nhiên.
:::

::: proof
Xét [[composition]] $g \circ X$, một hàm trên $\Omega$. Theo @prop:rv-halflines, chỉ cần chứng minh $\{g(X) \le y\}$ là một biến cố với mọi $y$. Đặt $B = g^{-1}((-\infty, y])$, khi đó $\{g(X) \le y\} = X^{-1}(B)$. Vì $X$ là một biến ngẫu nhiên nên $X^{-1}(B)$ là một biến cố mỗi khi $B$ là một tập Borel.

Nếu $g$ không giảm và $x \in B$ thì mỗi $x' < x$ thỏa mãn $g(x') \le g(x) \le y$, nên $x' \in B$. Vậy $B$ là một khoảng không bị chặn bên trái, hoặc là $\emptyset$, hoặc là $\mathbb{R}$. Với $g$ không tăng, cùng lập luận đó cho một khoảng không bị chặn bên phải. Các khoảng là tập Borel.

Nếu $g$ liên tục thì phần bù $U = g^{-1}((y, \infty))$ của $B$ là một tập mở, và mỗi tập con mở của $\mathbb{R}$ là một hợp đếm được của các khoảng mở có đầu mút hữu tỉ. Vậy $U$ là một tập Borel, và $B$ cũng vậy.
:::

::: lean prop:rv-function-of-rv
:::

Một hàm liên tục trừ tại hữu hạn điểm, chẳng hạn hàm phần nguyên $\lfloor x \rfloor$, cũng cho một biến ngẫu nhiên: chia $\mathbb{R}$ thành hữu hạn khoảng và dùng lập luận trên cho từng khoảng.

## Trước hết là hàm phân phối

Phương pháp an toàn là tìm $F_Y$ từ định nghĩa: viết $\{Y \le y\}$ thành một biến cố về $X$, rồi tính xác suất của nó. Trường hợp đơn giản nhất là một ánh xạ tuyến tính.

::: example ex:rv-linear (Đổi thang đo tuyến tính)
Cho $Y = aX + b$ với $a > 0$. Khi đó $\{Y \le y\} = \{X \le \frac{y - b}{a}\}$, nên
$$ F_Y(y) = F_X\left(\frac{y - b}{a}\right) . $$
Nếu $X$ có một mật độ liên tục $f_X$ thì theo quy tắc lấy [[derivative]] của hàm hợp, $f_Y(y) = \frac{1}{a} f_X\left(\frac{y - b}{a}\right)$. Với chi tiết được đo theo xentimét, $Y = 10X$ có mật độ $\frac{1}{10} f_X(\frac{y}{10})$: đồ thị rộng gấp mười lần và thấp đi mười lần, nên diện tích vẫn bằng 1.
:::

Với $a < 0$, bất đẳng thức đổi chiều: $\{Y \le y\} = \{X \ge \frac{y - b}{a}\}$, và @exr:rv-linear-density yêu cầu tìm $F_Y$ và $f_Y$ trong trường hợp này.

::: example ex:rv-square (Bình phương của một điểm đều)
Cho $X$ đều trên $[-1, 1]$, với mật độ $\frac12$ trên đó, và đặt $Y = X^2$. Với $0 < y \le 1$,
$$ F_Y(y) = \mathbb{P}(-\sqrt{y} \le X \le \sqrt{y}) = \frac{2\sqrt{y}}{2} = \sqrt{y} . $$
Vậy $F_Y = 0$ trên $(-\infty, 0]$, $F_Y(y) = \sqrt{y}$ trên $[0, 1]$, và $F_Y = 1$ trên $[1, \infty)$. Hàm này liên tục, có đạo hàm liên tục trừ tại 0 và 1, nên theo @prop:rv-density-facts,
$$ f_Y(y) = \frac{1}{2\sqrt{y}} \qquad \text{với } 0 < y < 1 , $$
và $f_Y = 0$ ở ngoài. @fig:rv-density-transform giải thích vì sao: hai mảnh của trục $x$ đi đến mỗi mảnh của trục $y$, và gần $y = 0$ ánh xạ ép một mảnh dài thành một mảnh ngắn.
:::

::: figure fig:rv-density-transform {fig=p1-density-transform width=1.0}
Bình phương $Y = X^2$ của một điểm $X$ đều trên $[-1, 1]$. (a) Mật độ $f_X = \frac12$ trên $[-1, 1]$, với tập $\{X^2 \le \frac14\} = \{-\frac12 \le X \le \frac12\}$ được tô. (b) Ánh xạ $x \mapsto x^2$ đưa cả hai nửa được tô vào $[0, \frac14]$. (c) Mật độ $f_Y(y) = \frac{1}{2\sqrt y}$, với cùng xác suất $\frac12$ được tô trên $[0, \frac14]$.
:::

## Công thức đổi biến

Khi $g$ đơn điệu ngặt và trơn, phương pháp hàm phân phối cho một công thức chung cho mọi trường hợp.

::: theorem thm:density-transform (Mật độ của một hàm đơn điệu)
Cho $X$ có một mật độ $f_X$ bằng 0 ở ngoài một khoảng mở $I$ và liên tục trên $I$. Cho $g : I \to \mathbb{R}$ có đạo hàm liên tục với $g'(x) \neq 0$ với mọi $x \in I$. Đặt $J = g(I)$ và gọi $h : J \to I$ là [[inverse-function]] của $g$. Khi đó $Y = g(X)$ có mật độ
$$ f_Y(y) = f_X(h(y)) \, \lvert h'(y) \rvert \qquad \text{với } y \in J , $$
và $f_Y(y) = 0$ với $y \notin J$.
:::

::: proof
Vì $g'$ liên tục và không bao giờ bằng 0 trên khoảng $I$ nên theo định lý giá trị trung gian (N1, Chương 5), đạo hàm này giữ nguyên một dấu. Do đó $g$ đơn điệu ngặt và là một [[injective]], $J$ là một khoảng mở, và $h$ có đạo hàm liên tục $h'(y) = 1 / g'(h(y))$ (N1, Chương 7).

Giả sử $g$ tăng, và cố định $y \in J$ cùng một điểm $c \in I$. Khi đó $\{Y \le y\} = \{X \le h(y)\}$, nên
$$ F_Y(y) = \mathbb{P}(X \le c) + \int_c^{h(y)} f_X(x) \, dx = \mathbb{P}(X \le c) + \int_{g(c)}^{y} f_X(h(s)) \, h'(s) \, ds , $$
nhờ phép đổi biến $x = h(s)$ (N1, Chương 12). Hàm dưới dấu tích phân liên tục trên $J$, nên theo định lý cơ bản, $F_Y$ có đạo hàm $f_X(h(y)) h'(y)$ trên $J$. Phía dưới $J$ thì $F_Y = 0$, và phía trên $J$ thì $F_Y = 1$.

Nếu $g$ giảm thì $\{Y \le y\} = \{X \ge h(y)\}$, và các bước tương tự cho đạo hàm $-f_X(h(y)) h'(y)$, với $h' < 0$. Trong cả hai trường hợp, đạo hàm bằng $f_X(h(y)) \lvert h'(y) \rvert$.

Hàm $F_Y$ liên tục trên $\mathbb{R}$: bên trong $J$ nó khả vi, và tại một đầu mút của $J$ nó dần tới 0 hoặc 1 nhờ tính liên tục của xác suất. Nó có đạo hàm liên tục trừ tại nhiều nhất hai đầu mút của $J$, nên theo chiều ngược lại trong @prop:rv-density-facts, đạo hàm này là một mật độ của $Y$.
:::

::: lean thm:density-transform
:::

Thừa số $\lvert h'(y) \rvert$ là hệ số giãn của ánh xạ. Ở chỗ $g$ ép một khoảng dài thành một khoảng ngắn, cùng một lượng xác suất nằm trên một độ dài nhỏ hơn, nên mật độ tăng lên. Một cách kiểm tra tốt cho kết quả là xem tích phân của nó có bằng 1 không.

::: example ex:rv-exponential-from-uniform (Ví dụ mẫu: phân phối mũ từ phân phối đều)
Cho $U$ đều trên $(0, 1)$, cho $\lambda > 0$, và đặt $Y = -\frac{1}{\lambda} \ln U$. Tìm phân phối của $Y$.

Ở đây $I = (0, 1)$ và $g(u) = -\frac{1}{\lambda} \ln u$ có $g'(u) = -\frac{1}{\lambda u} < 0$. Hàm này biến $I$ thành $J = (0, \infty)$, với hàm ngược $h(y) = e^{-\lambda y}$ và $h'(y) = -\lambda e^{-\lambda y}$. Theo @thm:density-transform, với $y > 0$,
$$ f_Y(y) = 1 \cdot \lvert -\lambda e^{-\lambda y} \rvert = \lambda e^{-\lambda y} , $$
và $f_Y = 0$ với $y \le 0$. Vậy $Y$ có phân phối mũ với cường độ $\lambda$. Do đó một máy tính sinh được các số đều thì cũng sinh được các số có phân phối mũ, và @sec:rv-quantiles biến ý tưởng này thành một phương pháp tổng quát.
:::

## Biến ngẫu nhiên rời rạc

Với $X$ rời rạc, không có đạo hàm nào phải tính, và phương pháp ngắn hơn. Nếu $X$ nhận các giá trị $x_1, x_2, \ldots$ thì $Y = g(X)$ nhận các giá trị $g(x_k)$, và
$$ p_Y(y) = \sum_{k \,:\, g(x_k) = y} p_X(x_k) . $$
Chẳng hạn, nếu $X$ đều trên $\{-2, -1, 0, 1, 2\}$ thì $X^2$ có $p(0) = \frac15$, $p(1) = \frac25$ và $p(4) = \frac25$. Các giá trị của $X$ có cùng ảnh thì gộp xác suất của chúng lại.

::: pitfall pit:rv-transform-branches (Quên hệ số giãn, hoặc quên nhánh thứ hai)
Một đáp số sai thường gặp cho $Y = X^2$ ở trên là $f_Y(y) = f_X(\sqrt y) = \frac12$. Đáp số này bỏ sót hai thứ. Nó thiếu thừa số $\lvert h'(y) \rvert = \frac{1}{2\sqrt{y}}$, và thiếu cả nhánh $x = -\sqrt{y}$. @thm:density-transform chỉ đúng khi $g$ là một đối một. Với mọi $g$ khác, hãy quay lại $F_Y$, hoặc chia miền xác định thành các mảnh mà trên đó $g$ đơn điệu rồi cộng các kết quả lại.
:::

::: check chk:rv-transformations
1. Cho $X$ đều trên $[0, 1]$. Tìm mật độ của $Y = 3X + 2$.
2. Cho $X$ có phân phối mũ với cường độ 1. Tìm hàm phân phối của $\sqrt{X}$.
3. Cho $X$ nhận các giá trị $-1, 0, 1, 2$ với các xác suất $0.1, 0.2, 0.3, 0.4$. Tìm hàm khối xác suất của $\lvert X \rvert$.
:::
