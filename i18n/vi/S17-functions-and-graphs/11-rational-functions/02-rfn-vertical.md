---
title: "Tiệm cận đứng và điểm bị khuyết"
source: content/S17-functions-and-graphs/11-rational-functions/02-rfn-vertical.md
source_hash: "8d804e5b"
translator: agent
reviewed_by: ""
---

Một hàm phân thức không có giá trị tại một nghiệm của mẫu số. Ở gần một số như vậy có thể xảy ra hai điều. Các giá trị có thể lớn vượt mọi giới hạn, như $\frac1x$ ở gần 0. Hoặc chúng có thể tiến gần tới một số, như $\frac{x^2 - 1}{x - 1} = x + 1$ ở gần 1. Trong mục này ta phân biệt hai trường hợp từ công thức.

## Tiệm cận đứng

::: definition def:rfn-vertical (Tiệm cận đứng)
Cho $f$ là một hàm số xác định tại mọi $x$ với $0 < |x - a| < r$, với một số $r > 0$ nào đó. Đường thẳng $x = a$ là một tiệm cận đứng của đồ thị của $f$ khi với mọi số $M > 0$ có một số $\delta > 0$ sao cho
$$ |f(x)| > M \quad \text{với mọi } x \text{ mà } 0 < |x - a| < \delta. $$
:::

Nói bằng lời: ta có thể làm cho $|f(x)|$ lớn bao nhiêu cũng được bằng cách lấy $x$ đủ gần $a$, nhưng khác $a$. Khi đó đồ thị chạy lên hoặc chạy xuống dọc theo đường thẳng $x = a$. Đường thẳng $x = a$ là một **tiệm cận đứng**. Theo @prop:rfn-reciprocal[part 4], trục $y$, tức đường thẳng $x = 0$, là một tiệm cận đứng của $\frac1x$: với một $M$ cho trước, số $\delta = \frac1M$ thỏa mãn.

::: lemma lem:rfn-near-value (Một đa thức ở gần giá trị của nó)
Cho $g$ là một đa thức với $g(a) \ne 0$. Khi đó có một số $\delta > 0$ sao cho
$$ \tfrac12 |g(a)| < |g(x)| < 2\,|g(a)| \quad \text{với mọi } x \text{ mà } |x - a| < \delta. $$
:::

::: proof
Giả sử $g(a) > 0$. Đa thức $g(x) - \frac12 g(a)$ có giá trị $\frac12 g(a) > 0$ tại $a$. Theo @lem:pgr-near, nó vẫn dương với $|x - a| < \delta_1$, với một $\delta_1 > 0$ nào đó. Vậy ở đó $g(x) > \frac12 g(a) > 0$. Tương tự, đa thức $2g(a) - g(x)$ có giá trị $g(a) > 0$ tại $a$, nên nó dương với $|x - a| < \delta_2$. Gọi $\delta$ là số nhỏ hơn trong hai số $\delta_1$ và $\delta_2$. Với $|x - a| < \delta$ ta được $\frac12 g(a) < g(x) < 2g(a)$, và các số này đều dương. Nếu $g(a) < 0$, hãy áp dụng điều này cho $-g$.
:::

::: theorem thm:rfn-vertical (Nghiệm của mẫu số)
Cho $f(x) = \frac{p(x)}{q(x)}$, trong đó $p$ và $q$ là các đa thức, và cho $a$ là một nghiệm bội $k$ của $q$, tức là $q(x) = (x - a)^k s(x)$ với $s(a) \ne 0$. Giả sử $p(a) \ne 0$. Khi đó:

1. đường thẳng $x = a$ là một tiệm cận đứng của đồ thị của $f$;
2. ở gần $a$, dấu của $f(x)$ là dấu của $\frac{p(a)}{s(a)}$ nhân với dấu của $(x - a)^k$. Vậy nếu $k$ lẻ thì $f$ có dấu ngược nhau ở hai bên của $a$, còn nếu $k$ chẵn thì $f$ có cùng dấu ở cả hai bên.
:::

