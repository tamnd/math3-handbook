---
title: Bổ đề König
source: content/F2-logic/04-propositional-completeness/06-psc-konig.md
source_hash: "c462e2c2"
translator: agent
reviewed_by: ""
---

Chứng minh tính compact trong @sec:psc-compactness đi qua các phép suy dẫn. Mục này cho một chứng minh chỉ dùng các phép gán. Nó dựng phép gán thỏa từng biến một, và nó cần một bổ đề về các cây xâu vô hạn: bổ đề König.

## Cây xâu nhị phân

Một xâu nhị phân là một dãy hữu hạn các ký hiệu $0$ và $1$. Xâu rỗng có độ dài $0$. Như trong @sec:plf-formulas, một xâu $\sigma$ là một đoạn đầu của $\sigma \tau$. Với một xâu $\sigma$, các xâu $\sigma 0$ và $\sigma 1$ là hai con của nó.

::: definition def:psc-string-tree (Cây xâu nhị phân)
Một **cây xâu nhị phân** là một tập $T$ các xâu nhị phân sao cho mỗi đoạn đầu của một phần tử của $T$ đều là một phần tử của $T$. Các phần tử của $T$ là các nút của nó.
:::

::: lean def:psc-string-tree
:::

Vậy một cây khác rỗng chứa xâu rỗng, gốc của nó. Tập mọi xâu nhị phân là một cây, và tập các xâu có độ dài nhiều nhất $5$ cũng vậy. Tập các xâu không chứa $11$ là một cây: một đoạn đầu của một xâu như thế cũng không chứa $11$. Tập $\{1, 10\}$ không là một cây, vì nó không chứa xâu rỗng, một đoạn đầu của $1$.

::: definition def:psc-infinite-path (Đường đi vô hạn)
Một *đường đi vô hạn* qua một cây xâu nhị phân $T$ là một dãy vô hạn $b = (b_0, b_1, b_2, \dots)$ gồm $0$ và $1$ sao cho xâu $b_0 b_1 \dots b_{n - 1}$ nằm trong $T$ với mỗi $n$.
:::

::: lean def:psc-infinite-path
:::

Một đường đi vô hạn là một hàm từ $\mathbb{N}$ vào $\{0, 1\}$ (@def:sequence). Một cây có một đường đi vô hạn thì vô hạn, vì nó chứa một đoạn đầu của đường đi với mỗi độ dài. Bổ đề cho chiều đảo.

::: theorem thm:psc-konig (Bổ đề König)
Mỗi cây xâu nhị phân vô hạn đều có một đường đi vô hạn.
:::

::: proof
Gọi một nút $\sigma$ của $T$ là lớn nếu có vô hạn phần tử của $T$ nhận $\sigma$ làm một đoạn đầu. Gốc là lớn, vì mỗi phần tử của $T$ nhận xâu rỗng làm một đoạn đầu và $T$ vô hạn.

Cho $\sigma$ lớn. Mỗi phần tử của $T$ có đoạn đầu $\sigma$ là chính $\sigma$, hoặc có đoạn đầu $\sigma 0$, hoặc có đoạn đầu $\sigma 1$. Đây là ba tập có hợp vô hạn, và tập thứ nhất có một phần tử. Vậy một trong hai tập kia là vô hạn. Giả sử đó là tập ứng với $\sigma 0$. Nó khác rỗng, và $\sigma 0$ là một đoạn đầu của các phần tử của nó, nên $\sigma 0 \in T$, và $\sigma 0$ là lớn. Vậy mỗi nút lớn có một con lớn.

Định nghĩa $b_n$ bằng đệ quy: $b_n = 0$ nếu $b_0 \dots b_{n - 1} 0$ là lớn, và $b_n = 1$ nếu ngược lại. Theo quy nạp trên $n$, xâu $b_0 \dots b_{n - 1}$ là lớn với mỗi $n$. Xâu rỗng là lớn, và nếu $b_0 \dots b_{n - 1}$ là lớn thì một trong các con của nó là lớn, và phép đệ quy chọn một con lớn. Mỗi xâu lớn nằm trong $T$, nên $b$ là một đường đi vô hạn qua $T$.
:::

