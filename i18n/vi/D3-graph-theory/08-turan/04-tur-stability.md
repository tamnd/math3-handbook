---
title: "Tính ổn định"
source: content/D3-graph-theory/08-turan/04-tur-stability.md
source_hash: "fefb5a84"
translator: agent
reviewed_by: ""
---

Định lý Mantel nói rằng một đồ thị không có tam giác có nhiều nhất $n^2/4$ cạnh, và chỉ một đồ thị đạt được cận này. Liệu một đồ thị không có tam giác với gần $n^2/4$ cạnh có gần với $K_{n/2, n/2}$ không? Chương 5 đã dựng các đồ thị không có tam giác với sắc số lớn (@cor:vcol-triangle-free), nên những đồ thị như vậy có thể ở xa đồ thị hai phía. Mục này chỉ ra rằng một bậc nhỏ nhất lớn sẽ loại trừ chúng.

## Một điều kiện về bậc

::: theorem thm:tur-andrasfai (Andrásfai, Erdős và Sós cho tam giác)
Cho $G$ là một đồ thị trên $n$ đỉnh không có tam giác và có bậc nhỏ nhất $\delta(G) > 2n/5$. Khi đó $G$ là đồ thị hai phía.
:::

::: proof
Giả sử $G$ không phải là đồ thị hai phía. Theo @thm:bipartite-odd-cycle, nó có một chu trình lẻ. Cho $C$ là một chu trình lẻ ngắn nhất, có độ dài $\ell = 2k + 1$. Vì $G$ không có tam giác, $\ell \ge 5$.

Thứ nhất, $C$ không có dây cung. Một dây cung sẽ chia $C$ thành hai chu trình ngắn hơn, và vì tổng độ dài của chúng là $\ell + 2$, một trong hai chu trình là lẻ. Vậy mỗi đỉnh của $C$ có đúng hai láng giềng trên $C$.

Thứ hai, mỗi đỉnh $w$ nằm ngoài $C$ có nhiều nhất hai láng giềng trên $C$. Cho $a$ và $b$ là hai láng giềng của $w$ trên $C$. Chúng chia $C$ thành hai đường đi có độ dài $p$ và $q$ với $p + q = \ell$, nên một trong hai số $p$ và $q$ là lẻ và số kia chẵn. Đường đi lẻ và đường đi $a w b$ tạo thành một chu trình lẻ, dài hơn đường đi lẻ hai cạnh. Chu trình này không ngắn hơn $C$, nên đường đi lẻ có độ dài ít nhất $\ell - 2$, và đường đi chẵn có độ dài nhiều nhất 2. Độ dài đó không bằng 0, nên nó bằng 2: hai láng giềng bất kỳ của $w$ trên $C$ cách nhau 2 dọc theo $C$. Ba đỉnh của $C$ đôi một cách nhau 2 dọc theo $C$ sẽ đòi hỏi $\ell = 6$, là số chẵn. Vậy $w$ có nhiều nhất hai láng giềng trên $C$.

Bây giờ đếm các cạnh tại các đỉnh của $C$:
$$ \sum_{v \in C} \deg v \le 2\ell + 2(n - \ell) = 2n . $$
Nhưng mỗi bậc lớn hơn $2n/5$, nên tổng lớn hơn $\ell \cdot 2n/5 \ge 2n$. Mâu thuẫn này chứng minh định lý.
:::

::: lean thm:tur-andrasfai
:::

## Cận là chặt

::: proposition prop:tur-blowup (Đồ thị thổi phồng của $C_5$)
Cho $t \ge 1$. Thay mỗi đỉnh của chu trình 5 đỉnh bằng một tập độc lập gồm $t$ đỉnh, và nối mỗi đỉnh của một tập với mỗi đỉnh của tập kế tiếp quanh chu trình. Đồ thị có $n = 5t$ đỉnh, không có tam giác, và mọi bậc đều bằng $2t = 2n/5$. Nó không phải là đồ thị hai phía.
:::

::: proof
Hai đỉnh chỉ kề nhau nếu các tập của chúng đến từ hai đỉnh kề nhau của $C_5$. Một tam giác sẽ đến từ ba đỉnh đôi một kề nhau của $C_5$, mà $C_5$ không có ba đỉnh như vậy. Mỗi đỉnh có $t$ láng giềng trong mỗi tập của hai tập kề bên. Lấy mỗi tập một đỉnh cho một chu trình 5 đỉnh, nên đồ thị không phải là đồ thị hai phía.
:::

::: lean prop:tur-blowup
:::

Đồ thị này là [đồ thị thổi phồng]{.idx} của $C_5$, được vẽ trong @fig:tur-blowup. Vậy hằng số $2/5$ trong @thm:tur-andrasfai không thể hạ thấp. Hãy để ý định lý nói gì về số cạnh. Một đồ thị với $\delta > 2n/5$ có hơn $n^2/5$ cạnh, thấp hơn nhiều so với $n^2/4$ của Mantel. Một điều kiện về bậc nhỏ nhất mạnh hơn một điều kiện về số cạnh, và nó cho đúng cấu trúc.

::: figure fig:tur-blowup {fig=d3-tur-blowup width=0.4}
Đồ thị thổi phồng của $C_5$ với các phần kích thước 2. Mỗi đỉnh kề với bốn đỉnh của hai phần kề bên, nên $\delta = 4 = 2n/5$. Đồ thị không có tam giác, và chu trình 5 đỉnh nét đậm cho thấy nó không phải là đồ thị hai phía.
:::

## Phát biểu tổng quát

Cùng bài báo đó xét $K_{r+1}$ với mọi $r$ [@andrasfai1974].

::: remark rem:tur-andrasfai-general (Andrásfai, Erdős và Sós)
Cho $r \ge 2$. Một đồ thị trên $n$ đỉnh không có $K_{r+1}$ và có
$$ \delta(G) > \frac{3r - 4}{3r - 1}\, n $$
thì $r$-tô màu được. Với $r = 2$ hằng số là $2/5$. Lấy đồ thị thổi phồng của $C_5$ với các phần kích thước $a$ và đồ thị $T_{r-2}(3a(r-2))$, và nối mỗi đỉnh của đồ thị này với mỗi đỉnh của đồ thị kia. Đồ thị thu được là chính quy bậc $(3r-4)a$ trên $(3r-1)a$ đỉnh, không có $K_{r+1}$, và cần $r + 1$ màu. Vậy hằng số là chặt.
:::

Một kiểu ổn định thứ hai đếm cạnh, không đếm bậc. Erdős và Simonovits đã chứng minh rằng một đồ thị không có $K_{r+1}$ và có $t_r(n) - o(n^2)$ cạnh có thể biến thành $T_r(n)$ bằng cách thêm và bỏ $o(n^2)$ cạnh. Vậy các đồ thị gần cực trị thì gần đồ thị cực trị. D7 Tổ hợp cực trị, Chương 1 chứng minh điều này với một cận tường minh cho số cạnh phải thêm và bỏ.

::: check chk:tur-stability
1. Vì sao chứng minh của @thm:tur-andrasfai cần một chu trình lẻ ngắn nhất, chứ không phải một chu trình lẻ bất kỳ?
2. Chứng minh rằng đồ thị Petersen không có tam giác và không phải là đồ thị hai phía. Vì sao điều này không mâu thuẫn với @thm:tur-andrasfai?
3. Tìm một đồ thị trên 6 đỉnh không có tam giác, có $\delta = 2$, và không phải là đồ thị hai phía.
:::
