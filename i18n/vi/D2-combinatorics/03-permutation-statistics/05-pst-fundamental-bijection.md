---
title: Điểm vượt và song ánh cơ bản
source: content/D2-combinatorics/03-permutation-statistics/05-pst-fundamental-bijection.md
source_hash: "6ac702f0"
translator: agent
reviewed_by: ""
---

Các thống kê cho đến giờ đọc từ một dòng của $w$. Một điểm vượt so sánh $w_i$ với $i$, nên nó đọc $w$ như một ánh xạ. Mục này chứng minh rằng số điểm vượt có phân phối Euler. Công cụ là một song ánh của Foata biến các chu trình của một hoán vị thành một từ, và cũng song ánh đó đưa chu trình về kỷ lục.

## Điểm vượt

::: definition def:pst-excedance (Điểm vượt)
Một **điểm vượt** của $w \in S_n$ là một vị trí $i$ với $w_i > i$. Ta viết $\operatorname{exc}(w)$ cho số điểm vượt của $w$. Một vị trí $i$ với $w_i < i$ là một [điểm hụt]{.idx}.
:::

::: lean def:pst-excedance
:::

Trong các chu trình của $w$, một điểm vượt là một bước $i \to w(i)$ đi lên, và một điểm hụt là một bước đi xuống. Một chu trình độ dài $\ell \ge 2$ có ít nhất một bước đi lên và một bước đi xuống, còn một điểm bất động không có bước nào. Với $n = 3$, hoán vị đồng nhất không có điểm vượt nào, $132$, $213$, $321$ và $312$ có một, và $231$ có hai: $w_1 = 2 > 1$ và $w_2 = 3 > 2$. Vậy $\operatorname{exc}$ có phân phối $1, 4, 1$ trên $S_3$, đúng là hàng $A(3, k)$ của @sec:pst-eulerian. Ngoài ra, $i$ là một điểm hụt của $w$ đúng khi $w_i$ là một điểm vượt của $w^{-1}$, vì $w^{-1}(w_i) = i > w_i$. Vậy số điểm hụt của $w$ là $\operatorname{exc}(w^{-1})$.

## Song ánh cơ bản

Theo @thm:cycle-decomposition-unique, $w$ là tích của các chu trình rời nhau theo đúng một cách, nếu không kể thứ tự của các chu trình và phần tử đầu của mỗi chu trình. Ta cố định thứ tự: viết mỗi chu trình với phần tử lớn nhất đứng đầu, và xếp các chu trình theo thứ tự tăng của phần tử lớn nhất. Đó là [dạng chuẩn]{.idx} của $w$. Sau đó xóa các dấu ngoặc. **Song ánh cơ bản** của Foata là ánh xạ $w \mapsto \hat{w}$ từ $w$ đến từ còn lại [@foata1970].

Với $w = 3612574$ các chu trình là $1 \to 3 \to 1$, $5 \to 5$ và $2 \to 6 \to 7 \to 4 \to 2$. Dạng chuẩn là $(3 \; 1)(5)(7 \; 4 \; 2 \; 6)$, nên $\hat{w} = 3157426$, như trong @fig:pst-fundamental.

```go file=examples/D2/permstat/foata.go region=fundamental
for m := 1; m <= len(w); m++ {
    big := true // is m the largest element of its cycle?
    for j := w[m-1]; j != m; j = w[j-1] {
        if j > m {
            big = false
            break
        }
    }
    if big { // write the cycle of m, starting at m
        u = append(u, m)
        for j := w[m-1]; j != m; j = w[j-1] {
            u = append(u, j)
        }
    }
}
```

::: figure fig:pst-fundamental {fig=d2-pst-fundamental width=1.0}
Song ánh cơ bản trên $w = 3612574$. Trái: các chu trình của $w$, được tô màu. Phải: từ $\hat{w} = 3157426$. Các kỷ lục 3, 5 và 7 của nó mở đầu các chu trình, và một vạch trước mỗi kỷ lục cắt từ trở lại thành các chu trình.
:::

