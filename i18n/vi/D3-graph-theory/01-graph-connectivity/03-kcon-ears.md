---
title: Đồ thị 2-liên thông và các tai
source: content/D3-graph-theory/01-graph-connectivity/03-kcon-ears.md
source_hash: "8d31e691"
translator: agent
reviewed_by: ""
---

Whitney mô tả các đồ thị 2-liên thông theo hai cách: bằng các chu trình qua từng cặp đỉnh, và bằng một chu trình được thêm dần từng đường đi một.

## Phân tích tai

::: definition def:kcon-ear-decomposition (Phân tích tai)
Một [tai]{.idx} của một đồ thị con $H$ của $G$ là một đường đi của $G$ có hai đầu là hai đỉnh khác nhau của $H$ và các đỉnh, cạnh còn lại không thuộc $H$. Một **phân tích tai** của $G$ là một dãy $P_0, P_1, \dots, P_k$ trong đó $P_0$ là một chu trình, mỗi $P_i$ với $i \ge 1$ là một tai của $P_0 \cup \dots \cup P_{i-1}$, và $P_0 \cup \dots \cup P_k = G$.
:::

::: lean def:kcon-ear-decomposition
:::

Một tai có thể chỉ là một cạnh giữa hai đỉnh của $H$. Một [tai đóng]{.idx} của $H$ là một chu trình của $G$ có đúng một đỉnh trong $H$ và không có cạnh nào trong $H$. Một [phân tích tai đóng]{.idx} cho phép cả tai và tai đóng sau $P_0$.

Mỗi tai thêm số đỉnh mới ít hơn số cạnh một đơn vị, và chu trình $P_0$ có số đỉnh bằng số cạnh. Vậy một phân tích tai của một đồ thị có $n$ đỉnh và $m$ cạnh có $m - n + 1$ đường đi, tính cả $P_0$. Phép đếm tương tự đúng cho một phân tích tai đóng. @fig:kcon-ears cho thấy $15 - 10 + 1 = 6$ đường đi của một phân tích tai của đồ thị Petersen.

::: figure fig:kcon-ears {fig=d3-kcon-ears width=0.6}
Một phân tích tai của đồ thị Petersen: chu trình ngoài $P_0 = 0\,1\,2\,3\,4\,0$, rồi các tai $P_1 = 0\,5\,7\,2$, $P_2 = 1\,6\,8\,3$, $P_3 = 4\,9\,7$, $P_4 = 9\,6$ và $P_5 = 8\,5$, mỗi tai một màu riêng.
:::

## Định lý Whitney

::: theorem thm:kcon-whitney-two-connected (Định lý Whitney về đồ thị 2-liên thông) {lean="none: Mathlib has no vertex connectivity and no ear decompositions; the proof is long"}
Với một đồ thị $G$ có ít nhất ba đỉnh, các điều sau là tương đương:

1. $G$ là 2-liên thông;
2. mọi hai đỉnh của $G$ cùng nằm trên một chu trình;
3. $G$ có một phân tích tai.
:::

::: proof
(2) suy ra (1). Giả sử $G - v$ không liên thông, với $x$ và $y$ nằm trong hai thành phần liên thông khác nhau. Một chu trình qua $x$ và $y$ là hai đường đi từ $x$ đến $y$ chỉ chung hai đầu, và một trong hai đường tránh $v$. Điều này mâu thuẫn với cách chọn $x$ và $y$. Hơn nữa $G$ liên thông, nên $G$ là 2-liên thông.

(1) suy ra (2). Cho $x \ne y$, và quy nạp theo khoảng cách $d(x, y)$. Nếu $d(x, y) = 1$, thì $G - xy$ liên thông theo @thm:kcon-whitney-inequality, vì $\kappa'(G) \ge \kappa(G) \ge 2$. Một đường đi từ $x$ đến $y$ trong $G - xy$ và cạnh $xy$ tạo thành một chu trình. Nếu $d(x, y) \ge 2$, gọi $w$ là đỉnh đứng trước $y$ trên một đường đi ngắn nhất từ $x$ đến $y$. Khi đó $d(x, w) = d(x, y) - 1$, nên theo giả thiết quy nạp có một chu trình $C$ qua $x$ và $w$, là hợp của hai đường đi $P$ và $Q$ từ $x$ đến $w$. Nếu $y \in C$ thì xong. Trong trường hợp còn lại, vì $G - w$ liên thông, nó có một đường đi $R$ từ $x$ đến $y$. Gọi $z$ là đỉnh cuối cùng của $R$ nằm trên $C$; nó không phải là $w$, nên ta có thể coi nó nằm trên $P$. Khi đó $P$ từ $x$ đến $z$ nối tiếp bởi $R$ từ $z$ đến $y$, và $Q$ nối tiếp bởi cạnh $wy$, là hai đường đi từ $x$ đến $y$ chỉ chung hai đầu. Gộp lại, chúng tạo thành một chu trình qua $x$ và $y$.

