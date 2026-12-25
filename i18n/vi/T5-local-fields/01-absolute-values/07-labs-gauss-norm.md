---
title: "Chuẩn Gauss"
source: content/T5-local-fields/01-absolute-values/07-labs-gauss-norm.md
source_hash: "9257e51b"
translator: agent
reviewed_by: ""
---

## Hạng tử lớn nhất

Bây giờ xét trường hợp trường hằng số có giá trị tuyệt đối riêng của nó, như $\mathbb{Q}_2$. Một đa thức nên có độ lớn bao nhiêu? Ta chọn độ lớn của $x$, rồi lấy độ lớn của hạng tử lớn nhất.

Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes và $r > 0$ là một số thực. Với $g = a_0 + a_1x + \dots + a_nx^n \in K[x]$, ta đặt
$$ \lVert g \rVert_r = \max_{0 \leq i \leq n} \lvert a_i \rvert r^i . $$ {#eq:labs-gauss-norm}
Với $r = 1$, ta viết $\lVert g \rVert$, và đây là độ lớn lớn nhất của một hệ số.

::: example ex:labs-gauss-two (Các chuẩn của $2x^2 + x + 2$)
Lấy $K = \mathbb{Q}_2$ và $g = 2x^2 + x + 2$. Ba hạng tử có các độ lớn $\frac12$, $r$ và $\frac{r^2}{2}$. Vậy
$$ \lVert g \rVert_r = \begin{cases} \frac12 & \text{nếu } r \leq \frac12 , \\ r & \text{nếu } \frac12 \leq r \leq 2 , \\ \frac{r^2}{2} & \text{nếu } r \geq 2 . \end{cases} $$
Tại $r = \frac12$, các hạng tử $2$ và $x$ có cùng độ lớn, và tại $r = 2$ thì các hạng tử $x$ và $2x^2$ có cùng độ lớn. Với mọi $r$ khác, có đúng một hạng tử lớn nhất. Theo thang lôgarit, chuẩn là một đường gấp khúc gồm ba đoạn thẳng với các hệ số góc $0$, $1$, $2$ (@fig:labs-gauss-norm).
:::

::: figure fig:labs-gauss-norm {fig=t5-labs-gauss-norm width=0.8}
Chuẩn Gauss của $2x^2 + x + 2$ trên $\mathbb{Q}_2$. Trục ngang: $\log_2 r$. Trục dọc: $\log_2$ của độ lớn của mỗi hạng tử, tức là $-1$, $\log_2 r$ và $2\log_2 r - 1$. Chuẩn là đường biên đậm phía trên, với các góc tại $r = \frac12$ và $r = 2$.
:::

Hai góc này có một ý nghĩa. Cho $\xi$ là một nghiệm của $g$ trong $\mathbb{Q}_2$ hoặc trong một trường lớn hơn có giá trị tuyệt đối. Ba hạng tử với tổng $0$ không thể có đúng một hạng tử lớn nhất. Vậy $\lvert \xi \rvert$ là $\frac12$ hoặc $2$. Cả hai đều xảy ra: biệt thức $-15$ đồng dư với $1$ modulo $8$, nên nó là một bình phương trong $\mathbb{Q}_2$ (@prop:padl-squares). Hai nghiệm có tích $1$ và có tổng $-\frac12$ với độ lớn $2$, nên độ lớn của chúng là $2$ và $\frac12$. Chương 5 biến nhận xét này thành một phương pháp, đa giác Newton.

## Chuẩn có tính nhân

::: theorem thm:labs-gauss-norm (Chuẩn Gauss)
Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes và $r > 0$.

1. Ta có $\lVert gh \rVert_r = \lVert g \rVert_r \lVert h \rVert_r$ và $\lVert g + h \rVert_r \leq \max(\lVert g \rVert_r, \lVert h \rVert_r)$ với mọi $g, h \in K[x]$. Vậy $\bigl\lVert \frac gh \bigr\rVert_r = \frac{\lVert g \rVert_r}{\lVert h \rVert_r}$ là một giá trị tuyệt đối phi Archimedes được định nghĩa đúng đắn trên $K(x)$. Nó thác triển giá trị tuyệt đối của $K$, và $\lVert x \rVert_r = r$.
2. Cho $\lvert f \rvert'$ là một giá trị tuyệt đối phi Archimedes trên $K(x)$ thác triển giá trị tuyệt đối của $K$, với $\lvert x \rvert' \leq r$. Khi đó $\lvert g \rvert' \leq \lVert g \rVert_r$ với mọi $g \in K[x]$.
3. Với $r = 1$, trường thặng dư của $K(x)$ là $k(\bar x)$, trong đó $k$ là trường thặng dư của $K$, và $\bar x$ siêu việt trên $k$.
:::

::: lean thm:labs-gauss-norm
:::

Giá trị tuyệt đối này là **chuẩn Gauss** với bán kính $r$. Chỉ quy tắc cho tích cần một ý tưởng. Các tích trong một hệ số của $gh$ có thể triệt tiêu lẫn nhau. Vậy ta tìm một hệ số mà trong đó một tích lớn hơn mọi tích khác.

::: proof
1. Quy tắc cho tổng suy ra từ bất đẳng thức tam giác mạnh cho mỗi hệ số. Với $g = 0$ hoặc $h = 0$, quy tắc cho tích đúng. Cho $g = \sum a_ix^i$ và $h = \sum b_jx^j$ khác không. Mỗi tích thỏa mãn $\lvert a_ib_j \rvert r^{i + j} \leq \lVert g \rVert_r \lVert h \rVert_r$, nên $\lVert gh \rVert_r \leq \lVert g \rVert_r \lVert h \rVert_r$.

Với chiều ngược lại, gọi $m$ là chỉ số nhỏ nhất có $\lvert a_m \rvert r^m = \lVert g \rVert_r$, và $n$ là chỉ số nhỏ nhất có $\lvert b_n \rvert r^n = \lVert h \rVert_r$. Hệ số của $x^{m + n}$ trong $gh$ là tổng của mọi $a_ib_j$ với $i + j = m + n$. Nếu $(i, j) \neq (m, n)$ thì $i < m$ hoặc $j < n$. Vậy một trong hai thừa số $\lvert a_i \rvert r^i$, $\lvert b_j \rvert r^j$ nhỏ hơn chuẩn, và
$$ \lvert a_ib_j \rvert r^{m + n} < \lVert g \rVert_r \lVert h \rVert_r = \lvert a_mb_n \rvert r^{m + n} . $$
Tổng này có đúng một số hạng lớn nhất. Theo @eq:padl-isosceles, độ lớn của tổng là $\lvert a_mb_n \rvert$. Vậy $\lVert gh \rVert_r \geq \lVert g \rVert_r \lVert h \rVert_r$.

Nếu $\frac gh = \frac{g_1}{h_1}$ thì $gh_1 = g_1h$, và quy tắc cho tích cho thấy hai thương của các chuẩn bằng nhau. Với một tổng, ta viết hai phân thức với cùng một mẫu số $h$. Khi đó $\bigl\lVert \frac{g + g_1}{h} \bigr\rVert_r \leq \max\bigl(\bigl\lVert \frac gh \bigr\rVert_r, \bigl\lVert \frac{g_1}{h} \bigr\rVert_r\bigr)$.

2. Theo bất đẳng thức tam giác mạnh, $\lvert g \rvert' \leq \max_i \lvert a_i \rvert (\lvert x \rvert')^i \leq \lVert g \rVert_r$.

