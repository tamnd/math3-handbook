---
title: So sánh các thứ tự tốt
source: content/F3-set-theory/03-well-orders-ordinals/03-wo-comparison.md
source_hash: "a01bf404"
translator: agent
reviewed_by: ""
---

Hai tập hữu hạn có thể so sánh theo kích thước: ghép từng phần tử của chúng với nhau, và xem tập nào hết trước. Với hai thứ tự tốt, cùng ý tưởng đó vẫn dùng được, mà không cần đếm. Ghép phần tử nhỏ nhất của thứ tự này với phần tử nhỏ nhất của thứ tự kia, rồi phần tử tiếp theo với phần tử tiếp theo, và cứ thế. Tại một điểm không có phần tử liền trước, chẳng hạn $\infty$ trong $\mathbb{N} \cup \{\infty\}$, ghép nó với phần tử nhỏ nhất của thứ tự kia chưa được dùng. Định lý của mục này nói rằng quá trình này được định nghĩa tốt, và nó kết thúc theo một trong ba cách.

## Định lý so sánh

::: theorem thm:wo-comparison (So sánh các thứ tự tốt)
Cho $A$ và $B$ là các tập được sắp tốt. Khi đó đúng một trong các điều sau xảy ra:

1. $A \cong B$;
2. $A \cong B_b$ với một $b \in B$ nào đó;
3. $A_a \cong B$ với một $a \in A$ nào đó.

Trong mỗi trường hợp, đẳng cấu là duy nhất, và trong trường hợp 2 hoặc 3, điểm $b$ hoặc $a$ là duy nhất.
:::

Chứng minh không dựng phép ghép từng bước một. Nó viết ra toàn bộ phép ghép cùng một lúc, dưới dạng một tập các cặp. Một điểm $a$ đi tới một điểm $b$ khi phần của $A$ nằm dưới $a$ có cùng hình dạng với phần của $B$ nằm dưới $b$. Sau đó nó kiểm tra rằng tập các cặp này là một đẳng cấu giữa các đoạn đầu, và rằng một trong hai đoạn là toàn bộ thứ tự.

::: proof
Đặt
$$ f = \{(a, b) \in A \times B : A_a \cong B_b\} . $$ {#eq:wo-matching}
*Bước 1: $f$ là một hàm đơn ánh.* Nếu $(a, b)$ và $(a, b')$ thuộc $f$ thì $B_b \cong A_a \cong B_{b'}$, nên $b = b'$ theo @prop:wo-segments-distinct. Tương tự, $(a, b)$ và $(a', b)$ thuộc $f$ cho $a = a'$. Gọi $D \subseteq A$ là tập xác định của $f$ và $R \subseteq B$ là tập giá trị của nó.

