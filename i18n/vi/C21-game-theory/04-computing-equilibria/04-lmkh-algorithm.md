---
title: "Thuật toán Lemke-Howson"
source: content/C21-game-theory/04-computing-equilibria/04-lmkh-algorithm.md
source_hash: "b5e23a7f"
translator: agent
reviewed_by: ""
---

Cặp $(0, 0)$ là đủ nhãn, và @lem:lmkh-simple cho biết cách đi dọc theo một cạnh của $P$ hoặc $Q$. Thuật toán của Lemke và Howson [@lemke1964] ghép hai sự kiện này. Nó bỏ một nhãn, rồi nó đi từ đỉnh này sang đỉnh khác và giữ mọi nhãn khác, cho đến khi nhãn bị thiếu trở lại. Trong mục này, trò chơi $(A, B)$ là không suy biến, $A > 0$ và $B > 0$, và $[m + n] = \{ 1, \dots, m + n \}$.

::: algorithm alg:lmkh-lemke-howson (Thuật toán Lemke-Howson) {lean="none: thuật toán không được hình thức hóa"}
Đầu vào: một trò chơi $m \times n$ không suy biến $(A, B)$ với $A, B > 0$, và một nhãn $k \in [m + n]$.
1. đặt $(u, v) = (0, 0)$ và $\ell = k$; cho $R$ là $P$ nếu $k \le m$ và là $Q$ nếu ngược lại
2. lặp:
3. | trong $R$, bỏ nhãn $\ell$: dời $u$ (nếu $R = P$) hoặc $v$ (nếu $R = Q$) dọc theo cạnh của @lem:lmkh-simple, phần 3, đến đỉnh tiếp theo
4. | cho $\ell$ là nhãn mới của đỉnh đó, và cho $R$ là đa diện lồi kia
5. cho đến khi $\ell = k$
6. trả về $\bar x = u / \mathbf 1^{\mathsf T} u$ và $\bar y = v / \mathbf 1^{\mathsf T} v$
:::

Nhãn $\ell$ của bước 4 là một nhãn trùng. Trước bước dời, mọi nhãn khác $k$ là một nhãn của $u$ hoặc của $v$. Nhãn mới không phải là nhãn của đỉnh vừa dời, vì nó mới ở đó, nên nếu $\ell \ne k$ thì nó là một nhãn của đỉnh kia. Bước 3 của vòng tiếp theo bỏ nó ở đó. Ta gọi phương pháp này là **thuật toán Lemke-Howson**. Để chứng minh rằng nó dừng tại một cân bằng, ta xét mọi cặp mà nó có thể đi qua.

