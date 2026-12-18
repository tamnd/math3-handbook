---
title: Độ đo ngoài
source: content/N6-measure/03-lebesgue-measure/01-omeas-outer.md
source_hash: "1d283852"
translator: agent
reviewed_by: ""
---

Một khoảng có hai đầu $a \le b$ có độ dài $\ell = b - a$, dù nó mở, đóng hay nửa mở. Các tập khác nhận kích thước của chúng từ các phủ, như trong @fig:omeas-opening. Các Mục 3.1 đến 3.6 làm việc trong $\mathbb{R}$, và @sec:omeas-rn chuyển sang $\mathbb{R}^n$.

## Phủ bằng các khoảng

Một phủ của $E \subseteq \mathbb{R}$ bằng các khoảng mở là một dãy $I_1, I_2, \dots$ các khoảng mở với $E \subseteq \bigcup_k I_k$. Ta cho phép khoảng rỗng $(a, a)$ có độ dài $0$, nên một danh sách hữu hạn cũng là một phủ.

::: definition def:omeas-lebesgue-outer (Độ đo ngoài Lebesgue)
**Độ đo ngoài Lebesgue** của một tập $E \subseteq \mathbb{R}$ là
$$ m^*(E) = \inf \Big\{ \sum_{k=1}^{\infty} \ell(I_k) : I_1, I_2, \dots \text{ là các khoảng mở với } E \subseteq \bigcup_{k=1}^{\infty} I_k \Big\}. $$ {#eq:omeas-outer}
Đó là một số trong $[0, \infty]$, và nó được định nghĩa cho mọi tập con của $\mathbb{R}$.
:::

::: example ex:omeas-opening-set
Lấy tập $E$ của @fig:omeas-opening, gồm khoảng $[0.2, 0.5]$ cùng với các điểm $p_n = 0.9 - 0.3 \cdot 2^{-n}$ với $n \ge 0$ và giới hạn $0.9$ của chúng. Cố định $\delta > 0$. Phủ $[0.2, 0.5]$ bằng $(0.2 - \delta, 0.5 + \delta)$, phủ điểm $p_n$ bằng một khoảng mở dài $\delta 2^{-n}$, và phủ điểm $0.9$ bằng một khoảng mở dài $\delta$. Tổng độ dài là
$$ 0.3 + 2\delta + \sum_{n=0}^{\infty} \delta 2^{-n} + \delta = 0.3 + 5\delta. $$
Vậy $m^*(E) \le 0.3 + 5\delta$ với mọi $\delta > 0$, và $m^*(E) \le 0.3$. @thm:omeas-interval dưới đây chỉ ra rằng $m^*([0.2, 0.5]) = 0.3$, và vì mọi phủ của $E$ cũng phủ $[0.2, 0.5]$ nên ta được $m^*(E) = 0.3$. Các điểm không thêm gì.
:::

Cùng mẹo ấy dùng được cho mọi dãy điểm. @fig:omeas-rationals liệt kê các số hữu tỉ của $[0, 1]$ theo mẫu số, như Chương 1 đã làm, và đặt một khoảng dài $\varepsilon 2^{-n}$ quanh số thứ $n$.

::: figure fig:omeas-rationals {fig=n6-omeas-rationals width=0.85}
Các khoảng mở quanh tám số hữu tỉ đầu tiên của $[0, 1]$. Hàng $n$ là khoảng dài $\varepsilon/2^n$ có tâm tại $r_n$, vẽ với $\varepsilon = 1$. Độ dài giảm một nửa từ hàng này sang hàng sau, nên mọi khoảng gộp lại có tổng độ dài $\varepsilon$, dù có bao nhiêu số hữu tỉ.
:::

::: proposition prop:omeas-countable-null
Mọi tập đếm được $E \subseteq \mathbb{R}$ có $m^*(E) = 0$. Một tập $E$ có độ đo không theo nghĩa của N3 (@def:leb-measure-zero) khi và chỉ khi $m^*(E) = 0$.
:::

::: proof
Liệt kê $E$ thành $x_1, x_2, \dots$ (nếu $E$ hữu hạn thì danh sách hữu hạn). Với $\varepsilon > 0$ đặt $I_n = (x_n - \varepsilon 2^{-n-1}, x_n + \varepsilon 2^{-n-1})$. Các khoảng này phủ $E$ và độ dài của chúng cộng lại bằng $\sum_n \varepsilon 2^{-n} = \varepsilon$. Vậy $m^*(E) \le \varepsilon$ với mọi $\varepsilon > 0$, và $m^*(E) = 0$.

N3 nói rằng $E$ có độ đo không nếu với mọi $\varepsilon > 0$ có một phủ của $E$ bằng các khoảng mở với tổng độ dài nhỏ hơn $\varepsilon$. Điều này nói đúng rằng cận dưới đúng trong @eq:omeas-outer bằng $0$.
:::

Vậy $m^*(\mathbb{Q}) = 0$, dù $\mathbb{Q}$ trù mật trong $\mathbb{R}$. Độ đo ngoài không nhìn thấy tính trù mật.

## Ba tính chất

::: proposition prop:omeas-outer-properties
Độ đo ngoài Lebesgue có các tính chất sau.

1. $m^*(\varnothing) = 0$.
2. Nếu $A \subseteq B$ thì $m^*(A) \le m^*(B)$.
3. Với mọi dãy tập $E_1, E_2, \dots$,
$$ m^*\Big(\bigcup_{j=1}^{\infty} E_j\Big) \le \sum_{j=1}^{\infty} m^*(E_j). $$ {#eq:omeas-subadditive}
:::

::: proof
1. Khoảng rỗng phủ $\varnothing$.
2. Mọi phủ của $B$ là một phủ của $A$, nên cận dưới đúng cho $A$ được lấy trên một họ lớn hơn.
3. Nếu có $m^*(E_j) = \infty$ thì không có gì phải chứng minh. Trường hợp còn lại, cố định $\varepsilon > 0$. Với mỗi $j$ chọn một phủ $I_{j,1}, I_{j,2}, \dots$ của $E_j$ với $\sum_k \ell(I_{j,k}) \le m^*(E_j) + \varepsilon 2^{-j}$. Mọi khoảng $I_{j,k}$ gộp lại là một họ đếm được phủ $\bigcup_j E_j$. Xếp chúng thành một dãy. Tổng các số hạng không âm không phụ thuộc thứ tự, nên
$$ m^*\Big(\bigcup_j E_j\Big) \le \sum_j \sum_k \ell(I_{j,k}) \le \sum_j \big(m^*(E_j) + \varepsilon 2^{-j}\big) = \sum_j m^*(E_j) + \varepsilon. $$
Cho $\varepsilon \to 0$.
:::

Tính chất 3 là tính cộng tính dưới đếm được. Chứng minh chia sai số $\varepsilon$ thành các phần $\varepsilon 2^{-j}$, mỗi tập một phần, và cách làm này còn gặp lại nhiều lần.

Các phủ di chuyển theo tập. Nếu $I_k$ phủ $E$ thì $I_k + x$ phủ $E + x = \{e + x : e \in E\}$ với cùng các độ dài, và $r I_k$ phủ $r E$ với $r \ne 0$, với các độ dài nhân với $|r|$. Cả hai ánh xạ đều đảo ngược được, nên
$$ m^*(E + x) = m^*(E), \qquad m^*(rE) = |r| \, m^*(E). $$ {#eq:omeas-translate}

## Độ đo ngoài của một khoảng

Ta còn phải kiểm tra rằng độ đo ngoài cho một khoảng đúng độ dài của nó. Chặn khó nói rằng không phủ nào bằng nhiều khoảng có thể thắng một khoảng, và để có nó ta cần tính compact.

::: theorem thm:omeas-interval (Độ đo ngoài của một khoảng là độ dài của nó)
Với mọi khoảng $I$ có hai đầu $a \le b$, mở, đóng hay nửa mở, $m^*(I) = b - a$. Mọi khoảng không bị chặn có độ đo ngoài $\infty$.
:::

::: proof
Trước hết cho $I = [a, b]$. Phủ $(a - \varepsilon, b + \varepsilon)$ cho $m^*([a, b]) \le b - a + 2\varepsilon$ với mọi $\varepsilon > 0$.

Với chặn kia, cho $I_1, I_2, \dots$ là các khoảng mở phủ $[a, b]$. Ta chứng minh $\sum_k \ell(I_k) \ge b - a$. Khoảng $[a, b]$ là compact, nên theo định lý Heine-Borel (@thm:heine-borel) có hữu hạn khoảng $I_k$ đã phủ nó. Chỉ cần chứng minh rằng hữu hạn khoảng này có tổng độ dài ít nhất $b - a$.

Chọn trong chúng một khoảng $(a_1, b_1)$ chứa $a$. Nếu $b_1 > b$ thì dừng. Nếu không thì $b_1 \in [a, b]$, nên có một khoảng $(a_2, b_2)$ của họ hữu hạn chứa $b_1$. Khi đó $a_2 < b_1 < b_2$. Nếu $b_2 > b$ thì dừng; nếu không thì chọn $(a_3, b_3)$ chứa $b_2$, và cứ thế. Các đầu phải tăng, $b_1 < b_2 < \cdots$, nên không khoảng nào được chọn hai lần, và quá trình dừng sau không quá số bước bằng số khoảng của họ, tại một $(a_N, b_N)$ với $b_N > b$. Vì $a_{i+1} < b_i$ với mỗi $i$,
$$ \sum_{i=1}^{N} (b_i - a_i) = b_N - a_1 + \sum_{i=1}^{N-1} (b_i - a_{i+1}) > b_N - a_1 > b - a. $$
Các khoảng được chọn là một số trong các $I_k$, nên $\sum_k \ell(I_k) \ge b - a$. Điều này cho $m^*([a, b]) \ge b - a$.

Nếu $I$ là một khoảng bị chặn bất kỳ có hai đầu $a < b$ thì $[a + \varepsilon, b - \varepsilon] \subseteq I \subseteq [a, b]$ với $\varepsilon > 0$ nhỏ, và theo tính đơn điệu $b - a - 2\varepsilon \le m^*(I) \le b - a$. Một khoảng không bị chặn chứa các khoảng $[c, c + n]$ với mọi $n$, nên độ đo ngoài của nó ít nhất là $n$ với mọi $n$.
:::

N3 đã chứng minh cùng chặn đó trong @thm:leb-interval-not-null. Cùng với @eq:omeas-subadditive, nó cho thấy các số vô tỉ của $[0, 1]$ có độ đo ngoài $1$, dù chúng không chứa khoảng nào (@exr:omeas-rationals-cover).

## Độ đo ngoài không cộng tính

Chương 1 đã dựng một tập Vitali $V \subseteq [0, 1)$ mà các tịnh tiến $V + q$ với các số hữu tỉ $q \in [-1, 1]$ rời nhau từng đôi và nằm giữa $[0, 1)$ và $[-1, 2)$. Nếu $m^*$ cộng tính đếm được trên các tập này thì theo @eq:omeas-translate
$$ 1 \le \sum_{q} m^*(V + q) = \sum_q m^*(V) \le 3, $$
điều này không thể xảy ra: tổng của đếm được bản sao của một số là $0$ hoặc $\infty$. Mục sau tìm một họ lớn các tập mà trên đó $m^*$ cộng tính.

## Độ đo ngoài nói chung

Ba tính chất của @prop:omeas-outer-properties là tất cả những gì mục sau dùng. Vì thế ta đặt tên cho chúng.

::: definition def:omeas-outer-measure (Độ đo ngoài)
Một **độ đo ngoài** trên một tập $X$ là một hàm $\mu^*$ từ mọi tập con của $X$ vào $[0, \infty]$ sao cho $\mu^*(\varnothing) = 0$, $\mu^*(A) \le \mu^*(B)$ mỗi khi $A \subseteq B$, và $\mu^*(\bigcup_j E_j) \le \sum_j \mu^*(E_j)$ với mọi dãy tập con $E_j$.
:::

::: example ex:omeas-outer-examples
1. Độ đo ngoài Lebesgue $m^*$ là một độ đo ngoài trên $\mathbb{R}$.
2. Hàm đếm, $\mu^*(E)$ là số điểm của $E$ (hoặc $\infty$), là một độ đo ngoài trên mọi tập.
3. Trên một tập $X$ có ít nhất hai điểm, đặt $\mu^*(\varnothing) = 0$ và $\mu^*(E) = 1$ với mọi $E$ khác rỗng. Đây là một độ đo ngoài: một hợp các tập chỉ rỗng khi mọi tập đều rỗng.
4. Trên $\mathbb{R}$, đặt $\mu^*(E) = 0$ nếu $E$ đếm được và $\mu^*(E) = 1$ nếu không. Một hợp đếm được các tập đếm được là đếm được, nên tính cộng tính dưới đúng.
:::

Cách dựng $m^*$ dùng được cho mọi họ tập phủ. Cho $\mathcal{C}$ là một họ tập con của $X$ chứa $\varnothing$, và cho $\rho : \mathcal{C} \to [0, \infty]$ với $\rho(\varnothing) = 0$. Giả sử mọi tập $E \subseteq X$ được phủ bởi một dãy nào đó trong $\mathcal{C}$. Đặt
$$ \mu^*(E) = \inf \Big\{ \sum_{k} \rho(C_k) : C_k \in \mathcal{C}, \ E \subseteq \bigcup_k C_k \Big\}. $$ {#eq:omeas-outer-from-cover}

::: proposition prop:omeas-outer-from-cover
Hàm $\mu^*$ của @eq:omeas-outer-from-cover là một độ đo ngoài trên $X$, và $\mu^*(C) \le \rho(C)$ với mọi $C \in \mathcal{C}$.
:::

::: proof
Chứng minh của @prop:omeas-outer-properties chỉ dùng việc các phủ có thể ghép lại với nhau và mọi tập đều có một phủ; thay $\ell$ bằng $\rho$. Tập $C$ tự phủ chính nó, nên $\mu^*(C) \le \rho(C)$.
:::

Bất đẳng thức có thể chặt, vì các phủ bằng những tập nhỏ hơn có thể thắng. Với độ dài, @thm:omeas-interval cho dấu bằng, và @sec:omeas-extension tìm một điều kiện trên $\rho$ cho dấu bằng trong trường hợp tổng quát.

::: check chk:omeas-outer
1. Dùng các phủ để chứng minh rằng $m^*(\{1/n : n \ge 1\} \cup [2, 5]) = 3$.
2. Vì sao chứng minh của @thm:omeas-interval cần phủ con hữu hạn? Chuỗi các khoảng sẽ đứt ở đâu với một họ vô hạn?
3. Đặt $\mu^*(E) = 0$ với $E \subseteq \mathbb{N}$ hữu hạn và $\mu^*(E) = 1$ với $E$ vô hạn. $\mu^*$ có phải là một độ đo ngoài trên $\mathbb{N}$ không?
:::
