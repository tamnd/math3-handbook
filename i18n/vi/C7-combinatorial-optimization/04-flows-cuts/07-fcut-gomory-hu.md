---
title: "Mọi lát cắt nhỏ nhất trong một cây"
source: content/C7-combinatorial-optimization/04-flows-cuts/07-fcut-gomory-hu.md
source_hash: "27561c43"
translator: agent
reviewed_by: ""
---

Trong @sec:fcut-opening, một cây có bảy cạnh cho ta biết cả 28 số. Nhưng ta đã làm ra nó từ chính 28 số ấy. Bây giờ ta dựng nó bằng bảy lần tính luồng. Ta cũng đòi hỏi nhiều hơn các con số: mỗi cạnh của cây phải chỉ ra một lát cắt.

Trong mục này và mục sau, $G = (V, E)$ là một đồ thị vô hướng có $n \ge 2$ đỉnh và các khả năng thông qua $u(e) \ge 0$. Đồ thị có thể có cạnh song song, và $G$ không nhất thiết liên thông. Với $U \subseteq V$, cho $\delta(U)$ là tập các cạnh có đúng một đầu trong $U$. Vậy $\delta(U) = \delta(V \setminus U)$. Một *lát cắt giữa* $x$ và $y$ là một tập $U$ chứa đúng một trong hai đỉnh đó, và $\lambda(x, y)$ là khả năng thông qua $u(\delta(U))$ nhỏ nhất của một tập như thế.

## Hai lát cắt chồng chéo nhau

Hãy lấy hai nhóm thị trấn trên bản đồ, $U = \{B, E, H\}$ và $W = \{A, B\}$. Khả năng thông qua của chúng là 7 và 18, có tổng 25. Hai nhóm chồng chéo nhau: B thuộc cả hai, và mỗi nhóm có một thị trấn mà nhóm kia không có. Hãy thay chúng bằng $U \cap W = \{B\}$ và $U \cup W = \{A, B, E, H\}$. Các khả năng thông qua là 13 và 6, và tổng giảm xuống 19. Hoặc thay chúng bằng $U \setminus W = \{E, H\}$ và $W \setminus U = \{A\}$. Các khả năng thông qua là 14 và 9, có tổng 23. Tổng không bao giờ có thể tăng.

