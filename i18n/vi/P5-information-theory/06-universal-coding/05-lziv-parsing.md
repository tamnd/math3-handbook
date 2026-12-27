---
title: "Cụm và con trỏ"
source: content/P5-information-theory/06-universal-coding/05-lziv-parsing.md
source_hash: "e2ef32f1"
translator: agent
reviewed_by: ""
---

Một ước lượng có ngữ cảnh cần một bậc $k$ mà ai đó đã chọn. Bây giờ ta bắt đầu lại, không dùng mô hình nào. Ý tưởng của Ziv và Lempel là một văn bản có entropy nhỏ thì tự lặp lại. Vậy ta giữ lại mọi mẩu mà ta đã thấy, và mô tả mẩu tiếp theo bằng một con trỏ chỉ tới một mẩu cũ [@zivlempel1978].

::: definition def:lziv-parsing (Phép tách Lempel-Ziv) {lean="none: chưa có trong Mathlib"}
Cho $x^n$ là một từ trên bảng chữ cái $\mathcal{X}$. **Phép tách Lempel-Ziv** tách từ này từ trái sang phải thành các cụm. Mỗi cụm là từ ngắn nhất bắt đầu tại vị trí hiện tại và không trùng với cụm nào đứng trước. Nếu phần còn lại của văn bản tự nó là một cụm đứng trước, thì phần đó là cụm cuối cùng. Số các cụm là $c(x^n)$.
:::

Hãy bỏ chữ cái cuối cùng của một cụm mới. Từ còn lại ngắn hơn, nên nó là một cụm đứng trước hoặc là từ rỗng. Vậy mỗi cụm mới gồm một cụm cũ và một chữ cái mới. Ta đánh số từ rỗng là 0, và đánh số các cụm là $1, 2, \ldots$ theo thứ tự của chúng.

::: example ex:lziv-parse (Mười ba bit)
Văn bản 1011010100010 có các cụm
$$ 1 \mid 0 \mid 11 \mid 01 \mid 010 \mid 00 \mid 10 . $$
Cụm thứ ba không thể là 1, vì 1 là cụm số 1, nên cụm này là 11. Cụm thứ năm bắt đầu bằng 01, tức là cụm số 4, và lấy thêm một chữ cái. Viết dưới dạng cặp gồm số thứ tự của một cụm cũ và một chữ cái mới, các cụm là
$$ (0, 1), (0, 0), (1, 1), (2, 1), (4, 0), (2, 0), (1, 0) . $$
@fig:lziv-tree biểu diễn các cụm này dưới dạng một cây. Một cụm là một đường đi từ gốc, và mỗi cụm mới thêm một nút.
:::

::: figure fig:lziv-tree {fig=p5-lziv-tree panels=3 width=1.0}
Cây của các cụm của 1011010100010, sau hai, bốn và bảy cụm. Một bước sang trái đọc số 0, một bước sang phải đọc số 1. Số trong một nút là số thứ tự của cụm tương ứng. Để tìm cụm tiếp theo, hãy đi xuống từ gốc theo các chữ cái của văn bản cho tới khi thiếu một bước, rồi thêm bước này vào cây.
:::

```go file=examples/P5/universal/universal.go region=parse
// Phrase is an old phrase, given by its number, and one new letter. The empty
// phrase has the number 0. The last phrase of a text can be an old phrase
// without a new letter, and then Letter is -1.
type Phrase struct{ Old, Letter int }

// Parse cuts the text x into phrases.
func Parse(x []int) []Phrase {
    type edge struct{ node, letter int }
    tree := map[edge]int{}
    var phrases []Phrase
    at := 0 // the number of the old phrase that we have read so far
    for _, a := range x {
        if next, ok := tree[edge{at, a}]; ok {
            at = next
            continue
        }
        phrases = append(phrases, Phrase{at, a})
        tree[edge{at, a}] = len(phrases)
        at = 0
    }
    if at > 0 {
        phrases = append(phrases, Phrase{at, -1})
    }
    return phrases
}
```

Chương trình đi một bước trong cây cho mỗi chữ cái, nên thời gian chạy của nó tăng như $n$.

## Từ mã

Cụm số $j$ chỉ tới một trong các số $0, 1, \ldots, j - 1$. Ta viết con trỏ bằng $\lceil \log j \rceil$ bit và chữ cái mới bằng $\lceil \log m \rceil$ bit, trong đó $m \ge 2$ là số chữ cái trong $\mathcal{X}$. Bên đọc biết $j$, vì đã đếm các cụm. Vậy bên đọc biết tiếp theo có bao nhiêu bit. Cụm đầu tiên không có bit nào cho con trỏ.

