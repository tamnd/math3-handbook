---
title: Đường tăng
source: content/D1-discrete-mathematics/12-matchings/04-augmenting-paths.md
source_hash: "a86805b3"
translator: agent
reviewed_by: ""
---

Cặp ghép tham lam $\{x_1 y_1, x_2 y_3, x_3 y_2\}$ của @pit:match-greedy không thể lớn thêm bằng cách thêm một cạnh. Nhưng nó có thể lớn thêm nếu trước hết ta dời một số cạnh. Mục này chỉ ra cách tìm những bước dời như vậy, và cách chúng dẫn tới một thuật toán.

## Đường đi luân phiên và đường tăng

Cho $M$ là một cặp ghép trong một đồ thị $G$. Một [đường đi luân phiên]{.idx} là một đường đi (@def:path) có các cạnh lần lượt nằm trong $M$ và không nằm trong $M$.

::: definition def:augmenting-path (Đường tăng)
Cho $M$ là một cặp ghép trong một đồ thị $G$. Một **đường tăng** đối với $M$ là một đường đi luân phiên có ít nhất một cạnh và có hai đầu mút đều tự do.
:::

::: lean def:augmenting-path
:::

Cạnh đầu tiên và cạnh cuối cùng của một đường tăng không nằm trong $M$, vì các đầu mút của chúng tự do. Vậy một đường tăng có $k$ cạnh của $M$ và $k + 1$ cạnh nằm ngoài $M$, với một $k \ge 0$ nào đó. Một cạnh đơn lẻ có cả hai đầu mút tự do là một đường tăng với $k = 0$.

Ở hình bên trái của @fig:augmenting-path, đường đi $(x_4, y_1, x_1, y_2, x_3, y_4)$ là đường tăng đối với cặp ghép tham lam. Các cạnh $x_4 y_1$, $x_1 y_2$ và $x_3 y_4$ của nó nằm ngoài $M$, các cạnh $y_1 x_1$ và $y_2 x_3$ nằm trong $M$, và các đầu mút $x_4$ và $y_4$ của nó tự do. Ta bỏ hai cạnh của $M$ trên đường đi và thêm ba cạnh kia. Tập mới có bốn cạnh, và nó là cặp ghép của @fig:matching.

::: figure fig:augmenting-path {fig=d1-augmenting-path width=0.75}
Bên trái: cặp ghép tham lam có ba cạnh, và một đường tăng từ $x_4$ tới $y_4$ (các cạnh nét đứt không nằm trong cặp ghép). Bên phải: cặp ghép sau phép đổi dọc theo đường đi, có bốn cạnh.
:::

Với hai tập cạnh $A$ và $B$, [hiệu đối xứng]{.idx} $A \mathbin{\triangle} B$ là tập các cạnh nằm trong đúng một trong hai tập. Phép đổi dọc theo một đường đi $P$ thay $M$ bằng $M \mathbin{\triangle} E(P)$, trong đó $E(P)$ là tập các cạnh của $P$.

::: proposition prop:match-switch (Một phép đổi cho một cặp ghép lớn hơn)
Nếu $P$ là một đường tăng đối với một cặp ghép $M$ thì $M \mathbin{\triangle} E(P)$ là một cặp ghép có $\lvert M \rvert + 1$ cạnh.
:::

::: proof
Phép đổi bỏ $k$ cạnh của $M$ trên $P$ và thêm $k + 1$ cạnh còn lại của $P$, nên cỡ tăng thêm một. Một đỉnh ở giữa của $P$ được phủ bởi một cạnh của $P$ trong $M$, và sau phép đổi nó được phủ bởi cạnh kia của $P$ tại nó. Hai đầu mút của $P$ đã tự do, và sau phép đổi mỗi đầu mút được phủ bởi một cạnh của $P$. Một đỉnh nằm ngoài $P$ giữ nguyên cạnh của $M$ của nó, nếu nó có, và cạnh đó không chạm tới $P$. Vậy không đỉnh nào là đầu mút của hai cạnh của tập mới.
:::

::: lean prop:match-switch
:::

## Định lý Berge

Chiều ngược lại là sự kiện chính của mục này: nếu không có đường tăng nào thì cặp ghép đã là lớn nhất. Berge chứng minh điều này năm 1957 cho mọi đồ thị [@berge1957].

::: theorem thm:berge (Định lý Berge) {lean="none: thư viện này chỉ có một chiều, rằng cặp ghép cực đại không có đường tăng, chưa có chiều ngược lại"}
Một cặp ghép $M$ trong một đồ thị $G$ là một cặp ghép lớn nhất khi và chỉ khi $G$ không có đường tăng nào đối với $M$.
:::

