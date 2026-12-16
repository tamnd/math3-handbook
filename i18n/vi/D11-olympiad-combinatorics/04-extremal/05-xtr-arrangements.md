---
title: "Các cách sắp xếp cực hạn"
source: content/D11-olympiad-combinatorics/04-extremal/05-xtr-arrangements.md
source_hash: "e989c7b9"
translator: agent
reviewed_by: ""
---

Nhiều bài toán đòi hỏi một cách sắp xếp không có khiếm khuyết: một cách xếp chỗ ngồi không có cãi vã, một cách ghép cặp không có giao cắt, một thứ tự không có cặp xấu. Có hữu hạn cách sắp xếp, nên một trong số chúng làm cho một đại lượng được chọn nhỏ nhất. Nếu một khiếm khuyết luôn có thể được sửa bằng một thay đổi cục bộ làm giảm đại lượng, thì cách sắp xếp nhỏ nhất không có khiếm khuyết. Nghệ thuật nằm ở việc chọn đại lượng sao cho mọi lần sửa đều làm giảm nó.

## Tổng tích nhỏ nhất

::: example ex:xtr-rearrange (Tổng tích nhỏ nhất)
Cho $a_1 < a_2 < \dots < a_n$ và $b_1, \dots, b_n$ là các số thực. Trong mọi thứ tự $c_1, \dots, c_n$ của các số $b_1, \dots, b_n$, thứ tự nào làm cho tổng $a_1 c_1 + a_2 c_2 + \dots + a_n c_n$ nhỏ nhất?
:::

Có $n!$ thứ tự, nên một thứ tự nhỏ nhất tồn tại. Lấy một thứ tự như vậy, và giả sử nó có $c_i < c_j$ với một cặp $i < j$ nào đó. Đổi chỗ $c_i$ và $c_j$. Chỉ hai số hạng của tổng thay đổi, và
$$ (a_i c_j + a_j c_i) - (a_i c_i + a_j c_j) = (a_i - a_j)(c_j - c_i) < 0 , $$
vì $a_i < a_j$ và $c_i < c_j$. Phép đổi chỗ làm giảm tổng, điều này là không thể. Vậy trong một thứ tự nhỏ nhất, $i < j$ cho $c_i \ge c_j$. Các $c$ được xếp theo thứ tự giảm dần: $b$ lớn nhất đi với $a$ nhỏ nhất, và cứ thế. Với $a = (1, 2, 3)$ và $b = (1, 2, 3)$, tổng nhỏ nhất là $1 \cdot 3 + 2 \cdot 2 + 3 \cdot 1 = 10$, và tổng lớn nhất, với cùng thứ tự, là $14$.

Chứng minh dùng một lần sửa cục bộ, đổi chỗ hai số, và một đại lượng, tổng, mà mọi lần sửa đều làm giảm. Đó là khuôn mẫu của mục này. Chứng minh cũng cho thấy mọi thứ tự nhỏ nhất đều giảm dần, vì một thứ tự nhỏ nhất không thể có cặp xấu nào. Nếu một số $b$ bằng nhau, nhiều thứ tự là giảm dần, và tất cả cho cùng một tổng.

## Điểm đỏ và điểm xanh

::: example ex:xtr-putnam (Putnam 1979, Bài A4)
Cho một tập gồm $2n$ điểm trong mặt phẳng, không có ba điểm nào thẳng hàng. Trong số đó, $n$ điểm màu đỏ và $n$ điểm màu xanh. Có nhất thiết tồn tại $n$ đoạn thẳng, không có điểm chung, mỗi đoạn nối một điểm đỏ với một điểm xanh không?
:::

Bài toán đến từ cuộc thi Putnam năm 1979 [@alexanderson1985]. Nối mỗi điểm đỏ với một điểm xanh, dùng mỗi điểm xanh một lần. Một cách ghép như vậy là một [[matching|cặp ghép]] các điểm đỏ với các điểm xanh. Có $n!$ cặp ghép, và ta muốn một cặp ghép không có hai đoạn nào cắt nhau. Vì không có ba điểm nào thẳng hàng, hai đoạn của một cặp ghép chỉ có thể gặp nhau tại một điểm nằm bên trong cả hai, nên “không có điểm chung” nghĩa là “không cắt nhau”.

Đại lượng tự nhiên là tổng độ dài các đoạn, và lần sửa là phép đổi chỗ của @fig:xtr-uncross.

::: figure fig:xtr-uncross {fig=d11-xtr-uncross}
Trái: các điểm đỏ $R_1$, $R_2$ (tô đặc) được ghép với các điểm xanh $B_1$, $B_2$ (rỗng), và các đoạn cắt nhau tại $O$. Phải: phép đổi chỗ ghép $R_1$ với $B_2$ và $R_2$ với $B_1$. Các đoạn mới không cắt nhau, và tổng độ dài của chúng là $4.31$, so với $5.19$ của các đoạn cũ.
:::

::: proposition prop:xtr-noncrossing (Một cặp ghép có độ dài nhỏ nhất không có giao cắt)
Cho $n$ điểm đỏ và $n$ điểm xanh nằm trong mặt phẳng, không có ba điểm nào thẳng hàng. Một cặp ghép có tổng độ dài nhỏ nhất không có hai đoạn nào cắt nhau. Nói riêng, câu trả lời cho @ex:xtr-putnam là có.
:::

