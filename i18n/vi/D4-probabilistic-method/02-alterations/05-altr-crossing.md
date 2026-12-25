---
title: Bổ đề giao cắt
source: content/D4-probabilistic-method/02-alterations/05-altr-crossing.md
source_hash: "b658ca5e"
translator: agent
reviewed_by: ""
---

Một đồ thị là [[planar-graph|đồ thị phẳng]] khi nó có một hình vẽ trên mặt phẳng trong đó không có hai cạnh nào cắt nhau. Bổ đề giao cắt chỉ ra rằng một đồ thị có nhiều cạnh thì có nhiều giao điểm, và chứng minh của nó xóa các đỉnh một cách ngẫu nhiên.

Một hình vẽ của đồ thị $G$ đặt mỗi đỉnh tại một điểm riêng của mặt phẳng, và mỗi cạnh trên một đường cong đơn nối hai đầu mút của nó và không đi qua đỉnh nào khác. Ta gọi một hình vẽ là tốt nếu nó có ba tính chất. Hai cạnh gặp nhau tại hữu hạn điểm. Hai cạnh có chung một đầu mút chỉ gặp nhau tại đầu mút đó. Hai cạnh không có đầu mút chung gặp nhau nhiều nhất một lần, và tại đó chúng cắt nhau. Một giao điểm là một cặp cạnh không có đầu mút chung mà gặp nhau. Các hình vẽ có cạnh thẳng trong đó không có ba đỉnh nào thẳng hàng đều là hình vẽ tốt. @fig:altr-crossing cho thấy hai hình vẽ như vậy của $K_6$.

::: definition def:altr-crossing-number (Số giao cắt) {lean="none: drawings of graphs in the plane are not in Mathlib"}
**Số giao cắt** $\operatorname{cr}(G)$ của một đồ thị $G$ là số giao điểm nhỏ nhất trong một hình vẽ tốt của $G$.
:::

Một hình vẽ tốt không có giao điểm là một hình vẽ của một đồ thị phẳng đã vẽ, nên $\operatorname{cr}(G) = 0$ đúng khi $G$ phẳng. Một hình vẽ có ít giao điểm nhất luôn có thể sửa thành hình vẽ tốt, bằng cách đổi chỗ các đoạn của hai cạnh tại một điểm mà chúng gặp nhau.

::: figure fig:altr-crossing {fig=d4-altr-crossing width=1}
Hai hình vẽ của $K_6$ với các cạnh thẳng. (a) Trên một lục giác đều, mỗi tập bốn đỉnh cho một giao điểm, nên có $\binom{6}{4} = 15$ giao điểm. (b) Trên hai tam giác, một tam giác nằm trong tam giác kia và hơi xoay đi, có 3 giao điểm, vẽ bằng các chấm màu nhấn.
:::

## Một cận từ công thức Euler

::: proposition prop:altr-crossing-euler (Giao điểm từ công thức Euler) {lean="none: needs drawings in the plane and Euler's formula, not in Mathlib"}
Cho $G$ có $n \ge 3$ đỉnh và $m$ cạnh. Khi đó $\operatorname{cr}(G) \ge m - 3n + 6$. Do đó $\operatorname{cr}(G) \ge m - 3n$ với mọi đồ thị $G$.
:::

::: proof
Lấy một hình vẽ tốt của $G$ với $\operatorname{cr}(G)$ giao điểm, và bỏ một trong hai cạnh của mỗi giao điểm. Có nhiều nhất $\operatorname{cr}(G)$ cạnh bị bỏ, và hình vẽ của đồ thị $H$ còn lại không có giao điểm. Do đó $H$ phẳng, có $n$ đỉnh và ít nhất $m - \operatorname{cr}(G)$ cạnh.

Ta chứng minh rằng $H$ có nhiều nhất $3n - 6$ cạnh. Nếu $H$ liên thông, đây là @prop:planar-edge-bound, hệ quả của công thức Euler (@thm:euler-formula). Nếu không, cho $H$ có $c \ge 2$ thành phần liên thông với $n_1, \dots, n_c$ đỉnh. Một thành phần có $n_i \ge 3$ đỉnh có nhiều nhất $3 n_i - 6$ cạnh, và một thành phần có một hoặc hai đỉnh có nhiều nhất $n_i - 1$ cạnh. Trong mọi trường hợp một thành phần có nhiều nhất $3 n_i - 3$ cạnh, và tổng nhiều nhất là $3n - 3c \le 3n - 6$. Do đó $m - \operatorname{cr}(G) \le 3n - 6$.