::: proof
Nếu $G$ có một đường tăng đối với $M$ thì @prop:match-switch cho một cặp ghép lớn hơn, nên $M$ không phải là lớn nhất.

Ngược lại, giả sử $M$ không phải là lớn nhất, và cho $M'$ là một cặp ghép với $\lvert M' \rvert > \lvert M \rvert$. Cho $H$ là đồ thị trên các đỉnh của $G$ với tập cạnh $M \mathbin{\triangle} M'$. Một đỉnh là đầu mút của nhiều nhất một cạnh của $M$ và nhiều nhất một cạnh của $M'$, nên mỗi đỉnh có bậc nhiều nhất là 2 trong $H$. Một đồ thị liên thông có mọi bậc nhiều nhất là 2 là một đường đi hoặc một chu trình: một hành trình từ một đỉnh có bậc nhỏ nhất có thể đi tiếp cho tới khi nó quay về hoặc dừng lại. Dọc theo mỗi thành phần liên thông của $H$, các cạnh lần lượt thuộc $M$ và thuộc $M'$, vì hai cạnh của cùng một cặp ghép không có đầu mút chung. Vậy mỗi chu trình của $H$ có độ dài chẵn và có số cạnh của $M$ bằng số cạnh của $M'$.

Tập $M \mathbin{\triangle} M'$ có nhiều cạnh của $M'$ hơn cạnh của $M$, nên có một thành phần liên thông của $H$ cũng có nhiều cạnh của $M'$ hơn. Thành phần này là một đường đi $P$ bắt đầu và kết thúc bằng một cạnh của $M'$. Cho $v$ là một đầu mút của $P$. Nếu $v$ được phủ bởi một cạnh $e$ của $M$ thì $e$ không nằm trong $M'$, vì cạnh của $M'$ tại $v$ nằm trên $P$ và không nằm trong $M$. Khi đó $e$ sẽ là một cạnh của $H$ tại $v$, và $v$ sẽ có bậc 2 trong $H$. Điều này sai với một đầu mút của một đường đi. Vậy cả hai đầu mút của $P$ đều tự do đối với $M$, và $P$ là một đường tăng đối với $M$.
:::

Định lý cho một phương pháp: bắt đầu với một cặp ghép bất kỳ, tìm một đường tăng, đổi, và lặp lại. Mỗi phép đổi thêm một cạnh, nên có nhiều nhất $n/2$ phép đổi trong một đồ thị có $n$ đỉnh. Phần khó là việc tìm một đường tăng.

## Thuật toán cho đồ thị hai phía

Cho $G$ là đồ thị hai phía với hai phía $X$ và $Y$. Một đường đi luân phiên từ một đỉnh tự do $u \in X$ đi từ $X$ sang $Y$ dọc theo các cạnh nằm ngoài $M$, và từ $Y$ trở lại $X$ dọc theo các cạnh của $M$. Một phép tìm kiếm theo chiều sâu (@alg:dfs) từ $u$ với các quy tắc này tìm ra mọi đỉnh của $Y$ mà một đường đi luân phiên từ $u$ đi tới được. Mỗi đỉnh của $Y$ được thăm nhiều nhất một lần.

::: algorithm alg:bipartite-matching (Cặp ghép lớn nhất bằng đường tăng)
1. đặt $M = \emptyset$
2. với mỗi đỉnh $u \in X$:
3. $\quad$ tìm kiếm từ $u$, từ $X$ sang $Y$ dọc theo các cạnh nằm ngoài $M$ và từ $Y$ sang $X$ dọc theo các cạnh của $M$, và thăm mỗi đỉnh của $Y$ nhiều nhất một lần
4. $\quad$ nếu phép tìm kiếm tới được một đỉnh tự do của $Y$, đổi $M$ dọc theo đường đi từ $u$ tới đỉnh đó
5. trả về $M$
:::

::: lean alg:bipartite-matching
:::

Hàm `Max` của `examples/D1/matching` thực hiện các bước này. Hàm `try` tìm kiếm từ một đỉnh $u$ của $X$. Một đỉnh kề $v$ kết thúc một đường tăng nếu nó tự do. Trong trường hợp ngược lại, phép tìm kiếm tiếp tục từ bạn ghép của $v$. Khi phép tìm kiếm thành công, phép đệ quy đổi các cạnh trên đường quay về:

```go file=examples/D1/matching/matching.go region=augment
var seen []bool
var try func(u int) bool
try = func(u int) bool { // look for an augmenting path from the left vertex u
    for _, v := range g.Adj[u] {
        if seen[v] {
            continue
        }
        seen[v] = true
        if matchR[v] < 0 || try(matchR[v]) { // v is free, or its partner can move on
            matchL[u], matchR[v] = v, u
            return true
        }
    }
    return false
}
for u := 0; u < g.L; u++ {
    seen = make([]bool, g.R)
    if try(u) {
        size++
    }
}
```

Mỗi phép tìm kiếm xét mỗi cạnh nhiều nhất một lần, nên nó mất thời gian tỉ lệ với $n + m$ với $n$ đỉnh và $m$ cạnh. Toàn bộ thuật toán mất thời gian tỉ lệ với $n (n + m)$.

::: theorem thm:match-bipartite-correct (Thuật toán là đúng) {lean="none: needs the other direction of Berge's theorem and an invariant of the search in `matchBipartite`; the proof is long"}
Với một đồ thị hai phía, @alg:bipartite-matching trả về một cặp ghép lớn nhất.
:::

::: proof
Theo @prop:match-switch, $M$ luôn là một cặp ghép. Theo @thm:berge, chỉ cần chứng minh rằng khi kết thúc không có đường tăng nào. Một đường như vậy sẽ nối một đỉnh tự do của $X$ với một đỉnh tự do của $Y$, vì một đường đi có số cạnh lẻ trong một đồ thị hai phía thì đổi phía. Một đỉnh của $X$ tự do khi kết thúc đã tự do vào lúc phép tìm kiếm từ nó thất bại. Vậy chỉ cần chứng minh điều sau. Cho $M$ không có đường tăng nào bắt đầu tại $u \in X$, và cho $P$ là một đường tăng từ một đỉnh khác $x' \in X$ tới $y' \in Y$. Khi đó cặp ghép mới $M' = M \mathbin{\triangle} E(P)$ không có đường tăng nào bắt đầu tại $u$.

Giả sử $Q$ là một đường tăng đối với $M'$ từ $u$. Đường đi $Q$ gặp $P$, vì nếu không thì mọi cạnh của nó có cùng trạng thái đối với $M$ và $M'$, và $Q$ sẽ là đường tăng đối với $M$. Cho $w$ là đỉnh đầu tiên của $Q$ nằm trên $P$. Mỗi đỉnh của $P$ được $M'$ phủ bởi một cạnh của $P$. Nếu $w$ nằm trong $X$ thì $Q$ sẽ đi vào $w$ dọc theo cạnh của $M'$ tại $w$, là cạnh nằm trên $P$, và một đỉnh trước đó của $Q$ sẽ nằm trên $P$. Vậy $w \in Y$, và $Q$ đi vào $w$ dọc theo một cạnh nằm ngoài $M'$ và ngoài $P$, nên nằm ngoài $M$. Nếu $w \ne y'$ thì cạnh của $P$ từ $w$ hướng về $y'$ nằm trong $M$. Vậy phần của $Q$ từ $u$ tới $w$, tiếp theo là phần của $P$ từ $w$ tới $y'$, là một đường đi luân phiên đối với $M$. Đầu mút $y'$ của nó tự do đối với $M$, và $u$ tự do đối với $M$, vì $M'$ phủ mọi đỉnh mà $M$ phủ. Vậy đó là một đường tăng đối với $M$ từ $u$, mâu thuẫn.
:::

Năm 1973 Hopcroft và Karp đã tìm ra một phương pháp nhanh hơn [@hopcroft1973]. Mỗi vòng tìm nhiều đường tăng ngắn nhất không có đỉnh chung và đổi dọc theo tất cả các đường đó. Chỉ cần khoảng $2 \sqrt{n}$ vòng, nên thời gian tỉ lệ với $m \sqrt{n}$.

## Một phủ đỉnh từ lần tìm kiếm cuối cùng

Khi thuật toán dừng, các lần tìm kiếm cuối cùng cũng cho một chứng minh rằng cặp ghép là lớn nhất. Cho $Z$ là tập các đỉnh mà một đường đi luân phiên từ một đỉnh tự do nào đó của $X$ đi tới được, kể cả các đỉnh tự do của $X$. Cho
$$ C = (X \setminus Z) \cup (Y \cap Z) , \qquad S = X \cap Z . $$

::: proposition prop:match-cover-from-search (Phép tìm kiếm cho một phủ đỉnh và một tập Hall) {lean="none: needs the state of the last search of `matchBipartite`; the proof is long"}
Cho $M$ là một cặp ghép lớn nhất của một đồ thị hai phía. Khi đó $C$ là một phủ đỉnh với $\lvert C \rvert = \lvert M \rvert$. Ngoài ra $N(S) = Y \cap Z$, và $\lvert S \rvert - \lvert N(S) \rvert$ là số đỉnh tự do của $X$.
:::

