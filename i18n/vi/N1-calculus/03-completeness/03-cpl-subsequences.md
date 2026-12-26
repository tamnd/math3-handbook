---
title: Dãy con và định lý Bolzano-Weierstrass
source: content/N1-calculus/03-completeness/03-cpl-subsequences.md
source_hash: "b334b9b3"
translator: agent
reviewed_by: ""
---

Dãy $a_n = (-1)^n (1 + 1/n)$ phân kỳ, nhưng nó gồm hai phần hội tụ. Các số hạng có chỉ số chẵn là $\tfrac32, \tfrac54, \tfrac76, \dots$ và dần tới 1. Các số hạng có chỉ số lẻ là $-2, -\tfrac43, -\tfrac65, \dots$ và dần tới $-1$. Một phần của dãy giữ nguyên thứ tự các số hạng là một dãy con.

::: definition def:subsequence (Dãy con)
Cho dãy $(a_n)$ và một dãy tăng ngặt các số nguyên dương $n_1 < n_2 < n_3 < \dots$. Dãy $(b_k)$ với $b_k = a_{n_k}$ là một **dãy con** của $(a_n)$.
:::

::: lean def:subsequence
:::

Chỉ số của dãy con là $k$, không phải $n$. Số hạng $b_k$ là số hạng thứ $k$ mà ta giữ lại, còn $n_k$ cho biết nó nằm ở vị trí nào trong dãy ban đầu. Với các số hạng chẵn ở trên, $n_k = 2k$ và $b_k = a_{2k} = 1 + 1/(2k)$. Vì các $n_k$ là các số nguyên dương phân biệt xếp theo thứ tự tăng, quy nạp cho
$$ n_k \ge k \quad \text{với mọi } k . $$ {#eq:cpl-nk-ge-k}
Dãy $a_1, a_1, a_2, a_2, \dots$ không phải là dãy con của $(a_n)$, vì nó dùng một số hạng hai lần. Dãy $a_2, a_1, a_3, a_4, \dots$ cũng không phải là dãy con, vì nó đổi thứ tự.

## Dãy con của một dãy hội tụ

::: proposition prop:cpl-subsequence-limit (Dãy con giữ nguyên giới hạn)
Nếu $a_n \to L$ thì mọi dãy con của $(a_n)$ cũng dần tới $L$.
:::

::: proof
Cho $\varepsilon > 0$, và lấy $N$ sao cho $\lvert a_n - L \rvert < \varepsilon$ với mọi $n \ge N$. Với $k \ge N$, @eq:cpl-nk-ge-k cho $n_k \ge k \ge N$, nên $\lvert a_{n_k} - L \rvert < \varepsilon$.
:::

::: lean prop:cpl-subsequence-limit
:::

Mệnh đề này là một phép thử nhanh cho sự phân kỳ. Nếu hai dãy con có giới hạn khác nhau thì dãy không có giới hạn, vì nếu có thì cả hai dãy con đều phải dần tới giới hạn đó. @fig:cpl-subsequence minh họa điều này cho ví dụ ở đầu mục.

::: figure fig:cpl-subsequence {fig=n1-subsequence width=1}
Dãy $a_n = (-1)^n (1 + 1/n)$. Các số hạng chẵn $b_k = a_{2k}$ (điểm tô đặc) lập thành một dãy con dần tới 1, và các số hạng lẻ (điểm rỗng) lập thành một dãy con dần tới $-1$. Hai dãy con có giới hạn khác nhau cho thấy $(a_n)$ phân kỳ.
:::

::: example ex:cpl-two-subsequences (Phân kỳ nhờ hai dãy con)
1. $a_n = \cos(n \pi / 3)$. Dãy con $a_{6k} = 1$ dần tới 1, và $a_{6k+3} = -1$ dần tới $-1$. Vậy $(a_n)$ phân kỳ.
2. $a_n = n^{(-1)^n}$, tức là $1, 2, \tfrac13, 4, \tfrac15, \dots$. Các số hạng lẻ dần tới 0, còn các số hạng chẵn không bị chặn. Vậy $(a_n)$ phân kỳ.
:::

## Định lý Bolzano-Weierstrass

Một dãy bị chặn không nhất thiết hội tụ. Định lý sau nói rằng nó luôn có một phần hội tụ. Đây là hệ quả quan trọng thứ hai của tính đầy đủ, và các chương sau dùng nó để chứng minh một hàm liên tục trên một khoảng đóng có giá trị lớn nhất.

::: theorem thm:bolzano-weierstrass (Định lý Bolzano-Weierstrass)
Mọi dãy số thực bị chặn đều có một dãy con hội tụ.
:::

::: lean thm:bolzano-weierstrass
:::

Chứng minh thứ nhất chia đôi một khoảng nhiều lần, rồi áp dụng tính chất khoảng lồng nhau (@prop:reals-nested-intervals) của Chương 1. @fig:cpl-bisection-bw vẽ các bước cho một dãy cụ thể.

::: proof
Giả sử $\lvert a_n \rvert \le M$ với mọi $n$, và đặt $I_0 = [-M, M]$. Khi đó $I_0$ chứa $a_n$ với vô số $n$, thật ra với mọi $n$.

Giả sử $I_k = [c_k, d_k]$ chứa $a_n$ với vô số $n$. Cắt nó tại trung điểm thành hai nửa đóng. Ít nhất một nửa chứa $a_n$ với vô số $n$, vì nếu không thì $I_k$ chỉ chứa hữu hạn số hạng. Gọi $I_{k+1}$ là một nửa như vậy, lấy nửa bên trái nếu cả hai nửa đều thỏa. Ta được các khoảng đóng
$$ I_0 \supseteq I_1 \supseteq I_2 \supseteq \dots , \qquad d_k - c_k = \frac{2M}{2^k} . $$
Theo @prop:reals-nested-intervals, có một số $x$ thuộc mọi khoảng đó.

Bây giờ ta chọn các chỉ số. Gọi $n_1$ là một chỉ số với $a_{n_1} \in I_1$. Khi đã chọn $n_k$, khoảng $I_{k+1}$ chứa $a_n$ với vô số $n$, nên trong các chỉ số đó có một chỉ số với $n > n_k$; gọi $n_{k+1}$ là một chỉ số như thế. Khi đó $n_1 < n_2 < \dots$, và cả $a_{n_k}$ lẫn $x$ đều nằm trong $I_k$, nên
$$ \lvert a_{n_k} - x \rvert \le d_k - c_k = \frac{2M}{2^k} \le \frac{2M}{k} . $$
Vế phải dần tới 0, nên $a_{n_k} \to x$ theo @thm:squeeze.
:::

::: figure fig:cpl-bisection-bw {fig=n1-bisection-bw width=1}
Chứng minh của @thm:bolzano-weierstrass cho $a_n = (-1)^n (\tfrac12 + \tfrac1n)$. Mỗi hàng là một bản sao của trục số, với các số hạng là các vạch màu xám. Thanh đậm là $I_k$: đầu tiên là $[-2, 2]$, rồi $[-2, 0]$, $[-1, 0]$, $[-1, -\tfrac12]$, $[-\tfrac34, -\tfrac12]$ và $[-\tfrac58, -\tfrac12]$. Điểm tô đặc là số hạng được chọn $a_{n_k}$ với $n_k = 1, 3, 5, 7, 9$. Các khoảng thu hẹp dần về $-\tfrac12$.
:::

Trong hình, cả hai nửa của $[-2, 2]$ đều chứa vô số số hạng: các số hạng lẻ ở gần $-\tfrac12$ và các số hạng chẵn ở gần $\tfrac12$. Quy tắc chọn nửa bên trái, và từ đó trở đi các khoảng đi theo các số hạng lẻ. Chứng minh không nói cách quyết định một nửa có chứa vô số số hạng hay không. Với một dãy cho bởi công thức, bạn thường quyết định được, nhưng nói chung không có phép tính hữu hạn nào làm được việc này. Vậy định lý chứng minh một điểm tụ tồn tại mà không cho cách tìm nó.

## Chứng minh thứ hai, dùng các đỉnh

Chứng minh thứ hai tìm một dãy con đơn điệu rồi áp dụng @thm:monotone-convergence. Cách này dùng được cho mọi dãy, bị chặn hay không.

::: definition def:cpl-peak (Đỉnh)
Số hạng $a_m$ là một **đỉnh** của $(a_n)$ nếu $a_m \ge a_n$ với mọi $n > m$.
:::

::: lean def:cpl-peak
:::

Hãy hình dung các số hạng như những tòa tháp xếp thành hàng, và một người đứng trên tháp $m$ nhìn sang phải. Số hạng đó là một đỉnh nếu không có tòa tháp nào phía sau cao hơn. @fig:cpl-peak-points vẽ một dãy có vô số đỉnh và một dãy không có đỉnh nào.

::: figure fig:cpl-peak-points {fig=n1-peak-points width=1}
Các đỉnh. (a) Với $a_n = (2 + (-1)^n)/n$, các đỉnh là các số hạng chẵn $3/n$. Từ mỗi đỉnh, tầm nhìn sang phải (đường mảnh) đi qua phía trên mọi số hạng sau đó, và các đỉnh lập thành một dãy con giảm. (b) Với $b_n = -a_n$ không có đỉnh nào. Mỗi số hạng đều có một số hạng lớn hơn ở phía sau, và cách chọn $n_1 = 1$, $n_2 = 3$, $n_3 = 5$, và cứ thế, cho một dãy con tăng (điểm tô đặc).
:::

::: proposition prop:cpl-monotone-subsequence (Mọi dãy đều có một dãy con đơn điệu)
Mọi dãy số thực đều có một dãy con đơn điệu.
:::

::: proof
Trước hết, giả sử $(a_n)$ có vô số đỉnh, tại các chỉ số $m_1 < m_2 < \dots$. Mỗi $a_{m_k}$ là một đỉnh và $m_{k+1} > m_k$, nên $a_{m_k} \ge a_{m_{k+1}}$. Các đỉnh lập thành một dãy con giảm.

Tiếp theo, giả sử chỉ có hữu hạn đỉnh. Gọi $n_1$ là một chỉ số nằm sau đỉnh cuối cùng, hoặc $n_1 = 1$ nếu không có đỉnh nào. Số hạng $a_{n_1}$ không phải là đỉnh, nên có $n_2 > n_1$ với $a_{n_2} > a_{n_1}$. Số hạng $a_{n_2}$ cũng không phải là đỉnh, nên có $n_3 > n_2$ với $a_{n_3} > a_{n_2}$. Theo quy nạp, ta được một dãy con tăng ngặt.
:::

::: lean prop:cpl-monotone-subsequence
:::

Nếu $(a_n)$ bị chặn thì dãy con đơn điệu của @prop:cpl-monotone-subsequence bị chặn, nên hội tụ theo @thm:monotone-convergence. Đây là chứng minh thứ hai của @thm:bolzano-weierstrass. Chứng minh thứ nhất dùng tính chất khoảng lồng nhau, chứng minh thứ hai dùng định lý hội tụ đơn điệu, và cả hai điều này đều dựa vào tính đầy đủ.

::: check chk:cpl-subsequences
1. $a_3, a_5, a_7, \dots$ có phải là dãy con của $(a_n)$ không? $a_1, a_4, a_9, a_{16}, \dots$ thì sao? Còn $a_2, a_2, a_3, a_3, \dots$?
2. Dùng hai dãy con, chứng minh $a_n = \sin(n \pi / 2)$ phân kỳ.
3. Tìm các đỉnh của $a_n = 1/n$ và của $a_n = n$.
:::