3. Cho $f \in K(x)$ với $\lVert f \rVert \leq 1$. Ta viết $f = \frac gh$ và chia $g$ và $h$ cho một hệ số lớn nhất của $h$. Khi đó $\lVert h \rVert = 1$ và $\lVert g \rVert \leq 1$. Vậy cả hai có các hệ số trong $\mathcal{O}_K$, và ta có thể rút gọn chúng thành $\bar g, \bar h \in k[\bar x]$ với $\bar h \neq 0$. Thương $\bar f = \frac{\bar g}{\bar h} \in k(\bar x)$ chỉ phụ thuộc vào $f$, vì $gh_1 = g_1h$ kéo theo $\bar g\bar h_1 = \bar g_1\bar h$. Ánh xạ $f \mapsto \bar f$ là một đồng cấu vành lên $k(\bar x)$. Hạt nhân của nó được cho bởi $\bar g = 0$, tức là bởi $\lVert f \rVert < 1$.
:::

Định lý cho phép $K$ có giá trị tuyệt đối tầm thường. Khi đó $\lVert g \rVert_r$ là $r^i$ lớn nhất có $a_i \neq 0$. Với $r < 1$, đây là chỗ $x$ của $K(x)$, với $r > 1$ đó là chỗ $\infty$, và với $r = 1$ nó tầm thường. Với $K = \mathbb{Q}$ và $\lvert x \rvert_p$, ta được một chỗ của $\mathbb{Q}(x)$ với mỗi bán kính $r > 0$. Vậy tập các chỗ nằm trên cùng một số nguyên tố $p$ là không đếm được.

