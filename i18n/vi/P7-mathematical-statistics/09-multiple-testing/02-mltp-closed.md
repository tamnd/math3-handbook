---
title: "Nguyên lý kiểm định đóng"
source: content/P7-mathematical-statistics/09-multiple-testing/02-mltp-closed.md
source_hash: "cbf1431b"
translator: agent
reviewed_by: ""
---

Một quy tắc cho nhiều kiểm định phải dùng được dù tập các giả thuyết đúng là tập nào. Nguyên lý bao đóng đưa yêu cầu này về một kiểm định cho mỗi giao của các giả thuyết.

## Các giả thuyết có thể cùng đúng

Gọi $\mathcal{P}$ là tập mọi phân phối mà dữ liệu có thể có. Các giả thuyết $H_1, \ldots, H_m$ là các tập con của $\mathcal{P}$, và $H_i$ đúng nếu phân phối $P$ của dữ liệu thuộc $H_i$. Nhiều giả thuyết có thể cùng đúng. Gọi $I_0$ là tập các chỉ số của các giả thuyết đúng và $m_0$ là số phần tử của tập này. Cả hai phụ thuộc vào $P$, và ta không biết chúng.

Với mỗi $i$, cho $p_i$ là một [[p-value|giá trị p]] nhận giá trị trong $[0, 1]$. Giá trị này được gọi là *hợp lệ* nếu $P(p_i \le t) \le t$ với mọi $t \in [0, 1]$ và mọi $P \in H_i$. Các giá trị p của P2 là hợp lệ (@thm:hyt-p-uniform). Ta gọi giá trị p của một giả thuyết đúng là “giá trị p đúng”. Các giá trị p còn lại có thể có phân phối bất kỳ.

Một *quy tắc* dựa vào dữ liệu để chọn một tập các giả thuyết và bác bỏ các giả thuyết đó. Gọi $R$ là số giả thuyết bị bác bỏ và $V$ là số giả thuyết đúng trong số đó. [[family-wise-error-rate|Tỉ lệ sai lầm theo họ]] của @def:hyt-fwer là $P(V \ge 1)$. Một quy tắc *kiểm soát* tỉ lệ này ở mức $\alpha$ nếu $P(V \ge 1) \le \alpha$ với mỗi $P \in \mathcal{P}$.

## Nguyên lý bao đóng

Với một tập chỉ số $I$ khác rỗng, đặt $H_I = \bigcap_{i \in I} H_i$. Giả thuyết này nói rằng mọi $H_i$ với $i \in I$ đều đúng; các giả thuyết còn lại có thể đúng hoặc sai. Với mỗi $I$, lấy một kiểm định $\phi_I$ nhận các giá trị $0$ và $1$ và có mức $\alpha$, tức là $P(\phi_I = 1) \le \alpha$ với mỗi $P \in H_I$. Theo **nguyên lý kiểm định đóng**, $2^m - 1$ kiểm định này cho một quy tắc đối với từng giả thuyết riêng lẻ [@marcus1976].

::: theorem thm:mltp-closed (Kiểm định đóng) {lean="none: một trường hợp hữu hạn là bài tập"}
Bác bỏ $H_i$ nếu $\phi_I = 1$ với mọi tập $I$ chứa $i$. Quy tắc này kiểm soát tỉ lệ sai lầm theo họ ở mức $\alpha$.
:::

::: proof
Nếu $I_0$ rỗng thì không thể có bác bỏ sai. Ngược lại, $P \in H_{I_0}$. Giả sử quy tắc bác bỏ một giả thuyết đúng $H_i$. Khi đó $i \in I_0$, nên $I_0$ là một trong các tập chứa $i$, và $\phi_{I_0} = 1$. Vậy $P(V \ge 1) \le P(\phi_{I_0} = 1) \le \alpha$.
:::

Chứng minh chỉ dùng $\phi_{I_0}$. Ta cần mọi kiểm định còn lại vì ta không biết $I_0$. Nếu không có phân phối nào thuộc $H_I$ thì điều kiện đối với $\phi_I$ là rỗng, và ta có thể lấy $\phi_I = 1$.

Mỗi quy tắc kiểm soát tỉ lệ sai lầm theo họ đều được chứa trong một bao đóng. Đặt $\phi_I = 1$ nếu quy tắc bác bỏ một $H_i$ nào đó với $i \in I$. Khi đó $\phi_I$ có mức $\alpha$, và bao đóng của các kiểm định này bác bỏ mọi giả thuyết mà quy tắc bác bỏ.

## Quy tắc Holm là một bao đóng

