---
title: "Đồ thị ràng buộc"
source: content/D14-computational-complexity/11-pcp-theorem/03-pcpg-constraint-graphs.md
source_hash: "257043b5"
translator: agent
reviewed_by: ""
---

Ta có thể vẽ các ràng buộc trên hai biến thành các cạnh. Khi đó ta dùng được các hành trình và các trị riêng. Cái giá phải trả là một bảng chữ cái lớn hơn.

## Chữ cái trên các đỉnh

Trong chương này, một đồ thị là hữu hạn và vô hướng, và có thể có khuyên và cạnh song song, như trong @sec:bppr-expanders. Một khuyên tại $v$ được tính một lần trong bậc của $v$. Trong mục này và trong @sec:pcpg-powering, chữ $n$ là số đỉnh.

::: definition def:pcpg-constraint-graph (Đồ thị ràng buộc, giá trị không thỏa mãn) {lean="none: chỉ dùng với các phép quy dẫn trong thời gian đa thức"}
Một [[constraint-graph|**đồ thị ràng buộc**]] $G = (V, E, \Sigma, C)$ là một đồ thị $(V, E)$ có $n \geq 1$ đỉnh, cùng với một *bảng chữ cái* $\Sigma$ có ít nhất hai chữ cái và một *ràng buộc* cho mỗi cạnh. Ràng buộc $C_e$ của một cạnh $e$ giữa $u$ và $v$ là một tập các cặp $(a, b) \in \Sigma \times \Sigma$, trong đó $a$ ứng với $u$ và $b$ ứng với $v$.

