---
title: Thuật toán bông hoa của Edmonds
source: content/D3-graph-theory/02-general-matchings/06-gmat-blossom.md
source_hash: "8563f8aa"
translator: agent
reviewed_by: ""
---

Edmonds sửa phép tìm kiếm của D1 vào năm 1965 [@edmonds1965]. Khi phép tìm kiếm gặp một chu trình lẻ, nó co chu trình thành một đỉnh và đi tiếp. Mục này dựng thuật toán và chứng minh nó đúng bằng một rào chắn.

## Rừng xen kẽ

Phép tìm kiếm phát triển các cây từ mọi đỉnh tự do cùng một lúc. Mỗi đỉnh của một cây là chẵn hoặc lẻ, theo khoảng cách của nó tới gốc.

::: definition def:gmat-alternating-tree (Rừng xen kẽ)
Cho $M$ là một cặp ghép của $G$. Một **rừng xen kẽ** đối với $M$ là một rừng $F$ trong $G$ có các tính chất sau. Mỗi cây của $F$ chứa đúng một đỉnh tự do, là gốc của nó. Một đỉnh ở khoảng cách chẵn tới gốc của nó là chẵn, và một đỉnh ở khoảng cách lẻ là lẻ. Mỗi đỉnh lẻ có đúng hai đỉnh kề trong $F$: đỉnh cha của nó, và bạn cặp của nó trong $M$ là con duy nhất của nó. Một cây của $F$ là một **cây xen kẽ**.
:::

::: lean def:gmat-alternating-tree
:::

Trong một cây xen kẽ, đường đi từ gốc tới một đỉnh bất kỳ là xen kẽ. Nó bắt đầu bằng một cạnh nằm ngoài $M$, và nó tới mỗi đỉnh chẵn khác gốc bằng một cạnh của $M$. @fig:gmat-alternating-tree cho thấy một rừng có hai cây.

::: figure fig:gmat-alternating-tree {fig=d3-gmat-alternating-tree width=0.55}
Một rừng xen kẽ với các gốc $r$ và $r'$. Các đỉnh chẵn được tô đặc, các đỉnh lẻ để rỗng, và các cạnh đậm nằm trong $M$. Cạnh nét đứt $b_3 b_4$ nối các đỉnh chẵn của hai cây. Cạnh nét đứt $b_1 b_3$ nối các đỉnh chẵn của một cây.
:::

Phép tìm kiếm lấy một đỉnh chẵn $u$ và một cạnh $uv$ nằm ngoài $M$. Có bốn trường hợp.

- Đỉnh $v$ không nằm trong rừng. Khi đó $v$ được phủ, $v$ trở thành lẻ với cha là $u$, và bạn cặp của nó trở thành chẵn.
- Đỉnh $v$ lẻ. Khi đó cạnh này không cho gì mới.
- Đỉnh $v$ chẵn trong một cây khác. Đường đi trên cây từ gốc của $u$ tới $u$, cạnh $uv$, và đường đi trên cây từ $v$ tới gốc của nó tạo thành một đường tăng. Trong @fig:gmat-alternating-tree, cạnh $b_3 b_4$ cho $r\,a_2\,b_2\,a_3\,b_3\,b_4\,a_4\,r'$.
- Đỉnh $v$ chẵn trong cùng một cây. Các đường đi trên cây từ $u$ và $v$ gặp nhau tại một đỉnh chẵn $b$, và cùng với cạnh $uv$ chúng khép lại một chu trình lẻ. Trong @fig:gmat-alternating-tree, cạnh $b_1 b_3$ khép lại $r\,a_1\,b_1\,b_3\,a_3\,b_2\,a_2\,r$.

Trường hợp cuối là trường hợp mà phép tìm kiếm trên đồ thị hai phía không bao giờ gặp. Trong một đồ thị hai phía, hai đỉnh chẵn nằm cùng một phía và không kề nhau.

## Bông hoa và phép co

::: definition def:gmat-blossom (Bông hoa)
Cho $M$ là một cặp ghép của $G$. Một **bông hoa** đối với $M$ là một chu trình lẻ $B$ của $G$ có $(\lvert B \rvert - 1)/2$ cạnh nằm trong $M$. Đế của nó là đỉnh duy nhất của $B$ mà các cạnh này bỏ sót. Đồ thị $G/B$ thu được từ $G$ bằng cách co $B$ thành một đỉnh $v_B$, bỏ đi các khuyên và các cạnh song song, và $M/B$ là $M$ bỏ đi các cạnh của $B$.
:::