Với khẳng định thứ hai, một đồ thị có $n \le 2$ đỉnh có $m \le 1$. Khi đó $m - 3n < 0$ khi $n \ge 1$, và $m - 3n = 0$ khi $n = 0$.
:::

Với $K_6$ cận là $15 - 18 + 6 = 3$, và hình vẽ trong @fig:altr-crossing (b) có 3 giao điểm. Do đó $\operatorname{cr}(K_6) = 3$. Với $K_n$ có $n$ lớn, cận vào khoảng $n^2/2$, còn hình vẽ trên lục giác có $\binom{n}{4}$ giao điểm. Giá trị thật có bậc $n^4$, và định lý tiếp theo chứng minh điều đó.

## Bổ đề giao cắt

::: theorem thm:altr-crossing-lemma (Bổ đề giao cắt) {lean="none: rests on the crossing number, which needs drawings in the plane"}
Cho $G$ có $n$ đỉnh và $m \ge 4n$ cạnh. Khi đó
$$ \operatorname{cr}(G) \ge \frac{m^3}{64 n^2} . $$
:::

::: proof
Cố định một hình vẽ tốt của $G$ với $\operatorname{cr}(G)$ giao điểm. Cho $0 < p \le 1$, và đưa mỗi đỉnh vào một tập $S$ với xác suất $p$, độc lập với các đỉnh khác. Cho $H$ là đồ thị con cảm sinh bởi $S$, vẽ như trong hình vẽ của $G$. Hình vẽ này của $H$ là tốt. Cho $n_H$, $m_H$ và $x_H$ lần lượt là số đỉnh, số cạnh và số giao điểm của hình vẽ này của $H$. Theo @prop:altr-crossing-euler,
$$ x_H \ge \operatorname{cr}(H) \ge m_H - 3 n_H . $$
Bất đẳng thức này đúng với mỗi kết cục, nên nó cũng đúng với các giá trị trung bình.

Ta tính các giá trị trung bình. Một đỉnh nằm trong $S$ với xác suất $p$, nên $\mathbb{E}[n_H] = pn$. Một cạnh nằm trong $H$ khi hai đầu mút của nó nằm trong $S$, nên $\mathbb{E}[m_H] = p^2 m$. Một giao điểm là một cặp cạnh không có đầu mút chung, vì hình vẽ là tốt. Do đó nó liên quan tới bốn đỉnh phân biệt, và nó là một giao điểm của hình vẽ của $H$ khi cả bốn đỉnh đều nằm trong $S$. Vậy $\mathbb{E}[x_H] = p^4 \operatorname{cr}(G)$. Theo tính tuyến tính của kỳ vọng,
$$ p^4 \operatorname{cr}(G) \ge p^2 m - 3 p n , \qquad \operatorname{cr}(G) \ge \frac{m}{p^2} - \frac{3n}{p^3} . $$
Lấy $p = 4n/m$, giá trị này nhiều nhất bằng 1 vì $m \ge 4n$. Khi đó
$$ \operatorname{cr}(G) \ge \frac{m^3}{16 n^2} - \frac{3 m^3}{64 n^2} = \frac{m^3}{64 n^2} . $$
:::

Với $K_n$ ta có $m = n(n - 1)/2$, và $m \ge 4n$ khi $n \ge 9$. Bổ đề cho $\operatorname{cr}(K_n) \ge n(n - 1)^3 / 512$. A. Hill tìm được các hình vẽ của $K_n$ với
$$ H(n) = \frac{1}{4} \left\lfloor \frac{n}{2} \right\rfloor \left\lfloor \frac{n - 1}{2} \right\rfloor \left\lfloor \frac{n - 2}{2} \right\rfloor \left\lfloor \frac{n - 3}{2} \right\rfloor $$
giao điểm, khoảng $n^4/64$, và R. K. Guy đưa ra giả thuyết rằng chúng là tối ưu. Giả thuyết này đã được chứng minh với $n \le 12$. Do đó bổ đề cho đúng bậc $n^4$, còn hằng số của nó quá nhỏ, sai khác một thừa số khoảng 8. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố một chứng minh của giả thuyết cho mọi $n$ [@openai2026y]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. @fig:altr-crossing-random so sánh hai cận với $H(n)$.

