---
title: "Thừa một cạnh"
source: content/D7-extremal-combinatorics/01-turan-stability/02-tstb-supersaturation.md
source_hash: "3abe6506"
translator: agent
reviewed_by: ""
---

Trước khi nhìn xuống dưới giá trị lớn nhất, ta nhìn lên trên nó. Theo @thm:tur-mantel, một đồ thị có $\lfloor n^2/4 \rfloor + 1$ cạnh có một tam giác. Nó có một tam giác hay nhiều tam giác? Thêm một cạnh $xy$ vào phần lớn hơn của $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$. Khi đó $xy$ tạo thành một tam giác với mỗi đỉnh trong $\lfloor n/2 \rfloor$ đỉnh của phần kia, và không có tam giác nào khác. @fig:tstb-rademacher cho thấy điều này với $n = 10$.

::: figure fig:tstb-rademacher {fig=d7-tstb-rademacher width=0.62}
Đồ thị Turán $T_2(10) = K_{5,5}$ thêm một cạnh $xy$ trong phần dưới, có tất cả 26 cạnh. Cạnh này và hai đầu mút của nó tạo thành một tam giác với mỗi đỉnh trong 5 đỉnh phía trên. Mười cạnh đi lên của các tam giác này được vẽ sẫm.
:::

Rademacher chứng minh rằng không đồ thị nào có ít tam giác hơn.

::: theorem thm:tstb-rademacher (Định lý Rademacher)
Cho $n \ge 1$. Mỗi đồ thị có $n$ đỉnh và $\lfloor n^2/4 \rfloor + 1$ cạnh có ít nhất $\lfloor n/2 \rfloor$ tam giác.
:::

::: proof
Kế hoạch: ta dùng quy nạp theo $n$ và xóa một đỉnh $v$ có bậc nhỏ nhất. Số cạnh khiến $v$ có bậc không quá $\lfloor n/2 \rfloor$. Với $n$ lẻ, đồ thị nhỏ hơn đã có đủ tam giác. Với $n$ chẵn còn thiếu một tam giác, và ta tìm thấy nó tại $v$, hoặc đồ thị có dạng của @fig:tstb-rademacher.

Với $n \le 2$ không có đồ thị nào có nhiều cạnh như vậy. Với $n = 3$ đồ thị là một tam giác. Cho $n \ge 4$, cho $G$ có $m = \lfloor n^2/4 \rfloor + 1$ cạnh, và giả sử định lý đúng với $n - 1$. Chú ý rằng một đồ thị trên $n - 1$ đỉnh có nhiều hơn $\lfloor (n-1)^2/4 \rfloor + 1$ cạnh cũng có ít nhất $\lfloor (n - 1)/2 \rfloor$ tam giác, vì ta có thể xóa bớt cạnh trước. Cho $v$ là một đỉnh có bậc nhỏ nhất $d(v)$.

*Trường hợp 1: $n = 2k + 1$.* Ở đây $k \ge 2$ và $m = k^2 + k + 1$. Bậc trung bình là
$$ \frac{2m}{n} = \frac{2k^2 + 2k + 2}{2k + 1} = k + \frac{k + 2}{2k + 1} < k + 1 , $$
nên $d(v) \le k$. Đồ thị $G - v$ có $2k$ đỉnh và ít nhất $k^2 + 1$ cạnh, nên nó có ít nhất $k = \lfloor n/2 \rfloor$ tam giác.

*Trường hợp 2: $n = 2k$.* Ở đây $k \ge 2$ và $m = k^2 + 1$. Bậc trung bình là $k + \frac{1}{k} < k + 1$, nên $d(v) \le k$. Đồ thị $G - v$ có $2k - 1$ đỉnh, và $\lfloor (2k-1)^2/4 \rfloor = k^2 - k$.

Nếu $d(v) \le k - 1$ thì $G - v$ có ít nhất $k^2 - k + 2$ cạnh. Nó có một tam giác, và ta xóa một cạnh của tam giác này. Còn lại ít nhất $k^2 - k + 1$ cạnh, nên còn lại ít nhất $k - 1$ tam giác. Cùng với tam giác đã bị phá, có ít nhất $k$ tam giác.

Nếu $d(v) = k$ thì $G - v$ có $k^2 - k + 1$ cạnh và ít nhất $k - 1$ tam giác. Nếu hai láng giềng của $v$ kề nhau thì $v$ nằm trong một tam giác, và ta có $k$ tam giác. Nếu không, $N(v)$ là một tập độc lập gồm $k$ đỉnh. Mỗi $u \in N(v)$ có $d(u) \ge d(v) = k$, và mọi láng giềng của nó nằm trong tập $W$ gồm $k$ đỉnh còn lại. Vậy $u$ kề với mọi đỉnh của $W$. Điều này cho $k^2$ cạnh giữa $N(v)$ và $W$. Cạnh cuối cùng của $G$ phải nằm bên trong $W$, và nó tạo thành một tam giác với mỗi đỉnh trong $k$ đỉnh của $N(v)$.
:::

