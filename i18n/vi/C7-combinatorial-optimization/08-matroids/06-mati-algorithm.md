---
title: "Thuật toán với các đường tăng"
source: content/C7-combinatorial-optimization/08-matroids/06-mati-algorithm.md
source_hash: "9091498d"
translator: agent
reviewed_by: ""
---

Trong Mục 8.1, chuỗi $g, d, f, a, e, b, h$ đã sửa lại lựa chọn $I = \{a, b, c, d\}$. Làm sao tìm được một chuỗi như vậy? Với mỗi bước, ta cần biết những phép trao đổi nào giữ quy tắc thứ nhất, và những phép nào giữ quy tắc thứ hai. Chẳng hạn, $I - d + f$ không có chu trình, và $I - a + f$ không có màu nào xuất hiện hai lần. Vậy ta lập một danh sách mọi phép trao đổi tốt. Đó là một đồ thị có hướng, và một chuỗi là một đường đi trong đồ thị này.

## Đồ thị trao đổi

Cho $M_1$ và $M_2$ là hai matroid trên $E$, và cho $I$ là một tập độc lập chung. [Đồ thị trao đổi]{.idx} (exchange graph) của $I$ có tập đỉnh $E$. Với $y \in I$ và $x \notin I$, nó có

- cung $y \to x$ nếu $I - y + x$ độc lập trong $M_1$;
- cung $x \to y$ nếu $I - y + x$ độc lập trong $M_2$.

Các *phần tử xuất phát* là các phần tử $x \notin I$ sao cho $I + x$ độc lập trong $M_1$. Các *phần tử đích* là các phần tử $x \notin I$ sao cho $I + x$ độc lập trong $M_2$. Vậy một đường đi từ một phần tử xuất phát đến một phần tử đích luân phiên đi vào $I$ và đi ra khỏi $I$. Phần tử đầu và phần tử cuối không thuộc $I$. @fig:mati-exchange cho thấy đồ thị này trong ví dụ mở đầu.

::: figure fig:mati-exchange {fig=c7-mati-exchange width=0.98}
Đồ thị trao đổi của $I = \{a, b, c, d\}$ trong đồ thị mở đầu. Hàng trên là $I$. (a) Các cung của matroid thứ nhất: các phép trao đổi này cho một rừng. (b) Các cung của matroid thứ hai: các phép trao đổi này cho các màu khác nhau. Các cung được tô màu là đường đi $g, d, f, a, e, b, h$. Phần tử xuất phát $g$ và phần tử đích $h$ được tô đặc, và phần tử xuất phát còn lại là $i$.
:::

Ta có thể đọc chuỗi này trong @fig:mati-exchange. Các phần tử xuất phát là $g$ và $i$, vì $I + g$ và $I + i$ không có chu trình. Phần tử đích duy nhất là $h$. Từ $g$, cung duy nhất của matroid thứ hai đi đến $d$, vì cả hai có màu 4. Từ $d$, một cung của matroid thứ nhất đi đến $f$, rồi ta đi đến $a$, đến $e$, đến $b$ và đến $h$. Không có đường đi nào từ một phần tử xuất phát đến $h$ ngắn hơn.

Nếu một phần tử xuất phát cũng là một phần tử đích, thì đường đi chỉ có một phần tử, và ta thêm phần tử đó. Đây là bước tham lam.

## Vì sao phải là một đường đi ngắn nhất

Một đường đi dùng nhiều phép trao đổi cùng một lúc. Mỗi phép trao đổi đều tốt nếu ta chỉ làm riêng phép đó. Làm cùng nhau, chúng có thể cho kết quả xấu.

::: example ex:mati-shortcut (Một đường đi thất bại)
@fig:mati-shortcut cho thấy một đồ thị có bốn đỉnh và năm cạnh. Tập $I = \{y_1, y_2\}$ là một đường đi có các màu 1 và 2. Cạnh $x_0$ là một phần tử xuất phát, và $x_2$ là một phần tử đích. Đường đi $x_0, y_1, x_1, y_2, x_2$ nằm trong đồ thị trao đổi. Nhưng kết quả $\{x_0, x_1, x_2\}$ của nó chứa hai cạnh song song. Lý do là $y_1 \to x_2$ cũng là một cung. Đó là một lối tắt, và đường đi $x_0, y_1, x_2$ cho tập $\{x_0, y_2, x_2\}$. Tập này là một cây có các màu 1, 2, 3.
:::

