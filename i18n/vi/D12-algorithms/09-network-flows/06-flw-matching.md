---
title: "Cặp ghép bằng luồng"
source: content/D12-algorithms/09-network-flows/06-flw-matching.md
source_hash: "ef628789"
translator: agent
reviewed_by: ""
---

Năm công nhân nộp đơn cho năm công việc, và mỗi công nhân chỉ làm được một số công việc. Có bao nhiêu công nhân có thể nhận được việc, với mỗi công việc có nhiều nhất một công nhân? D1 đã giải bài toán này bằng các đường tăng (@alg:bipartite-matching). Luồng giải lại nó, và khi đó định lý luồng cực đại lát cắt cực tiểu cho các định lý của Kőnig và Hall trong vài dòng.

## Mạng của một đồ thị hai phía

Cho $G$ là một đồ thị hai phía với các phần $U$ và $W$ và tập cạnh $E$. Dựng một mạng $N_G$ với các đỉnh $U \cup W$ và hai đỉnh mới $s$ và $t$. Nó có các cung

- $(s, u)$ có khả năng thông qua 1 với mỗi $u \in U$;
- $(u, w)$ có khả năng thông qua 1 với mỗi cạnh $uw \in E$ có $u \in U$ và $w \in W$;
- $(w, t)$ có khả năng thông qua 1 với mỗi $w \in W$.

@fig:flw-matching cho thấy mạng của một đồ thị có năm đỉnh ở mỗi phía và chín cạnh.

::: figure fig:flw-matching {fig=d12-flw-matching width=0.9}
Mạng của một đồ thị hai phía với các phần $\{u_1, \dots, u_5\}$ và $\{v_1, \dots, v_5\}$ và chín cạnh, mọi cung có khả năng thông qua 1. Bốn cạnh $u_1 v_2$, $u_2 v_1$, $u_3 v_3$, $u_5 v_4$ có màu nhấn tạo thành một cặp ghép lớn nhất, và các cung có luồng 1 có cùng màu. Các đỉnh $u_2$ và $u_4$ có láng giềng duy nhất $v_1$, nên không cặp ghép nào phủ cả hai.
:::

::: theorem thm:flw-bipartite-matching (Cặp ghép là luồng nguyên) {lean="none: chứng minh cần các luồng cực đại nguyên, mà thư viện này chưa phát biểu"}
Kích thước lớn nhất của một [[matching|cặp ghép]] của $G$ bằng giá trị của một luồng cực đại trong $N_G$. Nếu $f$ là một luồng cực đại nguyên, thì các cạnh $uw$ có $f(u, w) = 1$ tạo thành một cặp ghép lớn nhất. Phương pháp Ford-Fulkerson tìm được một cặp ghép như vậy trong $O(n(n + m))$ bước, với $n$ đỉnh và $m$ cạnh của $G$.
:::

::: proof
Cho $M$ là một cặp ghép. Gửi một đơn vị dọc theo $s, u, w, t$ với mỗi cạnh $uw \in M$. Các cạnh của $M$ không có đỉnh chung, nên mỗi cung nhận nhiều nhất một đơn vị, và đây là một luồng có giá trị $|M|$.

Ngược lại, cho $f$ là một luồng nguyên, nên mỗi cung mang 0 hoặc 1. Một đỉnh $u \in U$ nhận nhiều nhất 1, dọc theo $(s, u)$, nên nó gửi 1 dọc theo nhiều nhất một cung $(u, w)$. Tương tự, một đỉnh $w \in W$ gửi nhiều nhất 1, dọc theo $(w, t)$, nên nó nhận 1 dọc theo nhiều nhất một cung $(u, w)$. Vậy các cạnh $uw$ có $f(u, w) = 1$ không có đỉnh chung và tạo thành một cặp ghép $M$. Áp dụng @lem:flw-cut-flow cho lát cắt với $S = \{s\} \cup U$. Không cung nào đi từ $T$ tới $S$, và các cung từ $S$ tới $T$ là các cung $(u, w)$. Vậy $|f| = f(S, T) = |M|$.