Vậy số tam giác nhảy từ 0 lên $\lfloor n/2 \rfloor$ khi thêm một cạnh vào giá trị lớn nhất.

## Bất đẳng thức Moon và Moser

Với một đồ thị $G$, gọi $k_s(G)$ là số đồ thị con đầy đủ trên $s$ đỉnh. Ta viết $k_s$ nếu $G$ cố định. Vậy $k_1 = n$, $k_2 = m$, và $k_3$ là số tam giác. Nếu $k_s$ lớn so với $k_{s-1}$ thì $k_{s+1}$ lớn so với $k_s$. Lý do là một phép đếm hai cách trên các cặp đồ thị con đầy đủ khác nhau ở một đỉnh, như trong @fig:tstb-moon-moser.

::: figure fig:tstb-moon-moser {fig=d7-tstb-moon-moser width=0.95}
Phép đếm hai cách với $s = 3$. Tam giác $A = \{a_1, a_2, a_3\}$ và một đỉnh $w$ nằm ngoài nó. (a) Nếu $w$ kề với mọi đỉnh của $A$ thì $w$ tạo thành một tam giác với mỗi cạnh trong ba cạnh của $A$. (b) Nếu $w$ chỉ kề với $a_2$ và $a_3$ thì nó tạo thành một tam giác với một cạnh, là phần chung $\{a_2, a_3\}$. (c) Nếu thiếu hai cạnh thì không có tam giác nào như vậy.
:::

::: theorem thm:tstb-moon-moser (Bất đẳng thức Moon và Moser)
Cho $s \ge 2$, và cho $G$ là một đồ thị trên $n$ đỉnh với $k_s(G) > 0$. Khi đó
$$ \frac{k_{s+1}(G)}{k_s(G)} \ge \frac{1}{s^2 - 1} \left( \frac{s^2 k_s(G)}{k_{s-1}(G)} - n \right) . $$ {#eq:tstb-moon-moser}
:::

::: proof
Kế hoạch: ta đếm theo hai cách các cặp có thứ tự $(A, B)$ gồm hai đồ thị con đầy đủ trên $s$ đỉnh có đúng $s - 1$ đỉnh chung. Ta đi qua phần chung để có một cận dưới, và đi qua $A$ cùng đỉnh mới để có một cận trên.

Vì $k_s > 0$, ta cũng có $k_{s-1} > 0$. Với một đồ thị con đầy đủ $C$ trên $s - 1$ đỉnh, gọi $a(C)$ là số đồ thị con đầy đủ trên $s$ đỉnh chứa $C$. Phần chung $C$ của $A$ và $B$ xác định $a(C)(a(C) - 1)$ cặp có thứ tự, nên số cặp là
$$ P = \sum_C a(C)^2 - \sum_C a(C) . $$
Mỗi $A$ chứa $s$ tập $C$, nên $\sum_C a(C) = s k_s$. Theo bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz), $\sum_C a(C)^2 \ge (s k_s)^2 / k_{s-1}$. Điều này cho
$$ P \ge \frac{s^2 k_s^2}{k_{s-1}} - s k_s . $$

Để có cận trên, cố định $A$. Một $B$ ghép cặp với $A$ có một đỉnh $w$ nằm ngoài $A$, và $w$ kề với mọi đỉnh của $A$, có thể trừ một đỉnh. Nếu $w$ kề với mọi đỉnh của $A$ thì nó cho $s$ tập $B$. Nếu nó kề với mọi đỉnh trừ một đỉnh thì nó cho một tập $B$. Gọi $c(A)$ là số đỉnh kề với mọi đỉnh của $A$. Mỗi đỉnh trong $n - s - c(A)$ đỉnh khác cho nhiều nhất một tập $B$, nên $A$ được ghép cặp với nhiều nhất
$$ s\, c(A) + n - s - c(A) = (s - 1)\, c(A) + n - s $$
tập $B$. Mỗi đồ thị con đầy đủ trên $s + 1$ đỉnh chứa $s + 1$ tập $A$, nên $\sum_A c(A) = (s + 1) k_{s+1}$. Ta được
$$ P \le (s - 1)(s + 1) k_{s+1} + (n - s) k_s . $$
Hai cận của $P$ cùng nhau cho $(s^2 - 1) k_{s+1} \ge s^2 k_s^2 / k_{s-1} - n k_s$. Ta chia cho $(s^2 - 1) k_s$.
:::

::: example ex:tstb-26-edges (10 đỉnh và 26 cạnh)
Cho $G$ có $n = 10$ đỉnh và $m = 26 = \lfloor 100/4 \rfloor + 1$ cạnh. Theo @thm:tstb-rademacher, nó có ít nhất 5 tam giác. Bây giờ dùng @eq:tstb-moon-moser với $s = 2$, $k_1 = 10$ và $k_2 = 26$:
$$ k_3 \ge \frac{26}{3} \left( \frac{4 \cdot 26}{10} - 10 \right) = \frac{26 \cdot 0.4}{3} = 3.46\ldots $$
Số tam giác là một số nguyên, nên bất đẳng thức Moon và Moser cho ít nhất 4 tam giác. Ở đây nó yếu hơn. Khi có nhiều cạnh thì nó mạnh: đồ thị $K_{10}$ có $m = 45$, và cận là $\frac{45}{3}(18 - 10) = 120 = \binom{10}{3}$.
:::