::: lean thm:psc-konig
:::

**Bổ đề König** nói rằng một cây vô hạn có phân nhánh hữu hạn phải vô hạn theo chiều sâu dọc theo một đường đi. @fig:psc-binary-tree cho thấy cây các xâu không chứa $11$, với một trong các đường đi vô hạn của nó. Chứng minh không dựng đường đi trong thời gian hữu hạn. Để quyết định một nút có lớn không, ta phải biết về vô hạn nút bên dưới nó.

::: figure fig:psc-binary-tree {fig=f2-psc-binary-tree width=0.9}
Cây các xâu nhị phân không chứa $11$, vẽ tới độ sâu $4$, với $0$ ở bên trái và $1$ ở bên phải. Mỗi nút được ghi nhãn bằng xâu của nó, và các xâu chứa $11$ không nằm trong cây (nhạt). Đường được đánh dấu là phần đầu của đường đi vô hạn $0, 1, 0, 1, \dots$. Mỗi nút của đường đi này là lớn.
:::

## Tính compact từ bổ đề König

Cho $\Gamma$ là một tập công thức theo các biến $p_0, p_1, \dots$. Đọc một xâu nhị phân $\sigma = \sigma_0 \dots \sigma_{n - 1}$ như một phép gán bộ phận: nó cho $p_i$ giá trị $\sigma_i$ với $i < n$, và không cho các biến khác giá trị nào. Một công thức $\varphi$ được $\sigma$ quyết định khi mọi biến của $\varphi$ nằm trong số $p_0, \dots, p_{n - 1}$. Khi đó $\sigma$ cho $\varphi$ một giá trị, theo @prop:plf-coincidence.

*Cây các phép gán bộ phận* của $\Gamma$ là tập $T_\Gamma$ các xâu $\sigma$ sao cho không công thức nào của $\Gamma$ mà $\sigma$ quyết định có giá trị $0$ dưới $\sigma$. Nó là một cây: nếu $\sigma$ là một đoạn đầu của $\tau$ thì mỗi công thức mà $\sigma$ quyết định cũng được $\tau$ quyết định với cùng giá trị, nên $\tau \in T_\Gamma$ kéo theo $\sigma \in T_\Gamma$.

::: theorem thm:psc-compactness-konig (Tính compact qua bổ đề König)
Mỗi tập công thức khả thỏa hữu hạn đều thỏa được.
:::

::: proof
Cho $\Gamma$ khả thỏa hữu hạn. Ta chỉ ra rằng $T_\Gamma$ có một nút với mỗi độ dài $n$. Cho $\Gamma_n$ là tập các công thức của $\Gamma$ mà các xâu độ dài $n$ quyết định. Tập $\Gamma_n$ có thể vô hạn, nhưng chỉ có $2^n$ xâu độ dài $n$. Với mỗi $\varphi \in \Gamma_n$, cho $S_\varphi$ là tập các xâu độ dài $n$ mà dưới chúng $\varphi$ có giá trị $1$. Có nhiều nhất $2^{2^n}$ tập như thế. Với mỗi tập $S$ xuất hiện dưới dạng một $S_\varphi$ nào đó, chọn một công thức $\varphi \in \Gamma_n$ với $S_\varphi = S$, và cho $\Delta$ là tập hữu hạn các công thức được chọn. Khi đó một xâu độ dài $n$ nằm trong mọi $S_\varphi$ với $\varphi \in \Gamma_n$ đúng khi nó nằm trong mọi $S_\varphi$ với $\varphi \in \Delta$. Vì $\Delta$ hữu hạn, có một phép gán $u$ thỏa nó. Xâu $\sigma = u(p_0) \dots u(p_{n - 1})$ thỏa $\Delta$, nên nó thỏa $\Gamma_n$. Mỗi công thức được một đoạn đầu của $\sigma$ quyết định đều nằm trong $\Gamma_n$, nên $\sigma \in T_\Gamma$.