Theo @thm:flw-integrality, một luồng cực đại nào đó là nguyên, và phương pháp tìm được một luồng như vậy. Cặp ghép của nó có kích thước bằng giá trị của một luồng cực đại, và theo phần thứ nhất, không cặp ghép nào lớn hơn. Giá trị nhiều nhất là $|U| \le n$, nên có nhiều nhất $n$ lần tăng luồng, mỗi lần $O(n + m)$ bước.
:::

::: algorithm alg:flw-bipartite-matching (Cặp ghép hai phía bằng một luồng)
Đầu vào: một đồ thị hai phía $G$ với các phần $U$ và $W$.

1. dựng mạng $N_G$
2. tìm một luồng cực đại nguyên $f$ trong $N_G$ bằng @alg:flw-edmonds-karp
3. trả về các cạnh $uw$ có $f(u, w) = 1$
:::

Hàm Go `BipartiteMatching` đánh số các đỉnh bên trái là $0, \dots, n_l - 1$, các đỉnh bên phải là $n_l, \dots, n_l + n_r - 1$, rồi tới $s$ và $t$. Nó ghi nhớ chỉ số của cung ứng với mỗi cạnh và đọc luồng trên cung đó ở cuối.

```go file=examples/D12/flow/matching.go region=bipartite-matching
s, t := nl+nr, nl+nr+1
g := New(nl + nr + 2)
for u := range nl {
    g.AddArc(s, u, 1)
}
for v := range nr {
    g.AddArc(nl+v, t, 1)
}
idx := make([]int, len(edges))
for k, e := range edges {
    idx[k] = g.AddArc(e[0], nl+e[1], 1) // each edge becomes an arc from left to right
}
EdmondsKarp(g, s, t)
var m [][2]int
for k, e := range edges {
    if g.Arcs[idx[k]].Flow == 1 { // the arcs with flow 1 form the matching
        m = append(m, e)
    }
}
return m
```

Phép thử `TestBipartiteMatching` so sánh kích thước của kết quả với một phép tìm kiếm qua mọi tập con các cạnh, trên các đồ thị hai phía ngẫu nhiên có tới 6 đỉnh ở mỗi phía.

Một đường tăng trong $N_f$ là một đường tăng của cặp ghép theo nghĩa của D1 (@def:augmenting-path). Nó rời $s$ tới một đỉnh $u$ mà không cạnh nào của $M$ phủ, và nó tới $t$ từ một đỉnh $w$ mà không cạnh nào của $M$ phủ. Ở giữa, nó đi thuận dọc theo các cạnh không thuộc $M$, từ $U$ sang $W$, và đi ngược dọc theo các cạnh của $M$, từ $W$ sang $U$. Vậy phương pháp của D1 là phương pháp Ford-Fulkerson trên $N_G$.

## Định lý Kőnig và định lý Hall

Một lát cắt cực tiểu của $N_G$ cho một [[vertex-cover|phủ đỉnh]] nhỏ nhất (@def:vertex-cover). Chứng minh gọn hơn nếu các cung $(u, w)$ có khả năng thông qua lớn hơn $|U|$, chẳng hạn $n + 1$. Điều này không thay đổi luồng nào trong chứng minh của @thm:flw-bipartite-matching, vì một đỉnh $u$ vẫn nhận nhiều nhất 1 và các luồng vẫn như cũ.

::: proposition prop:flw-konig (Định lý Kőnig) {lean="none: chứng minh cần các luồng cực đại nguyên, mà thư viện này chưa phát biểu"}
Trong một đồ thị hai phía, kích thước lớn nhất của một cặp ghép bằng kích thước nhỏ nhất của một phủ đỉnh.
:::

::: proof
Mỗi cạnh của một cặp ghép $M$ cần một đỉnh riêng trong một phủ $C$, vì không đỉnh nào phủ hai cạnh của $M$. Vậy $|M| \le |C|$.