::: lean def:gmat-blossom
:::

Trong trường hợp cuối ở trên, chu trình lẻ là một bông hoa có đế $b$, và đường đi trên cây từ gốc tới $b$ là cuống của nó. Trong $G/B$, đỉnh $v_B$ thế chỗ của $b$, nên rừng vẫn là một rừng xen kẽ, và $v_B$ chẵn. @fig:gmat-blossom cho thấy một phép tìm kiếm gặp một bông hoa.

::: figure fig:gmat-blossom {fig=d3-gmat-blossom width=0.7}
Phép tìm kiếm từ các đỉnh tự do $r$ và $f$ với $M = \{ub, c_1 c_2, c_3 c_4, hg\}$. Cây của $r$ có các đỉnh lẻ $u$, $c_1$ và $c_4$ và các đỉnh chẵn $b$, $c_2$ và $c_3$. Cạnh $c_2 c_3$ khép lại bông hoa được tô bóng, có đế $b$ và cuống $r\,u\,b$.
:::

::: theorem thm:gmat-shrinking (Bổ đề co) {lean="none: needs the contraction of a blossom and alternating paths; the proof is long"}
Cho $B$ là một bông hoa đối với $M$ có đế $b$ tự do, hoặc được nối với một đỉnh tự do bằng một đường đi xen kẽ có độ dài chẵn chỉ gặp $B$ tại $b$. Khi đó $M$ là một cặp ghép cực đại của $G$ khi và chỉ khi $M/B$ là một cặp ghép cực đại của $G/B$.
:::

::: proof
Nếu $b$ không tự do, đổi $M$ và $M/B$ dọc theo cuống. Cỡ không thay đổi, $B$ vẫn là một bông hoa, và $b$ trở thành tự do. Vậy cho $b$ tự do. Khi đó $v_B$ tự do đối với $M/B$, và mọi cạnh của $M$ tại một đỉnh của $B$ đều nằm trong $B$.

Cho $M/B$ có một đường tăng $P'$ trong $G/B$. Nếu $P'$ tránh $v_B$ thì nó là một đường tăng đối với $M$. Ngược lại, $v_B$ là một đầu mút của $P'$, và cạnh đầu tiên của $P'$ đến từ một cạnh $cy$ của $G$ với $c \in B$. Một trong hai đường đi dọc theo $B$ từ $b$ tới $c$ có số cạnh chẵn, và nó kết thúc tại $c$ bằng một cạnh của $M$ trừ khi $c = b$. Nối tiếp bằng $cy$ và phần còn lại của $P'$, nó là một đường tăng đối với $M$.

Ngược lại, cho $M$ có một đường tăng $P$ trong $G$. Nếu $P$ tránh $B$ thì nó là một đường tăng đối với $M/B$. Ngược lại, $b$ là đỉnh tự do duy nhất của $B$, nên có một đầu mút $x$ của $P$ nằm ngoài $B$. Cho $c$ là đỉnh đầu tiên của $B$ trên $P$ tính từ $x$. Cạnh của $P$ đi vào $c$ đến từ bên ngoài $B$, nên nó không nằm trong $M$. Trong $G/B$, phần của $P$ từ $x$ tới $c$ trở thành một đường đi từ $x$ tới đỉnh tự do $v_B$ kết thúc bằng một cạnh nằm ngoài $M/B$. Nó là một đường tăng đối với $M/B$. Bây giờ định lý Berge (@thm:berge) cho cả hai chiều.
:::

@fig:gmat-shrink cho thấy phép co và phép nâng cho bông hoa của @fig:gmat-blossom.

::: figure fig:gmat-shrink {fig=d3-gmat-shrink width=1.0}
Bên trái: đồ thị $G/B$ cho bông hoa của @fig:gmat-blossom. Cạnh $c_1 h$ đã trở thành $v_B h$, và phép tìm kiếm tìm ra đường tăng $r\,u\,v_B\,h\,g\,f$. Bên phải: đường đi được nâng lên $G$. Nó đi vào $B$ tại $c_1$ và đi vòng theo phía có độ dài chẵn tới đế $b$.
:::

