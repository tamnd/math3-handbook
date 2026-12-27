---
title: "Đa diện của các cây khung"
source: content/C7-combinatorial-optimization/03-paths-trees/05-spst-tree-polytope.md
source_hash: "6491746d"
translator: agent
reviewed_by: ""
---

Những người đo đạc của tám thị trấn có một mạng đường rẻ nhất dài 31 km. Họ muốn một chứng minh trên một trang giấy, không cần đến thuật toán. Đây là một chứng minh như vậy. Giữa các thị trấn B, D, E, G và H có các con đường BE, BH, DE, DG và EH, mỗi con đường dài 4 km. Một cây có nhiều nhất bốn con đường giữa năm thị trấn. Mọi con đường khác dài ít nhất 5 km. Một cây có bảy con đường, nên chi phí của nó ít nhất bằng $7 \cdot 5 - 4 \cdot 1 = 31$.

Chứng minh này có một con số dành cho một tập: mỗi con đường trả 5, và mỗi con đường bên trong tập BDEGH được trả lại 1. Ta sẽ thấy rằng *mỗi* cây rẻ nhất đều có một chứng minh loại này, và thuật toán Kruskal tìm ra nó.

## Các bất đẳng thức

Trong mục này, $G = (V, E)$ là một đồ thị liên thông có $n \ge 1$ đỉnh. Đồ thị có thể có cạnh song song và khuyên. Với $U \subseteq V$, cho $E[U]$ là tập các cạnh có cả hai đầu trong $U$. Một rừng có nhiều nhất $\lvert U \rvert - 1$ cạnh trong $E[U]$, nếu $U$ khác rỗng. Đó là @prop:tree-forest-edges áp dụng cho rừng trên $U$. Vậy vectơ liên thuộc $x = \chi^T$ của một cây khung $T$ thỏa
$$ x \ge 0, \qquad x(E[U]) \le \lvert U \rvert - 1 \ \ (\emptyset \ne U \subsetneq V), \qquad x(E) = n - 1 . $$ {#eq:spst-tree-system}

::: theorem thm:spst-tree-polytope (Edmonds: đa diện cây khung) {lean="none: Mathlib không có đa diện của các cây khung; được các phép thử Go kiểm tra"}
Cho $G$ là một đồ thị liên thông. Bao lồi của các vectơ liên thuộc của các cây khung của $G$ là tập các nghiệm $x \in \mathbb{R}^E$ của @eq:spst-tree-system. Nó được gọi là **đa diện cây khung**.
:::

Chứng minh xét bài toán đối ngẫu của $\min cx$ trên @eq:spst-tree-system. Bài toán này có một số $z_U$ cho mỗi tập khác rỗng $U$. Với $U \ne V$, ràng buộc có dạng $\le$ trong một bài toán cực tiểu, nên $z_U \le 0$. Số $z_V$ tự do. Bài toán đối ngẫu là
$$ \max \sum_U (\lvert U \rvert - 1) z_U \quad \text{với ràng buộc} \quad \sum_{U : \, e \in E[U]} z_U \le c_e \ \ (e \in E), \quad z_U \le 0 \ \ (U \ne V) . $$ {#eq:spst-tree-dual}
Trong chứng minh của những người đo đạc, $z_V = 5$ và $z_U = -1$ với $U = \{B, D, E, G, H\}$. Mọi số khác bằng 0.

::: proof
Cho $P$ là bao lồi và $Q$ là tập các nghiệm. Ta đã thấy $P \subseteq Q$. Nếu $n = 1$, thì $x(E) = 0$ và $x \ge 0$ buộc $x = 0$, nên $Q = P = \{0\}$. Cho $n \ge 2$. Ta chứng minh qua hai bước rằng $\min \{cx : x \in Q\}$ đạt được tại một cây khung với mỗi $c$ thực. Sau đó ta chứng minh $Q \subseteq P$.

*Một nghiệm đối ngẫu từ thuật toán Kruskal.* Trước hết, cho $G$ không có khuyên. Giả sử thuật toán lấy các cạnh $f_1, \dots, f_{n-1}$ theo thứ tự này, nên $c(f_1) \le \dots \le c(f_{n-1})$. Cho $T$ là cây thu được, và cho $U_i$ là tập các đỉnh được nối với $f_i$ bằng các cạnh $f_1, \dots, f_i$. Vậy $U_i$ là thành phần mà $f_i$ tạo ra khi nối hai thành phần nhỏ hơn. Mỗi $U_i \ne V$ về sau là một phần của một thành phần lớn hơn. Cho $p(i)$ là $j > i$ nhỏ nhất có $U_i \subseteq U_j$. Đặt
$$ z_{U_{n-1}} = z_V = c(f_{n-1}), \qquad z_{U_i} = c(f_i) - c(f_{p(i)}) \ \ (i < n - 1), $$ {#eq:spst-kruskal-dual}
và $z_U = 0$ với mọi tập khác. Vì $p(i) > i$, ta có $z_{U_i} \le 0$ với $i < n - 1$.

Cho $e$ là một cạnh, và cho $U_i$ là tập đầu tiên chứa cả hai đầu của $e$. Các tập chứa $U_i$ và khác chính $U_i$ là $U_{p(i)}, U_{p(p(i))}, \dots, V$. Hai tập $U_j$ bất kỳ thì lồng nhau hoặc rời nhau, nên không có $U_j$ nào khác chứa cả hai đầu của $e$. Tổng thu gọn lại:
$$ \sum_{U : \, e \in E[U]} z_U = \bigl( c(f_i) - c(f_{p(i)}) \bigr) + \bigl( c(f_{p(i)}) - c(f_{p(p(i))}) \bigr) + \dots + c(f_{n-1}) = c(f_i) . $$ {#eq:spst-tree-telescope}
Trước bước lấy $f_i$, hai đầu của $e$ ở hai thành phần khác nhau. Vậy trước đó $e$ chưa được xét, hoặc $e = f_i$. Thuật toán lấy các cạnh theo thứ tự chi phí. Do đó $c(f_i) \le c_e$, và $z$ chấp nhận được. Với $e = f_i$ có đẳng thức. Cây $T$ có đúng $\lvert U_i \rvert - 1$ cạnh trong $E[U_i]$, vì $U_i$ được nối liền bằng các cạnh của $T$. Vậy
$$ c(T) = \sum_{e \in T} \ \sum_{U : \, e \in E[U]} z_U = \sum_U z_U \lvert T \cap E[U] \rvert = \sum_U (\lvert U \rvert - 1) z_U . $$
Theo tính đối ngẫu yếu (@prop:pldy-duality), $\chi^T$ tối ưu trong $Q$ và $z$ tối ưu trong bài toán đối ngẫu.

*Khuyên.* Nếu $e$ là một khuyên tại $v$, thì @eq:spst-tree-system với $U = \{v\}$ cho $x_e = 0$. Vậy các khuyên không làm thay đổi gì trong $Q$, và không khuyên nào nằm trong một cây. (Trong bài toán đối ngẫu, số $z_{\{v\}}$ có hệ số $\lvert U \rvert - 1 = 0$. Hãy cho nó đủ âm đối với các khuyên tại $v$.)

*$Q \subseteq P$.* Đa diện lồi $P$ là tập nghiệm của hữu hạn bất đẳng thức $ax \le \beta$ (@prop:cvxs-minkowski-weyl-bounded). Với mỗi bất đẳng thức trong số đó, giá trị lớn nhất của $ax$ trên $Q$ đạt được tại một cây khung, theo phần đầu của chứng minh với $c = -a$. Các cây khung nằm trong $P$, nên giá trị lớn nhất này nhiều nhất bằng $\beta$. Do đó mỗi $x \in Q$ thỏa mọi bất đẳng thức của $P$.
:::

Chứng minh này cho hai kết quả cùng một lúc. Thứ nhất, nó chứng minh lại rằng thuật toán Kruskal đúng, lần này kèm một chứng chỉ. Chứng minh của @thm:kruskal-correct dành cho các đồ thị không có cạnh song song, và khi có chúng thì chứng minh vẫn như vậy. Thứ hai, chứng minh của ta cho một danh sách đầy đủ các bất đẳng thức. Các góc của đa diện lồi này đúng là các vectơ $\chi^T$, theo @prop:pldy-linear-over-hull. Nếu các chi phí là số nguyên, thì các số @eq:spst-kruskal-dual cũng là số nguyên. Vậy hệ @eq:spst-tree-system là nguyên đối ngẫu hoàn toàn (@def:pldy-tdi). Đây là con đường thứ hai đến định lý, nhờ @thm:pldy-edmonds-giles.

::: example ex:spst-tree-dual (Bản đồ)
Cho thuật toán lấy các con đường theo thứ tự BE, BH, DG, DE, AB, BC, CF. Nó tạo ra các tập trong bảng.

| con đường | chi phí | tập mới | tập kế tiếp | $z_U$ |
| --- | --- | --- | --- | --- |
| BE | 4 | B, E | B, E, H | $4 - 4 = 0$ |
| BH | 4 | B, E, H | B, D, E, G, H | $4 - 4 = 0$ |
| DG | 4 | D, G | B, D, E, G, H | $4 - 4 = 0$ |
| DE | 4 | B, D, E, G, H | A, B, D, E, G, H | $4 - 5 = -1$ |
| AB | 5 | A, B, D, E, G, H | tất cả trừ F | $5 - 5 = 0$ |
| BC | 5 | tất cả trừ F | tất cả | $5 - 5 = 0$ |
| CF | 5 | tất cả | | $5$ |

Giá trị là $4 \cdot (-1) + 7 \cdot 5 = 31$. Đó là chứng minh của những người đo đạc. @fig:spst-tree-dual vẽ các tập này thành một cây.
:::

::: figure fig:spst-tree-dual {fig=c7-spst-tree-dual width=0.95}
Thuật toán Kruskal trên bản đồ và nghiệm đối ngẫu của nó. Bên trái: các cạnh của cây rẻ nhất được vẽ đậm, và đường cong khép kín bao quanh tập BDEGH. Bên phải: các tập mà thuật toán tạo ra, mỗi tập nằm dưới tập thu nhận nó, cùng với các số $z_U$. Chỉ có hai số khác 0.
:::

Đây là toàn bộ thuật toán. Khi một cạnh nối hai thành phần, hai phía của nó trả lại chi phí của cạnh, và tập mới nhận chi phí ấy. Một đỉnh đơn lẻ có hệ số 0, nên chương trình không lưu nó.

```go file=examples/C7/paths/trees.go region=dual
for _, i := range order {
    e := edges[i]
    if &comp[e.U][0] == &comp[e.V][0] {
        continue // both ends are in the same component
    }
    for _, v := range []int{e.U, e.V} { // the two sets below the new one get their final numbers
        if at[v] >= 0 {
            t.Sets[at[v]].Times -= e.Cost
        }
    }
    set := append(append([]int{}, comp[e.U]...), comp[e.V]...)
    sort.Ints(set)
    for _, v := range set {
        comp[v], at[v] = set, len(t.Sets)
    }
    t.Edges, t.Sets = append(t.Edges, i), append(t.Sets, Cut{set, e.Cost})
}
```

::: pitfall pit:spst-tree-box (Cận cho từng cạnh là chưa đủ)
Ta dễ muốn chỉ dùng $0 \le x \le 1$ và $x(E) = n - 1$. Hãy lấy một tam giác và thêm một cạnh từ một đỉnh của nó đến một đỉnh thứ tư. Ba cạnh của tam giác có $x = 1$ và cạnh cuối cùng có $x = 0$. Vectơ này thỏa hệ ngắn, mà nó không phải là một cây khung. Bất đẳng thức cho tam giác, $x(E[U]) \le 2$, loại nó ra.
:::

Hệ có $2^n - 2$ bất đẳng thức cho các tập $U$. Không chương trình nào viết hết chúng ra. Nhưng giá trị lớn nhất của $x(E[U]) - \lvert U \rvert$ trên các tập khác rỗng có thể tìm được nhờ các lát cắt, nên bài toán tách (@def:pldy-separation-problem) có một lời giải nhanh. Nhiều bất đẳng thức trong số đó không cần thiết. @exr:spst-tree-facets hỏi những bất đẳng thức nào là cần.

::: check chk:spst-tree-polytope
1. Vectơ $x$ có giá trị 1 trên BE, BH, EH, DG, AB, BC và CF và giá trị 0 trên các con đường khác. Nó vi phạm bất đẳng thức nào?
2. Con đường FG bây giờ dài 4 km. Tìm một cây rẻ nhất và một nghiệm đối ngẫu với hai tập.
3. Vì sao trong @eq:spst-tree-system không có cận trên $x_e \le 1$?
:::
