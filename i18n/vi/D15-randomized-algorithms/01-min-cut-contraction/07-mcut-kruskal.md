---
title: "Phép co cạnh xem như một cây khung"
source: content/D15-randomized-algorithms/01-min-cut-contraction/07-mcut-kruskal.md
source_hash: "59343337"
translator: agent
reviewed_by: ""
---

Mỗi vòng của @alg:mcut-contract gộp hai nhóm đỉnh. Các nhóm sau $j$ vòng là các tập đỉnh của các cây của một rừng: mỗi vòng nối hai nhóm bằng một cạnh của $G$, nên mỗi nhóm được nối liền bởi các cạnh đã được chọn bên trong nó. Thuật toán Kruskal (@alg:kruskal) dựng một rừng theo cùng một cách. Nó xét các cạnh từng cạnh một, và nó lấy một cạnh khi hai đầu của cạnh đó ở hai cây khác nhau. Vì vậy ta có thể để thuật toán Kruskal chạy phép co cạnh thay cho ta.

::: proposition prop:mcut-kruskal (Thuật toán Kruskal trên một thứ tự ngẫu nhiên) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $G$ là một đa đồ thị liên thông có $n \ge 2$ đỉnh và $m$ cạnh. Xếp các cạnh theo một thứ tự ngẫu nhiên đều, tức là một trong $m!$ thứ tự, mỗi thứ tự với xác suất $1/m!$. Chạy thuật toán Kruskal trên thứ tự này, và dừng khi còn hai cây. Khi đó lát cắt giữa hai cây có cùng phân phối với lát cắt mà @alg:mcut-contract trả về trên $G$.
:::

::: proof
Gọi các tập đỉnh của các cây là các nhóm, và gọi $P_j$ là phân hoạch thành các nhóm sau khi thuật toán Kruskal đã lấy $j$ cạnh. Gọi $G_j$ là đa đồ thị có các đỉnh là các nhóm của $P_j$ và có các cạnh là các cạnh của $G$ có hai đầu ở hai nhóm khác nhau. Đây là đa đồ thị mà $j$ phép co cạnh cho trong @alg:mcut-contract, nếu chúng gộp cùng các nhóm theo cùng cách. Ta chỉ ra rằng, khi biết $P_0, \dots, P_j$, cạnh tiếp theo mà thuật toán Kruskal lấy là một cạnh được chọn đều của $G_j$.

Cho $j \le n - 3$, và cố định các cạnh đầu tiên của thứ tự, đến hết cạnh thứ $j$ mà thuật toán Kruskal lấy. Khi biết phần đầu này, mọi thứ tự của các cạnh khác có khả năng như nhau, vì mỗi thứ tự trong $m!$ thứ tự của tất cả các cạnh có cùng xác suất. Mỗi cạnh của $G_j$ nằm trong số các cạnh khác đó. Thật vậy, một cạnh mà thuật toán Kruskal đã xét thì hoặc đã được lấy, hoặc đã bị bỏ vì hai đầu của nó ở trong một cây. Trong cả hai trường hợp, bây giờ hai đầu của nó ở trong một nhóm, và nó không phải là một cạnh của $G_j$. Thuật toán Kruskal xét các cạnh khác theo thứ tự của chúng, bỏ mỗi cạnh có hai đầu trong một nhóm, và lấy cạnh đầu tiên của $G_j$ xuất hiện. Trong một thứ tự ngẫu nhiên đều của một tập, phần tử đầu tiên của một tập con cố định có phân phối đều trên tập con đó. Vậy, khi biết phần đầu, cạnh được lấy tiếp theo là mỗi cạnh của $G_j$ với xác suất $1/|E(G_j)|$.

Phân phối này chỉ phụ thuộc vào phần đầu qua $P_j$. Vậy, khi biết $P_0, \dots, P_j$, cạnh được lấy tiếp theo là một cạnh được chọn đều của $G_j$, và $P_{j+1}$ gộp hai đầu của nó. Vòng $j + 1$ của @alg:mcut-contract làm đúng như vậy: nó chọn đều một cạnh của $G_j$, đa đồ thị sau $j$ vòng, và gộp hai đầu của cạnh đó. Do đó các dãy $P_0, P_1, \dots, P_{n-2}$ của hai quá trình có cùng phân phối, bằng quy nạp theo $j$. Cả hai dừng sau $n - 2$ lần gộp với hai nhóm, và cả hai trả về lát cắt giữa hai nhóm đó.
:::

Chương trình chỉ cần một cấu trúc union-find cho các cây. Vòng lặp dưới đây dừng ngay khi còn hai cây, nên các cạnh sau thời điểm đó thậm chí không được đọc.