## Thuật toán

Thuật toán phát triển một rừng, co mỗi bông hoa mà nó gặp, và dừng một vòng tại đường tăng đầu tiên.

::: algorithm alg:gmat-blossom (Thuật toán bông hoa của Edmonds)
1. bắt đầu với một cặp ghép bất kỳ $M$, chẳng hạn $M = \emptyset$
2. lấy mỗi đỉnh tự do làm gốc của một cây; các gốc là chẵn và chờ trong một hàng đợi
3. khi hàng đợi còn khác rỗng, lấy một đỉnh chẵn $u$ ra khỏi nó; với mỗi cạnh $uv$ mà $v$ nằm ngoài bông hoa của $u$ và $v$ không phải là bạn cặp của $u$:
4. $\quad$ nếu $v$ không nằm trong rừng: cho $v$ là lẻ và bạn cặp $w$ của nó là chẵn, và đưa $w$ vào hàng đợi
5. $\quad$ nếu $v$ chẵn trong một cây khác: đổi $M$ dọc theo đường tăng, được nâng qua các bông hoa, và quay về bước 2
6. $\quad$ nếu $v$ chẵn trong cùng một cây: co bông hoa mà $uv$ khép lại; các đỉnh lẻ của nó trở thành chẵn và vào hàng đợi
7. trả về $M$; các đỉnh lẻ tạo thành một rào chắn
:::

Chương trình không dựng $G/B$. Nó gán cho mỗi đỉnh một đế, là đế của bông hoa lớn nhất chứa nó. Hai đỉnh nằm trong cùng một đỉnh đã co đúng khi chúng có cùng đế. Đây là vòng lặp tìm kiếm của `examples/D3/blossom`:

```go file=examples/D3/blossom/blossom.go region=search
for len(s.queue) > 0 {
    u := s.queue[0]
    s.queue = s.queue[1:]
    for _, v := range s.g.Neighbors(u) {
        switch {
        case s.base[u] == s.base[v] || s.mate[u] == v:
            continue
        case s.even[v] && s.root[v] != s.root[u]:
            return u, v
        case s.even[v]:
            s.shrink(u, v)
        case s.root[v] == -1: // v is not in the forest yet, so it is matched
            w := s.mate[v]
            s.parent[v], s.root[v], s.root[w], s.even[w] = u, s.root[u], s.root[u], true
            s.queue = append(s.queue, w)
        }
    }
}
```

Hàm `shrink` tìm đế như là đế chung đầu tiên trên các đường đi từ $u$ và $v$ tới gốc. Nó ghi lại các con trỏ cha quanh chu trình, để về sau `flip` có thể nâng một đường tăng qua bông hoa. Trong @fig:gmat-blossom, lúc đầu hàng đợi chứa $r$ và $f$. Đỉnh $b$ làm $c_1$ và $c_4$ thành lẻ, rồi $c_2$ tìm thấy đỉnh chẵn $c_3$ trong chính cây của nó. Sau phép co, $c_1$ là chẵn, và cạnh của nó tới đỉnh chẵn $h$ của cây của $f$ cho đường đi của @fig:gmat-shrink.

::: theorem thm:gmat-blossom-correct (Thuật toán bông hoa là đúng) {lean="none: a statement about the blossom algorithm, and Mathlib has no model of it"}
@alg:gmat-blossom trả về một cặp ghép cực đại $M$. Tập $A$ các đỉnh lẻ của rừng cuối cùng của nó là một rào chắn.
:::

::: proof
Mỗi phép đổi diễn ra dọc theo một đường tăng của $G$, nhờ phép nâng trong chứng minh của @thm:gmat-shrinking, nên $M$ tăng thêm một cạnh. Sau nhiều nhất $n/2$ vòng, có một vòng kết thúc với hàng đợi rỗng.

Xét rừng cuối cùng. Mỗi đỉnh chẵn đã được quét sau khi nó trở thành chẵn. Vậy mỗi cạnh tại một đỉnh chẵn $u$ đi tới một đỉnh lẻ hoặc vào bông hoa của $u$. Nếu không, lần quét sau đó đã thêm một đỉnh, tăng cặp ghép hoặc co. Vậy mỗi đỉnh chẵn đã co, và mỗi đỉnh chẵn không nằm trong bông hoa nào, là một thành phần liên thông của $G - A$. Nó có số đỉnh lẻ, vì một bông hoa co một số lẻ phần, mỗi phần có số đỉnh lẻ.

