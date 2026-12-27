---
title: "Lát cắt nhỏ nhất trong tất cả"
source: content/C7-combinatorial-optimization/04-flows-cuts/08-fcut-global.md
source_hash: "40c98771"
translator: agent
reviewed_by: ""
---

Cả mạng yếu nhất ở đâu? Bây giờ không có đỉnh phát hay đỉnh thu nào được cho trước.

::: definition def:fcut-global (Lát cắt cực tiểu toàn cục)
Cho $G = (V, E)$ là một đồ thị có $n \ge 2$ đỉnh và các khả năng thông qua hữu hạn $u \ge 0$. Một **lát cắt cực tiểu toàn cục** của $G$ là một tập $U$ có $\emptyset \ne U \ne V$ và có khả năng thông qua $u(\delta(U))$ nhỏ nhất. Khả năng thông qua nhỏ nhất này là $\lambda(G)$.
:::

Vậy $\lambda(G)$ là $\lambda(x, y)$ nhỏ nhất trên mọi cặp, và là nhãn nhỏ nhất của một cây Gomory-Hu. Nếu $G$ không liên thông, thì $\lambda(G) = 0$. Ta cũng có thể cố định một đỉnh $s$ và tính $\lambda(s, v)$ với $n - 1$ đỉnh còn lại, vì $s$ nằm ở một phía nào đó của mỗi lát cắt. Cả hai cách đều cần $n - 1$ luồng. Hai phương pháp của mục này không cần luồng nào. Chúng dùng *phép co*: nhập hai đỉnh thành một, xóa các cạnh giữa chúng, và giữ mọi cạnh khác, kể cả các cạnh song song. Các lát cắt của đồ thị mới là các lát cắt của $G$ không tách hai đỉnh đó.

## Luôn lấy đỉnh nối mạnh nhất

Hãy bắt đầu trên bản đồ với tập $\{A\}$. Hết lần này đến lần khác, thêm vào thị trấn nối với tập bằng các con đường có tổng khả năng thông qua lớn nhất. Từ A, các con đường đi đến B với 2, đến C với 4 và đến H với 3, vậy hãy thêm C. Bây giờ B có $2 + 1 = 3$ và H có 3; hãy lấy B trước. Cuối cùng bạn được thứ tự A, C, B, H, E, D, G, F. Khi thị trấn cuối cùng F được thêm vào, mọi thị trấn khác đã ở trong tập, và khả năng thông qua đến chúng là $1 + 4 = 5$.

Theo bảng trong @sec:fcut-opening, $\lambda(G, F) = 5$. Vậy thị trấn cuối cùng là một lát cắt nhỏ nhất giữa chính nó và thị trấn áp chót. Điều này luôn đúng. Ta gọi một thứ tự $v_1, \dots, v_n$ của các đỉnh là một *thứ tự kề lớn nhất* (order of largest adjacency) nếu với $i \ge 2$, đỉnh $v_i$ có khả năng thông qua $u(A_{i-1}, v)$ lớn nhất trong mọi $v \notin A_{i-1}$. Ở đây $A_i = \{v_1, \dots, v_i\}$, và $u(X, v)$ là khả năng thông qua của mọi cạnh giữa $v$ và tập $X$.

::: lemma lem:fcut-last-two (Hai đỉnh cuối cùng) {lean="none: Mathlib không có lát cắt với khả năng thông qua; được các phép thử Go kiểm tra"}
Trong một thứ tự kề lớn nhất với $n \ge 2$, tập $\{v_n\}$ là một lát cắt nhỏ nhất giữa $v_{n-1}$ và $v_n$.
:::

