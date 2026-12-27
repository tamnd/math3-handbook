---
title: "Nhiều cây có hướng từ gốc cùng một lúc"
source: content/C7-combinatorial-optimization/03-paths-trees/08-spst-disjoint.md
source_hash: "5de9064e"
translator: agent
reviewed_by: ""
---

Nguồn $r$ muốn có hai mạng độc lập. Nếu một cung bị hỏng, tin vẫn đến nơi qua mạng kia. Vậy ta tìm hai cây có hướng từ gốc, như trong @sec:spst-arborescences, cùng gốc $r$ và không có cung chung. Lấy đồ thị có hướng với các cung $r \to 1$, $r \to 2$, $1 \to 2$, $2 \to 1$, $1 \to 3$, $2 \to 3$. Nó có sáu cung, và hai cây có hướng từ gốc trên bốn đỉnh cần đúng sáu cung. Trước hết hãy lấy các cung $r \to 1$ và $r \to 2$, vì trông chúng an toàn. Khi đó chỉ còn lại $1 \to 2$, $2 \to 1$, $1 \to 3$ và $2 \to 3$. Không cung nào trong số đó đi vào $\{1, 2, 3\}$, và không có cây có hướng từ gốc thứ hai. Nhưng $\{r \to 1, 1 \to 2, 1 \to 3\}$ và $\{r \to 2, 2 \to 1, 2 \to 3\}$ thì được, như @fig:spst-disjoint cho thấy.

::: figure fig:spst-disjoint {fig=c7-spst-disjoint width=0.95}
Bên trái: hai cây có hướng từ gốc $r$ không có cung chung, một cây nét liền và một cây nét đứt. Bên phải: cũng đồ thị có hướng ấy. Đúng hai cung đi vào mỗi tập nằm trong các đường cong khép kín. Đó là các tập $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 2\}$ và $\{1, 2, 3\}$. Vậy không có cây có hướng từ gốc thứ ba, và không được phí cung nào.
:::

## Điều kiện

Mỗi cây có hướng từ gốc có một cung đi vào mỗi tập khác rỗng $U \subseteq V \setminus \{r\}$. Vậy $k$ cây có hướng từ gốc không có cung chung cần ít nhất $k$ cung đi vào mỗi tập như vậy. Điều kiện hiển nhiên này là đủ.

::: theorem thm:spst-disjoint-arborescences (Edmonds: các cây có hướng từ gốc rời nhau) {lean="none: Mathlib không có định lý về phép xếp các cây có hướng từ gốc; được các phép thử Go kiểm tra"}
Cho $r$ là một đỉnh của một đồ thị có hướng $D = (V, A)$, và cho $k \ge 1$. Các điều sau tương đương.

1. Có $k$ cây có hướng từ gốc $r$ sao cho không hai cây nào có cung chung.
2. $\lvert \delta^-(U) \rvert \ge k$ với mỗi tập khác rỗng $U \subseteq V \setminus \{r\}$.
:::