::: proof
Đa thức $q$ có hữu hạn nghiệm, nên có một số $r > 0$ sao cho $q(x) \ne 0$ với $0 < |x - a| < r$. Vậy $f$ xác định ở đó, như định nghĩa đòi hỏi.

Áp dụng @lem:rfn-near-value cho $p$ và cho $s$, và gọi $\delta_0$ là số nhỏ hơn trong hai số $\delta$ mà bổ đề cho ta. Với $|x - a| < \delta_0$ ta có $|p(x)| > \frac12 |p(a)|$ và $|s(x)| < 2|s(a)|$, và $p(x)$ và $s(x)$ lần lượt cùng dấu với $p(a)$ và $s(a)$. Đặt $K = \frac{|p(a)|}{4|s(a)|}$. Với $0 < |x - a| < \delta_0$,
$$ |f(x)| = \frac{|p(x)|}{|x - a|^k \, |s(x)|} > \frac{\frac12 |p(a)|}{|x - a|^k \cdot 2|s(a)|} = \frac{K}{|x - a|^k}. $$

1. Cho $M > 0$, và gọi $\delta$ là số nhỏ nhất trong các số $\delta_0$, 1 và $\frac{K}{M}$. Nếu $0 < |x - a| < \delta$ thì $|x - a| < 1$, nên $|x - a|^k \le |x - a|$, và
$$ |f(x)| > \frac{K}{|x - a|^k} \ge \frac{K}{|x - a|} > \frac{K}{K/M} = M. $$

2. Với $0 < |x - a| < \delta_0$, $f(x) = \frac{p(x)}{s(x)} \cdot \frac{1}{(x - a)^k}$. Thừa số thứ nhất cùng dấu với $\frac{p(a)}{s(a)}$, và thừa số thứ hai cùng dấu với $(x - a)^k$. Lũy thừa này dương với $x > a$. Với $x < a$, nó âm khi $k$ lẻ và dương khi $k$ chẵn.
:::

Phần thứ hai cho ta biết hướng đi ở mỗi bên. Ở bên mà $f$ dương, đồ thị đi lên dọc theo đường tiệm cận; ở bên mà $f$ âm, đồ thị đi xuống. @fig:rfn-vertical cho thấy ba trường hợp.

::: figure fig:rfn-vertical {fig=s17-rfn-vertical width=1}
Các tiệm cận đứng tại $x = 1$, vẽ nét chấm. (a) $y = \frac{x + 1}{x - 1}$: một nghiệm đơn của mẫu số, nên đồ thị đi xuống ở bên trái và đi lên ở bên phải. (b) $y = \frac{x + 1}{(x - 1)^2}$: một nghiệm kép, và đồ thị đi lên ở cả hai bên. (c) $y = -\frac{x + 1}{(x - 1)^2}$: một nghiệm kép, và đồ thị đi xuống ở cả hai bên.
:::

::: example ex:rfn-vertical-find (Hai đường tiệm cận và các bên của chúng)
Cho $f(x) = \frac{x + 1}{x^2 - 4} = \frac{x + 1}{(x - 2)(x + 2)}$. Tử số khác 0 tại 2 và tại $-2$, nên các đường thẳng $x = 2$ và $x = -2$ là các tiệm cận đứng.

Tại $a = 2$: $k = 1$, $s(x) = x + 2$ và $\frac{p(2)}{s(2)} = \frac34 > 0$. Vậy $f(x) > 0$ ở gần 2 bên phải và $f(x) < 0$ ở gần 2 bên trái. Đồ thị đi lên ở bên phải đường thẳng $x = 2$ và đi xuống ở bên trái.

Tại $a = -2$: $k = 1$, $s(x) = x - 2$ và $\frac{p(-2)}{s(-2)} = \frac{-1}{-4} = \frac14 > 0$. Một lần nữa đồ thị đi lên ở bên phải $x = -2$ và đi xuống ở bên trái. Kiểm tra lại: $f(-1.9) = \frac{-0.9}{(-3.9)(0.1)} \approx 2.3 > 0$.
:::