::: figure fig:mati-shortcut {fig=c7-mati-shortcut width=0.95}
(a) Một đồ thị cùng với màu của các cạnh. Các cạnh đậm là $I$. (b) Các cung của đồ thị trao đổi cần chú ý ở đây. Đường đi dài từ $x_0$ đến $x_2$ đi qua $x_1$ và $y_2$. Cung $y_1 \to x_2$ là một lối tắt.
:::

Vì vậy, ta lấy một đường đi có ít cung nhất. Nó không có lối tắt. Bổ đề sau nói vì sao như vậy là đủ. Khi đọc lần đầu, bạn có thể đọc phát biểu của nó rồi đi tiếp.

::: lemma lem:mati-exchange (Nhiều phép trao đổi cùng một lúc) {lean="none: không có trong Mathlib"}
Giả sử $I$ độc lập trong một matroid. Cho $Y \subseteq I$ và $X \subseteq E \setminus I$ có cùng kích thước. Nối $y \in Y$ với $x \in X$ nếu $I - y + x$ độc lập. Nếu đồ thị hai phía này có đúng một cặp ghép hoàn hảo, thì $(I \setminus Y) \cup X$ độc lập.
:::

::: proof
*Một thứ tự.* Ta khẳng định rằng có một $x \in X$ chỉ kề với một đỉnh. Giả sử không phải vậy. Từ một $x$, ta đi đến một đỉnh kề $y$ không được ghép với nó trong cặp ghép hoàn hảo, rồi đến đỉnh được ghép với $y$, và cứ thế tiếp tục. Đến một lúc nào đó ta trở lại một đỉnh đã qua, và ta được một chu trình trong đó cứ hai cạnh liên tiếp thì có một cạnh thuộc cặp ghép. Hãy đổi các cạnh trên chu trình này. Ta được một cặp ghép hoàn hảo thứ hai, và đó là một mâu thuẫn.

Gọi phần tử này là $x_1$ và đỉnh kề của nó là $y_1$. Bỏ hai phần tử này đi, và lặp lại với phần còn lại. Cuối cùng ta được $X = \{x_1, \dots, x_m\}$ và $Y = \{y_1, \dots, y_m\}$, trong đó $x_i$ và $y_i$ kề nhau, còn $y_j$ không kề với $x_i$ khi $j > i$.

*Tập này độc lập.* Giả sử $(I \setminus Y) \cup X$ chứa một mạch $C$. Gọi $i$ là số lớn nhất với $x_i \in C$. Số này tồn tại, vì $I$ không chứa mạch nào. Các phần tử khác của $C$ thuộc $I - y_i$, hoặc chúng là các $x_l$ với $l < i$. Phần tử $y_i$ không kề với $x_l$, nên tập $I - y_i + x_l$ phụ thuộc. Điều này có nghĩa là $x_l$ không làm tăng hạng của $I - y_i$. Theo @lem:mati-no-gain, tập $(I - y_i) \cup (C - x_i)$ có hạng $\lvert I \rvert - 1$. Phần tử $x_i$ không làm tăng hạng của $C - x_i$, nên nó không làm tăng hạng của một tập chứa $C - x_i$. Do đó $(I - y_i) \cup C$ có hạng $\lvert I \rvert - 1$. Nhưng tập này chứa $I - y_i + x_i$, là một tập độc lập có $\lvert I \rvert$ phần tử. Đây là một mâu thuẫn.
:::

::: lemma lem:mati-path (Tăng dọc theo một đường đi ngắn nhất) {lean="none: không có trong Mathlib"}
Cho $x_0, y_1, x_1, \dots, y_m, x_m$ là một đường đi có ít cung nhất từ một phần tử xuất phát đến một phần tử đích trong đồ thị trao đổi của $I$. Khi đó tập $I' = (I \setminus \{y_1, \dots, y_m\}) \cup \{x_0, \dots, x_m\}$ độc lập trong cả hai matroid, và $\lvert I' \rvert = \lvert I \rvert + 1$.
:::

