---
title: Đường đi Euler và chu trình Euler
source: content/D1-discrete-mathematics/10-connectivity/05-eulerian-trails.md
source_hash: "8ffb821d"
translator: agent
reviewed_by: ""
---

Chương 9 đã chỉ ra vì sao không có hành trình nào đi qua mỗi cây cầu ở Königsberg đúng một lần: một hành trình như vậy buộc mọi đỉnh, trừ hai đỉnh, phải có bậc chẵn. Mục này chứng minh chiều ngược lại, điều mà Euler đã phát biểu và Hierholzer đã chứng minh, và biến chứng minh đó thành một thuật toán. Mục này làm việc với đa đồ thị, vì Königsberg cần đến chúng, và một khuyên cộng thêm 2 vào bậc của đỉnh của nó.

## Định lý Euler

::: definition def:eulerian-trail (Đường đi Euler)
Một **đường đi Euler** trong một đa đồ thị $G$ là một đường đi không lặp cạnh dùng mỗi cạnh của $G$ đúng một lần. Một đường đi Euler khép kín là một **chu trình Euler**.
:::

::: lean def:eulerian-trail
:::

Lập luận về tính chẵn lẻ của @sec:graphs-as-models cho thấy hai sự kiện. Nếu $G$ có một chu trình Euler, mọi đỉnh đều có bậc chẵn. Nếu $G$ có một đường đi Euler từ $x$ tới $y \ne x$, thì $x$ và $y$ có bậc lẻ và mọi đỉnh khác có bậc chẵn. Định lý nói rằng với các đa đồ thị liên thông, các điều kiện này cũng là đủ.

::: theorem thm:euler-trail (Định lý Euler) {lean="none: thư viện này chỉ có định lý cho đơn đồ thị, chưa có cho đa đồ thị của mục này"}
Cho $G$ là một đa đồ thị liên thông có ít nhất một cạnh.

1. $G$ có một chu trình Euler khi và chỉ khi mọi đỉnh của $G$ đều có bậc chẵn.
2. $G$ có một đường đi Euler không khép kín khi và chỉ khi có đúng hai đỉnh của $G$ có bậc lẻ. Mỗi đường đi như vậy bắt đầu tại một trong hai đỉnh đó và kết thúc tại đỉnh kia.
:::

::: proof
Lập luận về tính chẵn lẻ cho chiều “chỉ khi” trong cả hai phần. Với chiều “khi” trong phần 1, ta dùng [[strong-induction|quy nạp mạnh]] theo số cạnh $m$. Giả sử mọi bậc đều chẵn, và bắt đầu một hành trình tại một đỉnh $v$ có cạnh. Ở mỗi bước, đi theo một cạnh mà hành trình chưa dùng, chừng nào còn một cạnh như vậy. Hành trình dừng lại sau nhiều nhất $m$ bước. Nó không thể dừng tại một đỉnh $w \ne v$. Mỗi lần đi qua $w$ trước đó dùng hai cạnh tại $w$, và lần tới cuối cùng dùng thêm một cạnh. Vì vậy một số lẻ các cạnh tại $w$ đã được dùng, và vì $\deg(w)$ chẵn, còn một cạnh tại $w$ chưa được dùng. Vì vậy hành trình dừng tại $v$, và nó là một đường đi không lặp cạnh khép kín $C$.

Nếu $C$ dùng tất cả các cạnh, nó là một chu trình Euler. Nếu không, gọi $H$ là $G$ bỏ đi các cạnh của $C$. Mỗi đỉnh mất một số chẵn cạnh, nên mọi bậc trong $H$ đều chẵn. Mỗi thành phần của $H$ có cạnh thì có ít hơn $m$ cạnh, nên theo giả thiết quy nạp nó có một chu trình Euler. Mỗi thành phần $K$ như vậy có một đỉnh chung với $C$. Để thấy điều này, lấy một đường đi trong $G$ từ $v$ tới một đỉnh của $K$, và gọi $w$ là đỉnh cuối cùng của nó nằm trên $C$. Sau $w$, đường đi chỉ dùng các cạnh của $H$, nên $w$ nằm trong $K$. Tại một đỉnh chung $u$, chèn chu trình của thành phần đó vào $C$: đi theo $C$ tới $u$, rồi đi hết vòng chu trình quay về $u$, rồi đi theo phần còn lại của $C$. Làm điều này với mỗi thành phần, và kết quả là một chu trình Euler của $G$.

Với chiều “khi” trong phần 2, gọi $x$ và $y$ là hai đỉnh có bậc lẻ. Thêm một cạnh mới $xy$, là cạnh thứ hai nếu $xy$ đã là một cạnh. Đa đồ thị mới liên thông và mọi bậc của nó đều chẵn, nên theo phần 1 nó có một chu trình Euler. Cho chu trình bắt đầu bằng cạnh mới, đi từ $y$ tới $x$, và bỏ bước đầu tiên này. Phần còn lại là một đường đi Euler của $G$ từ $x$ tới $y$.
:::

Phần 2 là lý do mục này làm việc với đa đồ thị: cạnh được thêm vào có thể là cạnh thứ hai giữa $x$ và $y$. Ở Königsberg cả bốn đỉnh đều có bậc lẻ, nên Königsberg không có chu trình Euler mà cũng không có đường đi Euler.