```go file=examples/D15/mincut/mincut.go region=kruskal
func KruskalCut(g Graph, order []int) []bool {
    parent, size := make([]int, g.N), make([]int, g.N)
    for v := range parent {
        parent[v], size[v] = v, 1
    }
    find := func(v int) int {
        for parent[v] != v {
            parent[v] = parent[parent[v]] // path halving
            v = parent[v]
        }
        return v
    }
    trees := g.N
    for _, i := range order {
        if trees == 2 {
            break
        }
        a, b := find(g.Edges[i].U), find(g.Edges[i].V)
        if a == b {
            continue // the edge is a loop of the contracted multigraph
        }
        if size[a] < size[b] {
            a, b = b, a
        }
        parent[b], size[a] = a, size[a]+size[b] // union by size
        trees--
    }
    side := make([]bool, g.N)
    for v := range side {
        side[v] = find(v) == find(0)
    }
    return side
}
```

Các phép thử của chương trình kiểm tra chính xác @prop:mcut-kruskal trên bốn đa đồ thị nhỏ: chúng chạy mã trên cả $m!$ thứ tự và so sánh các số đếm với phân phối của @alg:mcut-contract, được tính bằng phân số. @fig:mcut-kruskal cho thấy một lần chạy trên một đồ thị có 7 đỉnh và 11 cạnh.

::: figure fig:mcut-kruskal {fig=d15-mcut-kruskal width=0.8}
Một lần chạy của thuật toán Kruskal trên một thứ tự ngẫu nhiên của 11 cạnh của một đồ thị, được dừng khi còn hai cây. Các số trên các cạnh là vị trí của chúng trong thứ tự. Các cạnh ở các vị trí 1 và 4, bên trái, và 2, 3 và 7, bên phải, được lấy và tạo thành hai cây. Các cạnh ở các vị trí 5 và 6 bị bỏ, vì hai đầu của chúng đã ở trong một cây. Lần chạy dừng sau vị trí 7. Các cạnh ở các vị trí 10 và 11 nối hai cây và tạo thành lát cắt, một lát cắt nhỏ nhất có kích thước 2. Các cạnh ở các vị trí 8 và 9 không bao giờ được xét.
:::

## Thời gian của một lần chạy

Một thứ tự ngẫu nhiên đều của $m$ cạnh tốn $O(m)$ bước bằng phép xáo trộn đổi chỗ mỗi vị trí với một vị trí đều nằm trước nó hoặc trùng với nó. Vòng lặp thực hiện nhiều nhất $2m + 2n$ phép find, hai phép cho mỗi cạnh mà nó xét và phần còn lại để đọc ra hai phía, và $n - 2$ phép union. Với hợp theo hạng và nén đường đi, tất cả các phép này mất $O(m \, \alpha(n))$ bước theo @thm:dsu-alpha, trong đó $\alpha(n)$ là hàm Ackermann ngược của D12, Chương 5. Mã ở đây dùng hợp theo kích thước và chia đôi đường đi, vì chúng viết ngắn hơn; D12, Chương 5 cho biết rằng Tarjan và van Leeuwen đã chứng minh cùng cận đó cho chúng. Vậy một lần chạy của thuật toán co cạnh mất $O(m \, \alpha(n))$ bước, so với $O(n^2)$ cho bảng của @exr:mcut-matrix. Nếu thứ tự đến từ việc sắp xếp các trọng số ngẫu nhiên, như dưới đây, thì việc sắp xếp tốn $O(m \log m)$ bước.

Lát cắt cuối cùng không phải là lát cắt duy nhất mà lần chạy cho. Nếu thuật toán Kruskal dừng khi còn $t$ cây, cùng chứng minh đó chỉ ra rằng $t$ cây có phân phối của các nhóm của @alg:mcut-contract được dừng khi còn $t$ nhóm. Vậy một lần chạy của thuật toán Kruskal có thể thực hiện dòng 5 của @alg:mcut-karger-stein.

## Trọng số ngẫu nhiên và cây khung nhỏ nhất

Cho mỗi cạnh của $G$ một trọng số, được rút đều từ khoảng $[0, 1]$, độc lập với mọi cạnh khác. Với xác suất 1, $m$ trọng số phân biệt, và khi đó thứ tự theo trọng số tăng dần là đều, vì do tính đối xứng cả $m!$ thứ tự có cùng xác suất. Thuật toán Kruskal chạy được ngay trên một đa đồ thị. Trong mỗi tập các cạnh song song, nó lấy nhiều nhất cạnh nhẹ nhất, và không cây khung nào có trọng số nhỏ nhất chứa một cạnh nặng hơn trong tập đó. Vì vậy ta có thể chỉ giữ cạnh nhẹ nhất của mỗi tập, và áp dụng được hai kết quả sau đây, vốn được phát biểu cho các đồ thị. Theo @prop:grd-mst-unique, các trọng số phân biệt cho đúng một cây khung nhỏ nhất $T$, và thuật toán Kruskal trên thứ tự theo trọng số dựng $T$ (@thm:kruskal-correct).

