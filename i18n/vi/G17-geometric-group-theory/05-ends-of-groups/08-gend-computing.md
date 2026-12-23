---
title: "Tính toán và tính tiếp cận được"
source: content/G17-geometric-group-theory/05-ends-of-groups/08-gend-computing.md
source_hash: "a729234d"
translator: agent
reviewed_by: ""
---

Một máy tính chỉ thấy một mảnh hữu hạn của một đồ thị Cayley. Nó có thể nói gì về các đầu?

::: algorithm alg:gend-components (Đếm các phần ở ngoài một hình cầu)
Đầu vào: một tập phần tử sinh hữu hạn, một dạng chuẩn tắc cho các phần tử, và $n < R$. Đầu ra: số $c(n, R)$ các thành phần liên thông của $B(R) \setminus B(n)$ chứa một phần tử có độ dài $R$.

1. Tính các độ dài trong $B(R)$ bằng @alg:wmet-ball.
2. Với mỗi phần tử có độ dài $R$ chưa thuộc phần nào, bắt đầu một phần mới. Thêm các đỉnh kề có độ dài $n + 1, \dots, R$ chừng nào còn có đỉnh mới.
:::

Gọi $c(n)$ là số các thành phần vô hạn của $X \setminus B(n)$. Khi đó $c(n) \leq c(n, R)$ với mỗi $R$. Thật vậy, lấy một phần tử có độ dài ít nhất $R$ trong một thành phần vô hạn. Một đường đi ngắn nhất từ đó về phía $1$ ở trong thành phần này cho đến khi nó đi qua độ dài $R$. Cũng vì lý do này, $c(n, R)$ không tăng theo $R$. Với $R$ đủ lớn, hai số bằng nhau. Lý do là như sau. Mỗi phần chứa một trong hữu hạn phần tử có độ dài $n + 1$. Một thành phần hữu hạn không đạt đến độ dài $R$, và hai phần tử trong một thành phần được nối bởi một đường đi nằm trong một $B(R)$ nào đó. Nhưng chương trình không biết $R$ nào là đủ lớn. Vậy $c(n, R) = 1$ chứng minh rằng có không quá một thành phần ở ngoài $B(n)$ là vô hạn, còn một giá trị lớn hơn thì không chứng minh được gì.

| $c(3, R)$ | $R = 4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{Z}^2$ | 16 | 1 | 1 | 1 | 1 |
| $H(\mathbb{Z})$ | 82 | 24 | 1 | 1 | 1 |
| $BS(1, 2)$ | 36 | 1 | 1 | 1 | 1 |
| $L_2$ | 22 | 20 | 13 | 3 | 1 |
| $\mathbb{Z}/2 * \mathbb{Z}/3$ | 6 | 6 | 6 | 6 | 6 |

@fig:gend-components cho thấy $c(n)$ với $n$ nhỏ.

::: figure fig:gend-components {fig=g17-gend-components width=0.8}
Số $c(n)$ các thành phần vô hạn ở ngoài hình cầu bán kính $n$ của năm nhóm. Thang của $c(n)$ là thang lôgarit. Với $\mathbb{Z}^2$ và $L_2$, số này luôn là $1$.
:::

::: algorithm alg:gend-narrow (Các lát cắt hẹp)
Đầu vào: một đồ thị Cayley $X$ và $n < R$ với $c(n, R) = c(n) \geq 2$. Đầu ra: một số $k_n$.

1. Chia các thành phần vô hạn của $X \setminus B(n)$ thành hai lớp khác rỗng. Gọi $P$ và $Q$ là các tập phần tử có độ dài $R$ trong hai lớp đó. Dùng luồng để tính số lớn nhất các đường đi trong $B(R)$ từ $P$ đến $Q$ không có cạnh chung.
2. Làm như vậy với mọi cách chia, và gọi $k_n$ là số nhỏ nhất.
:::

Co $P$ thành một đỉnh nguồn và $Q$ thành một đỉnh đích, và thay mỗi cạnh bằng hai cung ngược chiều có sức chứa $1$. Khi đó định lý luồng cực đại lát cắt cực tiểu (@thm:flw-max-flow-min-cut và @thm:flw-integrality) cho thấy số trong bước 1 là số cạnh ít nhất cần để tách $P$ khỏi $Q$ trong $B(R)$ (xem @exr:flw-menger-undirected). Định lý này nằm trong Chương 9 của D12, *Thuật toán*. Chỉ chương trình này dùng nó, nên phần còn lại của chương không cần gì từ D12. Gọi $A$ là phía của $P$. Mỗi phần tử có độ dài lớn hơn $R$ nằm trong một trong hai lớp, và ta thêm các phần tử của lớp thứ nhất vào $A$. Ta được một lát cắt của $X$ với cùng biên. Vậy $k \leq k_n$. Ngược lại, cho $A$ là một lát cắt của $X$ sao cho mỗi cạnh của $\partial A$ có một đầu mút trong $B(n)$. Khi đó mỗi thành phần của $X \setminus B(n)$ nằm ở một phía, nên $A$ cho một cách chia, và $k_n \leq |\partial A|$. Vậy $k_n = k$ với mọi $n$ đủ lớn, nhưng một lần nữa chương trình không biết khi nào. Nó chứng minh $k \leq k_n$. Trong @ex:gend-narrow, nửa còn lại đến từ các đường đi vô hạn không có cạnh chung.

