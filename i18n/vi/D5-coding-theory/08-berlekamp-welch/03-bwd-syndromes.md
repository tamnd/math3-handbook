---
title: "Hội chứng và phương trình khóa"
source: content/D5-coding-theory/08-berlekamp-welch/03-bwd-syndromes.md
source_hash: "09df1221"
translator: agent
reviewed_by: ""
---

Hội chứng của Mục 2.5 chỉ phụ thuộc vào lỗi, và nó chỉ có $n - k$ chữ cái. Các bộ giải mã của ba mục tiếp theo bắt đầu từ nó.

Từ đây đến hết Mục 8.6, mã là mã cyclic $\operatorname{RS}_q[n, k]$ của @thm:rsb-cyclic-rs, với $n = q - 1$, $1 \le k < n$ và một phần tử sinh $\alpha$ của $\mathbb{F}_q^\times$. Các vị trí được đánh số từ 0 đến $n - 1$, và các từ mã là các từ có $c(\alpha^j) = 0$ với $1 \le j \le n - k$. Ta giả thiết $t \ge 1$.

## Tổng lũy thừa của các lỗi

Cho $y = c + e$, trong đó $e$ có các chữ cái khác không $Y_1, \dots, Y_w$ tại các vị trí $i_1, \dots, i_w$. Ta gọi $X_l = \alpha^{i_l}$ là số định vị và $Y_l$ là giá trị của một lỗi. Các số định vị đôi một phân biệt và khác 0. Các hội chứng là
$$ S_j = y(\alpha^j) = e(\alpha^j) = \sum_{l=1}^{w} Y_l X_l^j \qquad (1 \le j \le 2t) . $$ {#eq:bwd-syndromes}
Bên nhận biết vế trái và muốn tìm các $X_l$ và $Y_l$. Các phương trình không tuyến tính theo các $X_l$, nhưng một lần nữa, một đa thức có các không điểm thích hợp sẽ giúp ta.

::: definition def:bwd-error-locator (Đa thức định vị lỗi)
**Đa thức định vị lỗi** của $e$ là $\Lambda(x) = \prod_{l=1}^{w} (1 - X_l x) = 1 + \Lambda_1 x + \dots + \Lambda_w x^w$.
:::

::: lean def:bwd-error-locator
:::

Các không điểm của nó là các nghịch đảo $X_l^{-1}$, và mỗi không điểm đều là không điểm đơn. Với $w = 0$, ta có $\Lambda = 1$.

::: definition def:bwd-error-evaluator (Đa thức tính giá trị lỗi)
**Đa thức tính giá trị lỗi** của $e$ là $\Omega(x) = \sum_{l=1}^{w} Y_l X_l \prod_{m \ne l} (1 - X_m x)$.
:::

::: lean def:bwd-error-evaluator
:::

Nó có bậc nhỏ hơn $w$, và $\Omega = 0$ khi $w = 0$. Các hội chứng là các hệ số của $S(x) = S_1 + S_2 x + \dots + S_{2t} x^{2t - 1}$.

::: definition def:bwd-key-equation (Phương trình khóa)
**Phương trình khóa** cho $S$ đòi hỏi tìm các đa thức $A \ne 0$ và $B$ trên $\mathbb{F}_q$ với
$$ A(x) S(x) \equiv B(x) \pmod{x^{2t}} , \qquad \deg A \le t , \quad \deg B < t . $$ {#eq:bwd-key}
:::

::: lean def:bwd-key-equation
:::

::: theorem thm:bwd-key-equation (Phương trình khóa được thỏa mãn) {lean="none: chứng minh cần các hội chứng dưới dạng chuỗi lũy thừa, và tính nguyên tố cùng nhau của đa thức định vị và đa thức tính giá trị; chứng minh dài"}
Với mọi lỗi $e$, ta có $\Lambda S \equiv \Omega \pmod{x^{2t}}$ và $\gcd(\Lambda, \Omega) = 1$. Nếu $w \le t$ thì $(\Lambda, \Omega)$ là một nghiệm của phương trình khóa.
:::

::: proof
Theo @eq:bwd-syndromes, $S(x) = \sum_{l=1}^{w} Y_l X_l \sum_{j=0}^{2t-1} (X_l x)^j$. Tổng cấp số nhân thỏa mãn $(1 - X_l x) \sum_{j=0}^{2t-1} (X_l x)^j = 1 - (X_l x)^{2t} \equiv 1 \pmod{x^{2t}}$. Vậy tích của $\Lambda$ với số hạng thứ $l$ đồng dư với $Y_l X_l \prod_{m \ne l} (1 - X_m x)$. Tổng của các tích này là $\Omega$.

Một nhân tử chung bậc dương của $\Lambda$ và $\Omega$ sẽ nhận một $X_l^{-1}$ nào đó làm không điểm, vì $\Lambda$ là tích của các nhân tử tuyến tính. Nhưng
$$ \Omega(X_l^{-1}) = Y_l X_l \prod_{m \ne l} (1 - X_m X_l^{-1}) \ne 0 , $$ {#eq:bwd-omega-value}
vì $Y_l \ne 0$ và các số định vị đôi một phân biệt. Với $w = 0$, ước chung lớn nhất của 1 và 0 là 1. Về bậc, ta có $\deg \Lambda = w \le t$, và $\deg \Omega < w$ hoặc $\Omega = 0$.
:::

Với $w \le t$, hãy so sánh các hệ số của $x^{j-1}$ trong đồng dư thức, với $w < j \le 2t$. Ở vế phải chúng bằng 0, nên
$$ S_j + \Lambda_1 S_{j-1} + \dots + \Lambda_w S_{j-w} = 0 \qquad (w < j \le 2t) . $$ {#eq:bwd-recurrence}
Vậy các hội chứng thỏa mãn một hệ thức truy hồi tuyến tính với các hệ số của $\Lambda$.

::: example ex:bwd-key (Lại là từ của Mục 8.2)
Cho $q = 7$, $\alpha = 3$ và $k = 2$, nên $t = 2$. Trong @ex:bwd-welch, các lỗi là $Y_1 = 6 - 5 = 1$ tại vị trí 1 và $Y_2 = 2 - 6 = 3$ tại vị trí 4. Các số định vị là $X_1 = 3$ và $X_2 = 3^4 = 4$. Từ nhận được cho $S_1, \dots, S_4 = 1, 1, 2, 2$. Hai đa thức là $\Lambda = (1 - 3x)(1 - 4x) = 1 + 5x^2$ và $\Omega = 3(1 - 4x) + 12(1 - 3x) = 1 + x$. Tích $S\Lambda$ là $(1 + x + 2x^2 + 2x^3)(1 + 5x^2) \equiv 1 + x + 7x^2 + 7x^3 = 1 + x \pmod{x^4}$.
:::

## Hằng đẳng thức Newton và các hệ số nhân khác

Giả sử mọi giá trị lỗi đều bằng 1, như với mọi mã nhị phân (Mục 8.7). Khi đó $S_j$ là tổng lũy thừa $p_j(X_1, \dots, X_w)$, và $\Lambda_m = (-1)^m e_m(X_1, \dots, X_w)$ với các đa thức đối xứng sơ cấp $e_m$. Theo [[newton-identities|hằng đẳng thức Newton]] (@prop:splf-newton-identities), ta có $S_m + \Lambda_1 S_{m-1} + \dots + \Lambda_{m-1} S_1 = -m \Lambda_m$ với $1 \le m \le 2t$, trong đó $\Lambda_m = 0$ khi $m > w$. Vế trái là hệ số của $x^{m-1}$ trong $\Lambda S$, còn vế phải là hệ số tương ứng của $-\Lambda'$. Vậy trong trường hợp này, phương trình khóa là một danh sách các hằng đẳng thức Newton, và $\Omega = -\Lambda'$.

Một mã GRS có ma trận kiểm tra chẵn lẻ với các phần tử $u_i \alpha_i^j$ (@thm:rsb-grs-dual). Các hội chứng của nó là $\sum_i u_i e_i \alpha_i^j$ với $0 \le j < n - k$. Chúng có cùng dạng với @eq:bwd-syndromes, với $u_i e_i$ thay cho $Y_l X_l$ và $\alpha_i$ thay cho $X_l$. Nếu không có điểm nào bằng 0 thì mọi điều trong mục này vẫn đúng.

::: check chk:bwd-syndromes
1. Cả $2t$ hội chứng đều bằng 0, và $w \le t$. Bạn biết gì về $e$?
2. Tính $\Lambda$, $\Omega$ và $S$ cho một lỗi với $X_1 = 2$ và $Y_1 = 4$ trên $\mathbb{F}_7$, với $t = 2$.
3. Nếu $w < t$, cặp $(x\Lambda, x\Omega)$ có phải là một nghiệm của phương trình khóa không?
:::