Vậy $T_\Gamma$ vô hạn, và theo @thm:psc-konig nó có một đường đi vô hạn $b$. Đặt $v(p_i) = b_i$. Mỗi $\varphi \in \Gamma$ có hữu hạn biến, nên nó được $b_0 \dots b_{n - 1}$ quyết định với một $n$ nào đó. Xâu này nằm trong $T_\Gamma$, nên $\varphi$ không có giá trị $0$ dưới nó, và $\overline{v}(\varphi) = 1$. Vậy $v$ thỏa $\Gamma$.
:::

::: lean thm:psc-compactness-konig
:::

Với một $\Gamma$ hữu hạn, cây $T_\Gamma$ là một cây tìm kiếm. Một phép tìm kiếm theo chiều sâu qua nó, từ gốc, cắt một nút ngay khi có một công thức sai dưới nút đó, và dừng ở nút đầu tiên quyết định toàn bộ $\Gamma$. @fig:psc-partial-assignments cho thấy phép tìm kiếm trên một ví dụ nhỏ, và hàm `Branch` của examples/F2/sat thực hiện nó:

```go file=examples/F2/sat/countermodel.go region=branch
nodes++
for _, g := range at[n] {
    if g.Eval(v) == 0 {
        return false // the node is cut: a formula of Γ is false under it
    }
}
if n == len(vars) {
    return true // a branch of full length
}
for _, b := range []int{0, 1} {
    v[vars[n]] = b
    if walk(n + 1) {
        return true
    }
}
delete(v, vars[n])
return false
```

Ở đây `at[n]` liệt kê các công thức của $\Gamma$ được quyết định ở độ sâu $n$ mà chưa được quyết định trước đó. Đây là phép tìm kiếm của thuật toán DPLL không có lan truyền đơn vị và literal thuần.

::: figure fig:psc-partial-assignments {fig=f2-psc-partial-assignments width=0.8}
Cây các phép gán bộ phận của $\Gamma = \{p \vee q, \neg p, q \to r\}$, với các biến theo thứ tự $p$, $q$, $r$. Một dấu chéo đánh dấu một nút mà dưới nó một công thức của $\Gamma$ sai, với công thức đó ghi bên cạnh. Nút $1$ bị cắt bởi $\neg p$, nút $00$ bởi $p \vee q$, và $010$ bởi $q \to r$. Nhánh $011$ (được đánh dấu) thỏa $\Gamma$. Phép tìm kiếm thăm sáu nút và không bao giờ đi vào cây con của $1$.
:::

## Tô màu bản đồ và lát mặt phẳng

Một bản đồ là một tập các nước, trong đó một số cặp là láng giềng. Một phép tô bốn màu cho mỗi nước một trong các màu $1$, $2$, $3$, $4$, sao cho các láng giềng nhận các màu khác nhau. Định lý bốn màu phát biểu rằng mỗi bản đồ có hữu hạn nước, vẽ trên mặt phẳng với các nước liên thông, đều có một phép tô bốn màu. Chứng minh của nó kiểm tra nhiều trường hợp bằng máy tính, và ta không trình bày nó.

::: example ex:psc-four-colors (Bản đồ vô hạn)
Cho một bản đồ trên mặt phẳng có đếm được nước $C_0, C_1, \dots$. Lấy các biến $p_{i, c}$ cho mỗi nước $C_i$ và mỗi màu $c \in \{1, 2, 3, 4\}$, đọc là “$C_i$ có màu $c$”. Cho $\Gamma$ chứa, với mỗi $i$, công thức $p_{i, 1} \vee p_{i, 2} \vee p_{i, 3} \vee p_{i, 4}$ và các công thức $\neg (p_{i, c} \wedge p_{i, d})$ với $c \neq d$. Với mỗi cặp láng giềng $C_i$ và $C_j$, cho $\Gamma$ chứa $\neg (p_{i, c} \wedge p_{j, c})$ với mỗi $c$. Một tập con hữu hạn của $\Gamma$ nhắc tới hữu hạn nước. Các nước này tạo thành một bản đồ hữu hạn, bản đồ này có một phép tô bốn màu theo định lý bốn màu, và phép tô màu đó thỏa tập con. Theo tính compact, $\Gamma$ thỏa được, và một phép gán thỏa tô màu toàn bộ bản đồ.
:::

