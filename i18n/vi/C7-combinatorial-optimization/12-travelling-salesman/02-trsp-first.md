---
title: "Điều không thể làm được, và một tỉ số đầu tiên"
source: content/C7-combinatorial-optimization/12-travelling-salesman/02-trsp-first.md
source_hash: "dd4d029b"
translator: agent
reviewed_by: ""
---

## Bốn thị trấn và một con đường tồi

Bốn thị trấn nằm trên một hàng. Các chi phí là $AB = BC = CD = 1$, $AC = BD = 2$ và $AD = M$ với một số $M$ lớn. Có ba lộ trình. ABCD có chi phí $3 + M$, ACBD có chi phí $5 + M$, và ABDC có chi phí $1 + 2 + 1 + 2 = 6$. Bây giờ hãy xuất phát ở A và luôn đi đến thị trấn mới gần nhất. Bạn đi đến B, đến C và đến D, và khi đó chỉ còn con đường tồi. Kết quả có chi phí $3 + M$ so với 6. Với $M = 6000$, như vậy là đắt gấp khoảng một nghìn lần.

Ở đây các chi phí thật lạ. Từ A đến D có một đường đi qua B và C chỉ tốn 3, vậy tại sao lại có người trả $M$? Nếu các chi phí thỏa mãn [[triangle-inequality|bất đẳng thức tam giác]], điều này không thể xảy ra: $M \le 3$.

## Khi không có bất đẳng thức tam giác

Con đường tồi không chỉ là một ví dụ xấu. Nó loại bỏ mọi thuật toán nhanh muốn bảo đảm một tỉ số.

::: proposition prop:trsp-no-ratio (Không có tỉ số nào cho các chi phí tùy ý) {lean="none: Mathlib không có tính NP-khó của các bài toán cụ thể"}
Cho $\rho$ là một hàm cho một số nguyên $\rho(n) \ge 1$ với mỗi $n$ và tính được trong thời gian đa thức theo $n$, chẳng hạn $\rho(n) = 2^n$. Nếu P $\neq$ NP, thì không có thuật toán đa thức nào trả về, với mỗi đồ thị đầy đủ có $n \ge 3$ đỉnh và các chi phí $c \ge 0$, một lộ trình có chi phí nhiều nhất là $\rho(n) \cdot \operatorname{opt}$.
:::

::: proof
Giả sử có một thuật toán như vậy. Ta dùng nó để quyết định xem một đồ thị $G$ với $n \ge 3$ đỉnh có [[hamiltonian-cycle|chu trình Hamilton]] hay không. Cho mỗi cặp đỉnh một chi phí: 1 nếu cặp này là một cạnh của $G$, và $\rho(n) \, n + 1$ nếu không phải. Số $\rho(n)$ được tính trong thời gian đa thức, nên số chữ số của nó chỉ là đa thức, và thể hiện có kích thước đa thức.

Nếu $G$ có một chu trình Hamilton, thì $\operatorname{opt} = n$, và thuật toán trả về một lộ trình có chi phí nhiều nhất là $\rho(n) \, n$. Lộ trình này không chứa cặp đắt nào, nên mọi cặp của nó là cạnh của $G$. Nếu $G$ không có chu trình Hamilton, mỗi lộ trình chứa một cặp đắt. Vậy ta chạy thuật toán và xem lộ trình của nó. $G$ có một chu trình Hamilton khi và chỉ khi lộ trình này chỉ dùng các cạnh của $G$. Cách làm này quyết định một bài toán NP-đầy đủ (@thm:ckl-hamiltonian, @prop:ckl-undirected) trong thời gian đa thức, và khi đó P $=$ NP.
:::

Chứng minh không nói gì về các chi phí có bất đẳng thức tam giác. Ở đó, hai chi phí 1 và $\rho(n) \, n + 1$ không thể đứng cùng nhau. Vì vậy từ đây ta lấy bất đẳng thức này làm một điều kiện của bài toán.