::: proof
Một cặp ghép có tổng độ dài nhỏ nhất tồn tại, vì có $n!$ cặp ghép. Lấy một cặp ghép như vậy, và giả sử các đoạn $R_1 B_1$ và $R_2 B_2$ cắt nhau tại một điểm $O$. Thay chúng bằng $R_1 B_2$ và $R_2 B_1$, và giữ nguyên các đoạn khác. Theo bất đẳng thức tam giác,
$$ |R_1 B_2| \le |R_1 O| + |O B_2| , \qquad |R_2 B_1| \le |R_2 O| + |O B_1| . $$
Không bất đẳng thức nào xảy ra dấu bằng. Bất đẳng thức thứ nhất xảy ra dấu bằng sẽ đặt $O$ trên đoạn $R_1 B_2$, nên $R_1$, $O$, $B_2$ sẽ thẳng hàng, và khi đó đường thẳng $R_1 B_1$ qua $O$ sẽ chứa $B_2$, trái với giả thiết. Bất đẳng thức thứ hai cũng vậy. Cộng hai bất đẳng thức,
$$ |R_1 B_2| + |R_2 B_1| < |R_1 O| + |O B_1| + |R_2 O| + |O B_2| = |R_1 B_1| + |R_2 B_2| , $$
vì $O$ nằm trên cả hai đoạn cũ. Cặp ghép mới ngắn hơn, điều này là không thể. Vậy không có hai đoạn nào cắt nhau.
:::

Lần sửa không dừng lại ở hai đoạn mà nó thay đổi. Các đoạn mới có thể cắt các đoạn khác của cặp ghép, những đoạn trước đó không bị cắt. Một chứng minh sửa từng giao cắt một, và đếm chúng, thất bại vì lý do này. Tổng độ dài không quan tâm: nó giảm ở mọi lần sửa, bất kể điều gì xảy ra với số giao cắt. Chọn tổng độ dài thay vì số giao cắt là bước 1 của phương pháp, và đó là toàn bộ ý tưởng.

## Cùng chứng minh dưới dạng một quá trình

Chứng minh có thể được chạy như một quá trình. Bắt đầu từ một cặp ghép bất kỳ. Chừng nào hai đoạn còn cắt nhau, đổi chỗ các đầu xanh của chúng. Theo bất đẳng thức trong chứng minh, mọi phép đổi chỗ làm giảm tổng độ dài, nên tổng độ dài là một [[monovariant|đơn biến]] ngặt. Có hữu hạn cặp ghép, nên không cặp ghép nào có thể quay lại, và quá trình dừng. Nó chỉ dừng tại một cặp ghép không có giao cắt. Đây lại là Chương 3, và chương trình examples/D11/uncross chạy nó.

```go file=examples/D11/uncross/uncross.go region=uncross
steps := [][]int{append([]int(nil), m...)}
for {
    swapped := false
    for i := 0; i < len(m) && !swapped; i++ {
        for j := i + 1; j < len(m) && !swapped; j++ {
            if Cross(red[i], blue[m[i]], red[j], blue[m[j]]) {
                m[i], m[j] = m[j], m[i] // the total length falls
                swapped = true
            }
        }
    }
    if !swapped {
        return steps // no two segments cross
    }
    steps = append(steps, append([]int(nil), m...))
}
```

Ở đây điểm đỏ $i$ được ghép với điểm xanh $m_i$. Phép thử Cross dùng dấu của diện tích một tam giác: hai đoạn cắt nhau khi các đầu mút của mỗi đoạn nằm ở hai phía đối nhau của đường thẳng chứa đoạn kia. Các phép kiểm thử của chương trình chạy quá trình từ các cặp ghép ngẫu nhiên với tới 10 điểm đỏ và 10 điểm xanh. Chúng kiểm tra rằng mọi phép đổi chỗ làm giảm độ dài và cặp ghép cuối cùng không có giao cắt.

Hai chứng minh cho những thứ khác nhau. Chứng minh cực hạn chỉ ra một cặp ghép tốt, cặp ghép nhỏ nhất, nhưng không cho cách nào tìm ra nó ngoài việc thử cả $n!$ cặp ghép. Quá trình tìm ra một cặp ghép tốt nhanh trong thực tế, nhưng nó không nhất thiết là cặp ghép nhỏ nhất. @fig:xtr-matching vẽ một lần chạy dừng tại một cặp ghép không có giao cắt với tổng độ dài $8.03$, trong khi cặp ghép nhỏ nhất có độ dài $6.51$.

::: figure fig:xtr-matching {fig=d11-xtr-matching}
Năm điểm đỏ (tô đặc) và năm điểm xanh (rỗng). Trái: cặp ghép mà tại đó quá trình dừng. Lúc bắt đầu, các điểm đỏ từ trái sang phải được ghép với các điểm xanh từ phải sang trái, và trong 5 phép đổi chỗ tổng độ dài giảm từ 16.98 xuống 8.03. Phải: cặp ghép có tổng độ dài nhỏ nhất, 6.51. Không cặp ghép nào có giao cắt.
:::

::: check chk:xtr-arrangements
1. Với $a = (1, 2, 3, 4)$ và $b = (2, 3, 5, 7)$, tìm giá trị nhỏ nhất và lớn nhất của $a_1 c_1 + \dots + a_4 c_4$ trên mọi thứ tự $c$ của $b$.
2. Tìm bốn điểm, hai đỏ và hai xanh, không có ba điểm nào thẳng hàng, với một cặp ghép không có giao cắt nhưng không phải nhỏ nhất.
3. Vì sao quá trình gỡ giao cắt dừng ngay cả khi số giao cắt có thể tăng ở một phép đổi chỗ?
:::
