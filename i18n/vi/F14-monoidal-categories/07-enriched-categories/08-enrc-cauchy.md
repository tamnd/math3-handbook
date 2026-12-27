---
title: Tính đầy đủ Cauchy
source: content/F14-monoidal-categories/07-enriched-categories/08-enrc-cauchy.md
source_hash: "2a969adb"
translator: agent
reviewed_by: ""
---

Điểm $\sqrt 2$ không có trong $\mathbb{Q}$. Nhưng các số hữu tỉ biết khoảng cách $|x - \sqrt 2|$ từ mỗi $x$ đến chỗ trống đó. Theo bổ đề Yoneda, ta biết một điểm qua các khoảng cách của nó. Vậy những hàm nào trên một không gian $X$ trông giống các khoảng cách đến một điểm, và có luôn tồn tại một điểm như thế không?

## Cặp liên hợp

Một điểm $p$ của một không gian mêtric Lawvere $X$ cho hai hàm, khoảng cách $f(x) = d(x, p)$ *đến* $p$ và khoảng cách $g(y) = d(p, y)$ *từ* $p$. Bất đẳng thức tam giác cho $f(x) \le d(x, y) + f(y)$ và $g(y) \le g(x) + d(x, y)$. Nó cũng cho $d(x, y) \le f(x) + g(y)$, ứng với chuyến đi qua $p$. Và có một điểm thỏa $g(x) + f(x) = 0$, đó là chính điểm $p$. Trong quy tắc cuối cùng, ta chấp nhận cả trường hợp thiếu $p$.