## Điểm bị khuyết

Khi $p(a) = 0$ và $q(a) = 0$, định lý không cho biết gì. Khi đó $x - a$ là một nhân tử chung của $p$ và $q$ (@thm:rft-factor), và ta có thể giản ước nó. Ta giản ước cho tới khi không còn nghiệm chung nào.

::: theorem thm:rfn-lowest (Dạng tối giản)
Cho $f(x) = \frac{p(x)}{q(x)}$, trong đó $p$ và $q$ là các đa thức và không đa thức nào là đa thức không. Khi đó có các đa thức $p_1$ và $q_1$ không có nghiệm chung sao cho:

1. $f(x) = \frac{p_1(x)}{q_1(x)}$ với mọi $x$ thuộc tập xác định của $f$;
2. mọi nghiệm của $q_1$ đều là nghiệm của $q$.
:::

::: proof
Nếu $p$ và $q$ không có nghiệm chung, lấy $p_1 = p$ và $q_1 = q$. Nếu không, gọi $a$ là một nghiệm chung. Theo định lý về nghiệm và nhân tử, $p(x) = (x - a)u(x)$ và $q(x) = (x - a)v(x)$. Với $x$ thuộc tập xác định, $q(x) \ne 0$, nên $x \ne a$ và $v(x) \ne 0$, và
$$ \frac{p(x)}{q(x)} = \frac{(x - a)u(x)}{(x - a)v(x)} = \frac{u(x)}{v(x)}. $$
Mọi nghiệm của $v$ đều là nghiệm của $q$. Bậc của $v$ nhỏ hơn bậc của $q$ một đơn vị. Lặp lại bước này với $u$ và $v$. Mỗi bước làm giảm bậc của mẫu số, nên sau hữu hạn bước không còn nghiệm chung nào.
:::

Ta nói rằng $\frac{p_1}{q_1}$ ở dạng tối giản. Tập xác định của $f$ có thể nhỏ hơn tập xác định của $\frac{p_1}{q_1}$: một nghiệm $a$ của $q$ có thể đã biến mất khỏi mẫu số. Khi đó $\frac{p_1}{q_1}$ có giá trị tại $a$, nhưng $f$ thì không.

::: definition def:rfn-hole (Điểm bị khuyết)
Cho $f$ là một hàm phân thức, và cho $\frac{p_1}{q_1}$ ở dạng tối giản với $f(x) = \frac{p_1(x)}{q_1(x)}$ với mọi $x$ thuộc tập xác định của $f$. Cho $a$ là một số không thuộc tập xác định của $f$, với $q_1(a) \ne 0$. Khi đó đồ thị của $f$ có một điểm bị khuyết tại điểm $\left(a, \frac{p_1(a)}{q_1(a)}\right)$.
:::

Một **điểm bị khuyết** là một điểm duy nhất bị thiếu trên một đường cong. Ở gần $a$, đồ thị của $f$ là đồ thị của $\frac{p_1}{q_1}$, một đường cong liền nét, bị bỏ đi đúng một điểm nằm trên $a$. Vị trí của điểm bị khuyết không phụ thuộc vào cách chọn $\frac{p_1}{q_1}$. Nếu $\frac{p_2}{q_2}$ là một phân thức khác như vậy thì $p_1 q_2 - p_2 q_1$ có vô số nghiệm, đó là tất cả các số của tập xác định, nên nó là đa thức không (@cor:rft-zero), và $\frac{p_1(a)}{q_1(a)} = \frac{p_2(a)}{q_2(a)}$.

::: theorem thm:rfn-hole-or-asymptote (Điểm bị khuyết hay tiệm cận)
Cho $f$ là một hàm phân thức với $f = \frac{p_1}{q_1}$ ở dạng tối giản trên tập xác định của nó, như trong @thm:rfn-lowest, và cho $a$ là một số không thuộc tập xác định của $f$. Nếu $q_1(a) \ne 0$ thì đồ thị của $f$ có một điểm bị khuyết tại $a$. Nếu $q_1(a) = 0$ thì đường thẳng $x = a$ là một tiệm cận đứng của đồ thị của $f$.
:::

