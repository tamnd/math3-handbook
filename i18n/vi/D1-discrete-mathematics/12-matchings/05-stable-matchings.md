---
title: Cặp ghép ổn định
source: content/D1-discrete-mathematics/12-matchings/05-stable-matchings.md
source_hash: "f10b9880"
translator: agent
reviewed_by: ""
---

Trong các bài toán cho tới giờ, một cạnh hoặc được phép hoặc không. Trong nhiều bài toán thực tế, cả hai phía còn có thứ tự ưu tiên. Các bác sĩ trẻ xếp hạng các bệnh viện, các bệnh viện xếp hạng các bác sĩ, và một cặp thích nhau hơn những bạn ghép mà họ nhận được có thể rời bỏ kế hoạch. Mục này tìm một cặp ghép mà không cặp nào như vậy có thể phá vỡ.

## Thứ tự ưu tiên và cặp chặn

Có $n$ [người đề nghị]{.idx} và $n$ [người nhận]{.idx}. Mỗi người đề nghị có một danh sách mọi người nhận theo thứ tự ưu tiên ngặt, người tốt nhất đứng đầu, và mỗi người nhận có một danh sách như vậy gồm mọi người đề nghị. Một cặp ghép ở đây là một cặp ghép hoàn hảo của $K_{n,n}$: mỗi người đề nghị nhận một người nhận, và mỗi người nhận nhận một người đề nghị.

Một cặp $(p, r)$ gồm một người đề nghị và một người nhận không phải là bạn ghép của nhau là một [cặp chặn]{.idx} của một cặp ghép nếu $p$ thích $r$ hơn bạn ghép của mình và $r$ thích $p$ hơn bạn ghép của mình.

::: definition def:stable-matching (Cặp ghép ổn định)
Một cặp ghép hoàn hảo giữa những người đề nghị và những người nhận là một **cặp ghép ổn định** nếu nó không có cặp chặn nào.
:::

::: lean def:stable-matching
:::

Ta dùng ba người đề nghị $A$, $B$, $C$ và ba người nhận $1$, $2$, $3$ với các danh sách sau, người tốt nhất đứng đầu:
$$ A\colon 1, 2, 3 \qquad B\colon 1, 3, 2 \qquad C\colon 2, 3, 1 \qquad\qquad 1\colon B, A, C \qquad 2\colon A, C, B \qquad 3\colon C, B, A . $$
@fig:stable-blocking cho thấy cặp ghép $\{A1, B3, C2\}$. Ở đây $A$ và $C$ có lựa chọn đầu tiên của mình, nên họ không nằm trong cặp chặn nào. Nhưng $B$ thích $1$ hơn bạn ghép $3$ của mình, và $1$ thích $B$ hơn bạn ghép $A$ của mình. Vậy $(B, 1)$ là một cặp chặn, và cặp ghép này không ổn định.

::: figure fig:stable-blocking {fig=d1-stable-blocking width=0.5}
Ba người đề nghị với danh sách của họ ở bên trái, ba người nhận với danh sách của họ ở bên phải, và cặp ghép $\{A1, B3, C2\}$. Cặp nét đứt $(B, 1)$ chặn nó: $B$ thích $1$ hơn $3$, và $1$ thích $B$ hơn $A$.
:::

Có $n!$ cặp ghép hoàn hảo, nên kiểm tra tất cả là quá chậm khi $n$ lớn. Năm 1962 Gale và Shapley đã tìm ra một thuật toán nhanh, và cùng với nó là một chứng minh rằng cặp ghép ổn định luôn tồn tại [@gale1962].

## Thuật toán của Gale và Shapley