Trong rừng đã co, mỗi đỉnh lẻ có một con, là đỉnh chẵn. Mỗi đỉnh chẵn trừ gốc có một cha lẻ. Vậy số đỉnh chẵn bằng $\lvert A \rvert$ cộng số cây, và mỗi đỉnh tự do có một cây. Vậy $\operatorname{odd}(G - A) - \lvert A \rvert \ge n - 2\lvert M \rvert$. Theo @prop:gmat-deficiency-parity, đẳng thức xảy ra, và @cor:gmat-barrier-maximum cho thấy $M$ là cực đại và $A$ là một rào chắn.
:::

Một vòng quét mỗi cạnh nhiều nhất hai lần. Một phép co tốn thời gian tỉ lệ với $n$ và bỏ đi ít nhất hai đỉnh của đồ thị đã co, nên một vòng có nhiều nhất $n/2$ phép co. Một vòng tốn thời gian tỉ lệ với $n^2 + m$, và thuật toán tốn thời gian tỉ lệ với $n^3$. Bài kiểm thử của `examples/D3/blossom` kiểm tra `Max` trên 3000 đồ thị ngẫu nhiên có nhiều nhất 12 đỉnh bằng cách so với một phép tìm kiếm qua mọi cặp ghép, và trên 500 đồ thị hai phía bằng cách so với `examples/D1/matching`.

## Các tập Gallai-Edmonds từ một lần tìm kiếm

Lần tìm kiếm cuối cùng cũng cho các tập của @thm:gmat-gallai-edmonds.

::: algorithm alg:gmat-gallai-edmonds (Các tập Gallai-Edmonds từ một cặp ghép cực đại)
1. phát triển rừng của @alg:gmat-blossom một lần từ một cặp ghép cực đại $M$; nó không tìm thấy đường tăng nào
2. trả về $D$ = các đỉnh chẵn, $A$ = các đỉnh lẻ, và $C$ = các đỉnh nằm ngoài rừng
:::

Bên trong một bông hoa, mỗi đỉnh $c$ có một đường đi xen kẽ độ dài chẵn tới đế, dọc theo phía chẵn, và với các bông hoa lồng nhau điều này vẫn đúng theo quy nạp. Vậy mỗi đỉnh chẵn $v$ có một đường đi xen kẽ độ dài chẵn từ gốc của nó. Phép đổi dọc theo đường đi đó cho một cặp ghép cực đại bỏ sót $v$, nên $v \in D$.

Các đỉnh lẻ tạo thành một rào chắn $A'$. Theo @cor:gmat-barrier-maximum, mọi cặp ghép cực đại phủ $A'$ và các đỉnh nằm ngoài rừng. Các đỉnh này được ghép với nhau và không có đỉnh kề chẵn nào, nên chúng tạo thành các thành phần chẵn của $G - A'$. Vậy $D$ là tập các đỉnh chẵn. Mỗi đỉnh lẻ có một cha chẵn, nên $A'$ là tập các đỉnh kề của $D$ nằm ngoài $D$. Trong @fig:gmat-gallai-edmonds, phép tìm kiếm từ $d_1$, đỉnh bị một cặp ghép cực đại bỏ sót, trả về các tập của hình. Hàm `GallaiEdmonds` làm việc này, và bài kiểm thử của nó kiểm tra bốn phần của @thm:gmat-gallai-edmonds trên các đồ thị ngẫu nhiên.

::: check chk:gmat-blossom
1. Trong @fig:gmat-alternating-tree, những đỉnh nào của bông hoa do $b_1 b_3$ khép lại là lẻ trước phép co?
2. Vì sao một bông hoa có số đỉnh lẻ trong mỗi vòng, kể cả sau khi nó hấp thụ các bông hoa khác?
3. Nâng đường đi $r\,u\,v_B\,h\,g\,f$ của @fig:gmat-shrink nếu $h$ kề với $c_4$ thay cho $c_1$.
:::