::: definition def:enrc-adjoint-pair (Cặp liên hợp)
Cho $X$ là một không gian mêtric Lawvere. Một *cặp liên hợp* trên $X$ gồm các hàm $f, g \colon X \to [0, \infty]$ sao cho với mọi $x$ và $y$ trong $X$, ta có
$$ f(x) \le d(x, y) + f(y) , \qquad g(y) \le g(x) + d(x, y) , $$ {#eq:enrc-modules}
$$ d(x, y) \le f(x) + g(y) , \qquad \inf_{x \in X} \bigl( g(x) + f(x) \bigr) = 0 . $$ {#eq:enrc-pair}
Một điểm $p$ *biểu diễn* cặp này nếu $f(x) = d(x, p)$ và $g(x) = d(p, x)$ với mọi $x$.
:::

Tên gọi này đến từ các môđun. Theo @eq:enrc-modules, $g$ là một hàm tử làm giàu $X \to [0, \infty]$ và $f$ là một hàm tử làm giàu trên $X^{\mathrm{op}}$. Theo ngôn ngữ của Mục 8.6, chúng là hai profunctor giữa $X$ và một điểm. Quy tắc thứ nhất của @eq:enrc-pair là đối đơn vị của một phép liên hợp. Quy tắc thứ hai là đơn vị, một cấu xạ từ $0$ đến đối mút $\inf (g + f)$.

::: definition def:enrc-cauchy-complete (Đầy đủ Cauchy)
Một không gian mêtric Lawvere là một **phạm trù đầy đủ Cauchy** trên $[0, \infty]$ nếu mỗi cặp liên hợp trên nó được biểu diễn bởi một điểm.
:::

::: example ex:enrc-root-two (Chỗ trống tại $\sqrt 2$)
Trên $\mathbb{Q}$ với $|x - y|$, cho $f(x) = g(x) = |x - \sqrt 2|$. Các quy tắc @eq:enrc-modules và quy tắc thứ nhất của @eq:enrc-pair là các bất đẳng thức tam giác trong $\mathbb{R}$. Cận dưới đúng của $2 |x - \sqrt 2|$ trên $\mathbb{Q}$ là $0$. Tại $x = 1.41$, giá trị đã nhỏ hơn $0.009$. Vậy $(f, g)$ là một cặp liên hợp. Một điểm $p$ biểu diễn nó sẽ có $f(p) = 0$, và không số hữu tỉ nào thỏa điều này (@fig:enrc-cauchy).
:::

::: figure fig:enrc-cauchy {fig=f14-enrc-cauchy width=0.9}
Hàm $f(x) = g(x) = |x - \sqrt 2|$ trên các số hữu tỉ. Các chấm lớn là các điểm $1$, $1.5$, $1.4$, $1.42$ và $1.41$, các chấm nhỏ là thêm vài phân số khác. Vòng tròn đánh dấu chỗ trống. Bên phải là phần ở gần chỗ trống, được phóng to.
:::

Trong ví dụ này, $f = g$. Điều này không còn đúng khi không có tính đối xứng: trên $\mathbb{Q}$ với $d(x, y) = (y - x)^+$, chỗ trống tại $\sqrt 2$ có $f(x) = (\sqrt 2 - x)^+$ và $g(x) = (x - \sqrt 2)^+$.

## Các cặp là các điểm của bổ sung đầy đủ

::: theorem thm:enrc-cauchy (Cặp liên hợp và bổ sung đầy đủ)
Cho $X$ là một không gian mêtric (@def:ms-metric-space) và $\widehat X$ là bổ sung đầy đủ của nó (@def:cmpl-completion). Ta coi $X$ là một tập con của $\widehat X$, và $d$ là mêtric của $\widehat X$.

1. Với mỗi $p \in \widehat X$, các hàm $f_p(x) = g_p(x) = d(x, p)$ trên $X$ tạo thành một cặp liên hợp. Các điểm $p$ khác nhau cho các cặp khác nhau.
2. Cho $(f, g)$ là một cặp liên hợp trên $X$. Khi đó có các điểm $x_n$ trong $X$ thỏa $f(x_n) + g(x_n) \to 0$. Mỗi dãy như thế là một dãy Cauchy, và giới hạn $p$ của nó trong $\widehat X$ thỏa $f = f_p$ và $g = g_p$.
3. Vậy $p \mapsto (f_p, g_p)$ là một song ánh từ $\widehat X$ đến các cặp liên hợp trên $X$. Không gian $X$ đầy đủ khi và chỉ khi nó là một phạm trù đầy đủ Cauchy trên $[0, \infty]$.
:::

::: proof
*Phần 1.* Theo bất đẳng thức tam giác và tính đối xứng của $\widehat X$, ta có $d(x, p) \le d(x, y) + d(y, p)$, $d(y, p) \le d(x, p) + d(x, y)$ và $d(x, y) \le d(x, p) + d(y, p)$. Tập $X$ trù mật trong $\widehat X$, nên có các $x_n$ trong $X$ thỏa $d(x_n, p) \to 0$, và $\inf (g_p + f_p) = 0$. Giả sử $f_p = f_q$. Với cùng các $x_n$ đó, ta được $d(x_n, q) = f_q(x_n) = f_p(x_n) = d(x_n, p) \to 0$. Vậy dãy hội tụ đến $p$ và đến $q$, nên $p = q$.

*Phần 2.* Cận dưới đúng trong @eq:enrc-pair là $0$, nên với mỗi $n \ge 1$, có một điểm $x_n$ thỏa $g(x_n) + f(x_n) < 1/n$. Bây giờ lấy một dãy bất kỳ thỏa $f(x_n) + g(x_n) \to 0$. Cả hai hàm đều ít nhất bằng $0$, nên $f(x_n) \to 0$ và $g(x_n) \to 0$. Theo quy tắc thứ nhất của @eq:enrc-pair, ta có $d(x_m, x_n) \le f(x_m) + g(x_n)$, và tổng này nhỏ hơn mọi $\varepsilon > 0$ cho trước khi $m$ và $n$ đủ lớn. Vậy $(x_n)$ là một dãy Cauchy (@def:cmpl-cauchy), và nó có một giới hạn $p$ trong không gian đầy đủ $\widehat X$. Cho $x$ là một điểm của $X$. Với mọi $n$ đủ lớn, các giá trị $f(x_n)$ và $g(x_n)$ hữu hạn, và ta có $d(x, x_n) - g(x_n) \le f(x)$ theo @eq:enrc-pair và $f(x) \le d(x, x_n) + f(x_n)$ theo @eq:enrc-modules. Khi $n \to \infty$, cả hai cận đều dần đến $d(x, p)$, nên $f(x) = d(x, p)$. Theo cùng cách đó, $d(x_n, x) - f(x_n) \le g(x) \le g(x_n) + d(x_n, x)$ cho $g(x) = d(x, p)$.

*Phần 3.* Theo phần 2, mỗi cặp đến từ một điểm, và theo phần 1, chỉ từ một điểm. Nếu $X$ đầy đủ, thì nó đóng trong $\widehat X$ (@thm:cmpl-closed-subspace) và trù mật, nên $X = \widehat X$, và mỗi cặp được biểu diễn bởi một điểm của $X$. Ngược lại, giả sử mỗi cặp được biểu diễn bởi một điểm của $X$. Với $p \in \widehat X$, cặp $(f_p, g_p)$ được biểu diễn bởi một $q \in X$ nào đó, nên $f_p = f_q$, và $p = q$ theo phần 1. Vậy $X = \widehat X$ là đầy đủ.
:::

Câu "mỗi cặp liên hợp đến từ một điểm" có nghĩa với mỗi cơ sở. Bằng cách này, Lawvere biến tính đầy đủ thành một khái niệm của lý thuyết phạm trù [@lawvere1973, Section 3].

## Các cơ sở khác

Cho $\mathcal{V}$ đóng, đối xứng và có mọi giới hạn nhỏ và đối giới hạn nhỏ. Một cặp liên hợp trên một $\mathcal{A}$ nhỏ gồm các $\mathcal{V}$-hàm tử $f \colon \mathcal{A}^{\mathrm{op}} \to \mathcal{V}$ và $g \colon \mathcal{A} \to \mathcal{V}$ cùng với hai cấu xạ và hai đẳng thức tam giác. Hai cấu xạ này là một đối đơn vị $f(x) \otimes g(y) \to \mathcal{A}(x, y)$, tự nhiên theo $x$ và $y$, và một đơn vị từ $I$ đến đối mút của $g \otimes f$. $\mathcal{A}$ là đầy đủ Cauchy nếu mỗi cặp đẳng cấu với $\mathcal{A}(-, p)$, $\mathcal{A}(p, -)$ với một $p$ nào đó. Với $\mathcal{V} = \mathsf{Set}$, điều này nói rằng mọi lũy đẳng của $\mathcal{A}$ đều chẻ ra. Mục 8.6 có chứng minh.

Gói Go `enriched` kiểm tra các quy tắc của @def:enrc-adjoint-pair trên một số hữu hạn điểm, với số nhỏ nhất thay cho cận dưới đúng.

::: check chk:enrc-cauchy
1. Hàm $f(x) = |x - \sqrt 2| + 1$ thỏa quy tắc thứ nhất của @eq:enrc-modules trên $\mathbb{Q}$. Có một $g$ nào sao cho $(f, g)$ là một cặp liên hợp không?
2. Chứng minh rằng mỗi cặp liên hợp trên một không gian mêtric Lawvere hữu hạn được biểu diễn bởi một điểm.
:::
