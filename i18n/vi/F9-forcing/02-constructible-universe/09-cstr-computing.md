---
title: "Tính toán"
source: content/F9-forcing/02-constructible-universe/09-cstr-computing.md
source_hash: "205913ac"
translator: agent
reviewed_by: ""
---

Cho $A$ là số thứ tự $3 = \{0, 1, 2\}$. Ta muốn tìm mọi tập con của $A$ định nghĩa được mà không cần tham số, và ta không muốn thử mọi công thức, vì có vô hạn công thức. Thay vào đó, ta hỏi có những phần tử nào mà không công thức nào phân biệt được chúng với nhau. Một công thức với hai biến $x$ và $y$ nói về các cặp. Vậy ta bắt đầu với chín cặp phần tử của $A$, và ta viết $01$ cho cặp $(0, 1)$.

Các công thức nguyên tử là $x = y$, $x \in y$ và $y \in x$. Chúng cắt chín cặp thành ba ô:
$$ \{00, 11, 22\}, \qquad \{01, 02, 12\}, \qquad \{10, 20, 21\} . $$
Bây giờ xét một lượng từ. Công thức $\exists x\, (x \in y)$ hỏi xem ta có thể đổi thành phần thứ nhất của một cặp để đến được ô thứ hai hay không. Từ $00$ thì không thể. Từ $11$ ta đến được $01$, và từ $22$ ta đến được $02$. Vậy công thức này cắt $00$ ra khỏi ô thứ nhất. Tương tự, $\exists x\, (y \in x)$ đúng tại $00$ và tại $11$, và sai tại $22$. Vậy $00$, $11$ và $22$ thuộc ba ô khác nhau. Cặp $00$ thay cho phần tử 0, và cứ thế. Vậy mỗi phần tử của $A$ định nghĩa được, và cả 8 tập con cũng vậy.

## Thuật toán

Ta làm như vậy với một tập hữu hạn $A$ và với các bộ có độ dài $k$.

::: algorithm alg:cstr-def (Các tập con định nghĩa được của một tập hữu hạn)
Đầu vào: một tập hữu hạn $A \ne \emptyset$ và một số $k \ge 1$. Đầu ra: các tập con của $A$ định nghĩa được trên $(A, \in)$ mà không cần tham số bằng một công thức $\varphi(x_0)$ trong đó chỉ có mặt các biến $x_0, \dots, x_{k-1}$.

1. Đặt hai bộ $k$ phần tử của $A$ vào cùng một ô nếu cùng các công thức nguyên tử đúng tại cả hai.
2. Với mỗi bộ $t$ và mỗi $i < k$, tìm tập $R_i(t)$ các ô mà ta có thể đến được từ $t$ khi đổi thành phần $i$.
3. Cắt các ô: $t$ và $t'$ ở lại với nhau nếu chúng đã ở trong cùng một ô và $R_i(t) = R_i(t')$ với mỗi $i < k$.
4. Nếu số ô đã tăng, quay lại bước 2.
5. Đặt hai phần tử $a, b \in A$ vào cùng một khối nếu các bộ $(a, \dots, a)$ và $(b, \dots, b)$ ở trong cùng một ô. Dừng với mọi hợp của các khối.
:::

::: proposition prop:cstr-alg (Thuật toán đúng)
Khi bước 4 kết thúc, hai bộ độ dài $k$ ở trong cùng một ô khi và chỉ khi cùng các công thức với các biến $x_0, \dots, x_{k-1}$ đúng tại cả hai. Nếu $A$ bắc cầu thì $k = 2$ cho mọi tập con của $A$. Với mỗi $A$, số $k = |A|$ cho mọi tập con định nghĩa được mà không cần tham số.
:::

::: proof
*Mỗi ô có một công thức.* Ta chứng minh điều này bằng quy nạp theo các vòng. Một ô sau bước 1 được cho bởi một hội của các công thức nguyên tử và phủ định của chúng. Nếu $\gamma_c$ là một công thức cho ô $c$ thì $\exists x_i\, \gamma_c$ đúng tại $t$ khi và chỉ khi $c \in R_i(t)$. Vậy một hội của các công thức này và của phủ định của chúng, cùng với công thức của ô cũ, cho ô mới. Vậy hai bộ mà tại đó cùng các công thức đúng thì ở trong cùng một ô.

