---
title: Đạo hàm như một ánh xạ tuyến tính
source: content/N3-real-analysis/11-banach-derivatives/01-bder-frechet.md
source_hash: "b7b896f6"
translator: agent
reviewed_by: ""
---

N1 định nghĩa đạo hàm của $f$ tại $a$ là giới hạn của các tỉ sai phân $(f(a + h) - f(a))/h$ (@def:derivative). Trong một không gian định chuẩn ta không thể chia cho một vectơ $h$, nên ta dùng dạng tương đương của @prop:linear-approximation: số $f'(a)$ cho ánh xạ tuyến tính $h \mapsto f'(a) h$, và
$$ f(a + h) = f(a) + f'(a) h + o(h) \qquad \text{khi } h \to 0 . $$
Dạng này có nghĩa cho các ánh xạ giữa các không gian định chuẩn. Trong chương này $X$, $Y$ và $Z$ là các không gian định chuẩn thực, và $L(X, Y)$ là không gian định chuẩn các ánh xạ tuyến tính bị chặn $X \to Y$ với chuẩn toán tử (@def:nsp-operator-norm).

## Định nghĩa

::: definition def:bder-frechet (Đạo hàm Fréchet)
Cho $U \subseteq X$ mở, cho $f \colon U \to Y$, và cho $a \in U$. Ánh xạ $f$ khả vi tại $a$ khi có một ánh xạ tuyến tính bị chặn $A \in L(X, Y)$ với
$$ \lim_{h \to 0} \frac{\lVert f(a + h) - f(a) - A h \rVert}{\lVert h \rVert} = 0 . $$ {#eq:bder-frechet}
Khi đó $A$ là **đạo hàm Fréchet** của $f$ tại $a$, và ta viết $Df(a) = A$. Ánh xạ $f$ khả vi trên $U$ khi nó khả vi tại mỗi điểm của $U$.
:::

::: lean def:bder-frechet
:::

Giới hạn được lấy trên các $h \ne 0$ trong $X$ với $a + h \in U$, và $U$ chứa một hình cầu quanh $a$. Nói bằng lời, phần dư $r(h) = f(a + h) - f(a) - A h$ thỏa mãn $\lVert r(h) \rVert \le \varepsilon \lVert h \rVert$ với $\lVert h \rVert < \delta$. Vậy với mỗi $\varepsilon > 0$, đồ thị của phần dư nằm trong hình nón độ dốc $\varepsilon$ gần $h = 0$, như @fig:bder-remainder cho thấy với hàm sin.

::: figure fig:bder-remainder {fig=n3-bder-remainder width=0.6}
Phần dư $r(h) = \sin(1 + h) - \sin 1 - h \cos 1$ của hàm sin tại $a = 1$, với các hình nón $|y| \le \varepsilon |h|$ cho $\varepsilon = 0.4$ và $0.2$. Phần dư rời hình nón rộng hơn tại $h = 0.85$, và rời hình nón hẹp hơn tại $h = 0.44$ và $h = -0.55$. Mỗi hình nón, dù hẹp đến đâu, đều chứa đồ thị gần $0$.
:::

Với $X = Y = \mathbb{R}$, các ánh xạ tuyến tính bị chặn là các ánh xạ $h \mapsto c h$, và @eq:bder-frechet nói rằng $f'(a) = c$. Với $X = \mathbb{R}^n$ và $Y = \mathbb{R}^m$, mỗi ánh xạ tuyến tính đều bị chặn và mọi chuẩn đều tương đương (@cor:nsp-finite-dim). Khi đó định nghĩa chính là đạo hàm toàn phần của N2, và $Df(a)$ có ma trận Jacobi. Có hai điều thay đổi trong không gian vô hạn chiều. Một ánh xạ tuyến tính không nhất thiết bị chặn, nên định nghĩa đòi hỏi một ánh xạ bị chặn. Và hai chuẩn trên cùng một không gian không nhất thiết tương đương. Một ánh xạ có thể khả vi đối với một chuẩn mà không khả vi đối với chuẩn khác, như @exr:bder-superposition-l1 cho thấy. Các chuẩn tương đương cho cùng các đạo hàm, vì chúng chỉ thay đổi thương trong @eq:bder-frechet bởi các thừa số bị chặn.

::: proposition prop:bder-unique (Đạo hàm là duy nhất)
Cho $f \colon U \to Y$ khả vi tại $a \in U$. Khi đó ánh xạ $A$ trong @eq:bder-frechet là duy nhất, và $f$ liên tục tại $a$.
:::

::: proof
Cho $A$ và $B$ cùng thỏa mãn @eq:bder-frechet. Theo bất đẳng thức tam giác,
$$ \lVert (A - B) h \rVert \le \lVert f(a + h) - f(a) - A h \rVert + \lVert f(a + h) - f(a) - B h \rVert , $$
nên $\lVert (A - B) h \rVert / \lVert h \rVert \to 0$ khi $h \to 0$. Cố định $v \ne 0$ và đặt $h = t v$ với $t > 0$ nhỏ. Thương bằng $\lVert (A - B) v \rVert / \lVert v \rVert$ với mọi $t$, nên nó bằng $0$, và $Av = Bv$. Về tính liên tục, cận $\lVert f(a + h) - f(a) \rVert \le \lVert A \rVert \, \lVert h \rVert + \lVert r(h) \rVert$ tiến tới $0$ cùng với $h$.
:::

::: lean prop:bder-unique
:::

Chứng minh dùng việc $U$ mở: các điểm $a + tv$ nằm trong $U$ với $t$ nhỏ. Cùng lập luận đó cho thấy một ánh xạ tuyến tính bị chặn $A$ với $\lVert A h \rVert / \lVert h \rVert \to 0$ là ánh xạ không.

## Ánh xạ tuyến tính và song tuyến tính

Các ví dụ đầu tiên có phần dư mà ta tính được chính xác. Trên một tích $X \times Y$ ta dùng chuẩn $\lVert (x, y) \rVert = \max(\lVert x \rVert, \lVert y \rVert)$. Một ánh xạ $b \colon X \times Y \to Z$ là một ánh xạ song tuyến tính bị chặn khi nó tuyến tính theo từng biến và có một hằng số $C$ với $\lVert b(x, y) \rVert \le C \lVert x \rVert \, \lVert y \rVert$.

::: example ex:bder-linear-bilinear (Ánh xạ tuyến tính và song tuyến tính)
1. Một ánh xạ hằng có đạo hàm $0$ tại mỗi điểm.
2. Một ánh xạ $A \in L(X, Y)$ có $DA(a) = A$ tại mỗi $a$, vì $A(a + h) - A a - A h = 0$. Chẳng hạn, tích phân $f \mapsto \int_0^1 f$ là đạo hàm của chính nó trên $C[0, 1]$.
3. Một ánh xạ song tuyến tính bị chặn $b$ có đạo hàm
$$ Db(x, y)(h, k) = b(h, y) + b(x, k) . $$ {#eq:bder-bilinear}
Tính song tuyến tính cho $b(x + h, y + k) - b(x, y) - b(h, y) - b(x, k) = b(h, k)$, và $\lVert b(h, k) \rVert \le C \lVert (h, k) \rVert^2$. Ánh xạ trong @eq:bder-bilinear tuyến tính theo $(h, k)$ và bị chặn bởi $C (\lVert x \rVert + \lVert y \rVert) \, \lVert (h, k) \rVert$.
4. Các ánh xạ song tuyến tính bị chặn gồm có tích $(f, g) \mapsto fg$ của $C[0, 1]$ với $C = 1$, tích vô hướng của $\mathbb{R}^n$, và phép hợp $(S, T) \mapsto ST$ từ $L(Y, Z) \times L(X, Y)$ vào $L(X, Z)$, với $C = 1$ theo @thm:nsp-bounded-continuous.
:::

Với tích các hàm, @eq:bder-bilinear là quy tắc đạo hàm tích $D(fg) = (Df) g + f (Dg)$ dưới một dạng mới. Với phép hợp các toán tử, nó nói rằng đạo hàm của $(S, T) \mapsto ST$ là $(H, K) \mapsto HT + SK$. Thứ tự các thừa số là quan trọng, vì các toán tử không nhất thiết giao hoán.

## Nghịch đảo của một toán tử

Một toán tử $A \in L(X, Y)$ khả nghịch khi nó là một song ánh và nghịch đảo của nó bị chặn. Ký hiệu $\operatorname{GL}(X, Y)$ là tập các toán tử khả nghịch. Với $X = Y = \mathbb{R}$, đây là các số $a \ne 0$, và đạo hàm của $a \mapsto 1/a$ là $h \mapsto -h/a^2$. Cùng công thức đó đúng cho các toán tử, với các thừa số ở hai bên.

::: proposition prop:bder-inverse-operators (Toán tử nghịch đảo) {lean="none: thư viện này chỉ có kết quả cho toán tử từ một không gian vào chính nó, chưa có cho hai không gian khác nhau"}
Cho $X$ và $Y$ là các không gian Banach, và cho $A \in \operatorname{GL}(X, Y)$ với $\beta = \lVert A^{-1} \rVert$.

1. Mỗi $B \in L(X, Y)$ với $\lVert B - A \rVert < 1/\beta$ đều khả nghịch, và $\lVert B^{-1} \rVert \le \beta / (1 - \beta \lVert B - A \rVert)$. Vậy $\operatorname{GL}(X, Y)$ mở trong $L(X, Y)$.
2. Ánh xạ $\operatorname{inv}(B) = B^{-1}$ trên $\operatorname{GL}(X, Y)$ khả vi tại $A$, với
$$ D \operatorname{inv}(A) H = -A^{-1} H A^{-1} \qquad \text{với } H \in L(X, Y) . $$ {#eq:bder-inverse-derivative}
3. Ánh xạ $\operatorname{inv}$ liên tục.
:::

::: proof
1. Đặt $T = A^{-1}(A - B) \in L(X)$. Khi đó $B = A(I - T)$ và $\lVert T \rVert \le \beta \lVert A - B \rVert < 1$. Theo @prop:cmap-neumann, toán tử $I - T$ có một nghịch đảo bị chặn với chuẩn nhiều nhất là $1/(1 - \lVert T \rVert)$. Vậy $B$ có nghịch đảo bị chặn $(I - T)^{-1} A^{-1}$, với chuẩn nhiều nhất là $\beta/(1 - \beta \lVert B - A \rVert)$.

2. Cho $\lVert H \rVert \le 1/(2\beta)$ và $B = A + H$. Theo phần 1, $B$ khả nghịch với $\lVert B^{-1} \rVert \le 2\beta$. Từ $B^{-1} - A^{-1} = B^{-1}(A - B) A^{-1} = -B^{-1} H A^{-1}$ ta được
$$ B^{-1} - A^{-1} + A^{-1} H A^{-1} = (A^{-1} - B^{-1}) H A^{-1} = B^{-1} H A^{-1} H A^{-1} . $$
Chuẩn của vế phải nhiều nhất là $2\beta \cdot \beta^2 \lVert H \rVert^2$, tức là $o(\lVert H \rVert)$. Ánh xạ $H \mapsto -A^{-1} H A^{-1}$ tuyến tính với chuẩn nhiều nhất là $\beta^2$.

3. Cận $\lVert B^{-1} - A^{-1} \rVert \le 2\beta^2 \lVert H \rVert$ từ phần 2 cho tính liên tục tại $A$. Phần 3 cũng suy ra từ phần 2 và @prop:bder-unique.
:::

Với $X = Y = \mathbb{R}^n$, mệnh đề nói rằng các ma trận khả nghịch tạo thành một tập mở, và các phần tử của $B^{-1}$ phụ thuộc trơn vào các phần tử của $B$. Quy tắc Cramer cho cùng điều đó bằng định thức, nhưng định thức không tồn tại trong không gian vô hạn chiều.

::: check chk:bder-frechet
1. Chứng minh rằng $f(x) = \lVert x \rVert^2$ trên $\mathbb{R}^n$ với chuẩn Euclid có $Df(a) h = 2 a \cdot h$.
2. Cho $X = C[0, 1]$, và đặt $\delta(f) = f(\tfrac12)$. Tìm $D\delta(f)$.
3. Tính đạo hàm của $A \mapsto A^{-1}$ tại $A = I$ theo hướng $H$, và so sánh nó với chuỗi Neumann $(I + H)^{-1} = I - H + H^2 - \cdots$.
:::