::: theorem thm:lmkh-lemke-howson (Lemke và Howson) {lean="none: định lý không được hình thức hóa"}
Cho $(A, B)$ không suy biến với $A, B > 0$, và cho $k \in [m + n]$. Cho $G_k$ là đồ thị có các nút là các cặp $(u, v)$ gồm một đỉnh của $P$ và một đỉnh của $Q$ với
$$ L(u) \cup L(v) \supseteq [m + n] \setminus \{ k \} . $$
Nối $(u, v)$ với $(u', v)$ nếu $u'$ là đầu kia của cạnh của $P$ bỏ một nhãn $h$ tại $u$ và $(L(u) \setminus \{ h \}) \cup L(v) \supseteq [m + n] \setminus \{ k \}$. Nối $(u, v)$ với $(u, v')$ theo cùng cách trong $Q$. Khi đó $(0, 0)$ và các cặp đủ nhãn có bậc $1$ trong $G_k$, và mọi nút khác có bậc $2$. Vậy các nút bậc $1$ là các đầu mút của các đường đi, và @alg:lmkh-lemke-howson đi theo đường đi xuất phát từ $(0, 0)$. Nó dừng sau hữu hạn bước tại một cặp đủ nhãn $(u, v) \ne (0, 0)$, và $(\bar x, \bar y)$ là một cân bằng Nash.
:::

::: proof
Trước hết, các phép nối là đối xứng. Cho cạnh bỏ $h$ tại $u$ kết thúc tại $u'$, nơi nhãn mới là $h'$. Các điểm của cạnh là các điểm của $P$ có các nhãn $L(u) \setminus \{ h \} = L(u') \setminus \{ h' \}$. Vậy nó cũng là cạnh bỏ $h'$ tại $u'$, và điều kiện nối là như nhau ở cả hai đầu. Theo @lem:lmkh-simple, phần 3, tại một đỉnh $u$, mỗi nhãn $h \in L(u)$ cho đúng một cạnh, và các nhãn khác nhau cho các cạnh khác nhau, vì các cạnh mang các tập nhãn khác nhau.

Cho $(u, v)$ là một nút. Theo @lem:lmkh-simple, phần 2, $u$ có đúng $m$ nhãn và $v$ có đúng $n$ nhãn. Một phép nối tại $(u, v)$ bỏ một nhãn $h$ của $u$ hoặc của $v$, và nó được phép khi và chỉ khi $h = k$ hoặc $h$ là một nhãn của cả $u$ và $v$. Nếu không, $h$ là một nhãn khác $k$ mà cặp mới thiếu.

Cho $(u, v)$ là đủ nhãn. Khi đó $m + n$ nhãn, tính cả bội, cho cả $m + n$ nhãn, nên mỗi nhãn thuộc về đúng một trong hai tập $L(u)$ và $L(v)$. Không nhãn nào là nhãn chung, nên phép nối duy nhất được phép bỏ $k$, trong $P$ nếu $k \in L(u)$ và trong $Q$ nếu $k \in L(v)$. Bậc là $1$. Trường hợp này bao gồm $(0, 0)$.

Cho $(u, v)$ là một nút không đủ nhãn. Khi đó $L(u) \cup L(v) = [m + n] \setminus \{ k \}$, và $m + n$ nhãn, tính cả bội, cho $m + n - 1$ nhãn. Vậy có đúng một nhãn chung $h$, và $h \ne k$. Các phép nối được phép là bỏ $h$ trong $P$ và bỏ $h$ trong $Q$. Đây là hai nút kề khác nhau, nên bậc là $2$.

Đồ thị là hữu hạn, vì $P$ và $Q$ có hữu hạn đỉnh. Đi từ $(0, 0)$ dọc theo $G_k$ và không bao giờ quay lại. Phép đi không bao giờ trở về một nút mà nó đã gặp: nút đầu tiên được gặp lại sẽ có ba cạnh trong phép đi, hoặc sẽ là $(0, 0)$, nút có bậc $1$. Vậy phép đi dừng, và nó dừng tại một nút bậc $1$ khác $(0, 0)$, tức là một cặp đủ nhãn. Theo @prop:lmkh-labels, $(\bar x, \bar y)$ là một cân bằng. Ở mỗi bước, phép đi bỏ nhãn chung, như @alg:lmkh-lemke-howson làm ở bước 3 của nó, nên thuật toán đi theo phép đi này.
:::

Định lý cho một chứng minh rằng một trò chơi không suy biến có một cân bằng, và chứng minh này không dùng định lý điểm bất động nào. Nó cho thêm một sự kiện nữa, mà các chương trước không thấy được.

::: proposition prop:lmkh-odd (Một số lẻ cân bằng) {lean="none: không dự định nối với Lean"}
Một trò chơi hai ma trận không suy biến có một số lẻ cân bằng Nash.
:::

::: proof
Cộng một hằng số vào các lợi ích để $A, B > 0$; điều này không làm thay đổi các cân bằng hay tính không suy biến. Lấy $k = 1$ trong @thm:lmkh-lemke-howson. Tổng các bậc của các nút của $G_1$ bằng hai lần số phép nối, nên nó chẵn, và vậy số nút bậc lẻ là chẵn. Các nút này là $(0, 0)$ và các cặp đủ nhãn khác $(0, 0)$. Mỗi cặp đủ nhãn là một nút. Theo @lem:lmkh-simple, phần 1, các điểm của nó có nhiều nhất $m$ và $n$ nhãn, nên có đúng $m$ và $n$ nhãn, và theo phần 2 chúng là các đỉnh. Theo @prop:lmkh-labels, các cặp đủ nhãn khác $(0, 0)$ tương ứng một-một với các cân bằng. Vậy số cân bằng cộng một là số chẵn.
:::

Trò chơi @eq:lmkh-opening-game có ba cân bằng, và trò chơi @eq:lmkh-example cũng có ba. @prop:sgam-two-by-two-odd đã chứng minh cùng sự kiện này cho các trò chơi $2 \times 2$ bằng cách xét từng trường hợp.

## Các phép xoay trong hai bảng đơn hình

Một chương trình không đi dọc theo các cạnh bằng hình học. Nó dùng các hệ của @sec:lmkh-polytopes,
$$ B^{\mathsf T} x + r = \mathbf 1 , \qquad A y + s = \mathbf 1 , $$
với $x, r, y, s \ge 0$. Các biến $x_i$ và $s_i$ mang nhãn $i$, và $r_j$ và $y_j$ mang nhãn $m + j$. Một đỉnh của $P$ là một cơ sở của hệ thứ nhất, và các nhãn của nó là các biến phi cơ sở của nó. Tại $(0, 0)$, các biến bù $r$ và $s$ là biến cơ sở. Để bỏ một nhãn trong $P$, biến mang nhãn này đi vào cơ sở của hệ thứ nhất. Phép thử tỉ số của @prop:lpsx-ratio-test, không có hàng chi phí, chọn biến đi ra, và phép xoay của @prop:lpsx-pivot cho bảng đơn hình của đỉnh tiếp theo. Nhãn của biến đi ra là nhãn mới. Rồi biến mang nhãn đó đi vào trong hệ kia, và cứ thế tiếp tục. Thuật toán giữ $x_i s_i = 0$ và $r_j y_j = 0$ với mọi nhãn trừ một nhãn, và nó được gọi là phép xoay bù.

Trong một trò chơi không suy biến, giá trị nhỏ nhất của phép thử tỉ số chỉ đạt được một lần, vì nếu có hai tỉ số bằng nhau thì sẽ có một đỉnh với $m + 1$ nhãn. Chương trình còn tách các tỉ số bằng nhau bằng phép thử tỉ số theo thứ tự từ điển, phép thử này mô phỏng một nhiễu nhỏ của vế phải $\mathbf 1$. Lemke và Howson đã đề xuất nó, và với nó, phương pháp cũng chạy được cho các trò chơi suy biến [@vonstengel2002, Section 2.6]. Chương trình dùng số học hữu tỉ chính xác, và đây là vòng lặp chính của nó.

```go file=examples/C21/lemke/lemke.go region=lh
steps := 0
inP := k <= m // the polytope where the next label is dropped
drop := k
for {
    var left int
    if inP {
        e := varP(drop)
        r := P.leaving(e)
        left = labelP(P.basis[r])
        P.pivot(r, e)
    } else {
        e := varQ(drop)
        r := Q.leaving(e)
        left = labelQ(Q.basis[r])
        Q.pivot(r, e)
    }
    steps++
    if left == k { // the missing label is picked up
        break
    }
    drop, inP = left, !inP // the duplicate label is dropped in the other polytope
}
```

## Ví dụ

Với trò chơi @eq:lmkh-example, @fig:lmkh-path cho thấy đường đi với $k = 2$. Ta viết một cặp là $[u \mid v]$. Tại $[0 \mid 0]$, bỏ nhãn $2$ trong $P$: $u$ đi dọc theo trục $x_2$ đến $(0, \frac15, 0)$, với các nhãn $1, 3, 5$. Nhãn mới $5$ cũng là một nhãn của $v = 0$, nên bỏ $5$ trong $Q$: $v$ đi đến $(0, \frac13)$, với các nhãn $3, 4$. Nhãn $3$ là nhãn chung, nên bỏ nó trong $P$: $u$ đi đến $(0, \frac2{11}, \frac1{11})$, với các nhãn $1, 4, 5$. Nhãn $4$ là nhãn chung, nên bỏ nó trong $Q$: $v$ đi đến $(\frac1{10}, \frac3{10})$, với các nhãn $2, 3$. Nhãn $2$ đã trở lại, và cặp này là $E_3$. Bảng cho các đường đi với cả năm nhãn.

| $k$ | Số bước | Điểm cuối | Các đỉnh của $P$ và $Q$ trên đường đi |
| --- | --- | --- | --- |
| $1$ | $2$ | $E_1$ | $u = (\frac15, 0, 0)$, rồi $v = (\frac16, 0)$ |
| $2$ | $4$ | $E_3$ | như trong phần chính văn |
| $3$ | $3$ | $E_1$ | $u = (0, 0, \frac13)$, $v = (\frac16, 0)$, $u = (\frac15, 0, 0)$ |
| $4$ | $2$ | $E_1$ | $v = (\frac16, 0)$, rồi $u = (\frac15, 0, 0)$ |
| $5$ | $4$ | $E_3$ | $v = (0, \frac13)$, $u = (0, 0, \frac13)$, $v = (\frac1{10}, \frac3{10})$, $u = (0, \frac2{11}, \frac1{11})$ |

::: figure fig:lmkh-path {fig=c21-lmkh-path width=0.9}
Đường đi Lemke-Howson của trò chơi @eq:lmkh-example với nhãn bị bỏ $k = 2$. Các bước lần lượt ở $P$ (bên trái) và $Q$ (bên phải) và được đánh số từ $1$ đến $4$. Dấu $t : -a, +b$ của bước $t$ cho biết bước đó bỏ nhãn $a$ và nhận nhãn $b$. Đường đi kết thúc tại cân bằng $E_3$.
:::

Không đường đi nào từ $(0, 0)$ kết thúc tại $E_2$. Định lý giải thích $E_2$ nằm ở đâu. Trong $G_1$, nút $E_2 = [(\frac19, \frac19, 0) \mid (\frac18, \frac14)]$ có bậc $1$, nên nó là đầu mút của một đường đi. Nhãn $1$ thuộc về $v$, nên bỏ nó trong $Q$: $v$ đi đến $(\frac1{10}, \frac3{10})$ và nhận $3$. Bỏ $3$ trong $P$: $u$ đi đến $(0, \frac2{11}, \frac1{11})$ và nhận $1$. Đây là $E_3$. Vậy trong $G_1$, đường đi từ $(0, 0)$ nối $(0, 0)$ với $E_1$, và một đường đi thứ hai nối $E_2$ với $E_3$. Trò chơi @eq:lmkh-opening-game cũng vậy: sáu đường đi từ $(0, 0)$ kết thúc tại cân bằng thuần hoặc tại cân bằng có các giá $\{ 1, 3 \}$ và $\{ 1, 2 \}$, và không bao giờ kết thúc tại cân bằng có các giá đầy đủ. Nói chung, các đường đi của mọi nhãn $k$ gộp lại không nhất thiết đến được mọi cân bằng từ $(0, 0)$. Von Stengel thuật lại điều này, với một ví dụ của R. Wilson mà Shapley đưa ra [@vonstengel2002, Section 2.3].

::: check chk:lmkh-algorithm
1. Trong trò chơi @eq:lmkh-example, chạy @alg:lmkh-lemke-howson với $k = 4$. Bước đầu tiên nhận nhãn nào, và trong đa diện lồi nào?
2. Vì sao phép đi trong chứng minh của @thm:lmkh-lemke-howson không thể trở về $(0, 0)$?
3. Một trò chơi không suy biến có một cân bằng thuần và một cân bằng hỗn hợp mà bạn biết. Bạn có thể nói gì về số các cân bằng khác của nó?
:::