Thuật toán Kruskal lấy các cạnh của $T$ theo thứ tự trọng số của chúng. Lần chạy của @prop:mcut-kruskal dừng trước cạnh cuối cùng của $T$, tức là cạnh nặng nhất $f$ của $T$. Vậy hai cây là hai phần của $T$ khi bỏ $f$, và lát cắt của thuật toán co cạnh là lát cắt giữa chúng. Nói bằng lời: rút các trọng số ngẫu nhiên, tìm cây khung nhỏ nhất, và bỏ cạnh nặng nhất của nó. Cũng theo cách đó, việc co xuống $t$ nhóm bỏ $t - 1$ cạnh nặng nhất của $T$.

Cách nhìn này cho một dạng khác của biến cố trong @thm:mcut-karger. Mỗi cây khung có ít nhất một cạnh trong một lát cắt $C$, vì nó nối hai phía. Lần chạy trả về $C$ khi và chỉ khi $T$ chỉ có một cạnh trong $C$ và cạnh này là cạnh nặng nhất của $T$. @exr:mcut-kruskal-ties xét các trọng số có thể bằng nhau.

::: example ex:mcut-kruskal-bridge (Cầu, tính bằng các cây khung)
Lấy đồ thị của @ex:mcut-bridge: hai bản sao $A$ và $B$ của $K_4$, và cầu $b$ giữa chúng. Cho 13 cạnh các trọng số độc lập, đều trên $[0, 1]$. Mỗi cây khung chứa $b$, nên lần chạy trả về cầu khi và chỉ khi $b$ là cạnh nặng nhất của $T$. Các cạnh khác của $T$ tạo thành một cây khung nhỏ nhất $T_A$ của $A$ và một cây khung nhỏ nhất $T_B$ của $B$. Thật vậy, thuật toán Kruskal xử lý các cạnh của mỗi bản sao đúng như nó xử lý chúng khi chỉ có riêng bản sao đó.

Cho $0 \le u \le 1$. Mọi cạnh của $T_A$ có trọng số nhỏ hơn $u$ khi và chỉ khi các cạnh của $A$ có trọng số nhỏ hơn $u$ nối liền bốn đỉnh của $A$. Nếu chúng nối liền các đỉnh này, thuật toán Kruskal có một cây khung của $A$ trước khi nó xét một cạnh của $A$ có trọng số từ $u$ trở lên. Ngược lại, nếu mọi cạnh của $T_A$ có trọng số nhỏ hơn $u$, thì các cạnh này nối liền $A$.

Mỗi cạnh của $A$ có trọng số nhỏ hơn $u$ với xác suất $u$, độc lập với các cạnh khác. Một đồ thị con bao trùm liên thông của $K_4$ có 3, 4, 5 hoặc 6 cạnh. Có 16 đồ thị con như vậy với 3 cạnh, tức là các cây khung: 12 đường đi và 4 hình sao. Mỗi tập gồm từ 4 cạnh trở lên trong 6 cạnh đều liên thông, vì 3 đỉnh có nhiều nhất 3 cạnh giữa chúng. Vậy các cạnh có trọng số dưới $u$ nối liền $A$ với xác suất
$$ R(u) = 16u^3(1-u)^3 + 15u^4(1-u)^2 + 6u^5(1-u) + u^6 = 16u^3 - 33u^4 + 24u^5 - 6u^6 . $$
Khi biết trọng số $u$ của $b$, các biến cố của $A$ và của $B$ độc lập, và mỗi biến cố có xác suất $R(u)$. Các trọng số bằng nhau có xác suất 0. Vậy lần chạy trả về cầu với xác suất $\int_0^1 R(u)^2 \, du$. Ở đây
$$ R(u)^2 = 256u^6 - 1056u^7 + 1857u^8 - 1776u^9 + 972u^{10} - 288u^{11} + 36u^{12} , $$
và lấy tích phân từng số hạng
$$ \int_0^1 R(u)^2 \, du = \frac{256}{7} - 132 + \frac{619}{3} - \frac{888}{5} + \frac{972}{11} - 24 + \frac{36}{13} = \frac{6571}{15015} . $$
Đây là giá trị của @ex:mcut-bridge, vốn đến từ một bảng trên các đa đồ thị đã co. Hai phép tính không có bước nào chung.
:::

::: check chk:mcut-kruskal

1. Trong @fig:mcut-kruskal, lấy các vị trí này làm trọng số. Hai cây thiếu cạnh nào của cây khung nhỏ nhất?
2. Trên chu trình $C_n$, hãy chỉ ra rằng thuật toán Kruskal trên một thứ tự đều lấy $n - 2$ cạnh đầu tiên của thứ tự. Nó trả về lát cắt nào, và nó trả về một lát cắt nhỏ nhất cố định với xác suất bao nhiêu?
3. Thuật toán Kruskal được dừng khi còn $t$ cây. Khi đó nó chạy thuật toán nào của chương này?
:::