Một *phép gán* là một hàm $\sigma \colon V \to \Sigma$. Phép gán *vi phạm* $e$ nếu $(\sigma(u), \sigma(v)) \notin C_e$. [[unsat-value|**Giá trị không thỏa mãn**]] $\mathrm{UNSAT}(G)$ là tỉ lệ nhỏ nhất các cạnh mà một phép gán vi phạm,
$$ \mathrm{UNSAT}(G) = \min_{\sigma} \frac{ | \{ e \in E : \sigma \text{ vi phạm } e \} | }{|E|} , $$ {#eq:pcpg-unsat}
và $\mathrm{UNSAT}(G) = 0$ nếu $E$ rỗng.
:::

Tại một khuyên, cả hai chữ cái là cùng một chữ cái $\sigma(v)$. Với $|\Sigma| = 2^w$, một đồ thị ràng buộc là một bài toán thỏa mãn ràng buộc với $2w$ bit trong mỗi ràng buộc, và $\mathrm{UNSAT} = 1 - \mathrm{val}$. Số cạnh bị vi phạm là một số nguyên, nên $\mathrm{UNSAT}(G) = 0$ hoặc $\mathrm{UNSAT}(G) \geq \frac{1}{|E|}$.

::: example ex:pcpg-colouring (Màu)
Cho $H$ là một đồ thị không có khuyên. Lấy các đỉnh và các cạnh của đồ thị này, bảng chữ cái $\{1, 2, 3\}$, và ràng buộc “hai chữ cái khác nhau” cho mỗi cạnh. Giá trị không thỏa mãn là $0$ khi và chỉ khi $H$ có một phép tô màu với ba màu. Theo @thm:ckl-colouring, việc phân biệt $\mathrm{UNSAT}(G) = 0$ với $\mathrm{UNSAT}(G) \geq \frac{1}{|E|}$ là $\mathrm{NP}$-khó. Chứng minh của định lý PCP bắt đầu từ đây.

Lấy hai màu và một chu trình có $n = 5$ đỉnh. Dọc theo một chu trình lẻ, các màu không thể xen kẽ nhau, nên có ít nhất một cạnh bị vi phạm, và một cạnh là đủ. Vậy giá trị không thỏa mãn là $\frac15$.
:::

::: example ex:pcpg-formula-graph (Một công thức)
Cho $\varphi$ là một công thức mà mỗi mệnh đề tuyển có ba literal trên ba biến khác nhau. Đồ thị ràng buộc $G_\varphi$ có một đỉnh cho mỗi biến và một đỉnh cho mỗi mệnh đề tuyển. Bảng chữ cái của đồ thị là $\{0, 1\}^3$. Bit thứ nhất trong chữ cái của một biến là giá trị của biến đó, còn hai bit kia được bỏ qua. Chữ cái của một mệnh đề tuyển đề xuất các giá trị cho ba biến của mệnh đề tuyển đó. Một cạnh nối mỗi mệnh đề tuyển với từng biến của nó. Ràng buộc của cạnh nói rằng các giá trị được đề xuất thỏa mãn mệnh đề tuyển, và giá trị được đề xuất cho biến này bằng giá trị của biến. @fig:pcpg-graph cho thấy một đồ thị như vậy.

Nếu một phép gán $\sigma$ của $G_\varphi$ vi phạm $k$ cạnh, thì các giá trị tại các biến vi phạm nhiều nhất $k$ mệnh đề tuyển: một mệnh đề tuyển không có cạnh nào bị vi phạm thì được thỏa mãn. Ngược lại, một mệnh đề tuyển bị các giá trị vi phạm chỉ tốn một cạnh, vì mệnh đề tuyển có thể đề xuất các giá trị đó với một bit thay đổi. Vậy số cạnh bị vi phạm nhỏ nhất bằng số mệnh đề tuyển bị vi phạm nhỏ nhất. Nếu $\varphi$ có $m$ mệnh đề tuyển và mỗi phép gán vi phạm ít nhất $\varepsilon m$ mệnh đề tuyển trong số đó, thì $\mathrm{UNSAT}(G_\varphi) \geq \frac{\varepsilon}{3}$.
:::

::: figure fig:pcpg-graph {fig=d14-pcpg-graph width=0.95}
Đồ thị ràng buộc của $(x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee x_4) \wedge (x_1 \vee \neg x_3 \vee \neg x_4)$ với một phép gán không vi phạm cạnh nào.
:::

Chương trình tìm giá trị không thỏa mãn bằng một phép tìm kiếm toàn bộ. Chương trình lần lượt gán các chữ cái $0, \dots, K - 1$ cho các đỉnh, và dừng một nhánh khi nhánh đó đã có số cạnh bị vi phạm bằng phép gán tốt nhất tìm được cho đến lúc đó. Phương thức `costs` trả về một bảng: phần tử `[v][u][a*K+b]` với $u \leq v$ là số cạnh giữa $u$ và $v$ bị vi phạm bởi $a$ tại $v$ và $b$ tại $u$.

```go file=examples/D14/pcp/pcp.go region=graph
// Graph is a constraint graph. The vertices are 0, ..., N-1, and the letters are 0, ..., K-1.
type Graph struct {
    N, K  int
    Edges []Edge
}

// Edge joins U and V. OK says if the letter a at U and the letter b at V satisfy the constraint.
type Edge struct {
    U, V int
    OK   func(a, b int) bool
}

// Unsat returns the least number of violated edges over all assignments, and the first assignment
// that reaches it.
func (g Graph) Unsat() (least int, best []int) {
    cost := g.costs()
    least = len(g.Edges) + 1
    sigma := make([]int, g.N)
    var place func(v, bad int)
    place = func(v, bad int) {
        if bad >= least {
            return // no assignment that begins like this is better
        }
        if v == g.N {
            least, best = bad, slices.Clone(sigma)
            return
        }
        for a := range g.K {
            sigma[v] = a
            sum := bad
            for u := range v + 1 {
                sum += cost[v][u][a*g.K+sigma[u]]
            }
            place(v+1, sum)
        }
    }
    place(0, 0)
    return least, best
}
```

Phép tìm kiếm xem xét tới $K^n$ phép gán. Nếu một thuật toán nào đó làm được cùng việc này trong thời gian đa thức, thì $\mathrm{P} = \mathrm{NP}$ theo @ex:pcpg-colouring.

## Bậc hằng số

Hai bổ đề tiếp theo biến đổi đồ thị để các hành trình trên đồ thị có tính chất tốt. Một đỉnh có nhiều cạnh được thay bằng nhiều đỉnh phải thống nhất với nhau. Một đồ thị giãn nở bên trong nhóm đỉnh này làm cho việc không thống nhất phải trả giá đắt. @fig:pcpg-degree cho thấy điều này với một đỉnh.

Như trong @sec:bppr-walks, $\lambda(G)$ là giá trị tuyệt đối lớn nhất của một trị riêng của đồ thị chính quy $G$ khác với trị riêng thứ nhất, trong đó trị riêng thứ nhất là bậc. Ta dùng các đồ thị $H_k$ của @cor:bppr-expander-every-size, dựng từ các đồ thị của @thm:bppr-gabber-galil. Với mỗi $k \geq 1$ có một đồ thị $H_k$ có $k$ đỉnh và bậc $32$, và $\lambda(H_k) \leq 24 + 5 \sqrt 2 < 31.08$. Nói riêng, $H_1$ là một đỉnh với $32$ khuyên.

::: lemma lem:pcpg-degree (Bậc hằng số) {lean="none: dựa trên các đồ thị giãn nở, chưa có trong Mathlib"}
Có một thuật toán chạy trong thời gian đa thức biến mỗi đồ thị ràng buộc $G$ có ít nhất một cạnh và không có khuyên thành một đồ thị ràng buộc $G'$ trên cùng bảng chữ cái với các tính chất sau.

1. Đồ thị $G'$ là $33$-chính quy, có $2|E|$ đỉnh, và $|E'| \leq 65 |E|$. Mỗi chữ cái thỏa mãn ràng buộc của mỗi khuyên.
2. Nếu $\mathrm{UNSAT}(G) = 0$, thì $\mathrm{UNSAT}(G') = 0$.
3. Ta có $\mathrm{UNSAT}(G') \geq \frac{1}{600} \mathrm{UNSAT}(G)$.
:::

::: figure fig:pcpg-degree {fig=d14-pcpg-degree width=0.95}
Một đỉnh bậc $5$ trở thành một đám mây gồm $5$ điểm. Các đường đậm là các cạnh cũ. Các đường mảnh bên trong đám mây đòi hỏi các chữ cái bằng nhau.
:::

::: proof
*Cách dựng* (@fig:pcpg-degree). Bỏ đi các đỉnh không có cạnh. Một đỉnh $v$ có bậc $k \geq 1$ trở thành một *đám mây* gồm $k$ điểm, mỗi điểm ứng với một cạnh tại $v$. Điểm ứng với $v$ và $e$ là $(v, e)$. Một cạnh cũ $e$ giữa $u$ và $v$ trở thành một cạnh giữa $(u, e)$ và $(v, e)$ với ràng buộc cũ. Trên mỗi đám mây có $k$ điểm, ta đặt một bản sao của $H_k$ với ràng buộc “hai chữ cái bằng nhau”. Mỗi điểm có bậc $1 + 32$. Có $\sum_v \deg v = 2|E|$ điểm, vì $G$ không có khuyên, nên có nhiều nhất $32 \cdot 2 |E|$ cạnh mới. Từ đó suy ra Phần 1. Các đồ thị $H_k$ được tính trong thời gian đa thức, và đẳng thức luôn đúng tại mỗi khuyên.

*Phần 2.* Nếu $\sigma$ không vi phạm cạnh nào của $G$, hãy cho mọi điểm trong đám mây của $v$ chữ cái $\sigma(v)$.

*Phần 3.* Cho $\sigma'$ là một phép gán *bất kỳ* của $G'$. Ta chỉ ra rằng $\sigma'$ vi phạm ít nhất $\frac{1}{600} \mathrm{UNSAT}(G) |E'|$ cạnh. Gọi $\sigma(v)$ là chữ cái xuất hiện nhiều nhất trong đám mây của $v$. Nếu có nhiều chữ cái như vậy, hãy lấy chữ cái đầu tiên theo một thứ tự cố định. Gọi $F$ là tập các cạnh của $G$ mà $\sigma$ vi phạm; khi đó $|F| \geq \mathrm{UNSAT}(G) |E|$. Gọi $S$ là tập các điểm $(v, e)$ với $\sigma'(v, e) \neq \sigma(v)$.

Cho $e \in F$. Nếu $\sigma'$ không vi phạm bản sao của $e$ trong $G'$, thì một trong hai đầu mút của bản sao này thuộc $S$. Các cạnh khác nhau có các đầu mút khác nhau trong $G'$. Vậy $\sigma'$ vi phạm ít nhất $|F| - |S|$ cạnh cũ. Nếu $|S| \leq \frac{|F|}{2}$, thì số cạnh này ít nhất là $\frac{|F|}{2}$.

Bây giờ cho $|S| > \frac{|F|}{2}$. Xét đám mây của $v$ có $k$ điểm. Với một chữ cái $a \neq \sigma(v)$, gọi $S_a$ là tập các điểm của đám mây có chữ cái $a$. Số lần xuất hiện của chữ cái $\sigma(v)$ không nhỏ hơn số lần xuất hiện của $a$, nên $|S_a| \leq \frac k2$. Theo @cor:bppr-edge-expansion, có ít nhất
$$ \frac{32 - \lambda(H_k)}{2} |S_a| \geq \frac{8 - 5 \sqrt 2}{2} |S_a| > 0.464 \, |S_a| $$
cạnh của đám mây đi từ $S_a$ tới phần bù của tập này, và $\sigma'$ vi phạm tất cả các cạnh đó. Một cạnh được tính cho nhiều nhất hai chữ cái $a$. Vậy $\sigma'$ vi phạm nhiều hơn $0.232 \, |S|$ cạnh trong các đám mây, và số này lớn hơn $0.116 \, |F|$.

Trong cả hai trường hợp, $\sigma'$ vi phạm ít nhất $0.116 \, |F| \geq 0.116 \, \mathrm{UNSAT}(G) \, |E| \geq \frac{0.116}{65} \mathrm{UNSAT}(G) \, |E'|$ cạnh, và $\frac{0.116}{65} > \frac{1}{600}$. Nếu $F$ rỗng, thì không có gì phải chứng minh.
:::

Các đám mây có một hoặc hai điểm không cần xét riêng. Với $k = 1$, không có chữ cái nào khác $\sigma(v)$, và với $k = 2$, cận $|S_a| \leq \frac k2$ đúng với $|S_a| \leq 1$.

## Một đồ thị giãn nở

::: lemma lem:pcpg-expanderize (Một khe cho các trị riêng) {lean="none: dựa trên các đồ thị giãn nở, chưa có trong Mathlib"}
Có một thuật toán chạy trong thời gian đa thức biến đồ thị $G'$ của @lem:pcpg-degree thành một đồ thị ràng buộc $G''$ trên cùng các đỉnh và cùng bảng chữ cái với các tính chất sau.

1. Đồ thị $G''$ là $130$-chính quy, $\lambda(G'') \leq 122 + 5 \sqrt 2 < 129.08$, và $|E''| \leq 7 |E'|$. Tại mỗi đỉnh có ít nhất $65$ khuyên, và mỗi chữ cái thỏa mãn ràng buộc của mỗi khuyên.
2. Nếu $\mathrm{UNSAT}(G') = 0$, thì $\mathrm{UNSAT}(G'') = 0$.
3. Ta có $\mathrm{UNSAT}(G'') \geq \frac17 \mathrm{UNSAT}(G')$.
:::

::: proof
Giả sử $G'$ có $n$ đỉnh. Thêm các cạnh của $H_n$ và $65$ khuyên tại mỗi đỉnh. Mọi cạnh mới nhận ràng buộc $\Sigma \times \Sigma$, là ràng buộc luôn đúng. Bậc là $33 + 32 + 65 = 130$.

*Các trị riêng.* Ma trận kề là $A' + A_H + 65 I$, trong đó $A'$ ứng với $G'$ và $A_H$ ứng với $H_n$. Cả ba ma trận đều có vectơ riêng $\mathbf{1}$, nên chúng biến các vectơ trực giao với $\mathbf{1}$ thành các vectơ cũng trực giao với $\mathbf{1}$. Trên các vectơ này, $A'$ nhân độ dài với một thừa số nhiều nhất là $33$, $A_H$ với một thừa số nhiều nhất là $\lambda(H_n) \leq 24 + 5 \sqrt 2$, và các khuyên với thừa số $65$. Vậy mỗi trị riêng của $G''$ khác với trị riêng thứ nhất có giá trị tuyệt đối nhiều nhất là $33 + 24 + 5 \sqrt 2 + 65 = 122 + 5 \sqrt 2$.

*Các cạnh.* Một cạnh đóng góp nhiều nhất $2$ vào tổng các bậc, nên $33 n \leq 2 |E'|$. Có nhiều nhất $32 n + 65 n = 97 n \leq \frac{194}{33} |E'| < 6 |E'|$ cạnh mới. Từ đó suy ra Phần 1.

Mỗi phép gán vi phạm cùng các cạnh trong $G'$ và trong $G''$. Vậy Phần 2 đúng, và đối với Phần 3 chỉ có tổng số cạnh thay đổi, tăng lên nhiều nhất $7$ lần.
:::

Hai bổ đề kết hợp lại làm mất một thừa số $7 \cdot 600 = 4200$. Mất như vậy là nhiều, nhưng đó là một hằng số. Mục tiếp theo giành lại thừa số này.

::: check chk:pcpg-constraint-graphs
1. Giá trị không thỏa mãn của một tam giác với hai màu và ràng buộc “khác nhau” là bao nhiêu?
2. Vì sao hằng số trong @lem:pcpg-degree không phụ thuộc vào kích thước của bảng chữ cái?
3. Vì sao các khuyên trong @lem:pcpg-expanderize phải có một ràng buộc luôn đúng?
:::
