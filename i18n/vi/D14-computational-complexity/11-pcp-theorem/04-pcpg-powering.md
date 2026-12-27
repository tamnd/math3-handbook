---
title: "Phép lấy lũy thừa"
source: content/D14-computational-complexity/11-pcp-theorem/04-pcpg-powering.md
source_hash: "105d85db"
translator: agent
reviewed_by: ""
---

Nếu chỉ có ít cạnh bị vi phạm, thì một cạnh ngẫu nhiên hầu như không bao giờ cho thấy điều đó. Một hành trình gồm $t$ bước nhìn thấy $t$ cạnh. Vậy hãy lấy các hành trình làm các cạnh mới.

## Hành trình làm ràng buộc

Cho $G$ là một đồ thị ràng buộc $d$-chính quy. Tại mỗi đỉnh, đánh số $d$ cạnh của đỉnh đó, trong đó một khuyên có một số. Một *hành trình* $w$ gồm $t$ bước là một danh sách $v_0, e_1, v_1, \dots, e_t, v_t$, trong đó mỗi cạnh $e_i$ nối $v_{i-1}$ với $v_i$. Có $n d^t$ hành trình. Một *hành trình có phân phối đều* là một trong các hành trình đó, được chọn theo phân phối đều: đỉnh đầu $v_0$ có phân phối đều, và mỗi bước đi theo một cạnh có phân phối đều tại đỉnh hiện tại.

::: definition def:pcpg-power (Lũy thừa của đồ thị ràng buộc) {lean="none: Mathlib chưa có đồ thị ràng buộc"}
Cho $G = (V, E, \Sigma, C)$ là một đồ thị ràng buộc $d$-chính quy và $t \geq 1$. Gọi $B(v)$ là tập các đỉnh ở khoảng cách nhiều nhất $t$ tính từ $v$. Tập này có nhiều nhất $b = 1 + d + \dots + d^t$ phần tử. Phép lấy [[graph-powering|**lũy thừa của đồ thị ràng buộc**]] biến $G$ thành *lũy thừa* $G^t$, là đồ thị ràng buộc sau đây.

1. Các đỉnh là các đỉnh của $G$. Bảng chữ cái là $\Sigma^b$. Một chữ cái $a_v$ của đỉnh $v$ được đọc như một hàm $a_v \colon B(v) \to \Sigma$, trong đó mỗi đỉnh của $B(v)$ ứng với một vị trí của từ, theo một thứ tự cố định. Các vị trí khác được bỏ qua. Ta gọi $a_v(u)$ là *ý kiến* của $v$ về $u$.
2. Với mỗi hành trình $w$ gồm $t$ bước có một cạnh giữa $v_0$ và $v_t$. Chữ cái $a$ tại $v_0$ và chữ cái $a'$ tại $v_t$ thỏa mãn cạnh này nếu với mỗi $i = 1, \dots, t$, cặp $(a(v_{i-1}), a'(v_i))$ thỏa mãn ràng buộc của $e_i$.
:::

Mọi đỉnh $v_i$ đều ở khoảng cách nhiều nhất $t$ tính từ cả hai đầu mút, nên các ý kiến này có nghĩa. Mỗi đỉnh là đỉnh đầu của $d^t$ hành trình và, vì có thể đảo chiều các hành trình, là đỉnh cuối của $d^t$ hành trình. Một hành trình có $v_0 = v_t$ cho một khuyên. Số cạnh là $n d^t \leq 2 d^{t-1} |E|$, vì $dn \leq 2|E|$. Khi $d$ và $t$ là hằng số, số này là một hằng số nhân với $|E|$, và kích thước của bảng chữ cái cũng là một hằng số. Hằng số này lớn: kích thước là $|\Sigma|^b$. @fig:pcpg-walk cho thấy một hành trình và các ý kiến ứng với một bước của hành trình đó.

::: figure fig:pcpg-walk {fig=d14-pcpg-walk width=0.95}
Một hành trình gồm $t = 7$ bước. Với bước từ $v_3$ tới $v_4$, ràng buộc so sánh ý kiến của $v_0$ về $v_3$ với ý kiến của $v_7$ về $v_4$.
:::

Nếu $\sigma$ không vi phạm cạnh nào của $G$, thì các ý kiến $a_v(u) = \sigma(u)$ không vi phạm cạnh nào của $G^t$. Vậy từ $\mathrm{UNSAT}(G) = 0$ suy ra $\mathrm{UNSAT}(G^t) = 0$.