::: figure fig:altr-crossing-random {fig=d4-altr-crossing-random width=1}
Các cận dưới của $\operatorname{cr}(K_n)$, tính theo tỷ lệ so với số đếm $H(n)$ của Hill, với $9 \le n \le 80$. Đường nét liền là bổ đề giao cắt, tiến tới $1/8$. Đường nét đứt là cận $m - 3n + 6$ của @prop:altr-crossing-euler, tiến tới 0.
:::

Bổ đề là tốt nhất có thể, sai khác một thừa số hằng, với mọi $m \ge 4n$. Lấy $n/k$ bản sao rời nhau của $K_k$ với $k$ khoảng $2m/n$. Đồ thị có khoảng $m$ cạnh. Vẽ mỗi bản sao trên một đa giác đều, với $\binom{k}{4}$ giao điểm, và đặt các bản sao cách xa nhau. Tổng số giao điểm vào khoảng $(n/k) k^4 / 24 = m^3 / (3 n^2)$.

## Đếm giao điểm bằng chương trình

@alg:altr-crossings đếm các giao điểm của một hình vẽ có cạnh thẳng. Hai đoạn thẳng $ab$ và $cd$ không có đầu mút chung cắt nhau khi $c$ và $d$ nằm ở hai phía khác nhau của đường thẳng $ab$, và $a$ và $b$ nằm ở hai phía khác nhau của đường thẳng $cd$. Phía được xác định bởi dấu của một định thức $2 \times 2$.

::: algorithm alg:altr-crossings (Giao điểm của một hình vẽ bằng đoạn thẳng)
1. đặt $x = 0$
2. với mỗi cặp cạnh $ab$ và $cd$ không có đầu mút chung: tăng $x$ thêm 1 nếu đường thẳng $ab$ tách $c$ khỏi $d$ và đường thẳng $cd$ tách $a$ khỏi $b$
3. trả về $x$
:::

```go file=examples/D4/deletion/deletion.go region=crossings
count := 0
for i, e := range edges {
    for _, f := range edges[i+1:] {
        if e[0] == f[0] || e[0] == f[1] || e[1] == f[0] || e[1] == f[1] {
            continue // edges with a common end do not cross
        }
        a, b, c, d := pts[e[0]], pts[e[1]], pts[f[0]], pts[f[1]]
        if orient(a, b, c)*orient(a, b, d) < 0 && orient(c, d, a)*orient(c, d, b) < 0 {
            count++
        }
    }
}
return count
```

Các phép thử của chương trình đếm được 15 giao điểm cho $K_6$ trên một lục giác đều, 5 cho $K_5$ trên một ngũ giác đều, và 3 cho hình vẽ của $K_6$ trên hai tam giác.

## Điểm và đường thẳng

Cho $P$ là một tập hữu hạn các điểm và $L$ là một tập hữu hạn các đường thẳng trong mặt phẳng. Một liên thuộc là một cặp $(q, \ell)$ với $q \in P$, $\ell \in L$ và $q$ nằm trên $\ell$. Cho $I(P, L)$ là số liên thuộc. Hai điểm cùng nằm trên nhiều nhất một đường thẳng, nên một phép đếm ngắn cho $I(P, L) \le \lvert P \rvert \lvert L \rvert^{1/2} + \lvert L \rvert$, và E. Szemerédi và W. T. Trotter đã tìm ra bậc đúng [@szemereditrotter1983]. L. A. Székely nhận ra rằng bổ đề giao cắt cho một chứng minh ngắn [@szekely1997].

::: theorem thm:altr-szemeredi-trotter (Szemerédi và Trotter) {lean="none: rests on the crossing lemma"}
Với một tập hữu hạn $P$ các điểm và một tập hữu hạn $L$ các đường thẳng trong mặt phẳng,
$$ I(P, L) \le 4 \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} + 4 \lvert P \rvert + \lvert L \rvert . $$
:::