::: proof
Trường hợp thứ nhất chính là @def:rfn-hole. Trong trường hợp thứ hai, $p_1(a) \ne 0$, vì $p_1$ và $q_1$ không có nghiệm chung. Theo @thm:rfn-vertical, $x = a$ là một tiệm cận đứng của $\frac{p_1}{q_1}$. Tập xác định của $f$ chỉ thiếu hữu hạn số, nên với $x$ đủ gần $a$, $x \ne a$, ta có $f(x) = \frac{p_1(x)}{q_1(x)}$. Vậy $x = a$ cũng là một tiệm cận đứng của $f$.
:::

::: example ex:rfn-hole (Một điểm bị khuyết và một đường tiệm cận)
Cho $f(x) = \frac{x^2 - 1}{x^2 - x - 2}$. Phân tích thành nhân tử: $f(x) = \frac{(x - 1)(x + 1)}{(x - 2)(x + 1)}$. Tập xác định gồm mọi $x$ trừ 2 và $-1$. Giản ước nhân tử chung $x + 1$, ta được $f(x) = \frac{x - 1}{x - 2}$ trên tập xác định, ở dạng tối giản.

Tại $-1$, mẫu số mới bằng $-3 \ne 0$, nên đồ thị có một điểm bị khuyết tại $\left(-1, \frac{-2}{-3}\right) = \left(-1, \frac23\right)$. Tại 2, mẫu số mới bằng 0, nên $x = 2$ là một tiệm cận đứng. Vì $\frac{x - 1}{x - 2} = 1 + \frac{1}{x - 2}$, đồ thị là một đường hypebol được dịch chuyển với tâm $(2, 1)$ và bị thiếu một điểm (@fig:rfn-hole).
:::

::: figure fig:rfn-hole {fig=s17-rfn-hole width=0.6}
Đồ thị của $y = \frac{x^2 - 1}{x^2 - x - 2}$. Đó là đường hypebol $y = 1 + \frac{1}{x - 2}$ với tiệm cận đứng $x = 2$ (nét chấm), và với một điểm bị khuyết tại $\left(-1, \frac23\right)$, được vẽ bằng một vòng tròn rỗng.
:::

::: pitfall pit:rfn-every-root (Không phải nghiệm nào cũng cho một đường tiệm cận)
Câu “Các tiệm cận đứng nằm tại các nghiệm của mẫu số” chỉ đúng với một phân thức ở dạng tối giản. Với $\frac{x^2 - 4}{x - 2}$, mẫu số bằng 0 tại 2, nhưng đồ thị là đường thẳng $y = x + 2$ với một điểm bị khuyết tại $(2, 4)$. Một nghiệm chung cũng không phải lúc nào cũng cho một điểm bị khuyết: $\frac{x - 1}{(x - 1)^2} = \frac{1}{x - 1}$ vẫn giữ đường tiệm cận $x = 1$. Luôn luôn giản ước các nhân tử chung trước, và ghi lại danh sách các số mà bạn đã bỏ khỏi tập xác định.
:::

::: check chk:rfn-vertical
1. Tìm các tiệm cận đứng và các điểm bị khuyết của $\frac{x - 3}{x^2 - 9}$, của $\frac{x^2 + 1}{x^2 - 1}$ và của $\frac{x}{x^3 - x}$.
2. Với $f(x) = \frac{2 - x}{(x + 1)^2}$, đồ thị đi lên hay đi xuống ở mỗi bên của $x = -1$?
3. Tìm một hàm phân thức có đồ thị với tiệm cận đứng $x = 3$ và một điểm bị khuyết tại $(1, 2)$, và không có tiệm cận đứng hay điểm bị khuyết nào khác.
:::