::: lemma lem:fcut-cut-submodular (Hai bất đẳng thức cho các lát cắt) {lean="none: bài tập exr:fcut-lean-cut chứng minh bất đẳng thức thứ nhất cho một đồ thị hữu hạn có trọng số"}
Với mọi tập $U, W \subseteq V$,
$$ u(\delta(U \cap W)) + u(\delta(U \cup W)) \le u(\delta(U)) + u(\delta(W)) , $$ {#eq:fcut-submodular}
$$ u(\delta(U \setminus W)) + u(\delta(W \setminus U)) \le u(\delta(U)) + u(\delta(W)) . $$ {#eq:fcut-posimodular}
:::

::: proof
Hai tập chia $V$ thành bốn phần $U \cap W$, $U \setminus W$, $W \setminus U$ và phần còn lại $R$. Hãy xét một cạnh $e$ và hai phần chứa hai đầu của nó. Nếu cả hai đầu nằm trong cùng một phần, thì $e$ không thuộc lát cắt nào. Với các cạnh khác, hãy đếm số lần $e$ xuất hiện ở mỗi vế của @eq:fcut-submodular.

| hai đầu của $e$ | vế phải | vế trái |
| --- | --- | --- |
| $U \cap W$ và $R$ | 2 | 2 |
| $U \setminus W$ và $W \setminus U$ | 2 | 0 |
| hai phần khác bất kỳ | 1 | 1 |

Chẳng hạn, một cạnh giữa $U \cap W$ và $U \setminus W$ thuộc $\delta(W)$ và thuộc $\delta(U \cap W)$, và không thuộc lát cắt nào khác trong bốn lát cắt. Vì $u(e) \ge 0$, ta có bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, hãy dùng $\delta(W) = \delta(V \setminus W)$, và áp dụng @eq:fcut-submodular cho $U$ và $V \setminus W$. Giao của chúng là $U \setminus W$. Hợp của chúng là phần bù của $W \setminus U$, và phần bù này có cùng lát cắt với $W \setminus U$.
:::

@fig:fcut-uncross cho thấy ví dụ này. Bất đẳng thức thứ nhất cũng đúng cho các cung đi vào một tập, như trong @eq:spst-submodular, và cho các cung đi ra khỏi tập đó. Bất đẳng thức thứ hai không còn đúng cho các cung. Cho cung duy nhất đi từ $z$ đến $v$, và cho $U = \{v, z\}$ và $W = \{z\}$. Không cung nào đi vào $U$ hay $W$, nhưng có một cung đi vào $U \setminus W = \{v\}$.

::: figure fig:fcut-uncross {fig=c7-fcut-uncross width=0.95}
Bên trái: hai nhóm thị trấn chồng chéo nhau, $U = \{B, E, H\}$ với đường viền nét liền và khả năng thông qua 7, và $W = \{A, B\}$ với đường viền nét đứt và khả năng thông qua 18. Ở giữa: giao $\{B\}$ với 13 và hợp $\{A, B, E, H\}$ với 6. Con đường AH, vẽ đậm, thuộc cả hai lát cắt ở hình bên trái và không thuộc lát cắt nào ở đây. Bên phải: các hiệu $\{E, H\}$ với 14 và $\{A\}$ với 9. Ở đây con đường BC, vẽ đậm, đã biến khỏi cả hai lát cắt.
:::

Bổ đề tiếp theo nói các lát cắt nhỏ nhất dùng điều này như thế nào. Bên trong một lát cắt nhỏ nhất luôn có chỗ cho các lát cắt nhỏ nhất khác.

::: lemma lem:fcut-uncross (Các lát cắt nhỏ nhất không chồng chéo nhau) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Cho $U$ là một lát cắt nhỏ nhất giữa hai đỉnh $p$ và $q$, và cho $x, y \in U$ với $x \ne y$. Cho $W$ là một lát cắt nhỏ nhất giữa $x$ và $y$, và nếu cần, hãy thay $W$ bằng phần bù của nó, để $W$ không chứa đỉnh nằm ngoài $U$ trong hai đỉnh $p$ và $q$. Khi đó $U \cap W$ cũng là một lát cắt nhỏ nhất giữa $x$ và $y$.
:::

::: proof
Cho $p \in U$ và $q \notin U$, nên $q \notin W$. Khi đó $U \cup W$ chứa $p$ và không chứa $q$. Đó là một lát cắt giữa $p$ và $q$, nên $u(\delta(U \cup W)) \ge u(\delta(U))$. Theo @eq:fcut-submodular, $u(\delta(U \cap W)) \le u(\delta(W))$. Và $U \cap W$ chứa đúng một trong hai đỉnh $x$ và $y$, vì $W$ cũng vậy và cả hai đỉnh đều thuộc $U$.
:::

## Cây

::: definition def:fcut-gomory-hu-tree (Cây Gomory-Hu)
Một **cây Gomory-Hu** của $G$ là một cây $T$ với tập đỉnh $V$ và có tính chất sau. Với mỗi cạnh $xy$ của $T$, hai phần của $T$ sau khi bỏ $xy$ là hai phía của một lát cắt nhỏ nhất giữa $x$ và $y$ trong $G$. *Nhãn* của $xy$ là khả năng thông qua $\lambda(x, y)$ của lát cắt này.
:::

Cho $x$ và $y$ là hai đỉnh bất kỳ. *Khi đó $\lambda(x, y)$ là nhãn nhỏ nhất trên đường đi từ $x$ đến $y$ trong $T$, và cạnh có nhãn này chỉ ra một lát cắt nhỏ nhất giữa $x$ và $y$*. Theo @eq:fcut-ultra, $\lambda(x, y)$ ít nhất bằng nhãn nhỏ nhất trên đường đi. Mỗi cạnh của đường đi tách $x$ khỏi $y$ trong $T$, nên lát cắt của nó tách hai đỉnh đó trong $G$, và $\lambda(x, y)$ nhiều nhất bằng nhãn của nó.

Trên bản đồ, cây này là cây của @sec:fcut-opening. @fig:fcut-tree vẽ nó.

::: figure fig:fcut-tree {fig=c7-fcut-tree width=0.85}
Cây Gomory-Hu của bản đồ. Các thị trấn ở đúng chỗ của chúng, và các đường nét đậm là các cạnh của cây với nhãn của chúng. Các đường mảnh màu xám là những con đường khác. Trên bản đồ này, mỗi cạnh của cây là một con đường, nhưng điều đó không bắt buộc. Các đường cong nét đứt là lát cắt của các cạnh CD với 3, AC với 6 và AB với 7.
:::

::: pitfall pit:fcut-only-values (Số đúng, lát cắt sai)
Một cây có thể có các nhãn nhỏ nhất đúng trên mọi đường đi mà vẫn chỉ ra những lát cắt sai. Hãy lấy chu trình 1, 2, 3, 4 với bốn cạnh có khả năng thông qua 1. Mọi $\lambda(x, y)$ đều là 2, nên đường đi 1, 3, 2, 4 với ba nhãn 2 cho đúng mọi số. Nhưng khi bỏ cạnh giữa, nó có hai phần $\{1, 3\}$ và $\{2, 4\}$, và lát cắt này có khả năng thông qua 4. Nó không phải là cây Gomory-Hu. Đường đi 1, 2, 3, 4 thì phải.
:::

## Bảy luồng

Hãy bắt đầu với một túi chứa mọi đỉnh, và chia một túi làm hai bằng một lát cắt nhỏ nhất, hết lần này đến lần khác. Các túi là các đỉnh của một cây, và cuối cùng mỗi túi có một đỉnh.

::: algorithm alg:fcut-gomory-hu (Cây các lát cắt) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị $G$ có $n \ge 2$ đỉnh và các khả năng thông qua hữu hạn $u \ge 0$.

1. Bắt đầu với một cây có một nút, là túi $V$.
2. Chừng nào còn một túi $X$ có ít nhất hai đỉnh:
   1. Chọn $p \ne q$ trong $X$. Khi bỏ nút $X$, cây rời ra thành các nhánh. Với mỗi nhánh, co hợp của các túi của nó thành một đỉnh. Các đỉnh của $X$ giữ nguyên.
   2. Tìm một lát cắt nhỏ nhất giữa $p$ và $q$ trong đồ thị nhỏ hơn này, với hai phía $W \ni p$ và $W' \ni q$.
   3. Thay $X$ bằng hai nút $X \cap W$ và $X \cap W'$, và nối chúng bằng một cạnh có nhãn là khả năng thông qua của lát cắt. Nối mỗi nhánh với nút nằm cùng phía với nó trong hai nút này.
3. Trả về cây.
:::

::: theorem thm:fcut-gomory-hu (Gomory và Hu) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Mỗi đồ thị $G$ có $n \ge 2$ đỉnh và các khả năng thông qua hữu hạn $u \ge 0$ đều có một cây Gomory-Hu. @alg:fcut-gomory-hu tìm được một cây như vậy bằng $n - 1$ lần tính luồng lớn nhất.
:::

::: proof
Mỗi bước tạo thêm một túi và cần một luồng. Vậy có $n - 1$ bước, và kết quả là một cây trên $V$. Ta chứng minh rằng điều sau luôn đúng.

*Bất biến*. Với mỗi cạnh của cây các túi, giữa hai túi $X$ và $Y$, có các đỉnh $x \in X$ và $y \in Y$ có tính chất sau. Hai phía của cạnh tạo thành một lát cắt nhỏ nhất giữa $x$ và $y$ trong $G$, và khả năng thông qua của lát cắt này là nhãn của cạnh.

Lúc kết thúc, mỗi túi là một đỉnh, và bất biến chính là @def:fcut-gomory-hu-tree. Lúc bắt đầu, chưa có cạnh nào. Hãy xét một bước.

*Lát cắt trong đồ thị nhỏ hơn là một lát cắt nhỏ nhất trong $G$.* Các lát cắt của đồ thị nhỏ hơn là các lát cắt của $G$ không chia cắt nhánh nào. Vậy ta cần một lát cắt nhỏ nhất giữa $p$ và $q$ trong $G$ không chia cắt nhánh nào. Hãy lấy một lát cắt nhỏ nhất $W$ chia cắt ít nhánh nhất có thể, và giả sử nó chia cắt nhánh $B$. Theo bất biến, $B$ là một phía của một lát cắt nhỏ nhất giữa một $y \in B$ và một $x \in X$ nào đó. Khi đó $U = V \setminus B$ cũng là một lát cắt như thế, và $p, q \in U$. Ta có thể giả sử $y \notin W$, vì nếu không ta lấy phần bù. Theo @lem:fcut-uncross, $W \setminus B$ là một lát cắt nhỏ nhất giữa $p$ và $q$. Nó không chia cắt $B$, và nó không chia cắt nhánh nào khác mà $W$ không chia cắt, vì các nhánh rời nhau. Điều này mâu thuẫn với cách chọn $W$.

*Bất biến vẫn đúng sau bước này.* Với cạnh mới, lấy $p$ và $q$. Một cạnh không chạm vào $X$ giữ nguyên các túi và các phía của nó. Bây giờ hãy xét một cạnh giữa $X$ và một túi $Y$ trong nhánh $B$. Hai phía $B$ và $V \setminus B$ của nó không thay đổi. Cho $x \in X$ và $y \in Y$ là các đỉnh của cạnh này, và cho $B \subseteq W$, nên bây giờ cạnh kết thúc ở $X \cap W$. Trường hợp kia cũng như vậy, với $q$ thay cho $p$. Nếu $x \in W$, không có gì thay đổi. Nếu $x \notin W$, ta khẳng định rằng $p$ có thể thay $x$. Tập $B$ là một lát cắt giữa $p$ và $y$, nên $\lambda(p, y) \le u(\delta(B)) = \lambda(x, y)$. Với chiều còn lại, dùng @lem:fcut-uncross cho lát cắt nhỏ nhất $W$ giữa $p$ và $q$. Bổ đề cho một lát cắt nhỏ nhất $Z \subseteq W$ giữa $p$ và $y$. Cả $q$ lẫn $x$ đều không thuộc $Z$.

- Nếu $p \in Z$, thì $Z$ là một lát cắt giữa $p$ và $q$. Vậy $u(\delta(Z)) \ge \lambda(p, q) = u(\delta(W)) \ge \lambda(x, y)$, vì $W$ chứa $y$ và không chứa $x$.
- Nếu $y \in Z$, thì $Z$ là một lát cắt giữa $y$ và $x$. Vậy $u(\delta(Z)) \ge \lambda(x, y)$.

Trong cả hai trường hợp, $\lambda(p, y) \ge \lambda(x, y)$. Vậy $B$ là một lát cắt nhỏ nhất giữa $p$ và $y$, với cùng nhãn.
:::

::: example ex:fcut-seven-steps (Cây của bản đồ)
Chương trình lấy $q$ là thị trấn đầu tiên theo thứ tự bảng chữ cái mà không phải là thị trấn đầu tiên trong túi của nó, và lấy $p$ là thị trấn đầu tiên của túi này.

| bước | $p$, $q$ | túi | các phần | nhãn |
| --- | --- | --- | --- | --- |
| 1 | A, B | mọi thị trấn | A, C, D, F, G và B, E, H | 7 |
| 2 | A, C | A, C, D, F, G | A và C, D, F, G | 6 |
| 3 | C, D | C, D, F, G | C và D, F, G | 3 |
| 4 | B, E | B, E, H | B, H và E | 9 |
| 5 | D, F | D, F, G | D và F, G | 4 |
| 6 | F, G | F, G | F và G | 5 |
| 7 | B, H | B, H | B và H | 11 |

Sau bước 5, các túi D và F, G được nối bằng nhãn 4, ứng với hai thị trấn D và F. Bước 6 tách F khỏi G. Nhánh chứa D nằm cùng phía với G. Vậy bây giờ cạnh đó đi từ D đến G, và nó vẫn có nhãn 4: một lát cắt nhỏ nhất giữa D và F cũng là một lát cắt nhỏ nhất giữa D và G.
:::

Các dòng sau tìm lát cắt của một bước và chia túi `x`. Mảng `class` cho số của túi chứa mỗi đỉnh.

```go file=examples/C7/flows/gomoryhu.go region=gomory-hu
group := make([]int, n) // the vertex of the contracted graph to which v belongs
for v, c := range class {
    if c == x {
        group[v] = size + v // a vertex of the class x stays as it is
    } else {
        group[v] = branch[c] // each branch of the tree at x becomes one vertex
    }
}
var small []Edge
for _, e := range edges {
    small = append(small, Edge{group[e.U], group[e.V], e.Cap})
}
r, _, _ := Dinitz(TwoWays(size+n, small), size+p, size+q)
side := r.Reach(size + p) // the side of p in a smallest cut between p and q
value := CutValue(small, side)
for v, c := range class { // the vertices of x on the side of q form the new class
    if c == x && !side[size+v] {
        class[v] = size
    }
}
```

Gusfield chỉ ra rằng không cần các phép co: cả $n - 1$ luồng đều có thể tính trong chính $G$ [@gusfield1990]. Ta phát biểu điều này mà không dùng nó. Với đồ thị có hướng, tất cả những điều trên không còn đúng, vì các lát cắt nhỏ nhất từ $x$ đến $y$ và từ $y$ đến $x$ có thể có khả năng thông qua khác nhau.

::: check chk:fcut-gomory-hu
1. Đọc $\lambda(H, G)$ và một lát cắt nhỏ nhất giữa H và G từ cây của bản đồ.
2. $G$ chính nó là một cây với các khả năng thông qua dương. Cây nào là một cây Gomory-Hu của nó?
3. Trong ví dụ với hai nhóm $U$ và $W$, những cạnh nào làm cho @eq:fcut-submodular là bất đẳng thức nghiêm ngặt, và những cạnh nào làm cho @eq:fcut-posimodular là bất đẳng thức nghiêm ngặt?
:::