*Không công thức nào cắt một ô của vòng cuối.* Ta chứng minh điều này bằng quy nạp theo công thức. Nó đúng với các công thức nguyên tử, và nó được giữ qua $\neg$ và $\wedge$. Giả sử tập các bộ mà tại đó $\psi$ đúng là một hợp của các ô. Khi đó giá trị chân lý của $\exists x_i\, \psi$ tại $t$ chỉ phụ thuộc vào $R_i(t)$. Trong vòng cuối, các bộ của một ô có cùng $R_i$. Điều này chứng minh khẳng định thứ nhất.

*Bước 5.* Nếu một công thức $\varphi(x_0)$ đúng với $a$ và sai với $b$ thì các bộ $(a, \dots, a)$ và $(b, \dots, b)$ ở trong hai ô khác nhau. Theo chiều kia, cho $\psi(x_0, \dots, x_{k-1})$ đúng tại $(a, \dots, a)$ và sai tại $(b, \dots, b)$. Khi đó $\exists x_1 \cdots \exists x_{k-1}\ (x_1 = x_0 \wedge \dots \wedge x_{k-1} = x_0 \wedge \psi)$ chỉ có $x_0$ tự do, và nó đúng với $a$ và sai với $b$.

*Các tập bắc cầu.* Các công thức $\delta_a$ của @prop:cstr-def-finite chỉ cần hai biến. Thật vậy, $\delta_a(v)$ nói về $\delta_b(u)$, và bên trong $\delta_b(u)$ ta có thể dùng lại chữ $v$.

*Số $k = |A|$.* Cho $(a, \dots, a)$ và $(b, \dots, b)$ ở trong cùng một ô. Ta giữ thành phần thứ nhất $a$ và đổi lần lượt các thành phần khác của bộ thứ nhất cho đến khi nó liệt kê toàn bộ $A$. Vì $R_i$ không đổi trên một ô, ta có thể làm theo mỗi lần đổi trong bộ thứ hai, bộ này giữ thành phần thứ nhất $b$, và vẫn ở trong cùng một ô. Cuối cùng, hai danh sách thỏa cùng các công thức nguyên tử. Vậy ánh xạ từ danh sách này sang danh sách kia là một tự đẳng cấu của $(A, \in)$, và nó cho $a$ ứng với $b$. Một tự đẳng cấu giữ nguyên mỗi tập con định nghĩa được (@thm:dfn-automorphism). Vậy không có công thức nào phân biệt được $a$ và $b$.
:::

Vòng lặp chính của chương trình là các bước từ 1 đến 4. Cấu trúc có các phần tử $0, \dots, n - 1$, và `ts` là danh sách các bộ độ dài $k$. Hàm `number` cho các nhãn bằng nhau cùng một số.

```go file=examples/F9/constructible/constructible.go region=cells
label := make([]string, len(ts))
for t, tuple := range ts {
    label[t] = s.atomic(tuple) // the truth values of all atomic formulas at the tuple
}
cell, count := number(label)
for {
    for t, tuple := range ts {
        b := []byte(key(cell[t]))
        for i := 0; i < k; i++ { // which cells does the quantifier "there is x_i" reach from here?
            reach := make([]bool, count)
            for a := 0; a < n; a++ {
                reach[cell[t+(a-tuple[i])*place[i]]] = true // entry i of the tuple becomes a
            }
            for c, ok := range reach {
                if ok {
                    b = append(b, key(c)...)
                }
            }
            b = append(b, ';')
        }
        label[t] = string(b)
    }
    next, more := number(label)
    if more == count {
        return ts, cell // no quantifier cuts a cell
    }
    cell, count = next, more
}
```

Bước 5 gom các khối dưới dạng các tập bit.

```go file=examples/F9/constructible/constructible.go region=blocks
ts, cell := s.Cells(k)
block := map[int]uint64{} // the elements a, by the cell of the tuple (a, ..., a)
for t, tuple := range ts {
    if constant(tuple) {
        block[cell[t]] |= 1 << tuple[0]
    }
}
```

Mỗi vòng, trừ vòng cuối, thêm một ô, nên có không quá $n^k$ vòng, và mỗi vòng xét $k n$ lần đổi cho mỗi bộ trong $n^k$ bộ. Với $k = 2$, cách này nhanh. Với $V_4$, có 16 phần tử, ta có 256 cặp. Chương trình tìm được rằng $V_4$ chia thành 16 khối. Vậy $|L_5| = 2^{16} = 65536$, và ta được lực lượng $0, 1, 2, 4, 16, 65536$ của các tầng từ $L_0$ đến $L_5$ từ định nghĩa của $\mathbf{L}$, mà không dùng @prop:cstr-def-finite.

## Các tập có phần tử song sinh

