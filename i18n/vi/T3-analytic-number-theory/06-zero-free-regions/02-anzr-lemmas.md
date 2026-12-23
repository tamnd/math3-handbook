---
title: "Hai bổ đề về hàm chỉnh hình"
source: content/T3-analytic-number-theory/06-zero-free-regions/02-anzr-lemmas.md
source_hash: "8b875dc2"
translator: agent
reviewed_by: ""
---

Điều ta biết về $\zeta(s)$ gần $\sigma = 1$ là một cận của $|\zeta(s)|$. Các không điểm thể hiện trong $\frac{\zeta'}{\zeta}$. Con đường từ điều thứ nhất tới điều thứ hai đi qua $\log|\zeta(s)|$, phần thực của một lôgarit. Vì thế trước hết ta hỏi phần thực cho biết gì về cả hàm số.

## Phần thực chặn hàm số

Hàm $f(z) = \frac{2z}{1 + z}$ biến đĩa $|z| < 1$ thành nửa mặt phẳng $\operatorname{Re} w < 1$. Phần thực của nó nhỏ hơn $1$, nhưng $f(-0.9) = -18$. Vậy một cận trên của $\operatorname{Re} f$ không cho cận nào trên cả đĩa. Trên đĩa nhỏ hơn $|z| \le \frac12$ thì có: ở đó $|f(z)| \le 2$, và dấu bằng xảy ra tại $z = -\frac12$. Trong các hàm với $f(0) = 0$, ví dụ này là trường hợp xấu nhất. **Bổ đề Borel-Carathéodory** nói điều đó cho mọi đĩa.

::: lemma lem:anzr-borel-caratheodory (Borel và Carathéodory)
Cho $0 < r < R$. Cho $f$ chỉnh hình trên một tập mở chứa đĩa $|z - a| \le R$, và giả sử $\operatorname{Re} f(z) \le A$ trên đường tròn $|z - a| = R$.

1. Nếu $f(a) = 0$, thì với $|z - a| \le r$
$$ |f(z)| \le \frac{2r A}{R - r} , \qquad |f'(z)| \le \frac{2R A}{(R - r)^2} . $$ {#eq:anzr-borel-caratheodory}
2. Với giá trị $f(a)$ bất kỳ, ta có $|f(z)| \le \frac{2r A}{R - r} + \frac{R + r}{R - r} |f(a)|$ với $|z - a| \le r$.
:::

::: proof
Ta có thể giả sử $a = 0$. Với phần 1, viết $f(z) = \sum_{n \ge 1} c_n z^n$. Chuỗi này hội tụ đều với $|z| \le R$ theo @thm:cif-analytic. Trên đường tròn, $\operatorname{Re} f(R e^{i\theta})$ bằng một nửa tổng của các số hạng $c_n R^n e^{in\theta}$ và các số phức liên hợp của chúng. Lấy tích phân từng số hạng, ta thấy tích phân của $\operatorname{Re} f(R e^{i\theta})$ trên $[0, 2\pi]$ bằng $0$, và tích phân của $\operatorname{Re} f(R e^{i\theta}) \, e^{-in\theta}$ bằng $\pi c_n R^n$ với $n \ge 1$. Trong tích phân thứ hai, ta có thể thay $\operatorname{Re} f$ bằng $\operatorname{Re} f - A$. Hàm $A - \operatorname{Re} f$ không âm, nên
$$ \pi |c_n| R^n \le \int_0^{2\pi} \big( A - \operatorname{Re} f(R e^{i\theta}) \big) \, d\theta = 2\pi A . $$
Do đó $|c_n| \le \frac{2A}{R^n}$ với $n \ge 1$. Với $x = \frac rR$, ta được
$$ |f(z)| \le 2A \sum_{n \ge 1} x^n = \frac{2A x}{1 - x} , \qquad |f'(z)| \le \frac{2A}{R} \sum_{n \ge 1} n x^{n - 1} = \frac{2A}{R (1 - x)^2} , $$
và đó là hai cận cần tìm. Với phần 2, áp dụng phần 1 cho $f - f(0)$, hàm có phần thực không vượt quá $A + |f(0)|$ (@exr:anzr-borel-shift).
:::

Ước lượng Cauchy @eq:cif-estimates cần $|f|$ trên đường tròn. Ở đây chỉ cần một cận trên của phần thực, vì giá trị trung bình của nó bằng $0$. Bổ đề Schwarz cho một chứng minh thứ hai (@exr:anzr-borel-equality). @fig:anzr-borel vẽ một hàm đạt được cận này.

::: figure fig:anzr-borel {fig=t3-anzr-borel width=0.95}
Hàm $f(z) = \frac{2z}{1 + z}$. Bên trái: các đường tròn bán kính $\frac14$ (nét liền), $\frac12$ (nét đứt) và $0.7$ (chấm chấm) trong đĩa đơn vị. Bên phải: ảnh của chúng trong nửa mặt phẳng $\operatorname{Re} w < 1$. Hai điểm được đánh dấu là $z = -\frac12$ và $f(-\frac12) = -2$, tại đó cận $\frac{2r}{1 - r}$ được đạt tới.
:::

Các định lý chính chỉ dùng cận của $f'$, còn @exr:anzr-entire dùng phần 2.

## Các không điểm gần

Hàm $\frac{f'}{f}$ có dáng điệu như thế nào ở gần một không điểm $\rho$ của $f$? Với $\zeta$ và không điểm đầu tiên $\rho_1 = \frac12 + i\gamma_1$ của nó, trong đó $\gamma_1 = 14.1347\ldots$, chương trình cho các số sau tại $s = \sigma + i\gamma_1$.

| $\sigma$ | $0.51$ | $0.6$ | $0.75$ | $1$ |
|---|---|---|---|---|
| $\frac{\zeta'}{\zeta}(s)$ | $99.595 - 0.082i$ | $9.601 - 0.079i$ | $3.609 - 0.074i$ | $1.624 - 0.066i$ |
| $\frac{1}{s - \rho_1}$ | $100$ | $10$ | $4$ | $2$ |

Số hạng $\frac{1}{s - \rho_1}$ cho thấy vì sao các giá trị này lớn, và phần còn lại bị chặn. Bổ đề tiếp theo chứng minh điều này cho mọi hàm chỉnh hình có một cận đã biết.

::: lemma lem:anzr-local (Công thức địa phương)
Cho $R > 0$, và cho $f$ chỉnh hình trên một tập mở chứa đĩa $|s - s_0| \le R$. Giả sử $f(s_0) \neq 0$ và
$$ \Big| \frac{f(s)}{f(s_0)} \Big| \le e^M \qquad (|s - s_0| \le R) . $$ {#eq:anzr-local-bound}
Cho $\rho$ chạy qua các không điểm của $f$ với $|\rho - s_0| \le \frac R2$, mỗi không điểm được lặp lại theo cấp của nó. Khi đó với $|s - s_0| \le \frac R4$, nếu $s$ không phải là không điểm,
$$ \Big| \frac{f'}{f}(s) - \sum_\rho \frac{1}{s - \rho} \Big| \le \frac{16 M}{R} . $$ {#eq:anzr-local}
:::

::: proof
*Khử các không điểm bằng phép chia.* Chỉ có hữu hạn $\rho$, vì $f$ không đồng nhất bằng $0$ gần $s_0$ (@thm:cif-identity). Đặt
$$ g(s) = \frac{f(s)}{f(s_0)} \prod_\rho \frac{s_0 - \rho}{s - \rho} . $$
Sau khi bổ sung giá trị tại các điểm kỳ dị bỏ được, $g$ chỉnh hình ở mọi nơi mà $f$ chỉnh hình, $g(s_0) = 1$, và $g$ không có không điểm nào với $|s - s_0| \le \frac R2$.

*Cận vẫn đúng.* Trên đường tròn $|s - s_0| = R$ ta có $|s - \rho| \ge R - \frac R2 \ge |s_0 - \rho|$. Vậy mỗi thừa số có giá trị tuyệt đối không vượt quá $1$, và $|g| \le e^M$ trên đường tròn này. Theo @cor:cif-maximum-boundary, $|g| \le e^M$ trên cả đĩa. Các không điểm của $f$ trên đường tròn bán kính $R$ không gây trở ngại gì, vì ta chỉ khử các không điểm với $|\rho - s_0| \le \frac R2$.

*Lấy lôgarit.* Trong đĩa lớn, $g$ chỉ có hữu hạn không điểm, và chúng cách $s_0$ hơn $\frac R2$. Vậy $g$ không có không điểm nào trong một đĩa mở tâm $s_0$ với bán kính lớn hơn $\frac R2$ một chút. Ở đó $g = e^h$ với $h$ chỉnh hình và $h(s_0) = 0$ (@cor:cint-log-simply-connected). Hơn nữa $\operatorname{Re} h = \log|g| \le M$.

*Dùng bổ đề thứ nhất.* Áp dụng phần 1 của @lem:anzr-borel-caratheodory cho $h$ với các bán kính $\frac R4 < \frac R2$, ta được $|h'(s)| \le 2 \cdot \frac R2 \cdot M \cdot (\frac R4)^{-2} = \frac{16M}{R}$ với $|s - s_0| \le \frac R4$. Cuối cùng $h' = \frac{g'}{g} = \frac{f'}{f} - \sum_\rho \frac{1}{s - \rho}$.
:::

::: example ex:anzr-local (Một hàm có một không điểm)
Cho $f(z) = (1 - 4z) e^z$, $s_0 = 0$ và $R = 1$. Trên đĩa đơn vị $|f| \le 5e$, nên $M = 1 + \log 5 = 2.609\ldots$ Không điểm $\frac14$ đủ gần để được tính vào tổng, và $\frac{f'}{f}(z) = \frac{1}{z - 1/4} + 1$. Hiệu thật sự trong @eq:anzr-local là $1$, còn bổ đề cho phép $16M = 41.8$.
:::

@fig:anzr-local vẽ ba bán kính này. Với $\zeta(s)$ và $L(s, \chi)$ ta luôn lấy
$$ s_0 = \tfrac{17}{16} + it , \qquad R = \tfrac12 . $$ {#eq:anzr-center}
Khi đó đĩa lớn nằm trong $\frac{9}{16} \le \sigma \le \frac{25}{16}$, và công thức đúng tại $\sigma + it$ với $\frac{15}{16} \le \sigma \le \frac{19}{16}$. Sai số không vượt quá $32M$.

::: figure fig:anzr-local {fig=t3-anzr-local width=0.6}
Ba đường tròn của @lem:anzr-local quanh $s_0 = \frac{17}{16} + it$ với $R = \frac12$. Hàm số bị chặn trong đường tròn nét liền, các không điểm trong đường tròn nét đứt có mặt trong tổng, và công thức đúng trong đường tròn chấm chấm. Năm không điểm (các dấu chéo) là các điểm tự chọn để minh họa.
:::

## Từng không điểm một

Giả sử $s = \sigma + it$ nằm bên phải mọi không điểm $\rho = \beta + i\gamma$ trong tổng. Khi đó mỗi số hạng có phần thực dương:
$$ \operatorname{Re} \frac{1}{s - \rho} = \frac{\sigma - \beta}{(\sigma - \beta)^2 + (t - \gamma)^2} > 0 . $$ {#eq:anzr-positive}
Vậy ta có thể bỏ mọi không điểm mà ta không cần:
$$ - \operatorname{Re} \frac{f'}{f}(s) \le \frac{16M}{R} - \sum_{\rho \in S} \operatorname{Re} \frac{1}{s - \rho} $$ {#eq:anzr-one-sided}
với mọi tập $S$ gồm các không điểm $\rho$. Ta không cần biết có bao nhiêu không điểm.

::: check chk:anzr-lemmas
1. Cho $f(0) = 0$ và $\operatorname{Re} f \le 1$ trên $|z| = 1$. Khi đó $|f|$ có thể lớn đến đâu với $|z| \le \frac13$?
2. Trong chứng minh @lem:anzr-local, giả thiết rằng các không điểm trong tích thỏa mãn $|\rho - s_0| \le \frac R2$ được dùng ở đâu?
3. Vì sao không có cận dưới nào của $-\operatorname{Re} \frac{f'}{f}(s)$ tương tự như @eq:anzr-one-sided?
:::