Một viên gạch là một hình vuông đơn vị có một màu trên mỗi cạnh trong bốn cạnh của nó. Cố định một tập hữu hạn các viên gạch. Các ô là các hình vuông đơn vị có các đỉnh trong $\mathbb{Z}^2$, và ta gọi tên mỗi ô bằng đỉnh dưới bên trái $(x, y)$ của nó. Một cách lát một miền của mặt phẳng đặt một bản sao của một viên gạch lên mỗi ô của miền, không xoay. Hai ô có chung một cạnh phải có cùng màu trên cạnh đó. @fig:psc-tiles cho thấy một tập ba viên gạch và một cách lát một hình vuông.

::: proposition prop:psc-tiling (Lát mặt phẳng)
Giả sử một tập hữu hạn các viên gạch lát được mỗi hình vuông $n \times n$ ô, với mỗi $n \geq 1$. Khi đó nó lát được toàn bộ mặt phẳng.
:::

::: proof
Cho các viên gạch là $t_1, \dots, t_k$. Lấy một biến $p_{x, y, j}$ cho mỗi ô $(x, y)$ và mỗi $j \leq k$, đọc là “ô $(x, y)$ mang $t_j$”. Cho $\Gamma$ chứa, với mỗi ô $(x, y)$:

1. $p_{x, y, 1} \vee \dots \vee p_{x, y, k}$, và $\neg (p_{x, y, i} \wedge p_{x, y, j})$ với $i \neq j$;
2. $\neg (p_{x, y, i} \wedge p_{x + 1, y, j})$ khi cạnh phải của $t_i$ và cạnh trái của $t_j$ có màu khác nhau;
3. $\neg (p_{x, y, i} \wedge p_{x, y + 1, j})$ khi cạnh trên của $t_i$ và cạnh dưới của $t_j$ có màu khác nhau.

Một phép gán thỏa là một cách lát mặt phẳng. Một tập con hữu hạn của $\Gamma$ nhắc tới hữu hạn ô, và chúng nằm trong một hình vuông $n \times n$ ô với một $n$ nào đó. Một cách lát hình vuông đó, dời tới đúng chỗ, thỏa tập con. Theo tính compact, $\Gamma$ thỏa được.
:::

::: figure fig:psc-tiles {fig=f2-psc-tiles width=0.95}
Trái: một tập ba viên gạch, mỗi viên có một màu trên mỗi cạnh. Phải: một cách lát một hình vuông $4 \times 4$ ô bằng các viên gạch này. Dọc theo mỗi cạnh trong, hai ô có cùng màu. Theo @prop:psc-tiling, một tập viên gạch lát được mọi hình vuông như thế thì lát được mặt phẳng.
:::

Trong chứng minh, các cách lát các hình vuông không cần khớp với nhau: một cách lát hình vuông $10 \times 10$ không nhất thiết mở rộng cách lát đã chọn của hình vuông $5 \times 5$. Tính compact tìm ra một cách lát mặt phẳng, và bổ đề König giải thích bằng cách nào. Các cách lát các hình vuông kích thước $1, 3, 5, \dots$ quanh $(0, 0)$ tạo thành một cây có phân nhánh hữu hạn, và một đường đi vô hạn là một cách lát mặt phẳng. Không có thuật toán nào quyết định, với mỗi tập hữu hạn các viên gạch, liệu nó có lát được mặt phẳng hay không. F5 bàn về những câu hỏi như thế của lý thuyết tính toán.

::: check chk:psc-konig
1. Tập các xâu nhị phân có nhiều nhất hai ký hiệu $1$ có là một cây không? Nó có một đường đi vô hạn không?
2. Trong @fig:psc-partial-assignments, phép tìm kiếm thăm nút nào sau $00$?
3. Vì sao, trong chứng minh của ta, bản đồ của @ex:psc-four-colors cần có đếm được nước?
:::