*Bước 2: $f$ tăng.* Cho $(a, b) \in f$ và $a' < a$. Gọi $g : A_a \to B_b$ là đẳng cấu. Nó ánh xạ đoạn $A_{a'}$ của $A_a$ lên đoạn của $B_b$ nằm dưới $g(a')$, nên $A_{a'} \cong B_{g(a')}$. Vậy $a' \in D$ và $f(a') = g(a') < b = f(a)$. Điều này chỉ ra hai điều: $D$ là một đoạn đầu của $A$, và $f$ tăng. Cùng lập luận đó với vai trò của $A$ và $B$ đổi chỗ cho thấy $R$ là một đoạn đầu của $B$. Vậy $f$ là một đẳng cấu từ $D$ lên $R$.

*Bước 3: $D = A$ hoặc $R = B$.* Giả sử không phải vậy. Khi đó $D = A_a$ và $R = B_b$ với $a$ và $b$ nào đó, theo @prop:wo-segments-are-wa. Bây giờ $f$ là một đẳng cấu từ $A_a$ lên $B_b$, nên $(a, b) \in f$, và $a \in D = A_a$. Điều này sai.

*Bước 4: ba trường hợp.* Nếu $D = A$ và $R = B$ thì $A \cong B$. Nếu $D = A$ và $R \ne B$ thì $R = B_b$ với một $b$ nào đó, và $A \cong B_b$. Nếu $D \ne A$ thì $R = B$, và $A_a \cong B$.

*Bước 5: chỉ một trường hợp xảy ra.* Nếu $A \cong B$ và $A \cong B_b$ thì $B \cong B_b$, trái với @prop:wo-no-segment-iso. Nếu $A_a \cong B$ và $A \cong B_b$, gọi $g : A \to B_b$ là một đẳng cấu. Nó ánh xạ $A_a$ lên $B_{g(a)}$, một đoạn của $B_b$, nên $B \cong A_a \cong B_{g(a)}$, lại trái với @prop:wo-no-segment-iso. Trường hợp $A \cong B$ và $A_a \cong B$ là trường hợp thứ nhất với vai trò đổi chỗ. Tính duy nhất của đẳng cấu là @prop:wo-iso-unique, và tính duy nhất của $a$ hoặc $b$ là @prop:wo-segments-distinct.
:::

::: lean thm:wo-comparison
:::

Tập $f$ của @eq:wo-matching là một tập nhờ tiên đề tách (@def:zfc-separation), vì nó là một tập con của $A \times B$. Chứng minh không chọn gì cả: mỗi cặp thuộc $f$ hay không là do một tính chất không phụ thuộc vào bất kỳ lựa chọn nào. Chương 4 dựng các ánh xạ loại này bằng đệ quy siêu hạn, và chứng minh trên là một trường hợp sớm của phương pháp đó.

@fig:wo-comparison cho thấy trường hợp 2. Phép ghép đưa mỗi số tự nhiên tới chính nó, điểm đầu tiên sau bản sao của $\mathbb{N}$ trong $A$ tới điểm đầu tiên sau bản sao đó trong $B$, và điểm thứ hai tới điểm thứ hai. Sau đó $A$ hết, còn $B$ vẫn tiếp tục.

::: figure fig:wo-comparison {fig=f3-wo-comparison width=0.85}
Hai thứ tự tốt được ghép từ dưới lên. Thứ tự $A$ là một bản sao của $\mathbb{N}$ cùng hai điểm thêm, và $B$ là một bản sao của $\mathbb{N}$ cùng năm điểm thêm. Phép ghép nối mỗi điểm của $A$ với điểm của $B$ nằm bên dưới nó. Các điểm của $B$ sau điểm được nối cuối cùng được tô màu: $A$ đẳng cấu với đoạn của $B$ nằm dưới điểm thêm thứ ba của $B$.
:::

## Một tiền thứ tự trên các thứ tự tốt

Viết $A \preceq B$ khi $A$ đẳng cấu với $B$ hoặc với một đoạn đầu $B_b$. Định lý so sánh nói rằng $A \preceq B$ hoặc $B \preceq A$ với hai thứ tự tốt bất kỳ. Nó cũng nói rằng $A \preceq B$ và $B \preceq A$ cùng nhau cho $A \cong B$: nếu không thì hai trong ba trường hợp sẽ xảy ra cùng lúc. Vậy các thứ tự tốt, sai khác một đẳng cấu, tạo thành một thứ tự tuyến tính. Các mục sau biến các lớp của thứ tự này thành các tập, tức là các số thứ tự.

::: pitfall
Thứ tự $\preceq$ đòi hỏi một đẳng cấu lên một đoạn đầu, chứ không phải lên một tập con bất kỳ. Thứ tự $\mathbb{N}$ đẳng cấu với tập con $\{0\} \times \mathbb{N}$ của $\{0, 1\} \times \mathbb{N}$, một đoạn đầu. Nó cũng đẳng cấu với tập con $\{1\} \times \mathbb{N}$, mà tập này không phải là đoạn đầu. Với các thứ tự tốt, rốt cuộc hai khái niệm này trùng nhau: nếu $A$ đẳng cấu với một tập con nào đó của $B$ thì $A \preceq B$ (@exr:wo-order-preserving-type).
:::

## So sánh các thứ tự tốt hữu hạn

Với các thứ tự tốt hữu hạn, phép ghép của @eq:wo-matching là danh sách của @alg:wo-check, đọc song song. Phần tử thứ $k$ của $A$ có $k$ phần tử nằm dưới nó, nên đoạn của nó đẳng cấu với đoạn của phần tử thứ $k$ của $B$.

::: algorithm alg:wo-compare (So sánh hai thứ tự tốt hữu hạn)
1. liệt kê $A$ và $B$ theo thứ tự tăng dần bằng @alg:wo-check, thành $a_0 < a_1 < \dots < a_{m-1}$ và $b_0 < b_1 < \dots < b_{n-1}$
2. với $i = 0, 1, \dots, \min(m, n) - 1$
3. | đặt $f(a_i) = b_i$
4. nếu $m = n$: trả về $f$ và “$A \cong B$”
5. nếu $m < n$: trả về $f$ và “$A \cong B_{b_m}$”
6. trả về $f$ và “$A_{a_n} \cong B$”, với $f$ là đẳng cấu từ $A_{a_n}$ lên $B$
:::

Hàm Go `Compare` của gói `examples/F3/wellorder` làm cùng việc đó. Nó trả về phép ghép dưới dạng một map, và trường hợp dưới dạng $0$, $-1$ hoặc $+1$:

```go file=examples/F3/wellorder/wellorder.go region=compare
f := map[int]int{}
i := 0
for i < len(la) && i < len(lb) {
    f[la[i]] = lb[i] // the least element not yet matched goes to the least element not yet used
    i++
}
switch {
case i == len(la) && i == len(lb):
    return f, 0, true
case i == len(la):
    return f, -1, true // a runs out first: f maps a onto the segment of b below lb[i]
default:
    return f, +1, true // b runs out first
}
```

Phần kiểm thử của gói dựng các cặp ngẫu nhiên gồm hai thứ tự tốt hữu hạn và kiểm tra rằng trường hợp phù hợp với kích thước: $0$ khi $m = n$, $-1$ khi $m < n$ và $+1$ khi $m > n$. Với các thứ tự hữu hạn, định lý so sánh không nói gì hơn thế. Nội dung của nó nằm ở trường hợp vô hạn, khi kích thước không quyết định được, như @ex:wo-isomorphisms cho thấy.

::: check chk:wo-comparison
1. Trường hợp nào của @thm:wo-comparison xảy ra với $A = \mathbb{N} \cup \{\infty\}$ và $B = \{0, 1\} \times \mathbb{N}$? Hãy chỉ ra điểm $b$ hoặc $a$.
2. Trong chứng minh, vì sao tập xác định $D$ của $f$ là một đoạn đầu của $A$?
3. Hãy chạy @alg:wo-compare trên $A$: $2 < 0 < 1$ và $B$: $1 < 3 < 0 < 2$.
:::