Với $k = 1$, điều kiện nói rằng mỗi đỉnh tới được từ $r$. Chứng minh dưới đây là của Lovász [@lovasz1976]. Nó nuôi một cây có hướng từ gốc lớn dần từng cung một, và chú ý sao cho phần còn lại vẫn đủ tốt cho $k - 1$ cây khác. Nó cần một bất đẳng thức. Với một tập cung $B$ bất kỳ, viết $\delta_B^-(U) = \delta^-(U) \cap B$. Khi đó
$$ \lvert \delta_B^-(U \cap U') \rvert + \lvert \delta_B^-(U \cup U') \rvert \le \lvert \delta_B^-(U) \rvert + \lvert \delta_B^-(U') \rvert . $$ {#eq:spst-submodular}
Ta kiểm tra điều này với từng cung $(x, y)$. Nếu nó đi vào $U \cap U'$, thì $y$ thuộc cả hai tập và $x$ không thuộc một trong hai tập, nên cung này đi vào tập đó. Nếu nó đi vào $U \cup U'$, thì $x$ không thuộc tập nào và $y$ thuộc một trong hai tập, nên cung này đi vào tập đó. Nếu nó đi vào cả $U \cap U'$ lẫn $U \cup U'$, thì $y$ thuộc cả hai tập và $x$ không thuộc tập nào, nên cung này đi vào cả $U$ lẫn $U'$.

::: proof
Ta đã thấy 1 suy ra 2. Để chứng minh chiều ngược lại, ta dùng quy nạp theo $k$, và trường hợp $k = 0$, không có cây nào, là tầm thường. Cho $k \ge 1$, và giả sử điều kiện 2 đúng. Chỉ cần tìm một cây có hướng từ gốc $F$ thỏa
$$ \lvert \delta_B^-(U) \rvert \ge k - 1 \ \text{ với mỗi tập khác rỗng } U \subseteq V \setminus \{r\}, \quad \text{trong đó } B = A \setminus F . $$ {#eq:spst-rest}
Khi đó, theo giả thiết quy nạp, đồ thị có hướng với các cung $B$ có thêm $k - 1$ cây có hướng từ gốc.

Ta giữ một tập đỉnh $X$ có $r \in X$ và một tập cung $F$ có cả hai đầu trong $X$, sao cho $F$ là một cây có hướng từ gốc trên $X$ và @eq:spst-rest đúng. Ta bắt đầu với $X = \{r\}$ và $F = \emptyset$. Cho $X \ne V$. *Khẳng định: có một cung $a \in B$ đi từ $X$ đến một đỉnh ở ngoài $X$, và @eq:spst-rest vẫn đúng cho $F \cup \{a\}$.* Khi đó ta thêm $a$ vào $F$ và thêm vào $X$ đỉnh mà cung này đi vào, cho đến khi $X = V$.

Trước hết là một nhận xét. Nếu $U$ không có đỉnh nào trong $X$, thì không cung nào của $F$ đi vào $U$. Vậy theo điều kiện 2
$$ \lvert \delta_B^-(U) \rvert = \lvert \delta^-(U) \rvert \ge k \quad \text{nếu } U \cap X = \emptyset, \ U \ne \emptyset . $$ {#eq:spst-outside}
Gọi một tập $U \subseteq V \setminus \{r\}$ là *tới hạn* nếu $U \not\subseteq X$ và $\lvert \delta_B^-(U) \rvert = k - 1$. Nếu ta lấy ra khỏi $B$ một cung $a$ đi vào một đỉnh ở ngoài $X$, thì @eq:spst-rest chỉ có thể sai với một tập tới hạn mà $a$ đi vào.

*Trường hợp 1: không có tập tới hạn.* Theo @eq:spst-outside, ít nhất $k \ge 1$ cung của $B$ đi vào $V \setminus X$. Lấy cung nào trong số đó cũng được.

*Trường hợp 2: có một tập tới hạn.* Cho $U$ là một tập tới hạn có ít đỉnh nhất. Tập $U \setminus X$ khác rỗng. Theo @eq:spst-outside, ít nhất $k$ cung của $B$ đi vào nó. Chỉ có $k - 1$ cung của $B$ đi vào $U$. Vậy có một cung $a = (v, w)$ của $B$ đi vào $U \setminus X$ mà không đi vào $U$. Điều này có nghĩa là $w \in U \setminus X$ và $v \in U \cap X$. Vậy $a$ đi từ $X$ đến một đỉnh ở ngoài $X$.

Giả sử $a$ đi vào một tập tới hạn $U'$. Khi đó $w \in U'$ và $v \notin U'$. Các tập $U \cap U'$ và $U \cup U'$ chứa $w$ và không chứa $r$. Theo @eq:spst-rest và @eq:spst-submodular,
$$ (k - 1) + (k - 1) \le \lvert \delta_B^-(U \cap U') \rvert + \lvert \delta_B^-(U \cup U') \rvert \le \lvert \delta_B^-(U) \rvert + \lvert \delta_B^-(U') \rvert = 2(k - 1) . $$
Vậy $\lvert \delta_B^-(U \cap U') \rvert = k - 1$. Vì $w \in U \cap U'$ ở ngoài $X$, tập $U \cap U'$ là tới hạn. Nó không chứa $v \in U$, nên nó nhỏ hơn $U$. Điều này mâu thuẫn với cách chọn $U$. Do đó $a$ không đi vào tập tới hạn nào, và khẳng định đúng.
:::

## Tìm các cây ấy

Chứng minh này là một thuật toán. Với một cung $a = (v, w)$ từ $X$ ra ngoài, ta phải thử xem @eq:spst-rest có còn đúng khi bỏ $a$ không. Chỉ những tập chứa $w$ và không chứa $r$ là đáng kể. Vậy phép thử là một luồng cực đại từ $r$ đến $w$ trong đồ thị có hướng $(V, B \setminus \{a\})$ với khả năng thông qua đơn vị, trong đó các cung song song trở thành một cung có khả năng thông qua bằng số cung ấy. Theo @thm:flw-max-flow-min-cut, cung này dùng được khi và chỉ khi luồng có giá trị ít nhất $k - 1$. Nếu $a$ không dùng được, thì có một tập tới hạn $U'$ mà $a$ đi vào. Về sau $B$ nhỏ hơn, và theo @eq:spst-rest vẫn có $k - 1$ cung đi vào $U'$. Vậy $a$ không dùng được cho đến khi đỉnh mà nó đi vào nằm trong $X$. Do đó mỗi cung được thử nhiều nhất một lần cho mỗi cây. Như thế có nhiều nhất $km$ lần tính luồng. Chương trình của ta dành cho các đồ thị có hướng nhỏ, và nó thử mọi tập.

```go file=examples/C7/paths/disjoint.go region=grow
for reached := 1 << r; reached != 1<<d.N-1; {
    for i, a := range d.Arcs {
        if !left[i] || reached>>a.From&1 == 0 || reached>>a.To&1 == 1 {
            continue
        }
        left[i] = false
        if low, _ := weakest(d, r, left); low >= k-1 { // the rest is still good for k−1 arborescences
            tree = append(tree, i)
            reached |= 1 << a.To
            break
        }
        left[i] = true
    }
}
```

Định lý này chứa định lý Menger cho các cung (@exr:spst-menger). Nó cũng cho một sự thật kỳ lạ. Giả sử với *từng* đỉnh $v$ có $k$ đường đi từ $r$ đến $v$ không có cung chung, mỗi $v$ một hệ đường đi khác nhau. Khi đó một hệ gồm $k$ cây có hướng từ gốc phục vụ mọi đỉnh cùng một lúc.

Với đồ thị, câu hỏi là một đồ thị có bao nhiêu cây khung không có cạnh chung. Ở đó, đếm các cạnh qua một lát cắt là chưa đủ, và các phân hoạch như trong @sec:spst-cut-relaxation thay chỗ cho các lát cắt. Đó là một định lý của Nash-Williams và Tutte. Chương 8 chứng minh nó bằng matroid.

::: check chk:spst-disjoint
1. Bỏ cung $r \to 1$ khỏi ví dụ. Bây giờ có bao nhiêu cây có hướng từ gốc không có cung chung?
2. Các cung $r \to 1$, $1 \to 2$, $2 \to 3$, $3 \to r$ tạo thành một chu trình có hướng, và mỗi cung xuất hiện ba lần. $k$ lớn nhất là bao nhiêu?
3. Hãy đưa ra một đồ thị có hướng trong đó hai cung đi vào mỗi đỉnh riêng lẻ $v \ne r$, nhưng không có hai cây có hướng từ gốc không có cung chung.
:::