::: proof
Một đỉnh $y \in Y \cap Z$ được $M$ phủ, vì nếu không thì đường đi tới nó là một đường tăng. Bạn ghép của nó được tới ngay sau đó, nên nằm trong $Z$. Một đỉnh của $X \cap Z$ được $M$ phủ thì được tới từ bạn ghép của nó, vì các đường đi chỉ quay lại $X$ dọc theo các cạnh của $M$. Vậy các cạnh của $M$ ghép $Y \cap Z$ với các đỉnh được phủ của $S$, và $\lvert S \rvert - \lvert Y \cap Z \rvert$ là số đỉnh tự do của $X$.

Cho $xy$ là một cạnh với $x \in S$. Nếu $xy \notin M$ thì đường đi tới $x$ đi tiếp tới $y$, nên $y \in Z$. Nếu $xy \in M$ thì $y \in Z$ theo đoạn văn ở trên. Vậy mỗi cạnh có đầu mút trong $X \setminus Z$ hoặc trong $Y \cap Z$, và $C$ là một phủ đỉnh. Ngoài ra $N(S) \subseteq Y \cap Z$, và bao hàm thức kia đúng vì mỗi đỉnh của $Y \cap Z$ được tới từ một đỉnh của $S$.

Mỗi đỉnh tự do của $X$ nằm trong $Z$, nên mỗi đỉnh của $C$ được $M$ phủ. Không cạnh nào của $M$ có cả hai đầu mút trong $C$, vì bạn ghép của một đỉnh của $Y \cap Z$ nằm trong $Z$. Vậy ánh xạ gửi mỗi đỉnh của $C$ tới cạnh của $M$ chứa nó là đơn ánh, và $\lvert C \rvert \le \lvert M \rvert$, và @prop:match-weak-duality cho dấu bằng.
:::

Vậy thuật toán cho một chứng minh thứ hai của @thm:konig. Nó cũng trả lời @pit:match-hall-all-sets: khi $M$ không phủ $X$, tập $S$ có ít đỉnh kề hơn số phần tử. Hàm `Cover` của `examples/D1/matching` tính $Z$ bằng một phép tìm kiếm theo chiều sâu thứ hai từ mọi đỉnh tự do của $X$, và trả về $C$.


Trong @fig:matching chỉ có $x_5$ là tự do trong $X$. Các đường đi luân phiên từ $x_5$ tới được $y_1$ và $y_3$, rồi tới các bạn ghép $x_4$ và $x_2$ của chúng, và không tới thêm đỉnh nào nữa. Vậy $S = \{x_2, x_4, x_5\}$, như trong @fig:hall-violator, và $C = \{x_1, x_3, y_1, y_3\}$, như trong @fig:konig-cover.

::: pitfall pit:match-odd-cycles (Phép tìm kiếm cần một đồ thị hai phía)
@thm:berge đúng với mọi đồ thị, nhưng phép tìm kiếm của @alg:bipartite-matching thì không. Lấy chu trình $(r, a, b, c, d)$, một đỉnh thêm $f$ kề với $a$, và $M = \{ab, cd\}$. Đường đi $(r, d, c, b, a, f)$ là một đường tăng. Một phép tìm kiếm từ $r$ thăm $a$ trước sẽ đi tiếp tới $b$, $c$ và $d$, rồi dừng lại, vì $a$ đã được thăm. Trong một chu trình lẻ, một đỉnh có thể được tới ở cả một vị trí lẻ và một vị trí chẵn của một đường đi. Edmonds giải quyết điều này năm 1965: thuật toán của ông co một chu trình lẻ như vậy, gọi là một [bông hoa]{.idx}, thành một đỉnh [@edmonds1965].
:::

::: check chk:match-augmenting
1. Trong @fig:augmenting-path, hãy tìm một đường tăng thứ hai đối với cặp ghép tham lam, và cặp ghép sau phép đổi dọc theo đường đó.
2. Trong đường đi $P_6 = (v_1, \dots, v_6)$ cho $M = \{v_2 v_3, v_4 v_5\}$. Hãy tìm một đường tăng, và chứng minh rằng $M$ là tối đại nhưng không lớn nhất.
3. Chạy @alg:bipartite-matching trên $K_{3,3}$ với các đỉnh của $X$ theo thứ tự $x_1, x_2, x_3$ và mỗi danh sách đỉnh kề theo thứ tự $y_1, y_2, y_3$. Thuật toán trả về cặp ghép nào?
:::