::: proof
Một đường thẳng không chứa điểm nào của $P$ không đóng góp gì vào $I(P, L)$, và vế phải tăng theo $\lvert L \rvert$. Do đó ta có thể giả sử mỗi đường thẳng chứa một điểm của $P$. Dựng một đồ thị $G$ với tập đỉnh $P$. Trên mỗi đường thẳng $\ell$ có $k_\ell$ điểm, nối mỗi điểm với điểm kế tiếp dọc theo $\ell$, ta được $k_\ell - 1$ cạnh. Hai điểm chỉ cùng nằm trên một đường thẳng, nên không cặp nào được nối hai lần. Như vậy $G$ có $n = \lvert P \rvert$ đỉnh và
$$ m = \sum_{\ell \in L} (k_\ell - 1) = I(P, L) - \lvert L \rvert $$
cạnh. Vẽ mỗi cạnh là đoạn thẳng giữa hai đầu mút của nó. Một đoạn thẳng không chứa điểm nào của $P$ ngoài hai đầu mút, và trên mỗi đường thẳng các đoạn chỉ gặp nhau tại các đầu mút chung. Do đó hình vẽ là tốt, và mỗi giao điểm nằm tại điểm gặp nhau của hai đường thẳng. Hai đường thẳng gặp nhau nhiều nhất một lần, và tại điểm đó mỗi đường thẳng có nhiều nhất một đoạn đi qua. Do đó
$$ \operatorname{cr}(G) \le \binom{\lvert L \rvert}{2} < \frac{\lvert L \rvert^2}{2} . $$
Nếu $m < 4n$ thì $I(P, L) = m + \lvert L \rvert < 4 \lvert P \rvert + \lvert L \rvert$. Nếu $m \ge 4n$, bổ đề giao cắt cho $m^3 / (64 n^2) < \lvert L \rvert^2 / 2$, nên
$$ m < \bigl( 32 \, \lvert P \rvert^2 \lvert L \rvert^2 \bigr)^{1/3} < 4 \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} , $$
và $I(P, L) = m + \lvert L \rvert < 4 (\lvert P \rvert \lvert L \rvert)^{2/3} + \lvert L \rvert$. Trong cả hai trường hợp cận đều đúng.
:::

Số mũ $2/3$ không thể hạ thấp, như một lưới điểm cho thấy.

::: example ex:altr-grid-lines (Một lưới có nhiều liên thuộc)
Cho $k \ge 1$. Lấy các điểm $P = \{1, \dots, k\} \times \{1, \dots, 2k^2\}$ và các đường thẳng $y = ax + b$ với $a \in \{1, \dots, k\}$ và $b \in \{1, \dots, k^2\}$. Với $x = 1, \dots, k$, giá trị $ax + b$ nằm giữa 2 và $2k^2$, nên mỗi đường thẳng chứa $k$ điểm của $P$. Khi đó $\lvert P \rvert = 2k^3$, $\lvert L \rvert = k^3$ và $I(P, L) = k^4$. Vì $(\lvert P \rvert \lvert L \rvert)^{2/3} = 2^{2/3} k^4$,
$$ I(P, L) = 2^{-2/3} \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} \approx 0.63 \bigl( \lvert P \rvert \lvert L \rvert \bigr)^{2/3} . $$
Do đó định lý là tốt nhất có thể, sai khác một thừa số hằng. @fig:altr-incidences minh họa trường hợp $k = 3$.
:::

::: figure fig:altr-incidences {fig=d4-altr-incidences width=1}
Lưới của @ex:altr-grid-lines với $k = 3$: 54 điểm và 27 đường thẳng, với 81 liên thuộc. Ba đường thẳng qua điểm $(2, 9)$ được tô màu nhấn. Tỷ lệ theo chiều ngang lớn hơn tỷ lệ theo chiều dọc.
:::

::: check chk:altr-crossing
1. Tính cận của @prop:altr-crossing-euler cho $K_{3,3}$, và cho đồ thị Petersen, đồ thị có 10 đỉnh và 15 cạnh.
2. Trong chứng minh bổ đề giao cắt, giả thiết hình vẽ là tốt được dùng ở đâu?
3. Vì sao chứng minh của @thm:altr-szemeredi-trotter chỉ nối các điểm liên tiếp trên mỗi đường thẳng, mà không nối mọi cặp?
:::