::: algorithm alg:gale-shapley (Gale và Shapley, người đề nghị đưa ra đề nghị)
1. mọi người đề nghị đều tự do, và không người nhận nào giữ một đề nghị
2. chừng nào còn một người đề nghị $p$ tự do:
3. $\quad$ $p$ đề nghị với người nhận $r$ tốt nhất trong danh sách của mình mà $p$ chưa đề nghị
4. $\quad$ nếu $r$ không giữ đề nghị nào, $r$ giữ $p$
5. $\quad$ ngược lại, nếu $r$ thích $p$ hơn người đề nghị $q$ mà $r$ đang giữ, $r$ giữ $p$ và từ chối $q$, và $q$ lại tự do
6. $\quad$ ngược lại, $r$ từ chối $p$
7. trả về các cặp $(p, r)$ sao cho $r$ giữ $p$
:::

::: lean alg:gale-shapley
:::

Một người nhận không bao giờ chấp nhận dứt khoát. Người đó giữ đề nghị tốt nhất cho tới lúc đó và có thể bỏ nó sau này. Vì lý do này, phương pháp còn được gọi là [chấp nhận trì hoãn]{.idx}. @fig:gale-shapley-rounds chạy phương pháp trên các danh sách ở trên, với mọi người đề nghị tự do cùng đưa ra đề nghị một lúc trong mỗi vòng. Ở vòng 1, $A$ và $B$ đề nghị với $1$ và $C$ đề nghị với $2$. Người nhận $1$ thích $B$ hơn, nên giữ $B$ và từ chối $A$. Ở vòng 2, $A$ đề nghị với $2$, và $2$ thích $A$ hơn $C$, nên $C$ lại tự do. Ở vòng 3, $C$ đề nghị với $3$, và mọi người đề nghị đều được giữ.

::: figure fig:gale-shapley-rounds {fig=d1-gale-shapley-rounds width=1.0}
Thuật toán của Gale và Shapley trong ba vòng. Một mũi tên tô màu là một đề nghị mà người nhận giữ, và một mũi tên xám nét đứt là một đề nghị mà người nhận từ chối. Các đường mảnh là các đề nghị được giữ từ các vòng trước. Kết quả là $\{A2, B1, C3\}$.
:::

Kết quả $\{A2, B1, C3\}$ là ổn định. $B$ có lựa chọn đầu tiên của mình, nên không nằm trong cặp chặn nào. $A$ thích $1$ hơn $2$, nhưng $1$ thích bạn ghép $B$ của mình hơn $A$. $C$ thích $2$ hơn $3$, nhưng $2$ thích bạn ghép $A$ của mình hơn $C$.

::: theorem thm:gale-shapley (Định lý Gale-Shapley) {lean="none: needs the bound on the number of proposals and the stability of the output of `matchGaleShapley`; the proof is long"}
Với mọi danh sách ưu tiên, @alg:gale-shapley dừng sau nhiều nhất $n^2$ đề nghị, và nó trả về một cặp ghép ổn định. Vậy cặp ghép ổn định luôn tồn tại.
:::

::: proof
Một người đề nghị đề nghị với mỗi người nhận nhiều nhất một lần, nên có nhiều nhất $n^2$ đề nghị, và thuật toán dừng.

Một khi người nhận đã giữ một đề nghị thì người đó giữ một đề nghị cho tới cuối, và mỗi lần thay đổi cho người đó một người đề nghị mà người đó thích hơn. Giả sử một người đề nghị $p$ tự do và đã đề nghị với cả $n$ người nhận. Khi đó cả $n$ người nhận đều giữ đề nghị, từ $n$ người đề nghị khác nhau, và $p$ không nằm trong số đó. Chỉ có $n$ người đề nghị, nên điều này không thể xảy ra. Vậy một người đề nghị tự do luôn còn một người nhận trong danh sách của mình, và thuật toán chỉ dừng khi mọi người đề nghị đều được giữ. Khi đó kết quả là một cặp ghép hoàn hảo.