Tập $\{0, \{1\}\}$ không bắc cầu, và hai phần tử của nó ở trong cùng một khối với mỗi $k$. Điều này xảy ra thường xuyên đến mức nào? Ta lấy mọi tập con $A$ của $V_4$ có không quá 6 phần tử. Cột cuối đếm các $A$ trong đó mỗi tập con của $A$ định nghĩa được mà không cần tham số.

| $\lvert A \rvert$ | mọi $A \subseteq V_4$ | bắc cầu | mỗi tập con định nghĩa được |
|---|---|---|---|
| 1 | 16 | 1 | 16 |
| 2 | 120 | 1 | 32 |
| 3 | 560 | 2 | 192 |
| 4 | 1820 | 9 | 286 |
| 5 | 4368 | 24 | 678 |
| 6 | 8008 | 74 | 981 |

Hầu hết các tập không bắc cầu, và hầu hết có hai phần tử trông giống nhau khi nhìn từ bên trong. Các tập bắc cầu không bao giờ có những phần tử song sinh như vậy.

## Đếm lượng từ

Một tập bắc cầu hữu hạn có một công thức cho mỗi tập con. Công thức đó có thể ngắn đến mức nào? Ta đếm các dấu $\forall$ và $\exists$ trong một công thức không có tham số.

Không có lượng từ nào, một công thức $\varphi(x)$ chỉ có thể nói $x = x$ hoặc $x \in x$ và các tổ hợp của chúng. Vậy nó định nghĩa $\emptyset$ hoặc $A$. Với một lượng từ, ta được các tập $\{x : \exists y\ \theta(x, y)\}$ và phần bù của chúng, trong đó $\theta$ không có lượng từ. Một $\theta$ như vậy là một hợp của các ô trong số ba ô của bước 1. Với $A = 3$, công thức $\exists y\, (y = x)$ cho $A$, công thức $\exists y\, (x \in y)$ cho $\{0, 1\}$, và $\exists y\, (y \in x)$ cho $\{1, 2\}$. Các hợp và các phần bù là $\emptyset$, $A$, $\{0, 1\}$, $\{1, 2\}$, $\{0\}$ và $\{2\}$. Vậy $\{1\}$ và $\{0, 2\}$ cần hai lượng từ. Hai là đủ: “$x$ có một phần tử, và $x$ là một phần tử” định nghĩa $\{1\}$.

Với hai lượng từ, ta có thể nối hai công thức như vậy bằng một phép nối, hoặc đặt một lượng từ bên trong lượng từ kia, như trong $\exists y\, \exists z\, \theta$ và $\exists y\, \forall z\, \theta$. Với loại thứ hai, chương trình duyệt mọi $\theta$, tức là mọi tập các ô của các bộ ba. Sau đây là kết quả cho một số tập bắc cầu.

| tập bắc cầu $A$ | không lượng từ | một | hai |
|---|---|---|---|
| $1 = \{0\}$ | 2 | 0 | 0 |
| $2 = \{0, 1\}$ | 2 | 2 | 0 |
| $\{0, 1, \{1\}\}$ | 2 | 6 | 0 |
| $3 = \{0, 1, 2\}$ | 2 | 4 | 2 |
| $4 = \{0, 1, 2, 3\}$ | 2 | 4 | 10 |

Có 13 tập bắc cầu khác rỗng có không quá 4 phần tử, và trong mỗi tập đó hai lượng từ là đủ cho mọi tập con. Đây là một kết quả của chương trình cho 13 tập này. Nó không phải là một sự thật tổng quát. Nếu không phân biệt các công thức tương đương thì chỉ có hữu hạn công thức $\varphi(x)$ có không quá hai lượng từ, giả sử là $N$ công thức. Một tập bắc cầu có $n$ phần tử có $2^n$ tập con, nên nếu $2^n > N$ thì một số tập con cần nhiều lượng từ hơn. Tập $V_3$ là chủ đề của @exr:cstr-quantifiers.

::: check chk:cstr-computing
1. Thực hiện thuật toán bằng tay với $A = \{0, \{1\}\}$ và $k = 2$. Cuối cùng có bao nhiêu ô?
2. Bước 1 cho bao nhiêu ô các cặp với một tập $A$ có ít nhất hai phần tử, trong đó không phần tử nào là một phần tử của một phần tử khác?
3. Cho $k = 1$. Thuật toán tìm được gì với một tập bắc cầu có hai phần tử?
4. Công thức nào với hai lượng từ định nghĩa $\{0, 2\}$ trong $A = 3$?
:::