(3) suy ra (1). Một chu trình là 2-liên thông. Cho $H$ là 2-liên thông và $P$ là một tai của $H$ có hai đầu $a \ne b$; ta chứng minh $H \cup P$ là 2-liên thông. Nếu $v$ là một đỉnh trong của $P$, thì $(H \cup P) - v$ là $H$ với hai đường đi treo tại $a$ và $b$. Nếu $v \in H$, thì $H - v$ liên thông, và các đỉnh trong của $P$ treo tại $a$ hoặc tại $b$, mà một trong hai đỉnh này không phải là $v$. Vậy không đỉnh nào làm $H \cup P$ mất liên thông, và quy nạp theo các tai cho (1).

(1) suy ra (3). Một đồ thị 2-liên thông có một chu trình theo (2). Trong các đồ thị con của $G$ có một phân tích tai, lấy một đồ thị con lớn nhất, $H$. Mỗi cạnh của $G$ giữa hai đỉnh của $H$ đều nằm trong $H$, vì nếu không nó là một tai có độ dài 1. Giả sử $V(H) \ne V(G)$. Vì $G$ liên thông, nó có một cạnh $uv$ với $u \in H$ và $v \notin H$. Đồ thị $G - u$ liên thông, nên nó có một đường đi từ $v$ đến $H - u$; lấy phần của đường đi này cho đến đỉnh đầu tiên $w$ của nó thuộc $H$. Thêm cạnh $uv$ vào phía trước, ta được một tai của $H$ từ $u$ đến $w$. Điều này mâu thuẫn với cách chọn $H$. Vậy $V(H) = V(G)$ và khi đó $H = G$.
:::

Chứng minh (1) suy ra (3) cho thấy bất kỳ chu trình nào cũng có thể mở đầu phân tích. Các tai đóng làm cùng việc đó cho các cạnh, theo @exr:kcon-closed-ears.

::: theorem thm:kcon-closed-ears (Tai đóng) {lean="none: Mathlib has no ear decompositions; the proof is long"}
Một đồ thị có ít nhất hai đỉnh là 2-liên thông cạnh khi và chỉ khi nó có một phân tích tai đóng.
:::

## Các tai từ một cây tìm kiếm theo chiều sâu

Một lần tìm kiếm theo chiều sâu cho một phân tích tai trong thời gian tuyến tính. Mỗi cạnh ngược đi từ đầu trên $v$ xuống đầu dưới $w$. Với mỗi cạnh ngược, theo thứ tự của phép tìm kiếm tại $v$, thuật toán đi xuống $w$ rồi leo lên cây cho đến khi gặp một đỉnh đã được đánh dấu. Đường đi vạch ra là một [chuỗi]{.idx}.

::: algorithm alg:kcon-ears (Các tai nhờ chuỗi)
1. chạy tìm kiếm theo chiều sâu; gọi $v_1, \dots, v_n$ là các đỉnh theo thứ tự của phép tìm kiếm
2. với $v = v_1, \dots, v_n$, và với mỗi cạnh ngược từ $v$ xuống một đỉnh $w$ nào đó:
3. $\quad$ đánh dấu $v$ và bắt đầu chuỗi $v, w$
4. $\quad$ khi đỉnh cuối $x$ của chuỗi chưa được đánh dấu: đánh dấu $x$ và thêm $\mathrm{parent}(x)$ vào chuỗi
5. $\quad$ xuất chuỗi
:::

```go file=examples/D3/connectivity/connectivity.go region=ears
visited := make([]bool, n)
for _, v := range order {
    for _, w := range g.Neighbors(v) {
        if pre[w] < pre[v] || parent[w] == v {
            continue // only the back edges from v down to a descendant w
        }
        visited[v] = true
        ear := []int{v, w}
        for x := w; !visited[x]; x = parent[x] { // climb the tree to a visited vertex
            visited[x] = true
            ear = append(ear, parent[x])
        }
        ears = append(ears, ear)
    }
}
```