Giả sử $(p, r)$ chặn kết quả, trong đó $p$ có bạn ghép $r'$ và $r$ có bạn ghép $p'$. Vì $p$ thích $r$ hơn $r'$ nên $p$ đã đề nghị với $r$ trước $r'$. Vậy $r$ đã từ chối $p$, ngay lập tức hoặc về sau, để lấy một người đề nghị mà $r$ thích hơn $p$. Từ đó trở đi $r$ chỉ giữ những người đề nghị tốt hơn, nên $r$ thích $p'$ hơn $p$. Điều này mâu thuẫn với cách chọn $(p, r)$. Vậy kết quả là ổn định.
:::

Trong `examples/D1/galeshapley`, hàm `Match` giữ một ngăn xếp `free` gồm những người đề nghị tự do. Mảng `rank` cho vị trí của mỗi người đề nghị trong danh sách của mỗi người nhận, nên mỗi đề nghị mất thời gian hằng số. Mảng `next` cho vị trí của đề nghị tiếp theo trong danh sách của mỗi người đề nghị, `holds` cho người đề nghị mà một người nhận đang giữ, và `partner` cho người nhận đang giữ một người đề nghị:

```go file=examples/D1/galeshapley/galeshapley.go region=propose
for len(free) > 0 {
    p := free[len(free)-1]
    free = free[:len(free)-1]
    r := prop[p][next[p]]
    next[p]++
    switch q := holds[r]; {
    case q < 0: // r is free and holds p
        holds[r], partner[p] = p, r
    case rank[r][p] < rank[r][q]: // r prefers p, and q is free again
        holds[r], partner[p], partner[q] = p, r, -1
        free = append(free, q)
    default: // r rejects p
        free = append(free, p)
    }
}
```

Thứ tự đưa ra đề nghị của những người đề nghị tự do không làm thay đổi kết quả. Thật ra mỗi người đề nghị nhận được bạn ghép tốt nhất mà người đó có trong một cặp ghép ổn định bất kỳ, và mỗi người nhận nhận được bạn ghép tệ nhất (@exr:match-gs-optimal). Phía đưa ra đề nghị có lợi thế.

::: pitfall pit:match-roommates (Một tập người chưa chắc có cặp ghép ổn định)
Chứng minh dùng hai phía. Khi phải chia một tập người thành các cặp, cặp ghép ổn định có thể không tồn tại. Cho $a$, $b$, $c$, $d$ là bốn người với các danh sách $a\colon b, c, d$ và $b\colon c, a, d$ và $c\colon a, b, d$, và cho $d$ có danh sách bất kỳ. Bạn ghép của $d$ là một trong $a$, $b$, $c$, chẳng hạn $c$. Khi đó $c$ thích $b$ hơn $d$, và $b$ thích $c$ hơn bạn ghép $a$ của mình. Hai trường hợp kia giống như vậy sau một phép đổi tên vòng quanh. Đây là [bài toán bạn cùng phòng ổn định]{.idx}.
:::

Các bệnh viện và các bác sĩ dùng phương pháp này. Năm 1984 Roth đã chứng minh rằng phương pháp được dùng từ năm 1952 để ghép các bác sĩ trẻ với các bệnh viện ở Hoa Kỳ cho cùng một cặp ghép như thuật toán này khi các bệnh viện là người đề nghị [@roth1984]. Roth và Shapley nhận giải Nobel Tưởng niệm về Khoa học Kinh tế năm 2012 cho lý thuyết này và ứng dụng của nó [@nobel2012].

::: check chk:match-stable
1. Tìm mọi cặp chặn của cặp ghép $\{A1, B2, C3\}$ với các danh sách của @fig:stable-blocking.
2. Chứng minh rằng nếu mọi người đề nghị có lựa chọn đầu tiên khác nhau thì thuật toán dừng sau $n$ đề nghị.
3. Cho $p\colon r, s$ và $q\colon s, r$ là danh sách của những người đề nghị, và $r\colon q, p$ và $s\colon p, q$ là danh sách của những người nhận. Tìm cả hai cặp ghép ổn định, và cặp ghép mà @alg:gale-shapley trả về.
:::
