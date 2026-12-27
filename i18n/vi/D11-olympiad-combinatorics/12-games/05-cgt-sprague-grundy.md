---
title: Định lý Sprague-Grundy
source: content/D11-olympiad-combinatorics/12-games/05-cgt-sprague-grundy.md
source_hash: "98565498"
translator: agent
reviewed_by: ""
---

Trò chơi Nim với nhiều đống được tạo thành từ các trò chơi một đống, chơi song song. Nhiều trò chơi tách ra theo cách này. Trong Kayles, Mục 6, một nước đi có thể cắt một hàng ki thành hai hàng, và từ đó hai hàng là hai trò chơi riêng biệt. Để giải những trò chơi như vậy, ta cần biết các phần kết hợp với nhau ra sao. Mục này chỉ ra rằng mỗi phần hoạt động như một đống Nim, và các phần kết hợp với nhau bằng tổng Nim.

## Tổng các trò chơi

::: definition def:cgt-sum (Tổng các trò chơi)
Cho $G$ và $H$ là các trò chơi vô tư. Một thế của **tổng các trò chơi** $G + H$ là một cặp $(x, y)$ gồm một thế $x$ của $G$ và một thế $y$ của $H$. Một nước đi chọn một trong hai trò chơi và đi một nước ở đó. Vậy các lựa chọn của $(x, y)$ là các cặp $(x', y)$ với $x'$ là một lựa chọn của $x$, và các cặp $(x, y')$ với $y'$ là một lựa chọn của $y$.
:::

Một thế $(x, y)$ là thế cuối khi cả $x$ và $y$ đều là thế cuối. Tổng của nhiều trò chơi hơn được định nghĩa theo cùng cách, và trò chơi Nim với $k$ đống là tổng của $k$ trò chơi một đống. Tổng lại là hữu hạn, vì mỗi nước đi rút ngắn ván chơi dài nhất trong một trong các phần.

Kết quả của $x$ và $y$ không quyết định kết quả của $(x, y)$. Hai đống Nim với 1 và 2 viên sỏi đều là thế N. Tổng của chúng là một thế N, vì nước đi từ 2 xuống 1 để lại hai đống bằng nhau. Hai đống 2 và 2 cũng là thế N, nhưng tổng của chúng là một thế P. Vậy ta cần thông tin chi tiết hơn về mỗi phần so với nhãn P hay N của nó.

## Giá trị Grundy

::: definition def:cgt-mex (Mex)
**mex** của một tập hữu hạn $S$ các số tự nhiên là số tự nhiên nhỏ nhất không thuộc $S$. Ta viết nó là $\operatorname{mex} S$.
:::

::: lean def:cgt-mex
:::

Tên gọi này là viết tắt của “minimum excluded”, tức là số nhỏ nhất bị loại trừ. Ví dụ, $\operatorname{mex} \{0, 1, 3\} = 2$, $\operatorname{mex} \{1, 2\} = 0$, và $\operatorname{mex} \emptyset = 0$. Mex tồn tại theo [[well-ordering-principle|nguyên lý sắp thứ tự tốt]], vì các số tự nhiên không thuộc $S$ tạo thành một tập khác rỗng.

::: definition def:cgt-grundy (Giá trị Grundy)
Cho $x$ là một thế của một trò chơi vô tư hữu hạn. **Giá trị Grundy** của $x$ là
$$ \mathcal{G}(x) = \operatorname{mex} \{ \mathcal{G}(y) : y \text{ là một lựa chọn của } x \} . $$ {#eq:cgt-grundy}
:::

::: lean def:cgt-grundy
:::

Định nghĩa là đệ quy, và nó đúng đắn vì cùng lý do như các nhãn của @thm:cgt-zermelo: mỗi lựa chọn $y$ của $x$ có ván chơi dài nhất ngắn hơn, nên giá trị của nó được định nghĩa trước. Một thế cuối có giá trị $\operatorname{mex} \emptyset = 0$. @fig:cgt-mex cho thấy một trò chơi cho bởi đồ thị của nó, với giá trị tại mỗi đỉnh.

::: figure fig:cgt-mex {fig=d11-cgt-mex}
Một quân cờ nằm trên một đỉnh, và một nước đi trượt nó xuống dọc theo một mũi tên. Số tại mỗi đỉnh là giá trị Grundy của nó, mex của các giá trị tại đầu cuối các mũi tên của nó. Đỉnh trên cùng có mũi tên đến các giá trị 3, 1 và 0, nên giá trị của nó là 2. Các đỉnh được tô đậm có giá trị 0, và chúng là các thế P.
:::

Một đống $n$ viên sỏi trong trò chơi Nim có các lựa chọn $0, 1, \dots, n - 1$. Theo quy nạp, giá trị của chúng là $0, 1, \dots, n - 1$, nên đống có giá trị $n$. Trong trò chơi trừ với $S = \{1, 2\}$, các giá trị là $0, 1, 2, 0, 1, 2, \dots$, số dư của $n$ khi chia cho 3.

Hai sự kiện suy ra ngay từ mex. Cho $\mathcal{G}(x) = g$.

1. Với mỗi $h < g$, có một lựa chọn của $x$ có giá trị $h$.
2. Không lựa chọn nào của $x$ có giá trị $g$.

Một số lựa chọn có thể có giá trị lớn hơn $g$. Theo nghĩa này, một thế có giá trị $g$ trông giống một đống $g$ trong trò chơi Nim, đống có thể đi đến mọi đống nhỏ hơn, và các lựa chọn thừa không thay đổi điều này. Ứng dụng đầu tiên của giá trị là nhãn.

::: lemma lem:cgt-grundy-zero (Giá trị 0 nghĩa là P)
Một thế $x$ là một thế P đúng khi $\mathcal{G}(x) = 0$.
:::

::: proof
Cho $P$ là tập các thế có giá trị 0. Nếu $\mathcal{G}(x) = 0$, thì theo sự kiện 2, không lựa chọn nào có giá trị 0, nên không nước đi nào dẫn từ $P$ tới $P$. Nếu $\mathcal{G}(x) > 0$, thì theo sự kiện 1, có một lựa chọn có giá trị 0, và một nước đi dẫn vào $P$. Theo lập luận của Mục 1, $P$ là tập các thế P.
:::

::: lean lem:cgt-grundy-zero
:::

## Định lý

::: theorem thm:cgt-sprague-grundy (Định lý Sprague-Grundy)
Với các thế $x$ của $G$ và $y$ của $H$,
$$ \mathcal{G}(x, y) = \mathcal{G}(x) \oplus \mathcal{G}(y) . $$ {#eq:cgt-sprague-grundy}
:::

::: proof
Ta dùng quy nạp mạnh theo tổng độ dài của các ván chơi dài nhất từ $x$ và từ $y$. Mỗi lựa chọn của $(x, y)$ có tổng nhỏ hơn, nên công thức đúng với nó. Cho $a = \mathcal{G}(x)$, $b = \mathcal{G}(y)$ và $s = a \oplus b$. Ta chứng tỏ rằng không lựa chọn nào của $(x, y)$ có giá trị $s$, và mỗi $t < s$ là giá trị của một lựa chọn nào đó. Khi đó mex bằng $s$.

*Không lựa chọn nào có giá trị $s$.* Lấy một lựa chọn $(x', y)$. Theo giả thiết quy nạp, giá trị của nó là $\mathcal{G}(x') \oplus b$. Theo sự kiện 2, $\mathcal{G}(x') \ne a$, nên $\mathcal{G}(x') \oplus b \ne a \oplus b$, vì ta có thể giản ước $b$. Các lựa chọn $(x, y')$ cũng vậy, với vai trò của hai trò chơi đổi cho nhau.

*Mỗi $t < s$ đều đạt được.* Cho $t < s$, và cho $u = t \oplus s$. Xét vị trí đứng đầu mà $t$ và $s$ khác nhau. Vì $t < s$, ở đó $s$ có chữ số 1 và $t$ có chữ số 0, nên vị trí này là chữ số đứng đầu của $u$. Vì $s = a \oplus b$ có chữ số 1 ở vị trí này, đúng một trong hai số $a$ và $b$ có nó; chẳng hạn $a$. Khi đó $a \oplus u < a$, như trong chứng minh của @thm:cgt-bouton. Theo sự kiện 1, $x$ có một lựa chọn $x'$ với $\mathcal{G}(x') = a \oplus u$. Theo giả thiết quy nạp,
$$ \mathcal{G}(x', y) = a \oplus u \oplus b = s \oplus u = t . $$
Nếu thay vào đó $b$ có chữ số này, cùng lập luận cho một lựa chọn $(x, y')$ có giá trị $t$.
:::

R. P. Sprague chứng minh định lý này năm 1935 [@sprague1935], và P. M. Grundy tìm ra nó một lần nữa năm 1939 [@grundy1939]. Cùng với @lem:cgt-grundy-zero, nó giải mọi tổng: tổng các trò chơi có giá trị $g_1, \dots, g_k$ là một thế P đúng khi $g_1 \oplus \dots \oplus g_k = 0$. Định lý Bouton là trường hợp mọi phần đều là một đống Nim, với $\mathcal{G}(n) = n$.

Sau đây là dạng của định lý giải thích vì sao nó nổi tiếng. Gọi hai thế $x$ và $x'$, có thể của hai trò chơi khác nhau, là tương đương nếu với mọi thế $z$ của mọi trò chơi vô tư, các tổng $x + z$ và $x' + z$ có cùng nhãn. Theo định lý và @lem:cgt-grundy-zero, $x + z$ là một thế P đúng khi $\mathcal{G}(x) = \mathcal{G}(z)$. Vậy một thế $x$ tương đương với một đống Nim có $\mathcal{G}(x)$ viên sỏi. Mọi thế của mọi trò chơi vô tư hữu hạn đều hoạt động, trong mọi tổng, như một đống Nim.

Định lý cũng cho nước đi thắng. Trong một tổng có tổng giá trị $s$ khác 0, chọn một phần có giá trị $g$ thỏa mãn $g \oplus s < g$, và đi trong phần đó đến một lựa chọn có giá trị $g \oplus s$. Một lựa chọn như vậy tồn tại theo sự kiện 1.

::: example ex:cgt-sum (Tổng của hai trò chơi trừ)
Cho $G$ là trò chơi trừ với $S = \{1, 2\}$, có các giá trị $n \bmod 3$, và $H$ là trò chơi trừ với $S = \{1, 2, 3\}$, có các giá trị $n \bmod 4$. Thế $(x, y)$ của $G + H$ có giá trị $(x \bmod 3) \oplus (y \bmod 4)$. Nó là một thế P đúng khi $x \bmod 3 = y \bmod 4$. Ví dụ, $(5, 7)$ có giá trị $2 \oplus 3 = 1$. Phần $H$ có giá trị 3, và $3 \oplus 1 = 2 < 3$, nên nước đi thắng đi trong $H$ từ 7 xuống 6, có giá trị 2. @fig:cgt-sum cho thấy giá trị của mọi thế với $x \le 5$ và $y \le 7$.
:::

::: figure fig:cgt-sum {fig=d11-cgt-sum}
Trái: các đống từ 0 đến 5 của trò chơi trừ $G$, trong đó một nước đi lấy 1 hoặc 2 viên sỏi. Bên dưới chúng, các đống từ 0 đến 7 của trò chơi trừ $H$, trong đó một nước đi lấy 1, 2 hoặc 3 viên sỏi. Dưới mỗi đống là giá trị Grundy của nó, và các đống có giá trị 0 được tô đậm. Phải: các thế $(x, y)$ của $G + H$, với $x$ theo các hàng và $y$ theo các cột. Mỗi ô chứa tổng Nim của hai giá trị. Các ô có số 0 được tô đậm; chúng là các thế P của tổng.
:::

## Tính các giá trị

Chương trình examples/D11/grundy tính giá trị của các thế $0, 1, \dots, n - 1$ của một trò chơi trong đó mọi lựa chọn của $x$ là một số nhỏ hơn. Một nước đi có thể tách một thế thành một tổng, như trong Kayles, nên mỗi lựa chọn là một danh sách các thế, và giá trị của nó là tổng Nim của các giá trị của chúng theo @thm:cgt-sprague-grundy.

::: algorithm alg:cgt-grundy (Các giá trị Grundy theo thứ tự)
1. với $x = 0, 1, \dots, n - 1$:
2. $\quad$ với mỗi lựa chọn của $x$, một danh sách các thế $y_1, \dots, y_j$, tính $\mathcal{G}(y_1) \oplus \dots \oplus \mathcal{G}(y_j)$
3. $\quad$ cho $\mathcal{G}(x)$ là mex của các số này
:::

```go file=examples/D11/grundy/grundy.go region=grundy
g := make([]int, n)
for x := 0; x < n; x++ {
    var reach []int
    for _, parts := range options(x) {
        v := 0
        for _, y := range parts {
            v ^= g[y] // the value of a sum is the nim-sum
        }
        reach = append(reach, v)
    }
    g[x] = Mex(reach)
}
return g
```

Các kiểm thử kiểm tra chính định lý trên 200 trò chơi ngẫu nhiên. Với mỗi cặp thế, chúng giải tổng bằng một phép tìm kiếm trên trò chơi, và so sánh nhãn với tổng Nim của hai giá trị.

::: check chk:cgt-sprague-grundy
1. Tính $\operatorname{mex} \{0, 2, 3\}$, $\operatorname{mex} \{0, 1, 2\}$ và $\operatorname{mex} \{4\}$.
2. Tính các giá trị Grundy của các đống từ 0 đến 9 trong trò chơi trừ với $S = \{1, 3, 4\}$, và so sánh chúng với @ex:cgt-one-three-four.
3. Trong @fig:cgt-mex, những nước đi nào thắng từ đỉnh trên cùng?
4. Trong @ex:cgt-sum, tìm một nước đi thắng từ $(4, 6)$.
:::