Trong chương trình, $b$ là kích thước của hình cầu lớn nhất. Một chữ cái của $G^t$ là một số nhỏ hơn $K^b$ viết trong cơ số $K$, và chữ số $i$ của số này là ý kiến về đỉnh mang số $i$ trong hình cầu. Giá trị `from[v]` liệt kê các bước bắt đầu tại $v$. Một `step` có các đỉnh `from` và `to` và phép kiểm tra `ok` của cạnh tương ứng theo chiều này. Giá trị `ball[v]` là $B(v)$ theo thứ tự tăng, và `Opinion(a, i, k)` là chữ số $i$ của $a$ trong cơ số $k$.

```go file=examples/D14/pcp/power.go region=power
// Power returns the graph G^t. It has one edge for each walk with t steps, from its first vertex to its
// last one. A letter of G^t is a list of letters of G, one for each vertex of the ball with radius t.
func (g Graph) Power(t int) Graph {
    from, ball := g.steps(), g.balls(t)
    p := Graph{N: g.N, K: 1}
    for range slices.MaxFunc(ball, func(b, c []int) int { return len(b) - len(c) }) {
        p.K *= g.K
    }
    says := func(v, a, u int) int { return Opinion(a, slices.Index(ball[v], u), g.K) }
    var extend func(walk []step)
    extend = func(walk []step) {
        first, last := walk[0].from, walk[len(walk)-1].to
        if len(walk) == t {
            walk = slices.Clone(walk)
            p.Edges = append(p.Edges, Edge{first, last, func(a, b int) bool {
                for _, s := range walk {
                    if !s.ok(says(first, a, s.from), says(last, b, s.to)) {
                        return false
                    }
                }
                return true
            }})
            return
        }
        for _, s := range from[last] {
            extend(append(walk, s))
        }
    }
    for v := range g.N {
        for _, s := range from[v] {
            extend([]step{s})
        }
    }
    return p
}
```

::: example ex:pcpg-cycle-powers (Các lũy thừa của một chu trình)
Lấy chu trình có $5$ đỉnh, hai màu và ràng buộc “khác nhau”. Đồ thị này là $2$-chính quy, với $5 \cdot 2^t$ hành trình. Sau đó cho mỗi đỉnh một khuyên luôn đúng. Bây giờ đồ thị là $3$-chính quy, với $5 \cdot 3^t$ hành trình. Các hình cầu có $3$ đỉnh khi $t = 1$ và $5$ đỉnh khi $t = 2, 3$, nên các bảng chữ cái lần lượt có $8$, $32$ và $32$ chữ cái. Một phép tìm kiếm toàn bộ trên tất cả $8^5$ hoặc $32^5$ phép gán cho số hành trình bị vi phạm:

| đồ thị | $G$ | $G^1$ | $G^2$ | $G^3$ |
| --- | --- | --- | --- | --- |
| chu trình | $1/5$ | $2/10$ | $0/20$ | $12/40$ |
| chu trình có khuyên | $1/10$ | $2/15$ | $8/45$ | $30/135$ |

Khi không có khuyên, giá trị không thỏa mãn giảm xuống $0$ với $t = 2$. Bước thứ nhất của một hành trình hỏi $v_0$ về chính đỉnh này và hỏi $v_2$ về một đỉnh kề của $v_2$. Bước thứ hai hỏi $v_0$ về một đỉnh kề và hỏi $v_2$ về chính đỉnh này. Vậy mỗi đỉnh có thể nói màu thứ nhất cho chính mình và màu thứ hai cho cả hai đỉnh kề, và mọi hành trình đều được thỏa mãn. Khi có khuyên, giá trị không thỏa mãn tăng từ $0.1$ lên $0.133$, $0.178$ và $0.222$. Các khuyên trộn lẫn hai loại bước, và một đỉnh phải nói cùng một điều, dù hành trình có một số chẵn hay một số lẻ bước không phải là khuyên.
:::

## Phép khuếch đại

