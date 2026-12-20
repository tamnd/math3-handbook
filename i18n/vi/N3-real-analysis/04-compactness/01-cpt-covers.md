---
title: Phủ mở và tập compact
source: content/N3-real-analysis/04-compactness/01-cpt-covers.md
source_hash: "47725f69"
translator: agent
reviewed_by: ""
---

Một tập được phủ bởi một họ tập khi mỗi điểm của nó nằm trong một tập của họ. Các tập trong mục này là các tập mở của một không gian mêtric $X$, và các họ có thể vô hạn. Câu hỏi là khi nào hữu hạn tập trong số đó đã đủ làm việc này.

::: definition def:cpt-open-cover (Phủ mở)
Cho $A$ là một tập con của một không gian mêtric $X$. Một họ $\mathcal{U} = (U_i)_{i \in I}$ các tập mở của $X$ là một **phủ mở** của $A$ khi $A \subseteq \bigcup_{i \in I} U_i$. Một **phủ con** của $\mathcal{U}$ là một họ con $(U_i)_{i \in J}$, với $J \subseteq I$, vẫn còn là một phủ mở của $A$. Phủ con là hữu hạn khi $J$ hữu hạn.
:::

::: lean def:cpt-open-cover
:::

Tập chỉ số $I$ có thể hữu hạn, đếm được hoặc không đếm được. Các khoảng $(x - 1, x + 1)$, mỗi khoảng cho một $x \in \mathbb{R}$, tạo thành một phủ mở của $\mathbb{R}$ đánh chỉ số bởi $\mathbb{R}$. Các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$ tạo thành một phủ con, và nó đếm được. Không họ con hữu hạn nào phủ $\mathbb{R}$, vì một hợp hữu hạn các khoảng bị chặn là bị chặn.

::: definition def:cpt-compact (Tập compact)
Một tập con $K$ của một không gian mêtric $X$ là một **tập compact**, hay là **compact**, khi mỗi phủ mở của $K$ có một phủ con hữu hạn. Không gian mêtric $X$ là compact khi nó là một tập compact của chính nó.
:::

::: lean def:cpt-compact
:::

Định nghĩa đòi hỏi một phủ con hữu hạn của mỗi phủ mở. Để chỉ ra $K$ không compact, chỉ cần một phủ mở không có phủ con hữu hạn. Để chỉ ra $K$ compact, ta phải xử lý mọi phủ mở cùng một lúc.

::: example ex:cpt-first-examples (Các tập compact và các tập không compact)
1. Một tập hữu hạn $K = \{ x_1, \dots, x_n \}$ là compact. Cho một phủ mở, với mỗi $k$ chọn một phần tử $U_{i_k}$ chứa $x_k$. Khi đó $U_{i_1}, \dots, U_{i_n}$ phủ $K$.
2. Khoảng $(0, 1]$ không compact. Các tập $U_n = (1/n, 2)$ với $n \ge 1$ phủ nó, vì mỗi $x > 0$ có $x > 1/n$ khi $n$ lớn. Các tập lớn dần theo $n$, nên một họ con hữu hạn có hợp là $U_N$ với $N$ là chỉ số lớn nhất của nó. Tập này không chứa điểm $1/N$ của $(0, 1]$ (@fig:cpt-no-subcover).
3. Tập $\mathbb{N}$ với mêtric rời rạc không compact. Mỗi hình cầu $B(n, \tfrac12) = \{n\}$ là mở, và các hình cầu này phủ $\mathbb{N}$. Một phủ con phải giữ lại mỗi hình cầu đó, nên không phủ con nào hữu hạn.
4. Tập $K = \{0\} \cup \{ 1/n : n \ge 1 \}$ của $\mathbb{R}$ là compact. Cho một phủ mở, chọn một phần tử $U$ chứa $0$. Nó chứa một khoảng $(-r, r)$, và do đó nó chứa $1/n$ với mỗi $n > 1/r$. Mỗi điểm trong hữu hạn điểm còn lại nằm trong một phần tử nào đó, và các phần tử này cùng với $U$ phủ $K$.
:::

::: figure fig:cpt-no-subcover {fig=n3-cpt-no-subcover width=0.85}
Khoảng $(0, 1]$, vẽ có màu, và một số phần tử của phủ mở của nó bởi các khoảng $U_n = (1/n, 2)$. Mỗi điểm của $(0, 1]$ nằm trong một $U_n$ nào đó, nhưng các khoảng lớn dần theo $n$, và hữu hạn khoảng bất kỳ trong số đó có hợp là $U_N$, tập này không chứa các điểm gần $0$.
:::

Các phần 2 và 4 khác nhau ở một điểm. Tập $\{ 1/n \}$ không có $0$ thì không compact: các khoảng $(\tfrac{1}{n} - \tfrac{1}{3n^2}, \tfrac1n + \tfrac{1}{3n^2})$ mỗi khoảng chứa một điểm của nó và chúng phủ nó. Thêm điểm giới hạn $0$ làm cho tập trở thành compact. Mệnh đề tiếp theo giải thích điều này.

## Tập compact là đóng và bị chặn

::: proposition prop:cpt-closed-bounded (Tập compact là đóng và bị chặn)
Mỗi tập compact $K$ của một không gian mêtric $X$ là đóng và bị chặn.
:::