Với $\mathbb{Z}$ và các phần tử sinh $1$ và $2$, chương trình tìm được $k_n = 3$. Nó tìm được $2$ với đồ thị thang, và $1$ với $F_2$ và $\mathbb{Z}/2 * \mathbb{Z}/3$. Mọi lát cắt hẹp qua một cạnh được tìm nhờ chứng minh của @lem:gend-finitely-many. Phép tìm kiếm bỏ cạnh đó, lấy một đường đi ngắn nhất giữa hai đầu mút của nó, và thử từng cạnh của đường đi.

```go file=examples/G17/ends/ends.go region=cuts
// Cuts returns each set A of vertices with e.U in A and e.V not in A whose
// boundary has k edges and whose two sides are connected.
func (g Graph) Cuts(e Edge, k int) [][]bool {
    var found [][]bool
    removed := map[Edge]bool{e.norm(): true}
    var search func()
    search = func() {
        edges, side := g.path(e.U, e.V, removed)
        if side != nil {
            if len(removed) == k && g.connectedSides(side, e.V, removed) && !contains(found, side) {
                found = append(found, side)
            }
            return
        }
        if len(removed) == k {
            return
        }
        for _, f := range edges {
            removed[f] = true
            search()
            delete(removed, f)
        }
    }
    search()
    return found
}
```

Với một đồ thị hữu hạn, danh sách này đầy đủ. Trong một hình cầu $B(R)$ của một đồ thị Cayley, nó chứa mỗi lát cắt hẹp qua $e$ nếu $R$ đủ lớn. Nhưng nó cũng có thể chứa các lát cắt của hình cầu không phải là lát cắt của $X$.

## Các nhóm tiếp cận được

Nếu $G$ có nhiều hơn một đầu, thì nó tác động lên một cây như trong @thm:gend-structure-tree. Các nhóm con ổn định của các đỉnh lại có thể có nhiều hơn một đầu, và ta cũng có thể cắt chúng. Việc này có kết thúc không? Chương 6 đặt câu hỏi này với các phép tách, còn ta đặt nó với các lát cắt.

::: definition def:gend-accessible (Nhóm tiếp cận được)
Cho $G$ là một nhóm hữu hạn sinh với đồ thị Cayley $X$ ứng với một tập phần tử sinh hữu hạn. Nhóm $G$ là một **nhóm tiếp cận được** nếu có một số $n$ với tính chất sau. Với hai đầu khác nhau bất kỳ của $X$, có một lát cắt $A$ với $|\partial A| \leq n$ sao cho $A$ chứa một trong hai đầu và $A^*$ chứa đầu kia.
:::

Điều này không phụ thuộc vào tập phần tử sinh. Cho $S'$ là một tập khác, và gọi $C$ là độ dài lớn nhất của một phần tử của $S'$ theo các phần tử sinh cũ. Ta thay mỗi cạnh mới bằng một đường đi gồm không quá $C$ cạnh cũ. Nếu cạnh mới rời $A$, thì đường đi của nó chứa một cạnh của $\partial A$. Mỗi cạnh cũ nằm trên không quá $2C|S'|$ đường đi trong số này. Vậy biên mới của $A$ có không quá $2C|S'|n$ cạnh.

Một nhóm có không quá hai đầu là tiếp cận được. Các nhóm $F_2$ và $\mathbb{Z}/2 * \mathbb{Z}/3$ là tiếp cận được với $n = 1$. Thomassen và Woess chứng minh rằng $G$ tiếp cận được khi và chỉ khi việc cắt dừng lại: hữu hạn bước dẫn đến các nhóm có không quá một đầu [@thomassenwoess1993]. Ta phát biểu hai định lý của Dunwoody mà không chứng minh.

::: theorem thm:gend-dunwoody (Dunwoody, phát biểu mà không chứng minh)
1. Mỗi nhóm trình bày hữu hạn là tiếp cận được [@dunwoody1985].
2. Có một nhóm hữu hạn sinh không tiếp cận được [@dunwoody1993].
:::

Vậy nhóm trong phần 2 không có phép trình bày hữu hạn nào. Với mỗi $n$, đồ thị Cayley của nó có hai đầu mà không lát cắt nào có không quá $n$ cạnh tách được.

::: pitfall
Một lát cắt hẹp tách một số đầu, nhưng không tách mọi đầu. Đồ thị của $(\mathbb{Z} \times \mathbb{Z}/2) * \mathbb{Z}/2$ gồm các đồ thị thang được nối với nhau bởi các cạnh đơn lẻ. Nó có các lát cắt với một cạnh, nhưng hai đầu của cùng một đồ thị thang cần hai cạnh.
:::

::: check chk:gend-computing
1. Chương trình cho $c(5, 9) = 4$ với một nhóm nào đó. Bạn biết gì về $c(5)$ và về số đầu?
2. Vì sao $c(n, R) = 1$ với một cặp $(n, R)$ không phải là một chứng minh rằng $G$ có một đầu?
3. Số $n$ nào dùng được trong @def:gend-accessible với đồ thị thang?
:::