::: definition def:trsp-metric (Bài toán người du lịch mêtric) {lean="none: Mathlib không có bài toán tối ưu nào trên các lộ trình"}
Một thể hiện của **bài toán người du lịch mêtric** là một tập hữu hạn $V$ với $n \ge 3$ phần tử và một chi phí $c(uv) \ge 0$ cho mỗi cặp phần tử khác nhau, sao cho
$$ c(uw) \le c(uv) + c(vw) \qquad \text{với mọi phần tử khác nhau } u, v, w \in V . $$ {#eq:trsp-triangle}
Một *lộ trình* là một chu trình trong đồ thị đầy đủ trên $V$ chứa mọi đỉnh. Yêu cầu là tìm một lộ trình $C$ có chi phí nhỏ nhất, trong đó chi phí $c(C)$ là tổng chi phí của $n$ cạnh của nó. Chi phí nhỏ nhất này là $\operatorname{opt}$.
:::

Các chi phí không phụ thuộc vào chiều đi, và hai phần tử khác nhau có thể có chi phí 0. Các phần tử là các thị trấn trong những câu chuyện của ta, và là các đỉnh trong các phát biểu. Dạng quyết định vẫn là NP-đầy đủ, vì các chi phí 1 và 2 luôn thỏa mãn @eq:trsp-triangle, và một đồ thị có chu trình Hamilton khi và chỉ khi có một lộ trình chỉ dùng các cặp có chi phí 1.

Một bản đồ thiếu một số con đường không gây khó khăn gì. Nếu đồ thị liên thông, hãy lấy $c(uv)$ là độ dài của một đường đi ngắn nhất từ $u$ đến $v$, tức là [[metric-closure-of-a-graph|bao đóng mêtric]]. Theo @prop:gopt-metric-closure, khi đó một lộ trình tương ứng với một hành trình khép kín trên các con đường với cùng độ dài. Hành trình này có thể qua một thị trấn hai lần, như người lái xe của ta trên đường từ C đến H.

## Các lối tắt

Một *hành trình khép kín* là một danh sách $w_1, w_2, \dots, w_k$ các đỉnh. Nó đi từ mỗi đỉnh đến đỉnh tiếp theo, và từ $w_k$ về $w_1$. Nó có thể ghé một đỉnh nhiều lần, và chi phí của nó là tổng của $k$ bước. Ta đặt $c(vv) = 0$, nên một bước cũng có thể đứng yên tại chỗ. Khi đó @eq:trsp-triangle đúng với mọi $u, v, w$, kể cả khi vài đỉnh trong chúng bằng nhau, vì các chi phí không âm.

::: lemma lem:trsp-shortcut (Lối tắt) {lean="none: bài tập exr:trsp-lean-shortcut chứng minh bất đẳng thức cho danh sách các điểm trong Lean"}
Cho $W$ là một hành trình khép kín, và cho $S$ là một tập khác rỗng các đỉnh mà $W$ ghé qua. Liệt kê các đỉnh của $S$ theo thứ tự của các lần ghé đầu tiên. Hành trình khép kín theo danh sách này có chi phí nhiều nhất là $c(W)$.
:::

::: proof
Ta quy nạp theo số $k$ các đỉnh trong danh sách $W$. Nếu $k = \lvert S \rvert$, thì $W$ ghé mỗi đỉnh của $S$ đúng một lần và không ghé đỉnh nào khác, và $W$ chính là danh sách mà ta muốn. Giả sử $k > \lvert S \rvert$. Khi đó có một phần tử $w_i$ của danh sách nằm ngoài $S$, hoặc là một lần ghé sau của một đỉnh của $S$. Bỏ nó khỏi danh sách. Gọi $u$ là phần tử đứng trước $w_i$ và $v$ là phần tử đứng sau nó, trong đó danh sách được đọc theo vòng tròn. Hai bước từ $u$ đến $w_i$ và từ $w_i$ đến $v$ được thay bằng một bước từ $u$ đến $v$, và $c(uv) \le c(u w_i) + c(w_i v)$. Vậy hành trình mới có chi phí nhiều nhất là $c(W)$. Nó có $k - 1$ phần tử và có cùng thứ tự các lần ghé đầu tiên trong $S$. Theo giả thiết quy nạp, hành trình theo danh sách nói trên có chi phí nhiều nhất bằng chi phí của hành trình mới.
:::

Với $S = V$, kết quả là một lộ trình. Trong chương trình, các lối tắt là một vòng lặp ngắn.

```go file=examples/C7/tour/tour.go region=shortcut
var tour []int
for _, v := range walk {
    if !slices.Contains(tour, v) {
        tour = append(tour, v)
    }
}
return tour
```

## Một cây được nhân đôi

Một lộ trình bỏ đi một cạnh của nó là một cây khung. Vậy một cây khung rẻ nhất có chi phí nhiều nhất bằng chi phí của một lộ trình, và ta tìm được nó rất nhanh. Làm sao để có một lộ trình từ một cây? Hãy đi vòng quanh cây. Nếu bạn dùng mỗi cạnh một lần theo mỗi chiều, bạn ghé mọi đỉnh và trở về.

::: theorem thm:trsp-double-tree (Cây được nhân đôi) {lean="none: Mathlib không có cây khung nhỏ nhất với chi phí"}
Cho $T$ là một cây khung rẻ nhất của một thể hiện của bài toán người du lịch mêtric. Lấy mỗi cạnh của $T$ hai lần, đi theo một chu trình Euler của đa đồ thị này, và dùng các lối tắt. Kết quả là một lộ trình có chi phí nhiều nhất là
$$ 2 c(T) \le \Bigl( 2 - \frac 2n \Bigr) \operatorname{opt} . $$
Phương pháp này cần $O(n^2)$ bước.
:::

::: proof
Đa đồ thị có mỗi cạnh của $T$ hai lần là liên thông, và mỗi đỉnh có bậc gấp đôi bậc của nó trong $T$, một số chẵn. Vậy nó có một [[eulerian-circuit|chu trình Euler]] theo @thm:euler-trail. Chu trình Euler này là một hành trình khép kín $W$ qua mọi đỉnh, và $c(W) = 2 c(T)$. Theo @lem:trsp-shortcut, các lối tắt cho một lộ trình có chi phí nhiều nhất là $2 c(T)$.

Cho $C$ là một lộ trình có chi phí $\operatorname{opt}$. Cạnh đắt nhất của $C$ có chi phí ít nhất bằng trung bình $\operatorname{opt} / n$. Khi bỏ cạnh này, $C$ là một đường đi qua mọi đỉnh, tức là một cây khung. Vậy $c(T) \le (1 - \frac1n) \operatorname{opt}$.

Thuật toán Prim (@alg:prim) tìm $T$ với $O(n^2)$ bước cho một đồ thị đầy đủ có $n$ đỉnh. Đa đồ thị có $2n - 2$ cạnh, và chu trình Euler cùng các lối tắt cần $O(n)$ bước, nếu ta đánh dấu các đỉnh đã ghé.
:::

::: example ex:trsp-double-map (Tám thị trấn)
Một cây khung rẻ nhất của bản đồ có các con đường BE, BH, DE, DG, AB, BC và CF, với độ dài 31. Hành trình vòng quanh cây từ A là
$$ A, B, E, D, G, D, E, B, H, B, C, F, C, B, A \qquad \text{với } 62 \text{ km}. $$
Các lần ghé đầu tiên có thứ tự A, B, E, D, G, H, C, F. Lộ trình này dài $5 + 4 + 4 + 4 + 12 + 9 + 5 + 11 = 54$ km. @fig:trsp-double-tree cho thấy ba bước. Cận của định lý là $(2 - \frac14) \cdot 38 = 66.5$.
:::

::: figure fig:trsp-double-tree {fig=c7-trsp-double-tree width=0.98}
Tám thị trấn. (a) Một cây khung rẻ nhất dài 31 km. (b) Hành trình khép kín đi dọc theo cây, dùng mỗi con đường hai lần và dài 62 km. Các số cho thứ tự các bước của nó. (c) Lộ trình A, B, E, D, G, H, C, F dài 54 km. Các đoạn nét đứt là các cặp thay cho hai hay nhiều bước của hành trình.
:::

Với phương pháp này, số 2 là tốt nhất. Trong @exr:trsp-double-tight, một hình sao có vành làm cho lộ trình dài gần gấp đôi lộ trình tốt nhất.

## Hai quy tắc đơn giản

Người lái xe của ta dùng quy tắc *láng giềng gần nhất*. Trên bản đồ, kết quả phụ thuộc vào điểm xuất phát.

| Xuất phát | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Độ dài của lộ trình | 42 | 38 | 48 | 38 | 48 | 50 | 38 | 38 |

Bốn điểm xuất phát tìm được một lộ trình ngắn nhất. Nhưng quy tắc này không cho một tỉ số không đổi. Trong trường hợp xấu nhất, lộ trình của nó dài gấp nhiều lần lộ trình tốt nhất, và số lần này lớn dần như $\log n$, và không bao giờ hơn thế [@rosenkrantzstearnslewis1977]. Nguyên nhân là các bước cuối. Quy tắc này bỏ lại một số thị trấn phía sau, và cuối cùng nó phải đi gom chúng.

Quy tắc *chèn gần nhất* bắt đầu với một thị trấn. Nó luôn lấy một thị trấn gần các thị trấn của chuyến đi vòng hiện có nhất, và chèn vào chỗ làm độ dài tăng ít nhất. Từ A, nó lấy B, E, D, G, H, C và F, và chuyến đi vòng dài dần lên: 10, 18, 24, 32, 34, 40, 42. Quy tắc này có tỉ số 2, vì lộ trình của nó có chi phí nhiều nhất bằng hai lần một cây khung rẻ nhất (@exr:trsp-insertion).

::: check chk:trsp-first
1. Trong ví dụ với bốn thị trấn, cho $M = 3$. Bây giờ những lộ trình nào là tốt nhất?
2. Vì sao chứng minh của @prop:trsp-no-ratio cần số chữ số của $\rho(n)$ chỉ là đa thức?
3. Một hành trình khép kín ghé các thị trấn theo thứ tự A, B, C, B, D, A, E. Các lối tắt cho lộ trình nào? Những bước nào được thay?
4. Một cây khung rẻ nhất của một bản đồ có mười thị trấn dài 90 km. Hãy cho một cận dưới và một cận trên cho lộ trình ngắn nhất.
:::