::: proof
Nếu $K$ rỗng, không có gì để chứng minh. Ngược lại, cố định một điểm $a \in K$. Các hình cầu $B(a, n)$ với $n \ge 1$ phủ $X$, nên chúng phủ $K$. Một phủ con hữu hạn có một bán kính lớn nhất $N$, và các hình cầu lớn dần theo $n$, nên $K \subseteq B(a, N)$. Vậy $K$ bị chặn.

Về tính đóng, lấy một điểm $x \notin K$ và đặt $U_n = \{ y \in X : d(y, x) > 1/n \}$. Mỗi $U_n$ là mở: nếu $d(y, x) > 1/n$, bất đẳng thức tam giác đặt hình cầu $B(y, d(y, x) - 1/n)$ vào trong $U_n$. Mỗi $y \in K$ khác $x$, nên $d(y, x) > 0$ và $y \in U_n$ khi $n$ lớn. Vậy các tập $U_n$ phủ $K$. Chúng lớn dần theo $n$, nên một phủ con hữu hạn cho $K \subseteq U_N$ với một $N$. Khi đó hình cầu $B(x, 1/N)$ không giao $K$. Vậy phần bù của $K$ là mở, và $K$ đóng.
:::

::: lean prop:cpt-closed-bounded
:::

Chiều ngược lại nói chung không đúng. Trong phần 3 của @ex:cpt-first-examples, không gian $\mathbb{N}$ với mêtric rời rạc là đóng trong chính nó và bị chặn, vì mọi khoảng cách đều không quá 1, nhưng nó không compact. @sec:cpt-totally-bounded đưa ra một tập đóng bị chặn của $\ell^2$ không compact, và cũng có những tập như vậy trong $\ell^1$, $\ell^\infty$ và $C[0, 1]$. Trong $\mathbb{R}^m$ chiều ngược lại đúng, và đây là định lý Heine và Borel trong @sec:cpt-heine-borel.

::: proposition prop:cpt-closed-subset (Tập con đóng của tập compact)
Cho $K$ là một tập compact của một không gian mêtric $X$, và cho $F \subseteq K$ là một tập đóng của $X$. Khi đó $F$ compact.
:::

::: proof
Cho $\mathcal{U}$ là một phủ mở của $F$. Phần bù $X \setminus F$ là mở, và thêm nó vào $\mathcal{U}$ cho một phủ mở của $X$, do đó của $K$. Một phủ con hữu hạn của $K$ phủ $F$. Nó có thể chứa $X \setminus F$, tập không có điểm nào của $F$, nên sau khi bỏ nó đi, hữu hạn phần tử còn lại của $\mathcal{U}$ phủ $F$.
:::

::: lean prop:cpt-closed-subset
:::

## Tính compact không phụ thuộc vào không gian lớn hơn

Một tập $K$ có compact hay không chỉ phụ thuộc vào $K$ với các khoảng cách của chính nó, chứ không phụ thuộc vào không gian xung quanh nó. Điều này quan trọng vì ta thường xem một tập compact như một không gian mêtric riêng.

::: proposition prop:cpt-intrinsic (Tính compact là một tính chất của không gian con)
Cho $K$ là một tập con của một không gian mêtric $X$. Khi đó $K$ là một tập compact của $X$ khi và chỉ khi không gian mêtric $K$, với mêtric cảm sinh, là compact.
:::

::: proof
Theo @prop:mtop-relatively-open, các tập mở của không gian $K$ là các tập $U \cap K$ với $U$ mở trong $X$. Giả sử $K$ compact trong $X$, và cho $(V_i)$ là một phủ của $K$ bởi các tập mở của $K$. Viết $V_i = U_i \cap K$ với $U_i$ mở trong $X$. Các tập $U_i$ tạo thành một phủ mở của $K$ trong $X$, nên hữu hạn tập trong số đó phủ $K$, và các $V_i$ tương ứng phủ $K$. Chiều còn lại là cùng lập luận đó đọc ngược lại: từ một phủ mở $(U_i)$ trong $X$, chuyển sang phủ $(U_i \cap K)$ của không gian $K$.
:::

::: lean prop:cpt-intrinsic
:::

Vậy một tập compact của $X$ tự nó là một không gian mêtric compact, và một không gian mêtric compact là compact trong mỗi không gian chứa nó với cùng các khoảng cách. Theo @prop:cpt-closed-bounded, khi đó nó đóng trong mỗi không gian như vậy. So sánh với phần 1 của @thm:cmpl-closed-subspace, phần này nói điều tương tự cho các không gian đầy đủ. Tính đầy đủ không đủ để làm cho một tập compact, vì $\mathbb{R}$ đầy đủ và không compact. Ngược lại, tính compact cho tính đầy đủ, như các mục tiếp theo cho thấy.

::: check chk:cpt-covers
1. Đưa ra một phủ mở của $[0, \infty)$ không có phủ con hữu hạn, và một phủ mở của $(0, 1)$ không có phủ con hữu hạn.
2. Cho $K$ và $L$ là các tập compact của $X$. Chứng minh rằng $K \cap L$ compact.
3. Tập $\{ 1/n : n \ge 1 \} \cup \{ 1 + 1/n : n \ge 1 \}$ có compact không? Điều gì thay đổi nếu ta thêm các điểm $0$ và $1$?
:::