Cụm cuối cùng có thể là một cụm cũ không có chữ cái mới. Giả sử bên đọc biết $n$. Bên đọc chép lại cụm cũ, thấy rằng văn bản đã có $n$ chữ cái, và dừng lại. Vậy ta không cần dấu hiệu nào cho trường hợp này. Nếu bên đọc không biết $n$, ta gửi $n$ trước. @sec:lziv-recurrence đưa ra một từ mã cho $n$ với khoảng $\log n + 2 \log \log n$ bit.

Gọi $L(x^n)$ là số bit của từ mã. Với $c = c(x^n)$, ta có $\lceil \log j \rceil < \log c + 1$ với mỗi $j \le c$, nên
$$ L(x^n) \le c \, \big( \log c + 1 + \lceil \log m \rceil \big) . $$ {#eq:lziv-length}

Trong @ex:lziv-parse, các con trỏ cần $0 + 1 + 2 + 2 + 3 + 3 + 3 = 14$ bit, và các chữ cái cần 7 bit. Vậy 13 bit trở thành 21 bit. Một văn bản ngắn thường tốn nhiều hơn phần nó tiết kiệm được. Mã có lợi khi phần lớn các chữ cái thuộc về những cụm dài hơn chi phí của chúng. @fig:lziv-parsing cho thấy điều này với một văn bản dài hơn.

::: figure fig:lziv-parsing {fig=p5-lziv-parsing width=1.0}
Phép tách của 300 lần tung một đồng xu có xác suất 0.1 cho số 1. Mỗi khối là một cụm, và chiều cao của khối là số chữ cái của cụm đó. Đường nét liền là số bit mà cụm này tốn. Cụm cuối cùng là một cụm cũ, 0000. Các khối dài, phần lớn gồm các số 0, bù cho các khối ngắn: 300 chữ cái cần 265 bit.
:::

Bên đọc dựng cùng danh sách các cụm. Cụm $j$ là một mẩu của văn bản mà bên đọc đã viết ra, nên bên đọc chỉ giữ hai đầu mút của mẩu đó.

```go file=examples/P5/universal/universal.go region=decode
// Decode reads the code word of a text with n letters over an alphabet of m
// letters. It returns the text and the number of the bits that it has read.
func Decode(in []byte, n, m int) ([]int, int) {
    read, x := 0, []int{}
    next := func(size int) (v int) {
        for ; size > 0; size-- {
            v = 2*v + int(in[read])
            read++
        }
        return v
    }
    starts, ends := []int{0}, []int{0} // phrase j is x[starts[j]:ends[j]]
    for len(x) < n {
        old := next(CeilLog(len(starts)))
        starts = append(starts, len(x))
        x = append(x, x[starts[old]:ends[old]]...)
        if len(x) < n {
            x = append(x, next(CeilLog(m)))
        }
        ends = append(ends, len(x))
    }
    return x, read
}
```

Tại mỗi vị trí, từ mã cho biết tiếp theo có bao nhiêu bit. Vậy với $n$ cố định, không từ mã nào là đoạn đầu của một từ mã khác, và mã này là mã tiền tố. Mã này giải mã được duy nhất theo @def:srcd-uniquely-decodable.

## Có bao nhiêu cụm

Theo @eq:lziv-length, chi phí là khoảng $c \log c$. Số $c$ có thể lớn đến mức nào? Các cụm, trừ cụm cuối cùng, là những từ đôi một khác nhau. Chỉ có $m$ từ gồm một chữ cái và $m^2$ từ gồm hai chữ cái. Vậy nhiều cụm phải dài, và các cụm dài dùng hết văn bản.

::: lemma lem:lziv-phrase-count (Số các cụm) {lean="none: chưa có trong Mathlib"}
Cho $m \ge 2$ và $n > m^4$, và đặt $u = \log_m n$. Với mỗi từ $x^n$,
$$ c(x^n) \le (1 + \delta_n) \frac nu , \qquad 1 + \delta_n = \frac u{u - 2 \log_m u} + \frac 2u + \frac un , $$ {#eq:lziv-phrase-count}
và $\delta_n \to 0$ khi $n \to \infty$.
:::

::: proof
Cho $k \ge 0$ là một số nguyên. Có $m + m^2 + \cdots + m^k < 2 m^k$ từ gồm từ 1 đến $k$ chữ cái. Vậy, không kể cụm cuối cùng, có ít hơn $2 m^k$ cụm có không quá $k$ chữ cái. Mọi cụm khác có nhiều hơn $k$ chữ cái. Tổng cộng các cụm này có không quá $n$ chữ cái, nên có nhiều nhất $\frac n{k + 1}$ cụm như vậy. Cộng thêm 1 cho cụm cuối cùng,
$$ c(x^n) \le \frac n{k + 1} + 2 m^k + 1 . $$ {#eq:lziv-count-k}

Đặt $v = u - 2 \log_m u$ và lấy $k = \lfloor v \rfloor$. Ta cần $v > 0$. Biểu thức $u - 2 \log u$ bằng 0 tại $u = 4$ và tăng sau đó, vì đạo hàm $1 - \frac{2 \log e}u$ của nó dương với $u \ge 4$. Với $m \ge 2$, ta có $\log_m u \le \log u$, và $u > 4$. Vậy $v > 0$. Bây giờ $k + 1 > v$, và $m^k \le m^v = \frac n{u^2}$. Vậy
$$ c(x^n) \le \frac nv + \frac{2n}{u^2} + 1 = \frac nu \Big( \frac uv + \frac2u + \frac un \Big) . $$
Khi $n \to \infty$, ta có $u \to \infty$, $\frac{\log_m u}u \to 0$ và $\frac un \to 0$. Vậy $\delta_n \to 0$.
:::

Với các bit, bổ đề cho $c \le 12488$ khi $n = 10^5$. Giá trị lớn nhất thật sự là 8951. Giá trị này thuộc về một văn bản liệt kê mọi từ gồm một chữ cái, rồi mọi từ gồm hai chữ cái, và cứ thế tiếp tục. Các số $\delta_n$ tiến chậm tới 0: số $1 + \delta_n$ là 2.07 với $n = 10^5$ và 1.86 với $n = 10^6$.

Vì mỗi cụm có ít nhất một chữ cái, ta có $c \le n$, và $\log c \le \log n = u \log m$. Vậy theo bổ đề, với $n > m^4$,
$$ \frac{c(x^n) \log c(x^n)}n \le (1 + \delta_n) \log m . $$ {#eq:lziv-worst}
Khi qua giới hạn, không văn bản nào tốn hơn $\log m$ bit cho mỗi chữ cái, và đây là số bit ta phải trả khi không dùng mã nào. Ba văn bản sau cho thấy phạm vi của chi phí.

- Các số nhị phân $1, 10, 11, 100, \ldots$ cho tới 65535, viết liền nhau, có 983041 bit. Mỗi số là một cụm riêng. Từ mã có 1048560 bit, nên văn bản dài thêm 6.7 %.
- Một triệu số 0 có các cụm $0, 00, 000, \ldots$, tổng cộng 1414 cụm, và cụm cuối cùng là cụm cũ. Từ mã có 14920 bit.
- Một triệu lần tung một đồng xu có xác suất 0.1 có 36679 cụm, và từ mã có 0.558 bit cho mỗi chữ cái. Entropy là 0.469. Mỗi văn bản ngẫu nhiên của chương này là một lần chạy của bộ sinh SplitMix64 với hạt giống 1. Một hạt giống khác cho các số khác, và với các văn bản ngắn thì sự khác biệt không nhỏ.

::: pitfall pit:lziv-family (Nhiều chương trình, một tên)
“Lempel-Ziv” là tên của một họ. Phép tách của mục này là phương pháp năm 1978. Phương pháp năm 1977 không có danh sách các cụm. Phương pháp này có thể chỉ tới bất kỳ vị trí nào trước đó trong một cửa sổ của văn bản [@zivlempel1977], và @sec:lziv-recurrence nghiên cứu ý tưởng này. Welch thay đổi phương pháp năm 1978 sao cho không phải gửi chữ cái mới nào [@welch1984]. Các định lý dưới đây nói về đúng dạng của @def:lziv-parsing.
:::

::: check chk:lziv-parsing
1. Tách 0010111010 thành các cụm và viết các cặp.
2. Một văn bản trên một bảng gồm 26 chữ cái có 200 cụm. Cặp của cụm số 200 tốn bao nhiêu bit?
3. Vì sao $c(x^n) \ge \sqrt{2n} - 1$ với mỗi văn bản?
:::