::: theorem thm:pst-fundamental-bijection (Song ánh cơ bản) {lean="none: needs the standard cycle form, not in Mathlib"}
Ánh xạ $w \mapsto \hat{w}$ là một song ánh từ $S_n$ đến $S_n$. Với mỗi $w \in S_n$,
$$ \operatorname{cyc}(w) = \operatorname{rec}(\hat{w}), \qquad \operatorname{des}(\hat{w}) = |\{i : w_i < i\}| = \operatorname{exc}(w^{-1}) . $$ {#eq:pst-fundamental}
:::

::: proof
Trước hết ta chứng minh rằng các kỷ lục của $\hat{w}$ là các chữ đầu của các chu trình. Chữ đầu của một chu trình là chữ lớn nhất trong chu trình của nó, và nó lớn hơn các chữ lớn nhất của các chu trình đứng trước. Vậy nó lớn hơn mọi chữ đứng trước nó, và nó là một kỷ lục. Mọi chữ khác đều nhỏ hơn chữ đầu của chu trình chứa nó, chữ này đứng trước nó, nên nó không phải kỷ lục. Điều này chứng minh $\operatorname{cyc}(w) = \operatorname{rec}(\hat{w})$.

Vậy có thể đọc lại $w$ từ $u = \hat{w}$: cắt $u$ trước mỗi kỷ lục, và đọc mỗi mảnh như một chu trình. Ngược lại, lấy một $u \in S_n$ bất kỳ và cắt nó trước mỗi kỷ lục. Mỗi mảnh bắt đầu bằng kỷ lục của nó, kỷ lục này lớn hơn các chữ khác của mảnh, vì một chữ lớn hơn tiếp theo sẽ là một kỷ lục mới. Các chữ đầu của các mảnh tăng dần. Vậy các mảnh là dạng chuẩn của một hoán vị $w$, và $\hat{w} = u$. Hai ánh xạ là ngược của nhau, và $w \mapsto \hat{w}$ là một song ánh.

Về các điểm giảm, xét hai chữ kề nhau $a$, $b$ của $\hat{w}$. Nếu $b$ mở đầu một chu trình mới, nó là một kỷ lục, nên $a < b$ là một điểm tăng. Trong trường hợp này $a$ là chữ cuối của chu trình chứa nó, nên $w(a)$ là chữ đầu của chu trình đó, là chữ lớn nhất, và $w(a) \ge a$. Nếu $a$ và $b$ nằm trong cùng một chu trình, thì $b = w(a)$, nên $a > b$ đúng khi $w(a) < a$. Chữ cuối của $\hat{w}$ là chữ cuối của chu trình chứa nó, nên một lần nữa $w(a) \ge a$. Vậy các điểm giảm của $\hat{w}$ tương ứng một đối một với các chữ $a$ có $w(a) < a$. Đẳng thức cuối đã được chứng minh ở trên.
:::

::: corollary cor:pst-exc-eulerian (Điểm vượt và kỷ lục) {lean="none: rests on the fundamental bijection"}
Với $1 \le k \le n$, số các $w \in S_n$ với $\operatorname{exc}(w) = k - 1$ là số Euler $A(n, k)$. Số các $w \in S_n$ với $\operatorname{rec}(w) = k$ là số Stirling $c(n, k)$.
:::

::: proof
Các ánh xạ $w \mapsto w^{-1}$ và $w \mapsto \hat{w}$ là các song ánh của $S_n$. Theo @eq:pst-fundamental, số các $w$ với $\operatorname{exc}(w) = k - 1$ bằng số các $v = w^{-1}$ có $k - 1$ điểm hụt, và bằng số các $u = \hat{v}$ với $\operatorname{des}(u) = k - 1$. Số này là $A(n, k)$. Khẳng định thứ hai suy ra từ $\operatorname{cyc}(w) = \operatorname{rec}(\hat{w})$ và @def:stirling-first.
:::

Vậy song ánh chứng minh lại @ex:pst-records, lần này bằng một ánh xạ. Các thống kê có phân phối Euler, như $\operatorname{des}$ và $\operatorname{exc}$, được gọi là các [thống kê Euler]{.idx}. Phép thử `TestFundamental` kiểm tra @eq:pst-fundamental và ánh xạ ngược với $n \le 8$, và `TestEulerian` kiểm tra rằng $\operatorname{exc}$ là thống kê Euler với $n \le 9$.

Song ánh giữ hai số cùng một lúc. Theo @eq:pst-fundamental, nó đưa cặp gồm $\operatorname{cyc}(w)$ và số điểm hụt của $w$ đến cặp $\operatorname{rec}(\hat{w})$, $\operatorname{des}(\hat{w})$. Vậy hai cặp này có cùng phân phối đồng thời trên $S_n$. Hai chứng minh riêng bằng đa thức sinh, mỗi chứng minh cho một thống kê, sẽ không cho thấy điều này.

::: check chk:pst-fundamental-bijection
1. Tìm $\hat{w}$ với $w = 2431$, và kiểm tra @eq:pst-fundamental.
2. Hoán vị $w$ nào có $\hat{w} = 21534$?
:::