## Nhiều đồ thị con đầy đủ khi vượt số cạnh Turán

Ta có thể dùng bất đẳng thức này lặp đi lặp lại, bắt đầu từ $s = 2$ trở lên. Kết quả dễ viết nếu ta biểu diễn số cạnh dưới dạng $m = (1 - \frac{1}{x}) \frac{n^2}{2}$ với một số thực $x \ge 1$. Khi $x$ là một số nguyên và là ước của $n$, đây là số cạnh của $T_x(n)$.

::: corollary cor:tstb-many-cliques (Đồ thị con đầy đủ theo số cạnh)
Cho $r \ge 1$, và cho $G$ là một đồ thị có $n \ge 1$ đỉnh và $m = \left( 1 - \frac{1}{x} \right) \frac{n^2}{2}$ cạnh, trong đó $x \ge r$ là một số thực. Khi đó
$$ k_{r+1}(G) \ge \left( \frac{n}{x} \right)^{r+1} \frac{x(x-1) \cdots (x - r)}{(r+1)!} . $$
:::

::: proof
Kế hoạch: bất đẳng thức Moon và Moser biến một cận dưới của $k_s/k_{s-1}$ thành một cận dưới của $k_{s+1}/k_s$, và ta nhân các cận này với nhau.

Nếu $x = r$ thì vế phải là 0. Cho $x > r$. Ta chứng minh bằng quy nạp theo $s$ rằng với $2 \le s \le r + 1$
$$ k_{s-1} > 0 \quad \text{và} \quad \frac{k_s}{k_{s-1}} \ge \frac{(x - s + 1)\, n}{s x} . $$ {#eq:tstb-ratio}
Với $s = 2$, vế trái là $m/n = \frac{(x - 1) n}{2x}$, nên có đẳng thức. Giả sử @eq:tstb-ratio đúng với một $s \le r$ nào đó. Khi đó $x > r \ge s$, nên vế phải dương và $k_s > 0$. Theo @eq:tstb-moon-moser
$$ \frac{k_{s+1}}{k_s} \ge \frac{n}{s^2 - 1} \left( \frac{s(x - s + 1)}{x} - 1 \right) = \frac{n}{s^2 - 1} \cdot \frac{(s - 1)(x - s)}{x} = \frac{(x - s)\, n}{(s + 1) x} . $$
Đây là @eq:tstb-ratio cho $s + 1$. Tích của các tỉ số với $s = 2, \dots, r + 1$ và của $k_1 = n = \frac{n}{x} \cdot x$ là cận cần tìm.
:::

Cho $r \ge 1$ và $\varepsilon > 0$ cố định, và cho $G$ có ít nhất $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ cạnh. Khi đó $1/x \le 1/r - \varepsilon$, nên $x$ vượt $r$ ít nhất một lượng chỉ phụ thuộc vào $r$ và $\varepsilon$. Theo hệ quả này, $G$ có ít nhất $c\, n^{r+1}$ đồ thị con đầy đủ trên $r + 1$ đỉnh, với một số $c > 0$ chỉ phụ thuộc vào $r$ và $\varepsilon$. Đây là cấp lớn nhất có thể, vì $n$ đỉnh chỉ có $\binom{n}{r+1}$ tập con gồm $r + 1$ đỉnh. Hiện tượng này có tên là **siêu bão hòa clique**: khi vượt số cạnh Turán, không chỉ có một $K_{r+1}$, mà có một tỉ lệ dương trong tất cả các $K_{r+1}$ có thể có. Chương 2 chứng minh điều tương tự cho mỗi đồ thị bị cấm.

::: pitfall pit:tstb-one-more (Một cạnh và một tỉ lệ dương)
Siêu bão hòa với $c\, n^{r+1}$ bản sao cần nhiều hơn cận $\varepsilon n^2/2$ cạnh, chứ không phải một cạnh. Thêm một cạnh cho $\lfloor n/2 \rfloor$ tam giác, chứ không cho $c\, n^3$ tam giác. Đồ thị của @fig:tstb-rademacher cho thấy không có cận nào tốt hơn khi chỉ thừa một cạnh.
:::

::: check chk:tstb-supersaturation
1. Một đồ thị có 8 đỉnh và 18 cạnh. @thm:tstb-rademacher và @eq:tstb-moon-moser nói gì về các tam giác của nó?
2. Chứng minh rằng có đẳng thức trong @eq:tstb-moon-moser với đồ thị Turán $T_3(6)$ và $s = 2$.
3. Với các tam giác của một đồ thị có $0.3\, n^2$ cạnh, @cor:tstb-many-cliques cho cận nào?
:::