::: proof
*Matroid thứ hai.* Các cung của nó trên đường đi là $x_{i-1} \to y_i$ với $i = 1, \dots, m$. Không có cung $x_i \to y_j$ nào với $j > i + 1$, vì một cung như vậy sẽ làm đường đi ngắn hơn. Vậy đồ thị hai phía của các cặp giữa $\{x_0, \dots, x_{m-1}\}$ và $\{y_1, \dots, y_m\}$ có đúng một cặp ghép hoàn hảo: $y_m$ chỉ có thể ghép với $x_{m-1}$, rồi $y_{m-1}$ chỉ có thể ghép với $x_{m-2}$, và cứ thế tiếp tục. Theo @lem:mati-exchange, tập $J = I' - x_m$ độc lập trong $M_2$. Nó có $\lvert I \rvert$ phần tử.

Bây giờ ta thêm $x_m$. Không $x_i$ nào với $i < m$ là phần tử đích, vì nếu vậy thì đường đi đã dừng ở đó. Vậy $x_i$ không làm tăng hạng của $I$ trong $M_2$, và $W = I \cup \{x_0, \dots, x_{m-1}\}$ có hạng $\lvert I \rvert$ (@lem:mati-no-gain). Do đó $J$ là một tập con độc lập tối đại của $W$. Tập $W + x_m$ chứa $I + x_m$, nên hạng của nó là $\lvert I \rvert + 1$. Nếu $J + x_m$ phụ thuộc, thì $J$ cũng tối đại trong $W + x_m$, và hạng này sẽ là $\lvert I \rvert$. Vậy $I' = J + x_m$ độc lập trong $M_2$.

*Matroid thứ nhất.* Các cung của nó trên đường đi là $y_i \to x_i$. Không có cung $y_i \to x_j$ nào với $j > i$, và không $x_i$ nào với $i > 0$ là phần tử xuất phát. Bằng cùng lập luận, $I' - x_0$ độc lập trong $M_1$, và khi đó $I'$ cũng vậy.
:::

## Thuật toán và chứng chỉ của nó

::: algorithm alg:mati-intersection (Giao của hai matroid)
**Đầu vào.** Hai matroid $M_1$, $M_2$ trên $E$. Ta chỉ biết chúng qua các câu trả lời của câu hỏi: tập này có độc lập không?

**Đầu ra.** Một tập độc lập chung lớn nhất $I$, và một tập $S$ với $\lvert I \rvert = r_1(S) + r_2(E \setminus S)$.

1. Bắt đầu với $I = \emptyset$.
2. Tìm kiếm trong đồ thị trao đổi của $I$ từ mọi phần tử xuất phát, theo thứ tự của khoảng cách, cho đến khi tới được một phần tử đích hoặc không tìm thấy gì mới.
3. Nếu tới được một phần tử đích, hãy đi ngược theo phép tìm kiếm về một phần tử xuất phát. Với mỗi phần tử của đường đi này, thêm nó vào $I$ nếu nó không thuộc $I$, và lấy nó ra nếu nó thuộc $I$. Trở lại bước 2.
4. Nếu không tới được phần tử đích nào, gọi $R$ là tập các phần tử đã tới được. Dừng với $I$ và $S = E \setminus R$.
:::

Đoạn mã sau cho thấy phép tìm kiếm. Đồ thị trao đổi không bao giờ được viết ra. Ta hỏi về một cung khi phép tìm kiếm cần đến nó. Hàm `Exchange(I, y, x)` trả về $I - y + x$, và $-1$ có nghĩa là không có phần tử nào.

```go file=examples/C7/matroid/intersection.go region=search
for e := range n {
    from[e] = -2
    if !slices.Contains(I, e) && m1.Independent(Exchange(I, -1, e)) {
        from[e], queue = -1, append(queue, e)
    }
}
for k := 0; k < len(queue); k++ {
    e := queue[k]
    inside := slices.Contains(I, e)
    if !inside && m2.Independent(Exchange(I, -1, e)) {
        for v := e; v >= 0; v = from[v] {
            path = append([]int{v}, path...)
        }
        return path, nil
    }
    for f := range n {
        if from[f] != -2 || slices.Contains(I, f) == inside {
            continue
        }
        if inside && m1.Independent(Exchange(I, e, f)) || !inside && m2.Independent(Exchange(I, f, e)) {
            from[f], queue = e, append(queue, f)
        }
    }
}
```