## Bổ đề Gauss trong một dòng

Cho $R$ là một miền phân tích duy nhất với trường các thương $K$. Với một phần tử nguyên tố $\pi$ của $R$, gọi $\lVert g \rVert$ là chuẩn Gauss đối với giá trị tuyệt đối $\pi$-adic. Với $g \in R[x]$, chuẩn này là độ lớn $\pi$-adic của [[polynomial-content|nội dung]] của $g$ (@def:pring-content). Vậy quy tắc cho tích với mọi $\pi$ nói rằng $\operatorname{cont}(gh)$ và $\operatorname{cont}(g)\operatorname{cont}(h)$ liên kết với nhau (@prop:pring-content-product). Nói riêng, tích của hai đa thức nguyên bản là nguyên bản, và đây là @thm:pring-gauss-lemma.

::: corollary cor:labs-monic-factors (Nhân tử có hệ số cao nhất 1 thì có các hệ số trong vành định giá)
Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes, cho $g \in \mathcal{O}_K[x]$ có hệ số cao nhất 1, và cho $g = g_1g_2$ với $g_1, g_2 \in K[x]$ có hệ số cao nhất 1. Khi đó $g_1$ và $g_2$ có các hệ số trong $\mathcal{O}_K$.
:::

::: proof
Một đa thức có hệ số cao nhất 1 có một hệ số bằng $1$, nên $\lVert g_1 \rVert \geq 1$ và $\lVert g_2 \rVert \geq 1$. Tích của hai chuẩn là $\lVert g \rVert = 1$. Vậy cả hai chuẩn đều bằng $1$.
:::

::: lean cor:labs-monic-factors
:::

::: pitfall pit:labs-max-points (Chuẩn không phải là giá trị lớn nhất)
Với $x_0 \in \mathcal{O}_K$, ta có $\lvert g(x_0) \rvert \leq \lVert g \rVert$, nhưng cận này có thể không đạt được. Trên $\mathbb{Q}_2$, đa thức $g = x^2 - x$ có $\lVert g \rVert = 1$. Với $x_0 \in \mathbb{Z}_2$, số $x_0(x_0 - 1)$ là chẵn, nên mọi giá trị có độ lớn không vượt quá $\frac12$. Lý do là $\bar g = \bar x^2 - \bar x$ khác đa thức không nhưng bằng không tại mọi điểm của $\mathbb{F}_2$. Nếu trường thặng dư vô hạn thì có $x_0 \in \mathcal{O}_K$ với $\lvert g(x_0) \rvert = \lVert g \rVert$.
:::

::: check chk:labs-gauss-norm
1. Tính $\lVert 6x^3 + x + 4 \rVert_r$ trên $\mathbb{Q}_2$ với $r = \frac14$, $1$ và $4$.
2. Với những $r$ nào thì hai hạng tử của đa thức này đạt độ lớn lớn nhất?
3. Với giá trị tuyệt đối thông thường trên $\mathbb{Q}$, bước nào trong chứng minh của phần 1 không đúng? Kiểm tra với $g = h = x + 1$ và $r = 1$.
:::