Lấy $\phi_I$ là kiểm định Bonferroni: bác bỏ $H_I$ nếu giá trị nhỏ nhất trong các $p_i$ với $i \in I$ không vượt quá $\frac{\alpha}{\lvert I \rvert}$. Với các giá trị p hợp lệ, kiểm định này có mức $\alpha$ (@thm:union-bound). Bao đóng xét $2^m - 1$ tập, nhưng [[holm-procedure|thủ tục Holm]] (@alg:hyt-holm) đạt cùng kết quả trong $m$ bước.

::: proposition prop:mltp-holm (Quy tắc Holm là bao đóng của kiểm định Bonferroni) {lean="none: không có trong Mathlib"}
Với mọi giá trị $p_1, \ldots, p_m$, kể cả khi có các giá trị bằng nhau, bao đóng của các kiểm định Bonferroni $\phi_I$ bác bỏ đúng những giả thuyết mà thủ tục Holm ở mức $\alpha$ bác bỏ.
:::

::: proof
Đánh số các giả thuyết sao cho $p_1 \le \cdots \le p_m$, với thứ tự tùy ý giữa các giá trị bằng nhau.

*Holm bác bỏ thì bao đóng bác bỏ.* Giả sử thủ tục Holm bác bỏ $H_j$. Khi đó $p_l \le \frac{\alpha}{m - l + 1}$ với mọi $l \le j$. Cho $I$ là một tập chứa $j$, và gọi $l$ là chỉ số nhỏ nhất trong $I$. Khi đó $l \le j$, và $I$ là tập con của $\{l, \ldots, m\}$. Vậy $\lvert I \rvert \le m - l + 1$, và
$$ \min_{i \in I} p_i = p_l \le \frac{\alpha}{m - l + 1} \le \frac{\alpha}{\lvert I \rvert} . $$
Do đó $\phi_I = 1$ với mỗi $I$ chứa $j$.

*Holm giữ lại thì bao đóng giữ lại.* Nếu thủ tục Holm không bác bỏ $H_j$ thì nó dừng tại một bước $l \le j$ nào đó có $p_l > \frac{\alpha}{m - l + 1}$. Tập $I = \{l, \ldots, m\}$ chứa $j$, có $m - l + 1$ phần tử, và giá trị p nhỏ nhất của nó là $p_l$. Vậy $\phi_I = 0$, và bao đóng không bác bỏ $H_j$.
:::

Cùng với @thm:mltp-closed, kết quả này chứng minh lại rằng thủ tục Holm kiểm soát tỉ lệ sai lầm theo họ (@prop:hyt-holm).

::: example ex:mltp-closure (Ba giả thuyết)
Trong @fig:mltp-closure, bao đóng bác bỏ $H_1$, vì các kiểm định của cả bốn tập chứa $1$ đều bác bỏ. Bao đóng không bác bỏ $H_2$ và cũng không bác bỏ $H_3$, vì kiểm định của $\{2, 3\}$ không bác bỏ. Thủ tục Holm so sánh $0.01$ với $0.0167$, rồi so sánh $0.03$ với $0.025$, và dừng lại.
:::

::: figure fig:mltp-closure {fig=p7-mltp-closure width=1.0}
Bao đóng của các kiểm định Bonferroni với $p_1 = 0.01$, $p_2 = 0.03$, $p_3 = 0.04$ và $\alpha = 0.05$. Mỗi ô so sánh giá trị p nhỏ nhất của một tập $I$ với $\frac{0.05}{\lvert I \rvert}$. Mọi kiểm định đều bác bỏ (ô được tô màu), trừ kiểm định của ô viền đứt nét $\{2, 3\}$.
:::

Một kiểm định $\phi_I$ tốt hơn cho một quy tắc tốt hơn. Trong $\{2, 3\}$, giá trị p nhỏ nhất hơi lớn quá mức cho phép, nhưng *cả hai* giá trị đều nhỏ hơn $0.05$. Kiểm định của mục tiếp theo sử dụng điều này.

::: check chk:mltp-closed
1. Với $m = 4$, bao nhiêu kiểm định phải bác bỏ thì bao đóng bác bỏ $H_1$?
2. Các giả thuyết là $\theta \le 0$ và $\theta \ge 1$ cho cùng một số thực $\theta$. Ta có thể lấy kiểm định nào cho giao của chúng? Khi đó bao đóng cho kết quả gì?
3. Trong phần đầu của chứng minh @prop:mltp-holm, ta dùng tính chất các giá trị p đã được sắp xếp ở đâu?
:::