::: theorem thm:mati-algorithm (Tính đúng đắn và số câu hỏi) {lean="none: được các phép thử Go kiểm tra"}
@alg:mati-intersection tìm được một tập độc lập chung lớn nhất $I$ và một tập $S$ với $\lvert I \rvert = r_1(S) + r_2(E \setminus S)$. Đặt $r = \lvert I \rvert$ ở lúc kết thúc. Thuật toán thực hiện $r + 1$ lần tìm kiếm, và nó hỏi nhiều nhất $(r + 1)(r + 2) \lvert E \rvert$ câu hỏi. Với $r \ge 1$, số này là $O(r^2 \lvert E \rvert)$.
:::

::: proof
Theo @lem:mati-path, mỗi lần tìm kiếm, trừ lần cuối, làm $I$ tăng thêm một phần tử, và $I$ vẫn độc lập trong cả hai matroid. Vậy có $r + 1$ lần tìm kiếm.

*Chứng chỉ.* Trong lần tìm kiếm cuối, gọi $R$ là tập các phần tử đã tới được, và đặt $S = E \setminus R$. Ta chứng minh rằng $I \cap S$ là một tập con tối đại của $S$ độc lập trong $M_1$. Lấy $x \in S \setminus I$. Nó không được tới, nên nó không phải là phần tử xuất phát, và $I + x$ chứa một mạch $C$ của $M_1$. Với mỗi $y \in C - x$, có cung $y \to x$ (@lem:mati-unique-circuit). Vậy $y$ cũng không được tới, và $C \subseteq (I \cap S) + x$. Do đó $\lvert I \cap S \rvert = r_1(S)$.

Tương tự, lấy $x \in R \setminus I$. Nó được tới và không phải là phần tử đích, nên $I + x$ chứa một mạch $C$ của $M_2$. Với mỗi $y \in C - x$, có cung $x \to y$, nên $y$ được tới, và $C \subseteq (I \cap R) + x$. Do đó $\lvert I \cap R \rvert = r_2(R)$. Kết hợp lại, $\lvert I \rvert = r_1(S) + r_2(E \setminus S)$, và theo @eq:mati-weak, không có tập độc lập chung nào lớn hơn.

*Số câu hỏi.* Giả sử $\lvert I \rvert = i$ trong một lần tìm kiếm. Với mỗi $x \notin I$, ta hỏi nhiều nhất hai lần rằng $I + x$ có độc lập không, mỗi matroid một lần. Với mỗi cặp $y \in I$ và $x \notin I$, ta hỏi nhiều nhất hai lần. Tất cả là nhiều nhất $2(i + 1) \lvert E \rvert$ câu hỏi. Tổng trên $i = 0, \dots, r$ là $(r + 1)(r + 2) \lvert E \rvert$.
:::

Đây là một chứng minh thứ hai của @thm:mati-intersection, và nó không dùng chứng minh thứ nhất.

::: example ex:mati-run (Lần tìm kiếm cuối)
Giả sử cạnh $f$ lại có màu 4. Thuật toán thêm $a$, $b$, $c$ và $d$ như trong cách chọn tham lam. Trong lần tìm kiếm thứ năm, các phần tử xuất phát là $g$ và $i$. Cả hai có màu 4, nên từ mỗi phần tử, cung duy nhất của matroid thứ hai đi đến $d$. Từ $d$ ta tới được $f$, $g$ và $i$. Cạnh $f$ cũng có màu 4, và nó chỉ dẫn trở lại $d$. Vậy $R = \{d, f, g, i\}$, và không tới được phần tử đích nào: phần tử đích duy nhất là $h$. Chứng chỉ là $S = \{a, b, c, e, h\}$. Đây là tập của @fig:mati-certificate, và bây giờ ta biết nó đã được tìm ra như thế nào.
:::

Với hai matroid phân hoạch của một đồ thị hai phía (@ex:mati-bipartite), đường đi của thuật toán là một đường tăng của cặp ghép, như trong D1.

::: check chk:mati-algorithm
1. Trong @fig:mati-exchange, bạn được đường đi nào từ phần tử xuất phát $i$? Nó cho tập nào?
2. Giả sử $M_1 = M_2$. Các phần tử xuất phát và các phần tử đích trông như thế nào, và các đường đi dài bao nhiêu?
3. Phần tử $x$ là một phần tử khuyên của $M_1$ và không thuộc $I$. Những cung nào đi vào nó?
4. Vì sao thuật toán dừng sau nhiều nhất $\lvert E \rvert + 1$ lần tìm kiếm, nếu ta không biết gì về các matroid?
:::