::: proposition prop:kcon-chains (Các chuỗi là một phân tích tai) {lean="none: a statement about the output of the chain algorithm, and Mathlib has no model of it"}
Nếu $G$ là 2-liên thông, các chuỗi của @alg:kcon-ears, theo thứ tự được xuất ra, là một phân tích tai của $G$. Chuỗi đầu tiên là một chu trình qua gốc, và mỗi chuỗi sau đó là một tai.
:::

::: proof
Gọi $r$ là gốc. Vì $G - r$ liên thông, $r$ có một con, và vì $r$ có bậc ít nhất 2, có một cạnh ngược đi từ $r$ xuống một đỉnh $w$ nào đó. Chuỗi đầu tiên leo từ $w$ qua các đỉnh chưa đánh dấu lên đến $r$, nên nó là một chu trình. Mỗi chuỗi sau đó bắt đầu tại một đỉnh đã đánh dấu và kết thúc tại đỉnh đã đánh dấu đầu tiên trên đường leo của nó, và các đỉnh trong của nó là mới. Còn phải chứng minh rằng hai đầu của nó khác nhau, và các chuỗi dùng hết mọi cạnh.

Xét một đỉnh $x \ne r$. Một chuỗi bắt đầu tại $u$ leo từ một hậu duệ của $u$ và dừng tại $u$ hoặc thấp hơn. Vậy chỉ các chuỗi bắt đầu tại một tổ tiên thực sự của $x$, tại $x$ hoặc thấp hơn $x$ mới gặp các hậu duệ của $x$. Cạnh cây từ $x$ đến đỉnh cha của nó không phải là một cầu, nên có một cạnh ngược đi từ một tổ tiên thực sự của $x$ xuống các hậu duệ của $x$ (Mục 2). Chuỗi của nó đến trước các chuỗi bắt đầu tại $x$ hoặc thấp hơn, vì phép tìm kiếm đến các tổ tiên trước. Vậy chuỗi đầu tiên gặp các hậu duệ của $x$ bắt đầu tại một tổ tiên thực sự của $x$, thấy các hậu duệ chưa được đánh dấu, và leo qua $x$ lên đỉnh cha của nó. Do đó mỗi đỉnh được đánh dấu trước khi các chuỗi của chính nó bắt đầu, mỗi cạnh cây nằm trong một chuỗi, và mỗi cạnh ngược cũng vậy, vì nó mở đầu một chuỗi.

Bây giờ cho một chuỗi sau $C'$ bắt đầu tại $v$ và đi xuống $w$, và gọi $c$ là con của $v$ mà các hậu duệ của nó chứa $w$. Nếu $v = r$, chuỗi đầu tiên đã đánh dấu $c$. Nếu $v \ne r$, thì $\mathrm{low}(c) < \mathrm{pre}(v)$ theo @prop:kcon-lowpoint, vì $v$ không phải là một đỉnh cắt. Vậy có một cạnh ngược đi từ một tổ tiên thực sự của $v$ xuống các hậu duệ của $c$, và như trên, một chuỗi bắt đầu phía trên $v$ đánh dấu $c$ trước các chuỗi tại $v$. Trong cả hai trường hợp đường leo của $C'$ dừng tại $c$ hoặc thấp hơn, nên hai đầu của $C'$ khác nhau.
:::

Với đồ thị Petersen, hàm `Ears` trả về một phân tích khác có sáu đường đi, và phép thử của nó kiểm tra kết quả trên 500 đồ thị 2-liên thông ngẫu nhiên. Nếu $G$ không 2-liên thông, một chuỗi nào đó sau chuỗi đầu tiên là một chu trình hoặc một cạnh nào đó nằm ngoài các chuỗi. J. M. Schmidt biến điều này thành một phép thử tính 2-liên thông trong thời gian tuyến tính.

::: check chk:kcon-ears
1. Một phân tích tai của $K_4$ có bao nhiêu tai? Hãy viết ra một phân tích như vậy.
2. Vì sao đồ thị mà hai tam giác tạo thành khi chúng chung một đỉnh không 2-liên thông? Nó có phân tích tai đóng nào?
3. Những đỉnh trong nào của các tai ở @fig:kcon-ears có bậc 2 trong $P_0 \cup \dots \cup P_3$?
:::