::: example ex:conn-nikolaus (Vẽ ngôi nhà bằng một nét)
Vẽ một hình vuông với các góc $1, 2, 3, 4$ theo thứ tự quanh nó, 1 và 2 ở dưới, cả hai đường chéo $13$ và $24$, và một mái nhà với đỉnh trên cùng 5 nối với 3 và 4. Bạn có thể vẽ ngôi nhà mà không nhấc bút và không vẽ đường nào hai lần không? Các bậc là $3, 3, 4, 4, 2$. Có đúng hai bậc lẻ, nên có một đường đi Euler, và nó bắt đầu tại 1 hoặc 2 và kết thúc tại đỉnh kia. Một đường đi như vậy là $(1, 2, 4, 3, 1, 4, 5, 3, 2)$. Bắt đầu tại 3, 4 hoặc 5 thì không bao giờ thành công.
:::

## Thuật toán Hierholzer

Chứng minh chính là một thuật toán. Đi cho tới khi bị kẹt, rồi tìm một đỉnh trên đường đi khép kín còn một cạnh chưa dùng, đi tiếp từ đó, và chèn đường đi khép kín mới vào đường đi cũ. @fig:euler-circuit cho thấy thuật toán trên $K_5$, nơi mọi bậc đều bằng 4.

::: algorithm alg:hierholzer (Chu trình Euler)
1. từ một đỉnh $v$ có cạnh, đi theo các cạnh chưa dùng cho tới khi bị kẹt; gọi đường đi không lặp cạnh khép kín đó là $C$
2. trong khi có một đỉnh $u$ của $C$ còn một cạnh chưa dùng:
3. $\quad$ đi từ $u$ theo các cạnh chưa dùng cho tới khi bị kẹt, điều này xảy ra tại $u$
4. $\quad$ chèn đường đi khép kín này vào $C$ tại $u$
:::

::: lean alg:hierholzer
:::

::: figure fig:euler-circuit {fig=d1-euler-circuit width=0.95}
Thuật toán Hierholzer trên $K_5$. Bên trái: từ 0, hành trình $(0, 1, 2, 0, 3, 4, 0)$ bị kẹt tại 0. Ở giữa: bốn cạnh chưa dùng tạo thành đường đi khép kín $(1, 3, 2, 4, 1)$ từ đỉnh 1 của đường đi thứ nhất. Bên phải: chèn đường đi thứ hai vào đường đi thứ nhất tại 1 cho chu trình Euler $(0, 1, 3, 2, 4, 1, 2, 0, 3, 4, 0)$.
:::

Một chương trình thực hiện việc ghép nối bằng một ngăn xếp. Ngăn xếp giữ hành trình hiện tại. Khi đỉnh ở đỉnh ngăn xếp còn một cạnh chưa dùng, hành trình đi theo cạnh đó, và đầu mút mới được đưa vào ngăn xếp. Khi đỉnh ở đỉnh ngăn xếp bị kẹt, nó được chuyển sang danh sách đầu ra. Đầu ra nhận chu trình theo thứ tự ngược, và một đỉnh rời ngăn xếp sớm chính là chỗ mà một đường đi khép kín về sau được chèn vào.

```go file=examples/D1/euler/euler.go region=hierholzer
stack := []int{start}
var trail []int
for len(stack) > 0 {
    u := stack[len(stack)-1]
    for next[u] < len(inc[u]) && used[inc[u][next[u]]] {
        next[u]++ // skip the edges at u that are used
    }
    if next[u] == len(inc[u]) { // no edge is left at u
        trail = append(trail, u)
        stack = stack[:len(stack)-1]
        continue
    }
    e := inc[u][next[u]]
    used[e] = true
    stack = append(stack, other(e, u)) // walk on along e
}
```

Ở đây `inc[u]` liệt kê số hiệu các cạnh tại $u$, và `next[u]` bỏ qua các cạnh đã dùng, nên mỗi cạnh được xét một số lần cố định. Thời gian chạy tỉ lệ với $n + m$. Hàm `Trail` trước hết đếm các đỉnh có bậc lẻ. Khi có hai đỉnh như vậy, nó bắt đầu tại một trong hai đỉnh đó, và cùng vòng lặp đó cho một đường đi Euler. Cuối cùng nó kiểm tra rằng đầu ra có $m + 1$ đỉnh. Một đầu ra ngắn hơn có nghĩa là một số cạnh nằm trong một thành phần khác.

::: pitfall pit:conn-euler-connected (Các cạnh phải liên thông)
Điều kiện về bậc không đủ cho một đồ thị có hai thành phần có cạnh: hai tam giác rời nhau có mọi bậc đều chẵn nhưng không có chu trình Euler. Các đỉnh cô lập không gây hại gì, vì một đường đi không lặp cạnh không bao giờ cần đi qua chúng. Vì vậy điều kiện chính xác là mọi cạnh đều nằm trong cùng một thành phần.
:::

::: check chk:conn-euler
1. Với những $n$ nào thì $K_n$ có một chu trình Euler? Với những $p$ và $q$ nào thì $K_{p,q}$ có?
2. Đồ thị Petersen có đường đi Euler không? $Q_4$ có chu trình Euler không?
3. Một đồ thị liên thông có đúng bốn đỉnh bậc lẻ. Số đường đi không lặp cạnh nhỏ nhất mà cùng nhau dùng mỗi cạnh đúng một lần là bao nhiêu?
:::
