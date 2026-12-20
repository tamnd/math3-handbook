---
title: Phép đồng phôi
source: content/N3-real-analysis/05-continuous-maps/03-mcont-homeomorphisms.md
source_hash: "104043b6"
translator: agent
reviewed_by: ""
---

Một phép đẳng cự giữ mọi khoảng cách, và vì vậy nó giữ mọi thứ mà mêtric định nghĩa. Một dạng giống nhau yếu hơn chỉ giữ các tập mở. Khi đó hai không gian có cùng các dãy hội tụ và cùng các ánh xạ liên tục, nhưng khoảng cách có thể thay đổi.

::: definition def:mcont-homeomorphism (Phép đồng phôi)
Một **phép đồng phôi** từ $X$ lên $Y$ là một song ánh $f \colon X \to Y$ sao cho $f$ và ánh xạ ngược $f^{-1} \colon Y \to X$ của nó đều liên tục. Hai không gian mêtric là **đồng phôi** khi có một phép đồng phôi từ không gian này lên không gian kia.
:::

::: lean def:mcont-homeomorphism
:::

Theo @thm:mcont-open-preimage, một song ánh $f$ là một phép đồng phôi khi và chỉ khi với mỗi $U \subseteq X$, tập $U$ mở trong $X$ khi và chỉ khi $f(U)$ mở trong $Y$. Thật vậy, $f(U)$ là nghịch ảnh của $U$ qua $f^{-1}$. Vậy một phép đồng phôi làm khớp các tập mở của $X$ với các tập mở của $Y$. Ánh xạ ngược của một phép đồng phôi và hợp của hai phép đồng phôi là các phép đồng phôi, theo @prop:mcont-composition.

Mỗi phép đẳng cự từ $X$ lên $Y$ là một phép đồng phôi. Hai mêtric $d$ và $d'$ trên một tập là tương đương khi và chỉ khi ánh xạ đồng nhất từ $(X, d)$ vào $(X, d')$ là một phép đồng phôi, theo @cor:mcont-equivalent-metrics.

::: example ex:mcont-line-homeomorphism (Một khoảng và đường thẳng)
Hai khoảng mở bất kỳ $(a, b)$ và $(c, d)$ là đồng phôi, nhờ ánh xạ afin $x \mapsto c + (d - c)(x - a)/(b - a)$. Khoảng bị chặn $(-1, 1)$ và đường thẳng $\mathbb{R}$ cũng đồng phôi. Ánh xạ
$$ h(x) = \frac{x}{1 - |x|} , \qquad x \in (-1, 1) , $$
liên tục và tăng. Nó dần tới $+\infty$ tại $1$ và tới $-\infty$ tại $-1$, nên nó ánh xạ $(-1, 1)$ lên $\mathbb{R}$, như @fig:mcont-line-homeomorphism cho thấy. Ánh xạ ngược của nó là $y \mapsto y/(1 + |y|)$, lại liên tục. Vậy $h$ là một phép đồng phôi.
:::

::: figure fig:mcont-line-homeomorphism {fig=n3-mcont-line-homeomorphism width=0.55}
Đồ thị của $h(x) = x/(1 - |x|)$ trên $(-1, 1)$. Hàm này liên tục và tăng, và nó nhận mỗi giá trị thực đúng một lần. Ánh xạ ngược $y \mapsto y/(1 + |y|)$ của nó liên tục, nên $h$ là một phép đồng phôi từ $(-1, 1)$ lên $\mathbb{R}$.
:::

Ví dụ này cho thấy một phép đồng phôi có thể thay đổi nhiều điều. Khoảng $(-1, 1)$ bị chặn, còn $\mathbb{R}$ thì không. Đường thẳng $\mathbb{R}$ đầy đủ, còn $(-1, 1)$ thì không: dãy $1 - 1/n$ là một dãy Cauchy của $(-1, 1)$ không có giới hạn, và ảnh của nó qua $h$ là $n - 1$, không phải là một dãy Cauchy.

Với một hàm thực trên một khoảng, N1 đã chứng minh rằng một song ánh liên tục lên một khoảng có ánh xạ ngược liên tục (@thm:continuous-inverse). Trong các không gian mêtric, điều này không còn đúng.

::: example ex:mcont-circle-bijection (Một song ánh liên tục không phải là phép đồng phôi)
Cho $S$ là đường tròn đơn vị của $\mathbb{R}^2$, và cho $f(t) = (\cos t, \sin t)$ với $t \in [0, 2\pi)$. Ánh xạ $f$ liên tục, và nó là một song ánh từ $[0, 2\pi)$ lên $S$. Ánh xạ ngược của nó không liên tục tại điểm $(1, 0) = f(0)$. Các điểm $t_n = 2\pi - 1/n$ thỏa mãn $f(t_n) \to f(0)$, như @fig:mcont-circle-bijection cho thấy, trong khi $t_n \to 2\pi$ chứ không tới $0$.
:::