Cho các cung $(u, w)$ khả năng thông qua $n + 1$, và cho $(S, T)$ là một lát cắt cực tiểu của $N_G$. Lát cắt với $S = \{s\}$ có khả năng thông qua $|U| \le n$, nên $(S, T)$ không có cung thuận $(u, w)$ nào. Đặt $C = (U \cap T) \cup (W \cap S)$. Các cung thuận của lát cắt là các cung $(s, u)$ với $u \in U \cap T$ và $(w, t)$ với $w \in W \cap S$, nên $c(S, T) = |C|$. Tập $C$ là một phủ đỉnh. Một cạnh $uw$ với $u \notin C$ và $w \notin C$ sẽ có $u \in S$ và $w \in T$, và cung của nó sẽ là một cung thuận của lát cắt. Theo @thm:flw-max-flow-min-cut và @thm:flw-bipartite-matching, một cặp ghép lớn nhất có kích thước $c(S, T) = |C|$.
:::

Đây là định lý của D1 (@thm:konig), giờ là một trường hợp của định lý luồng cực đại lát cắt cực tiểu. Trong @fig:flw-matching, lát cắt cực tiểu có $S = \{s, u_2, u_4, v_1\}$, và nó cho phủ $\{u_1, u_3, u_5, v_1\}$ có kích thước 4. Với một tập $X \subseteq U$, cho $N(X)$ là tập các đỉnh của $W$ có một láng giềng trong $X$. Điều kiện Hall suy ra từ cùng lát cắt đó.

::: proposition prop:flw-hall (Định lý Hall)
Một đồ thị hai phía với các phần $U$ và $W$ có một cặp ghép phủ $U$ khi và chỉ khi $|N(X)| \ge |X|$ với mỗi $X \subseteq U$.
:::

::: proof
Nếu một cặp ghép phủ $U$, nó ánh xạ $X$ tới $|X|$ đỉnh khác nhau của $N(X)$. Ngược lại, giả sử không cặp ghép nào phủ $U$. Khi đó luồng cực đại của $N_G$, với khả năng thông qua $n + 1$ trên các cung $(u, w)$, có giá trị nhỏ hơn $|U|$. Cho $(S, T)$ là một lát cắt cực tiểu, nên $c(S, T) < |U|$, và cho $X = U \cap S$. Lát cắt không có cung thuận $(u, w)$ nào, nên $N(X) \subseteq W \cap S$. Do đó
$$|U| > c(S, T) = |U \setminus X| + |W \cap S| \ge |U| - |X| + |N(X)|,$$
và $|N(X)| < |X|$.
:::

::: lean prop:flw-hall
:::

Trong @fig:flw-matching, tập $X = \{u_2, u_4\}$ có $N(X) = \{v_1\}$, nên không cặp ghép nào phủ cả năm đỉnh bên trái, và cặp ghép lớn nhất có kích thước 4. @sec:flw-lean phát biểu định lý Hall theo dạng của Mathlib.

## Cặp ghép nhanh hơn

@thm:flw-bipartite-matching cho $O(nm)$ bước khi mỗi đỉnh có một cạnh. J. E. Hopcroft và R. M. Karp tìm ra một thuật toán mất $O(m \sqrt{n})$ bước [@hopcroft1973]. Trong mỗi vòng, nó tăng dọc theo một tập lớn nhất các đường tăng ngắn nhất không có đỉnh chung, và $O(\sqrt{n})$ vòng là đủ. Trong ngôn ngữ của luồng, đó là thuật toán Dinitz trên $N_G$: một vòng là một pha, và các đường đi của một pha tạo thành một luồng chặn.

::: check chk:flw-matching
1. Trong @fig:flw-matching, cho một cặp ghép lớn nhất thứ hai, và kiểm tra rằng phủ $\{u_1, u_3, u_5, v_1\}$ chạm tới cả chín cạnh.
2. Tại sao chứng minh của @prop:flw-konig cần khả năng thông qua lớn trên các cung $(u, w)$?
3. Thêm cạnh $u_4 v_5$ vào đồ thị của @fig:flw-matching. Bây giờ có một cặp ghép hoàn hảo không?
:::
