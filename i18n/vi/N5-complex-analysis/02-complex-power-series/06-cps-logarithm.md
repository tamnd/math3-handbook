---
title: Lôgarit
source: content/N5-complex-analysis/02-complex-power-series/06-cps-logarithm.md
source_hash: "00c7a793"
translator: agent
reviewed_by: ""
---

Trên đường thẳng thực, hàm mũ là một đối một, và hàm ngược của nó là [[natural-logarithm|lôgarit tự nhiên]] $\ln$ (@def:log). Hàm mũ phức không phải là một đối một, theo @thm:cps-exp-periodic, nên phương trình $e^w = z$ có nhiều nghiệm. Với $z \ne 0$, viết $z = |z| e^{i\theta}$ với $\theta$ là một acgumen của $z$. Khi đó
$$ e^w = z \iff w = \ln |z| + i(\theta + 2\pi k) \text{ với một số nguyên } k . $$ {#eq:cps-all-logs}
Thật vậy, $e^w = z$ nghĩa là $e^{\operatorname{Re} w} = |z|$, và $\operatorname{Im} w$ là một acgumen của $z$. Các số này là các lôgarit của $z$. Chúng nằm trên một đường thẳng đứng, cách nhau $2\pi$. Số $0$ không có lôgarit. Để có một hàm, ta phải chọn một lôgarit cho mỗi $z$, và ta muốn sự lựa chọn là liên tục.

::: definition def:cps-branch-log (Nhánh của lôgarit)
Cho $U \subseteq \mathbb{C} \setminus \{0\}$ là tập mở. Một **nhánh của lôgarit** trên $U$ là một hàm liên tục $L \colon U \to \mathbb{C}$ với $e^{L(z)} = z$ với mọi $z \in U$.
:::

::: lean def:cps-branch-log
:::

## Hai sự kiện về các nhánh

::: theorem thm:cps-branches (Các nhánh của lôgarit)
Cho $L$ là một nhánh của lôgarit trên một tập mở $U$.

1. Hàm $L$ chỉnh hình trên $U$, với $L'(z) = 1/z$.
2. Nếu $U$ là một miền và $L_1$ là một nhánh khác trên $U$, thì $L_1 = L + 2\pi i k$ với một số nguyên $k$ duy nhất.
:::

::: proof
1. Cố định $z \in U$ và cho $h \ne 0$ nhỏ, với $z + h \in U$. Đặt $w = L(z)$ và $w_h = L(z + h)$. Khi đó $e^{w_h} - e^{w} = h \ne 0$, nên $w_h \ne w$, và
$$ \frac{L(z + h) - L(z)}{h} = \frac{w_h - w}{e^{w_h} - e^{w}} . $$
Khi $h \to 0$, $w_h \to w$ nhờ tính liên tục của $L$. Thương $(e^{w_h} - e^w)/(w_h - w)$ dần tới đạo hàm $e^w = z$ của hàm mũ tại $w$, và $z \ne 0$. Vậy tỉ sai phân của $L$ dần tới $1/z$.
2. Hàm $k(z) = (L_1(z) - L(z))/(2\pi i)$ liên tục trên $U$. Các giá trị của nó là số nguyên, vì $e^{L_1(z)} = e^{L(z)}$ và @thm:cps-exp-periodic. Một hàm liên tục nhận giá trị nguyên trên một tập liên thông là hàm hằng (@prop:mcon-constant).
:::

::: lean thm:cps-branches
:::

Vậy một nhánh trên một miền được xác định bởi giá trị của nó tại một điểm.

## Lôgarit chính

Acgumen chính $\operatorname{Arg} z \in (-\pi, \pi]$ của Chương 1 liên tục trên mặt phẳng có vết cắt
$$ \mathbb{C}^- = \mathbb{C} \setminus (-\infty, 0] , $$
và nhảy một lượng $2\pi$ khi đi qua nửa trục thực âm (@def:hol-argument).

::: definition def:cps-principal-log (Lôgarit chính)
**Lôgarit chính** là hàm trên $\mathbb{C} \setminus \{0\}$ với
$$ \operatorname{Log} z = \ln |z| + i \operatorname{Arg} z . $$ {#eq:cps-principal-log}
:::

::: lean def:cps-principal-log
:::

Theo @eq:cps-all-logs, $e^{\operatorname{Log} z} = z$ với mọi $z \ne 0$. Trên mặt phẳng có vết cắt, $\operatorname{Log}$ liên tục, vì $\ln |z|$ và $\operatorname{Arg} z$ liên tục. Vậy nó là một nhánh của lôgarit trên $\mathbb{C}^-$, và theo @thm:cps-branches nó chỉnh hình ở đó, với đạo hàm $1/z$. Trên nửa trục thực dương nó là lôgarit tự nhiên. Nó là hàm ngược của hàm mũ trên dải của @prop:cps-exp-strip: $\operatorname{Log}(e^w) = w$ khi và chỉ khi $-\pi < \operatorname{Im} w \le \pi$.

Trên nửa trục thực âm, $\operatorname{Log}$ không liên tục: $\operatorname{Log}(-1) = i\pi$, nhưng các điểm ngay dưới $-1$ có lôgarit gần $-i\pi$.

Các vết cắt khác cho các nhánh khác. Với $\alpha$ thực, gọi $\arg_\alpha z$ là acgumen của $z$ trong $(\alpha, \alpha + 2\pi]$. Khi đó $\ln |z| + i \arg_\alpha z$ là một nhánh của lôgarit trên mặt phẳng bỏ đi tia xuất phát từ $0$ theo góc $\alpha$. Với $\alpha = -\pi$ nó là $\operatorname{Log}$.

## Không có lôgarit trên mặt phẳng thủng

@fig:cps-log-branch theo dõi acgumen của $e^{it}$ một cách liên tục khi $t$ chạy từ $0$ tới $2\pi$. Nó bắt đầu tại $0$ và kết thúc tại $2\pi$, dù điểm đã quay về $1$. Một lôgarit liên tục sẽ phải quay về giá trị ban đầu của nó. Chứng minh biến hình ảnh này thành một lập luận.

::: figure fig:cps-log-branch {fig=n5-cps-log-branch width=0.65}
Acgumen của điểm $e^{it}$ của đường tròn đơn vị, với $0 \le t \le 2\pi$. Khi được theo dõi liên tục, nó bằng $t$, và nó tăng thêm $2\pi = 6.283$ sau một vòng (màu đậm). Acgumen chính $\operatorname{Arg} e^{it}$ (màu thứ hai) trùng với nó cho tới $t = \pi$, rồi nhảy xuống một lượng $2\pi$.
:::

::: proposition prop:cps-no-global-log (Không có lôgarit trên mặt phẳng thủng)
Không có hàm liên tục $L$ nào trên đường tròn đơn vị $|z| = 1$ với $e^{L(z)} = z$. Đặc biệt không có nhánh nào của lôgarit trên $\mathbb{C} \setminus \{0\}$, và cũng không có trên bất kỳ tập mở nào chứa đường tròn đơn vị.
:::

::: proof
Giả sử $L$ là một hàm như vậy. Với $t$ thực, các số $L(e^{it})$ và $it$ đều là lôgarit của $e^{it}$. Theo @thm:cps-exp-periodic,
$$ L(e^{it}) = it + 2\pi i \, k(t) $$
với một số nguyên $k(t)$. Hàm $k(t) = (L(e^{it}) - it)/(2\pi i)$ liên tục trên khoảng $[0, 2\pi]$ và nhận giá trị nguyên, nên nó là hằng theo @prop:mcon-constant. Nhưng $e^{i \cdot 0} = e^{2\pi i}$, nên $L(e^{i \cdot 0}) = L(e^{2\pi i})$, tức là $2\pi i \, k(0) = 2\pi i + 2\pi i \, k(2\pi)$. Điều này cho $k(0) = 1 + k(2\pi)$, một mâu thuẫn.
:::

::: lean prop:cps-no-global-log
:::

Chương 3 chứng tỏ rằng một nhánh tồn tại trên mỗi miền không có lỗ hổng và không chứa $0$.

## Chuỗi của $\operatorname{Log}(1 + z)$

Chuỗi thực của $\ln(1 + x)$ trong N1 mở rộng ra đĩa đơn vị.

::: proposition prop:cps-log-series (Chuỗi của lôgarit)
Với $|z| < 1$,
$$ \operatorname{Log}(1 + z) = \sum_{n=1}^{\infty} \frac{(-1)^{n+1} z^n}{n} = z - \frac{z^2}{2} + \frac{z^3}{3} - \cdots . $$ {#eq:cps-log-series}
:::

::: proof
Chuỗi có bán kính $1$. Gọi tổng của nó là $g(z)$. Theo @thm:cps-holomorphic,
$$ g'(z) = \sum_{n=1}^{\infty} (-1)^{n+1} z^{n-1} = \frac{1}{1 + z} . $$
Đặt $h(z) = (1 + z) e^{-g(z)}$ trên đĩa. Khi đó $h'(z) = e^{-g(z)} - (1 + z) g'(z) e^{-g(z)} = 0$. Một hàm có đạo hàm $0$ trên một miền là hàm hằng (@thm:hol-zero-derivative), nên $h(z) = h(0) = 1$, và $e^{g(z)} = 1 + z$. Vậy $g(z)$ là một nhánh của lôgarit của $1 + z$ trên đĩa.

Với $|z| < 1$, điểm $1 + z$ nằm trong mặt phẳng có vết cắt, nên $\operatorname{Log}(1 + z)$ là một nhánh thứ hai như vậy. Cả hai triệt tiêu tại $z = 0$, nên chúng trùng nhau theo @thm:cps-branches.
:::

::: lean prop:cps-log-series
:::

Với $-z$ thay cho $z$, mệnh đề cho $-\operatorname{Log}(1 - z) = \sum_{n \ge 1} z^n/n$ với $|z| < 1$.

::: pitfall pit:cps-log-identities
Số $\operatorname{Log} z + \operatorname{Log} w$ là một lôgarit của $zw$, nhưng không nhất thiết là lôgarit chính. Với $z = w = -1$ nó bằng $2\pi i$, trong khi $\operatorname{Log}(1) = 0$. Vì vậy các công thức cho $\ln$ dựa trên $\ln(xy) = \ln x + \ln y$ nói chung không đúng cho $\operatorname{Log}$. Công thức $\operatorname{Log}(e^w) = w$ cũng vậy, nó chỉ đúng khi $-\pi < \operatorname{Im} w \le \pi$. Quy tắc an toàn là: hai lôgarit của cùng một số chênh nhau một bội nguyên của $2\pi i$.
:::

::: check chk:cps-logarithm
1. Tính $\operatorname{Log}(-3i)$ và $\operatorname{Log}(\sqrt3 + i)$.
2. Tìm mọi $w$ với $e^w = 1 + i$.
3. Cho một nhánh của lôgarit trên mặt phẳng bỏ đi tia $[0, i\infty)$ của nửa trục ảo dương, và giá trị của nó tại $-1$.
:::