::: theorem thm:pcpg-powering (Khuếch đại khoảng cách) {lean="none: Mathlib chưa có đồ thị ràng buộc; chứng minh cần cận phổ cho các hành trình"}
Cho $d$, $1 \leq \ell < d$ và $s \geq 2$ là các số nguyên và $\lambda < d$ là một số thực. Có một số $\beta > 0$ chỉ phụ thuộc vào bốn số này và có tính chất sau. Cho $G$ là một đồ thị ràng buộc $d$-chính quy với một bảng chữ cái gồm $s$ chữ cái và $\lambda(G) \leq \lambda$. Giả sử mỗi đỉnh có ít nhất $\ell$ khuyên, và mỗi chữ cái thỏa mãn ràng buộc của mỗi khuyên. Khi đó với mỗi $t \geq 1$
$$ \mathrm{UNSAT}(G^t) \geq \beta \sqrt t \cdot \min \Bigl( \mathrm{UNSAT}(G), \frac1t \Bigr) , $$ {#eq:pcpg-powering}
và từ $\mathrm{UNSAT}(G) = 0$ suy ra $\mathrm{UNSAT}(G^t) = 0$. Với $p = \frac{\ell}{d}$, ta có thể lấy
$$ \beta = \frac{\kappa^4}{4} \Bigl( 1 + \frac{d}{d - \lambda} \Bigr)^{-1} , \qquad \kappa = \frac{1}{2s} \exp \Bigl( - \frac{4 + \sqrt{2s}}{p} \Bigr) . $$ {#eq:pcpg-beta}
:::

Đây là phép [[gap-amplification|**khuếch đại khoảng cách**]]. Kế hoạch của chứng minh có bốn bước.

1. Từ một phép gán của $G^t$, ta lấy ý kiến phổ biến nhất về mỗi đỉnh. Đó là một phép gán $\sigma$ của $G$, nên $\sigma$ vi phạm một tập $F$ gồm ít nhất $\mathrm{UNSAT}(G) |E|$ cạnh.
2. Ta chỉ xét các bước trong một cửa sổ gồm khoảng $\sqrt t$ bước ở giữa hành trình. Trong cửa sổ, cả hai đầu mút thống nhất với $\sigma$ với xác suất ít nhất là $\kappa$. Khẳng định này cần các khuyên.
3. Vậy kỳ vọng của số $N$ các bước trong cửa sổ cho thấy một lỗi ít nhất là $\kappa^2$ nhân với tỉ lệ của $F$ và nhân với độ dài của cửa sổ.
4. Trong một đồ thị giãn nở, các lỗi này không dồn lại thành cụm. Nhờ đó ta có một cận trên cho $\mathbb{E}(N^2)$, và khi đó xác suất của $N > 0$ gần với kỳ vọng của $N$.

Ta bắt đầu với bước 4. Trong một đồ thị $d$-chính quy có $n$ đỉnh, cho $F$ là một tập cạnh không chứa khuyên. Tại một bước đã cho, một hành trình có phân phối đều đi qua một cạnh của $F$ với xác suất $p_F = \frac{2|F|}{dn}$, vì đỉnh ngay trước bước đó có phân phối đều và mỗi cạnh của $F$ có thể đi theo hai chiều. Ta có
$$ \frac{|F|}{|E|} \leq p_F \leq \frac{2 |F|}{|E|} , $$ {#eq:pcpg-part}
vì $|E| \leq dn \leq 2|E|$.

::: lemma lem:pcpg-edge-walk (Hành trình không quay lại quá thường xuyên) {lean="none: cận phổ cho một hành trình chưa có trong Mathlib"}
Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh và $\lambda = \lambda(G)$, và cho $F$ là một tập khác rỗng gồm các cạnh không phải là khuyên. Chọn một cạnh của $F$ theo phân phối đều, chọn một trong hai đầu mút của cạnh đó theo phân phối đều, và bắt đầu một hành trình tại đó. Với mỗi $i \geq 1$, bước $i$ của hành trình đi qua một cạnh của $F$ với xác suất nhiều nhất là
$$ \frac{2 |F|}{dn} + \Bigl( \frac{\lambda}{d} \Bigr)^{i - 1} \leq \frac{2 |F|}{|E|} + \Bigl( \frac{\lambda}{d} \Bigr)^{i - 1} . $$
:::

::: proof
Gọi $f(v) \leq d$ là số cạnh của $F$ tại $v$. Đỉnh đầu có phân phối $x$ với $x(v) = \frac{f(v)}{2|F|}$. Đặt $W = \frac1d A$, trong đó $A$ là ma trận kề. Trước bước $i$, hành trình có phân phối $W^{i-1} x$, và từ $v$ bước tiếp theo thuộc $F$ với xác suất $\frac{f(v)}{d}$. Vậy xác suất đang xét là
$$ \sum_v \frac{f(v)}{d} (W^{i-1} x)(v) = \frac{2|F|}{d} \, \langle x, W^{i-1} x \rangle . $$
Viết $x = \frac1n \mathbf{1} + z$. Các phần tử của $z$ có tổng bằng $0$, nên $z$ trực giao với $\mathbf{1}$. Trong một cơ sở trực chuẩn gồm các vectơ riêng, $W^{i-1}$ nhân mỗi thành phần của $z$ với một thừa số có giá trị tuyệt đối nhiều nhất là $(\lambda/d)^{i-1}$. Theo @prop:orth-parseval
$$ \langle x, W^{i-1} x \rangle = \frac1n + \langle z, W^{i-1} z \rangle \leq \frac1n + \Bigl( \frac{\lambda}{d} \Bigr)^{i-1} \|x\|^2 . $$
Cuối cùng, $\|x\|^2 \leq \max_v x(v) \cdot \sum_v x(v) \leq \frac{d}{2|F|}$. Nhân với $\frac{2|F|}{d}$. Dạng thứ hai suy ra từ $|E| \leq dn$.
:::

## Cửa sổ

Với $t \geq 1$, gọi $J \geq 0$ là số nguyên lớn nhất có $J^2 \leq t - 1$ và $t - 1 - J$ là số chẵn. Đặt $k_0 = \frac{t - 1 - J}{2} \geq 0$. Một bước của hành trình nằm trong *cửa sổ* nếu trước bước đó có đúng $k_0 + j$ bước, với $0 \leq j \leq J$. Khi đó sau bước này có $t - 1 - k_0 - j = k_0 + (J - j)$ bước. Vậy ở cả hai phía có ít nhất $k_0$ và nhiều nhất $k_0 + J$ bước.

Cửa sổ có $J + 1$ bước, và $J + 1 \geq \frac12 \sqrt t$: vì $J + 2$ là quá lớn, ta có $(J + 2)^2 \geq t$, và $J + 1 \geq \frac12 (J + 2)$. Hơn nữa,
$$ J^2 \leq 4 k_0 \quad \text{trừ khi } t = 2 . $$ {#eq:pcpg-window}
Với $J = 0$, vế trái là $0$. Với $J = 1$, bất đẳng thức đúng nếu $k_0 \geq 1$, còn $k_0 = 0$ nghĩa là $t = 2$. Với $J \geq 2$, ta có $J^2 \leq t - 1 = 2 k_0 + J \leq 2 k_0 + \frac12 J^2$.

Cố định một phép gán $a$ của $G^t$. Với một đỉnh $u$, gọi $\sigma(u)$ là *chữ cái phổ biến* của $u$: đó là giá trị có xác suất lớn nhất của $a_y(u)$, trong đó $y$ là đỉnh cuối của một hành trình có phân phối đều gồm $k_0$ bước xuất phát từ $u$. Nếu có nhiều chữ cái cùng đạt xác suất lớn nhất, hãy lấy chữ cái đầu tiên trong số đó. Đỉnh $y$ ở khoảng cách nhiều nhất $k_0 < t$ tính từ $u$, nên $a_y(u)$ là một ý kiến.

::: lemma lem:pcpg-loops (Cửa sổ thống nhất với chữ cái phổ biến) {lean="none: một bước trong một chứng minh về đồ thị ràng buộc, chưa có trong Mathlib"}
Cho $G$, $t$, $p$ và $\kappa$ như trong @thm:pcpg-powering. Cho $0 \leq j \leq J$, cho $u$ là một đỉnh, và gọi $y$ là đỉnh cuối của một hành trình có phân phối đều gồm $k_0 + j$ bước xuất phát từ $u$. Khi đó $a_y(u) = \sigma(u)$ với xác suất ít nhất là $\kappa$.
:::

Ý tưởng: khó phân biệt một hành trình gồm $k_0 + j$ bước với một hành trình gồm $k_0$ bước, vì ta không biết có bao nhiêu bước trong đó là khuyên.

::: proof
Tại mỗi đỉnh, đánh dấu $\ell$ khuyên của đỉnh đó. Một bước là *bước nghỉ* nếu bước đó đi theo một khuyên được đánh dấu. Tại mỗi đỉnh, việc này có xác suất $p$. Vậy trong một hành trình gồm $k$ bước, số $M$ các bước không phải là bước nghỉ có phân phối nhị thức với $k$ phép thử và xác suất $1 - p$, và
$$ P_k(m) = \Pr[M = m] = \binom{k}{m} (1 - p)^m p^{k - m} . $$
Khi đã cho $M = m$, đỉnh cuối $y$ là đỉnh cuối của một hành trình gồm $m$ bước không đi qua khuyên được đánh dấu nào. Vậy xác suất $g(m)$ để $a_y(u) = \sigma(u)$ với điều kiện $M = m$ không phụ thuộc vào $k$. Xác suất ứng với $k$ bước là $\sum_m P_k(m) g(m)$. Với $k = k_0$, xác suất này ít nhất là $\frac1s$, vì $\sigma(u)$ là chữ cái có xác suất lớn nhất trong $s$ chữ cái.

*Các trường hợp nhỏ.* Nếu $j = 0$, ta đã xong, vì $\kappa < \frac1s$. Nếu $t = 2$ và $j = 1$, thì $k_0 = 0$ và $\sigma(u) = a_u(u)$. Bước duy nhất là bước nghỉ với xác suất $p$, và khi đó $y = u$. Từ $e^x > x$, ta được $\kappa \leq e^{-4/p} < \frac p4 < p$.

*Các trường hợp khác.* Bây giờ $j \geq 1$, $t \neq 2$ và $k_0 \geq 1$. Ta so sánh $P_{k_0 + j}$ với $P_{k_0}$. Với $m \leq k_0$ và $m = (1 - p) k_0 + \delta$,
$$ \frac{P_{k_0 + j}(m)}{P_{k_0}(m)} = \prod_{i=1}^{j} \frac{(k_0 + i) p}{k_0 + i - m} = \prod_{i=1}^{j} \Bigl( 1 + \frac{(1 - p) i - \delta}{(k_0 + i) p} \Bigr)^{-1} , $$
vì $k_0 + i - m = (k_0 + i) p + (1 - p) i - \delta$, và số này dương. Tử số $(1 - p) i - \delta$ nhiều nhất là $j + |\delta|$. Từ $1 + x \leq e^x$, ta được
$$ \frac{P_{k_0 + j}(m)}{P_{k_0}(m)} \geq \exp \Bigl( - \frac{j (j + |\delta|)}{k_0 \, p} \Bigr) . $$ {#eq:pcpg-ratio}
Với các số $m$ có $|\delta| \leq \sqrt{s k_0 / 2}$, hãy dùng $j \leq J \leq 2 \sqrt{k_0}$ từ @eq:pcpg-window. Số mũ ít nhất là
$$ - \frac{2 \sqrt{k_0} \, \bigl( 2 \sqrt{k_0} + \sqrt{s k_0 / 2} \, \bigr)}{k_0 \, p} = - \frac{4 + \sqrt{2s}}{p} . $$
Phương sai của $M$ ứng với $k_0$ bước là $k_0 p (1 - p) \leq \frac{k_0}{4}$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), $|\delta| > \sqrt{s k_0/2}$ có xác suất nhiều nhất là $\frac{k_0 / 4}{s k_0 / 2} = \frac{1}{2s}$. Vậy các số $m$ có $|\delta| \leq \sqrt{s k_0 / 2}$ đóng góp ít nhất $\frac{1}{2s}$ vào tổng $\sum_m P_{k_0}(m) g(m) \geq \frac1s$. Theo @eq:pcpg-ratio, chúng đóng góp vào $\sum_m P_{k_0 + j}(m) g(m)$ ít nhất $\frac{1}{2s} \exp \bigl( - \frac{4 + \sqrt{2s}}{p} \bigr) = \kappa$.
:::

## Mômen bậc hai

::: proof (của @thm:pcpg-powering)
Ta đã thấy ở trên rằng từ $\mathrm{UNSAT}(G) = 0$ suy ra $\mathrm{UNSAT}(G^t) = 0$. Giả sử $\mathrm{UNSAT}(G) > 0$. Lấy một phép gán $a$ bất kỳ của $G^t$, các chữ cái phổ biến $\sigma$ của phép gán này, và tập $F$ các cạnh của $G$ mà $\sigma$ vi phạm. Khi đó $|F| \geq \mathrm{UNSAT}(G) |E| > 0$, và $F$ không chứa khuyên nào. Chọn một hành trình có phân phối đều gồm $t$ bước.

*Kỳ vọng.* Với một bước $i$ trong cửa sổ, gọi $A_i$ là biến cố
$$ e_i \in F , \qquad a_{v_0}(v_{i-1}) = \sigma(v_{i-1}) , \qquad a_{v_t}(v_i) = \sigma(v_i) . $$
Nếu $A_i$ xảy ra, thì cặp $(a_{v_0}(v_{i-1}), a_{v_t}(v_i))$ không thỏa mãn ràng buộc của $e_i$, và $a$ vi phạm cạnh của $G^t$ ứng với hành trình này. Cặp $(v_{i-1}, e_i)$ có phân phối đều trên $dn$ cặp gồm một đỉnh và một cạnh tại đỉnh đó, nên $e_i \in F$ có xác suất $p_F$. Khi đã cho cặp này, phần của hành trình trước bước đang xét, đọc ngược lại, là một hành trình có phân phối đều xuất phát từ $v_{i-1}$, và phần sau bước này là một hành trình có phân phối đều xuất phát từ $v_i$. Hai phần là độc lập, và mỗi phần có từ $k_0$ đến $k_0 + J$ bước. Theo @lem:pcpg-loops, $\Pr(A_i) \geq \kappa^2 p_F$. Gọi $N$ là số các bước trong cửa sổ mà $A_i$ xảy ra. Khi đó
$$ \mathbb{E}(N) \geq (J + 1) \, \kappa^2 \, p_F . $$

*Mômen bậc hai.* Gọi $N' \geq N$ là số các bước trong cửa sổ có $e_i \in F$. Với $i < i'$, xét điều kiện $e_i \in F$. Khi đó $v_i$ là một đầu mút có phân phối đều của một cạnh có phân phối đều của $F$, và bước $i'$ là bước $i' - i$ của một hành trình xuất phát từ $v_i$. Theo @lem:pcpg-edge-walk
$$ \Pr[e_i \in F, \, e_{i'} \in F] \leq p_F \Bigl( p_F + \Bigl( \frac{\lambda}{d} \Bigr)^{i' - i - 1} \Bigr) . $$
Tổng theo $i'$ của các lũy thừa nhiều nhất là $\frac{d}{d - \lambda}$. Đặt $D = 1 + \frac{2d}{d - \lambda}$. Khi đó
$$ \mathbb{E}(N^2) \leq \mathbb{E}(N'^2) \leq (J + 1) p_F + 2 (J + 1) p_F \Bigl( (J + 1) p_F + \frac{d}{d - \lambda} \Bigr) = (J + 1) p_F \bigl( D + 2 (J + 1) p_F \bigr) . $$

*Kết luận.* Đặt $X = 1$ nếu $N > 0$ và $X = 0$ trong trường hợp còn lại. Khi đó $N = N X$, và bất đẳng thức Cauchy-Schwarz cho $\mathbb{E}(N)^2 \leq \mathbb{E}(N^2) \Pr(N > 0)$. Vậy
$$ \Pr(N > 0) \geq \frac{\kappa^4 (J + 1) p_F}{D + 2 (J + 1) p_F} . $$
Vế phải tăng theo $(J + 1) p_F$. Đặt $\mu = \min(\mathrm{UNSAT}(G), \frac1t)$. Theo @eq:pcpg-part, $(J + 1) p_F \geq \frac12 \sqrt t \, \mu$, và $\sqrt t \, \mu \leq 1$. Do đó $a$ vi phạm ít nhất tỉ lệ
$$ \frac{\kappa^4 \, \frac12 \sqrt t \, \mu}{D + \sqrt t \, \mu} \geq \frac{\kappa^4}{2 (D + 1)} \sqrt t \, \mu $$
các cạnh của $G^t$. Hơn nữa $2 (D + 1) = 4 \bigl( 1 + \frac{d}{d - \lambda} \bigr)$. Điều này đúng với mỗi phép gán $a$.
:::

Cửa sổ là lý do của $\sqrt t$. Với $t$ bước, số bước nghỉ dao động khoảng $\sqrt t$, nên chỉ những hành trình có độ dài lệch nhau $O(\sqrt t)$ mới trông giống nhau. @exr:pcpg-square-root phát biểu chính xác điều này.

Trong định lý, giá trị không thỏa mãn tăng theo một thừa số lớn tùy ý nếu ta lấy $t$ lớn. Bậc của $G$ và các hằng số vẫn cố định. Nhưng bảng chữ cái của $G^t$ phụ thuộc vào $t$, nên không thể áp dụng định lý lần thứ hai cho kết quả với cùng một $\beta$. Bốn mục tiếp theo đưa bảng chữ cái trở về một kích thước cố định.

::: check chk:pcpg-powering
1. Đồ thị $G^3$ có bao nhiêu cạnh nếu $G$ là một đồ thị $4$-chính quy có $10$ đỉnh?
2. Tính $J$ và $k_0$ với $t = 1, 2, 3, 10$.
3. Chứng minh dùng điều kiện $\lambda < d$ ở đâu?
:::