::: proof
Cho $U$ là một lát cắt bất kỳ giữa $v_{n-1}$ và $v_n$. Ta chứng minh $u(\delta(U)) \ge u(A_{n-1}, v_n)$, khả năng thông qua của $\{v_n\}$. Gọi $v_i$ với $i \ge 2$ là *tới hạn* nếu đúng một trong hai đỉnh $v_{i-1}$ và $v_i$ thuộc $U$. Cho $q_i$ là khả năng thông qua của mọi cạnh trong $\delta(U)$ có cả hai đầu thuộc $A_i$. Ta khẳng định rằng
$$ u(A_{i-1}, v_i) \le q_i \quad \text{với mỗi đỉnh tới hạn } v_i . $$ {#eq:fcut-critical}
Vì $v_n$ là tới hạn và $q_n = u(\delta(U))$, điều này là đủ.

Với đỉnh tới hạn đầu tiên $v_i$, cả $A_{i-1}$ nằm ở phía bên kia. Vậy mọi cạnh giữa $A_{i-1}$ và $v_i$ thuộc $\delta(U)$, và hai vế của @eq:fcut-critical bằng nhau. Bây giờ giả sử khẳng định đúng với đỉnh tới hạn $v_i$, và cho $v_j$ là đỉnh tới hạn tiếp theo. Khi đó
$$ u(A_{j-1}, v_j) = u(A_{i-1}, v_j) + u(A_{j-1} \setminus A_{i-1}, v_j) . $$
Khi $v_i$ được chọn, $v_j$ chưa ở trong tập. Vậy $u(A_{i-1}, v_j) \le u(A_{i-1}, v_i) \le q_i$. Các đỉnh $v_i, \dots, v_{j-1}$ đều nằm ở cùng một phía, còn $v_j$ nằm ở phía kia. Vậy mọi cạnh giữa $A_{j-1} \setminus A_{i-1}$ và $v_j$ thuộc $\delta(U)$. Chúng chưa được tính trong $q_i$, vì $v_j \notin A_i$. Do đó tổng nhiều nhất là $q_j$.
:::

::: theorem thm:fcut-stoer-wagner (Stoer và Wagner) {lean="none: Mathlib không có lát cắt với khả năng thông qua; được các phép thử Go kiểm tra"}
Cho $G$ có $n \ge 2$ đỉnh và các khả năng thông qua hữu hạn $u \ge 0$. Lặp lại $n - 1$ lần: tìm một thứ tự kề lớn nhất, ghi lại lát cắt tách đỉnh cuối cùng $t$ của nó khỏi phần còn lại, và co hai đỉnh cuối cùng $s$ và $t$. Lát cắt rẻ nhất đã được ghi lại là một lát cắt cực tiểu toàn cục của $G$. Tất cả mất $O(n^3)$ bước.
:::

::: proof
Một lát cắt cực tiểu toàn cục hoặc tách $s$ và $t$, hoặc không. Trong trường hợp thứ nhất, lát cắt được ghi lại cũng rẻ bằng nó, theo @lem:fcut-last-two. Trong trường hợp thứ hai, nó là một lát cắt của đồ thị sau khi co. Vậy $\lambda(G)$ là số nhỏ hơn trong hai số: khả năng thông qua được ghi lại, và $\lambda$ của đồ thị sau khi co. Quy nạp theo $n$ cho kết quả: với hai đỉnh chỉ có một lát cắt, và nó được ghi lại. Mỗi lát cắt được ghi lại là một lát cắt của $G$ với cùng khả năng thông qua.

Hãy lưu các khả năng thông qua trong một ma trận, với tổng cho các cạnh song song. Một thứ tự mất $O(n^2)$ bước: sau mỗi đỉnh mới, cộng hàng của nó vào các tổng và tìm tổng lớn nhất. Một phép co cộng hai hàng. Với $n - 1$ thứ tự, tổng cộng là $O(n^3)$.
:::

Trên bản đồ, chương trình bắt đầu mỗi thứ tự ở A. Một đỉnh đại diện cho nhiều thị trấn được viết bằng tên của tất cả các thị trấn đó.

| thứ tự | lát cắt được ghi lại | khả năng thông qua |
| --- | --- | --- |
| A, C, B, H, E, D, G, F | F | 5 |
| A, C, B, H, E, D, FG | F, G | 4 |
| A, C, B, H, E, DFG | D, F, G | 3 |
| A, C, B, H, DEFG | D, E, F, G | 10 |
| A, C, DEFGH, B | B | 13 |
| A, BDEFGH, C | C | 7 |
| A, BCDEFGH | tất cả trừ A | 9 |

Số nhỏ nhất là 3, ứng với nhóm của @fig:fcut-opening. Đây là một thứ tự trong Go.

```go file=examples/C7/flows/global.go region=stoer-wagner
order := []int{alive[0]}
sum := make([]int, n) // sum[v] is the capacity between v and the vertices of the order
inOrder := make([]bool, n)
inOrder[alive[0]] = true
for len(order) < len(alive) {
    last, u := order[len(order)-1], -1
    for _, v := range alive {
        if !inOrder[v] {
            sum[v] += weight[last][v]
            if u < 0 || sum[v] > sum[u] {
                u = v
            }
        }
    }
    order, inOrder[u] = append(order, u), true
}
s, t := order[len(order)-2], order[len(order)-1]
if sum[t] < best { // the cut around t is a smallest cut between s and t
    best, side = sum[t], set(n, part[t]...)
}
```

Với một đống (heap) có thể tăng một giá trị trong thời gian hằng số tính trung bình, tất cả các thứ tự cộng lại mất $O(n(m + n \log n))$ bước [@stoerwagner1997].

## Co ngẫu nhiên

Chọn ngẫu nhiên một cạnh rồi co nó. Lặp lại cho đến khi chỉ còn hai đỉnh. Hai đỉnh này đại diện cho hai nhóm thị trấn. Trả về lát cắt đó. Đây là **thuật toán co ngẫu nhiên**. Một lát cắt nhỏ có ít cạnh, nên các cạnh của nó hiếm khi được chọn. Trên bản đồ, tổng khả năng thông qua là 33. Hãy chọn một con đường với xác suất tỉ lệ với khả năng thông qua của nó. Khi đó bước đầu tiên chỉ phá hỏng lát cắt quanh D, F, G với xác suất $3/33$.

::: algorithm alg:fcut-contraction (Phép co ngẫu nhiên) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị liên thông có $n \ge 2$ đỉnh và các khả năng thông qua hữu hạn $u > 0$.

1. Chừng nào còn hơn hai đỉnh, chọn một cạnh $e$ với xác suất $u(e) / u(E')$, trong đó $E'$ là tập các cạnh còn lại. Co $e$.
2. Trả về tập các đỉnh ban đầu mà một trong hai đỉnh cuối cùng đại diện.
:::

Đồ thị vẫn liên thông, nên luôn có một cạnh để chọn. Sau $n - 2$ phép co, thuật toán dừng. @fig:fcut-contraction cho thấy một lần chạy may mắn.

::: figure fig:fcut-contraction {fig=c7-fcut-contraction width=0.95}
Một lần chạy trên bản đồ tìm được lát cắt tốt nhất. Từ trái sang phải: bản đồ, đồ thị có năm đỉnh sau ba phép co, và hai đỉnh cuối cùng sau sáu phép co. Mỗi con số là tổng các khả năng thông qua giữa hai đỉnh. Các con đường đã được co trước mỗi hình được ghi tên bên dưới hình đó. Lần chạy này không hề chọn một trong ba con đường nét đậm CD, CF và DE.
:::

Cần may mắn đến mức nào?

::: theorem thm:fcut-karger (Karger) {lean="none: chứng minh cần một không gian xác suất cho một lần chạy gồm các phép co ngẫu nhiên; được các phép thử Go kiểm tra với 100000 lần chạy"}
Cho $G$ là một đồ thị liên thông có $n \ge 2$ đỉnh và các khả năng thông qua hữu hạn $u > 0$. Cho $\delta(U)$ là một lát cắt cực tiểu toàn cục cố định. Khi đó @alg:fcut-contraction trả về lát cắt này với xác suất ít nhất là $\frac{2}{n(n-1)}$. Do đó $G$ có nhiều nhất $\frac{n(n-1)}{2}$ lát cắt cực tiểu toàn cục, trong đó $U$ và $V \setminus U$ được tính là một lát cắt.
:::

::: proof
Lần chạy trả về lát cắt đó khi và chỉ khi nó không bao giờ chọn một cạnh của $\delta(U)$. Giả sử điều này đúng cho đến lúc này, và còn lại $i \ge 3$ đỉnh. Mỗi đỉnh trong số đó đại diện cho một tập đỉnh của $G$, không rỗng và không phải là cả $V$. Vậy các cạnh tại mỗi đỉnh có tổng khả năng thông qua ít nhất là $\lambda = \lambda(G)$. Mỗi cạnh có hai đầu, nên mọi cạnh còn lại có tổng khả năng thông qua ít nhất là $i\lambda/2$. Các cạnh của $\delta(U)$ còn lại đủ cả và có tổng là $\lambda$. Vậy cạnh tiếp theo thuộc $\delta(U)$ với xác suất nhiều nhất là $2/i$. Lát cắt sống sót qua mọi bước với xác suất ít nhất là
$$ \prod_{i=3}^{n} \Bigl(1 - \frac{2}{i}\Bigr) = \prod_{i=3}^{n} \frac{i-2}{i} = \frac{1 \cdot 2}{(n-1)n} . $$ {#eq:fcut-survive}
Mỗi lần chạy chỉ trả về một lát cắt. Vậy các biến cố nó trả về lát cắt thứ nhất, thứ hai, và cứ thế trong các lát cắt cực tiểu toàn cục, loại trừ lẫn nhau, và các xác suất của chúng có tổng nhiều nhất là 1. Vậy có nhiều nhất $n(n-1)/2$ lát cắt như thế.
:::

::: example ex:fcut-cycle-cuts (Chu trình có nhiều nhất)
Hãy lấy chu trình có $n \ge 3$ đỉnh với mọi khả năng thông qua bằng 1. Mỗi lát cắt chứa một số chẵn cạnh của chu trình, và ít nhất là hai, nên $\lambda = 2$. Hai cạnh bất kỳ tạo thành một lát cắt: bỏ chúng đi thì chu trình rời ra thành hai đường đi. Vậy có đúng $n(n-1)/2$ lát cắt cực tiểu toàn cục, và cận của @thm:fcut-karger không thể cải thiện. Một lần chạy trả về mỗi lát cắt trong số đó với xác suất ít nhất là $2/(n(n-1))$, và tổng nhiều nhất là 1. Vậy mỗi xác suất đúng bằng $2/(n(n-1))$.
:::

Hãy lặp lại lần chạy với các lựa chọn ngẫu nhiên mới, và giữ lát cắt tốt nhất. Sau $r$ lần chạy, xác suất để tất cả đều bỏ lỡ một lát cắt cực tiểu toàn cục cố định nhiều nhất là
$$ \Bigl(1 - \frac{2}{n(n-1)}\Bigr)^r \le e^{-2r/(n(n-1))} . $$
Vậy $r \ge \frac{n(n-1)}{2} \ln \frac1\eta$ lần chạy làm cho xác suất này nhiều nhất bằng một số $\eta > 0$ cho trước. Trên bản đồ, $n(n-1)/2 = 28$, và 194 lần chạy cho sai sót với xác suất nhiều nhất là $0.001$.

Trong chương trình, mỗi lần chạy mất $O(nm)$ bước, nên tất cả các lần chạy cộng lại chậm hơn thuật toán Stoer-Wagner. Nhưng nguy hiểm nằm ở gần cuối một lần chạy, và Karger và Stein chỉ lặp lại phần cuối. Với xác suất cao, họ tìm được một lát cắt cực tiểu toàn cục trong $O(n^2 \log^3 n)$ bước [@kargerstein1996]. Ta phát biểu điều này mà không chứng minh.

::: pitfall pit:fcut-uniform-edge (Khả năng thông qua phải được tính đến)
Đừng chọn cạnh theo phân bố đều khi các khả năng thông qua khác nhau. Giả sử một thị trấn được nối với phần còn lại bằng 1000 cạnh song song có khả năng thông qua $0.001$, và chín thị trấn kia tạo thành một cây gồm tám cạnh có khả năng thông qua 5. Lát cắt tốt nhất có khả năng thông qua 1. Cách chọn đều phá hỏng nó ngay ở bước đầu tiên với xác suất $1000/1008$.
:::

::: check chk:fcut-global
1. Tìm một thứ tự kề lớn nhất cho bản đồ, bắt đầu ở F. Nó cho lát cắt nào?
2. Trong chứng minh của @thm:fcut-karger, ta cần ở đâu việc $\delta(U)$ là một lát cắt *nhỏ nhất*?
3. Bản đồ chỉ có một lát cắt cực tiểu toàn cục. Cận đòi hỏi bao nhiêu lần chạy, nếu xác suất sai sót được phép là $0.01$?
:::