::: figure fig:mcont-circle-bijection {fig=n3-mcont-circle-bijection width=0.95}
Ánh xạ $f(t) = (\cos t, \sin t)$ quấn khoảng $[0, 2\pi)$ một vòng quanh đường tròn $S$. Các điểm $t_n$ gần $2\pi$ có ảnh gần $f(0)$, trong khi chúng vẫn ở xa $0$. Vậy ánh xạ ngược từ $S$ vào $[0, 2\pi)$ không liên tục tại $f(0)$.
:::

## Các tính chất tôpô

Một tính chất được các tập mở xác định thì truyền từ một không gian sang mỗi không gian đồng phôi với nó. Các tính chất như vậy có một tên gọi.

::: definition def:mcont-topological-property (Tính chất tôpô)
Một tính chất của các không gian mêtric là một **tính chất tôpô** khi mỗi không gian mêtric đồng phôi với một không gian có tính chất đó cũng có tính chất đó.
:::

::: lean def:mcont-topological-property
:::

Bị chặn và đầy đủ không phải là các tính chất tôpô, theo @ex:mcont-line-homeomorphism. Hoàn toàn bị chặn cũng không phải, vì $(-1, 1)$ hoàn toàn bị chặn còn $\mathbb{R}$ thì không. Mệnh đề tiếp theo liệt kê các tính chất là tôpô.

::: proposition prop:mcont-topological (Các tính chất được phép đồng phôi giữ nguyên)
Cho $f \colon X \to Y$ là một phép đồng phôi. Khi đó:

1. một dãy $x_n$ hội tụ tới $x$ trong $X$ khi và chỉ khi $f(x_n)$ hội tụ tới $f(x)$ trong $Y$;
2. một tập $A$ là mở, hoặc đóng, hoặc trù mật trong $X$ khi và chỉ khi $f(A)$ là mở, hoặc đóng, hoặc trù mật trong $Y$, và $f$ ánh xạ bao đóng của $A$ lên bao đóng của $f(A)$;
3. một điểm $x$ là cô lập trong $X$ khi và chỉ khi $f(x)$ là cô lập trong $Y$;
4. $X$ khả li khi và chỉ khi $Y$ khả li;
5. $X$ compact khi và chỉ khi $Y$ compact.
:::

::: proof
1. Một chiều là @prop:mcont-sequential cho $f$, và chiều kia là @prop:mcont-sequential cho $f^{-1}$.
2. Với các tập mở, đây là nhận xét sau @def:mcont-homeomorphism, và các tập đóng là phần bù của các tập mở. Bao đóng của $A$ là tập các giới hạn của các dãy của $A$ (@thm:mtop-closure-limits), nên phần 1 cho $f(\overline{A}) = \overline{f(A)}$. Một tập là trù mật khi bao đóng của nó là toàn bộ không gian, và $f$ là toàn ánh.
3. Một điểm $x$ là cô lập khi $\{ x \}$ là mở.
4. Một tập trù mật đếm được của $X$ đi tới một tập trù mật đếm được của $Y$, theo phần 2, và $f^{-1}$ làm điều tương tự theo chiều ngược lại.
5. Một không gian là compact khi và chỉ khi nó compact theo dãy (@thm:cpt-sequential-equivalence). Cho $X$ compact theo dãy, và cho $(y_n)$ là một dãy của $Y$. Một dãy con của $(f^{-1}(y_n))$ hội tụ, và theo phần 1, cùng dãy con đó của $(y_n)$ hội tụ. Chiều kia suy ra theo cùng cách với $f^{-1}$.
:::

::: lean prop:mcont-topological
:::

Vậy $[0, 1]$ và $(0, 1)$ không đồng phôi, vì một tập compact còn tập kia thì không. Đường tròn $S$ và $[0, 2\pi)$ không đồng phôi vì cùng lý do đó, và vì vậy không ánh xạ nào sửa được @ex:mcont-circle-bijection. Các cặp khác cần các tính chất khác. Các khoảng $[0, 1)$ và $(0, 1)$ đều khả li, không compact và không có điểm cô lập. Chúng không đồng phôi: bỏ điểm $0$ khỏi $[0, 1)$ còn lại một khoảng, trong khi bỏ một điểm bất kỳ khỏi $(0, 1)$ còn lại hai mảnh. Chương 6 làm chính xác chữ “mảnh”, và @exr:mcont-circle-interval dùng ý tưởng này cùng với định lý giá trị trung gian.

::: check chk:mcont-homeomorphisms
1. Tìm một phép đồng phôi từ $(0, 1)$ lên $(1, \infty)$ và một phép đồng phôi từ $\mathbb{R}$ lên $(0, \infty)$.
2. Chứng minh rằng ánh xạ $x \mapsto x^3$ là một phép đồng phôi của $\mathbb{R}$. Suy ra $d(x, y) = |x^3 - y^3|$ là một mêtric trên $\mathbb{R}$ tương đương với $|x - y|$.
3. Chứng minh rằng tính hữu hạn và tính đếm được là các tính chất tôpô. Tính chất mỗi hình cầu là một tập hữu hạn có phải là một tính chất tôpô không?
:::
