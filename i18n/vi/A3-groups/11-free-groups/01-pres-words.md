---
title: Từ
source: content/A3-groups/11-free-groups/01-pres-words.md
source_hash: "4935e0a3"
translator: agent
reviewed_by: ""
---

Trong một nhóm, tích $a b a^{-1} a b^{-1} b^{-1} b a$ bằng $a^2$, dù $a$ và $b$ là gì: triệt tiêu $a^{-1} a$, rồi $b b^{-1}$, rồi $b^{-1} b$. Bạn cũng có thể triệt tiêu theo một thứ tự khác, và @fig:pres-reduction cho thấy hai thứ tự cùng kết thúc ở một từ $a a$. Mục này chứng minh rằng kết quả cuối cùng không bao giờ phụ thuộc vào thứ tự. Chính sự kiện đó làm cho nhóm tự do có thể tồn tại.

::: figure fig:pres-reduction {fig=a3-pres-reduction width=0.95}
Từ $a b a^{-1} a b^{-1} b^{-1} b a$ được rút gọn theo hai thứ tự. (a) Mỗi bước triệt tiêu cặp đầu tiên gồm một chữ cái và nghịch đảo của nó. (b) Mỗi bước triệt tiêu cặp cuối cùng. Cả hai thứ tự đều kết thúc ở $a a$.
:::

## Chữ cái và từ

Ta làm việc với các ký hiệu hình thức, không phải với các phần tử của một nhóm. Cho $S$ là một tập. Với mỗi $s \in S$, lấy một ký hiệu mới $s^{-1}$, và gọi $S^{-1}$ là tập các ký hiệu này. Một chữ cái là một phần tử của $S \cup S^{-1}$. Với một chữ cái $x$, ta viết $x^{-1}$ cho chữ cái đối của nó: chữ cái đối của $s$ là $s^{-1}$, và chữ cái đối của $s^{-1}$ là $s$.

::: definition def:pres-word (Từ)
Cho $S$ là một tập. Một từ trong $S$ là một dãy hữu hạn $x_1 x_2 \cdots x_n$ các chữ cái lấy từ $S \cup S^{-1}$. Số $n$ là độ dài của nó. Từ có độ dài 0 là từ rỗng, được viết là $1$. Tích của hai từ là từ nhận được bằng cách viết từ này nối tiếp từ kia.
:::

::: lean def:pres-word
:::

Như vậy $a b^{-1} a$ và $a a b^{-1}$ là hai từ khác nhau có độ dài 3, và tích của $a b$ và $b^{-1} a$ là $a b b^{-1} a$. Ta viết $a^3$ cho $a a a$ và $a^{-2}$ cho $a^{-1} a^{-1}$. Nghịch đảo của từ $w = x_1 \cdots x_n$ là từ $w^{-1} = x_n^{-1} \cdots x_1^{-1}$.

## Rút gọn

::: definition def:pres-reduced (Từ rút gọn)
Một từ là một **từ rút gọn** khi không có chữ cái nào trong nó đứng cạnh chữ cái đối của nó, tức là khi nó không chứa $x x^{-1}$ nào. Một phép rút gọn sơ cấp xóa một cặp $x x^{-1}$ như vậy khỏi một từ. Một dạng rút gọn của một từ $w$ là một từ rút gọn mà bạn đạt tới từ $w$ bằng các phép rút gọn sơ cấp.
:::

::: lean def:pres-reduced
:::

Mỗi phép rút gọn sơ cấp làm một từ ngắn đi 2, nên sau nhiều nhất $n/2$ bước bạn đạt tới một từ rút gọn. Những cách chọn cặp khác nhau cho những đường đi khác nhau, như trong @fig:pres-reduction. Định lý sau nói rằng mọi đường đi đều kết thúc ở cùng một chỗ.

::: theorem thm:pres-reduced-unique (Một dạng rút gọn duy nhất)
Mọi từ có đúng một dạng rút gọn.
:::

::: proof
Gọi $R$ là tập các từ rút gọn. Với mỗi chữ cái $x$, định nghĩa một ánh xạ $L_x : R \to R$ bởi
$$ L_x(w) = \begin{cases} x w & \text{nếu } w \text{ không bắt đầu bằng } x^{-1}, \\ w' & \text{nếu } w = x^{-1} w' . \end{cases} $$
Trong trường hợp thứ nhất, $x w$ là rút gọn, vì $w$ rút gọn và chữ cái đầu của nó không phải là $x^{-1}$. Trong trường hợp thứ hai, $w'$ là rút gọn, vì nó là một phần của $w$. Vậy $L_x$ ánh xạ $R$ vào $R$.

Các ánh xạ $L_x$ và $L_{x^{-1}}$ là nghịch đảo của nhau. Lấy $w \in R$. Nếu $w$ bắt đầu bằng $x^{-1}$, viết $w = x^{-1} w'$. Khi đó $L_x(w) = w'$, và $w'$ không bắt đầu bằng $x$, vì $w$ rút gọn. Vậy $L_{x^{-1}}(w') = x^{-1} w' = w$. Nếu $w$ không bắt đầu bằng $x^{-1}$, thì $L_x(w) = x w$ bắt đầu bằng $x$, và $L_{x^{-1}}(x w) = w$. Điều này chứng tỏ $L_{x^{-1}} \circ L_x = \mathrm{id}$, và cùng lập luận đó với $x^{-1}$ thay cho $x$ cho $L_x \circ L_{x^{-1}} = \mathrm{id}$.

Với một từ $w = x_1 \cdots x_n$, đặt $L_w = L_{x_1} \circ \cdots \circ L_{x_n}$, với $L_1 = \mathrm{id}$. Một phép rút gọn sơ cấp xóa một cặp $x x^{-1}$ nào đó, và $L_x \circ L_{x^{-1}} = \mathrm{id}$, nên nó không làm thay đổi $L_w$. Do đó $L_w = L_r$ với mọi dạng rút gọn $r$ của $w$.

Cuối cùng, $L_r(1) = r$ với một từ rút gọn $r = y_1 \cdots y_m$. Thật vậy, hãy áp dụng các ánh xạ từ bên phải. $L_{y_m}(1) = y_m$. Nếu $L_{y_{k+1}} \circ \cdots \circ L_{y_m}(1) = y_{k+1} \cdots y_m$, thì $y_{k+1} \neq y_k^{-1}$ vì $r$ rút gọn, nên $L_{y_k}$ đặt $y_k$ vào phía trước. Vậy mọi dạng rút gọn $r$ của $w$ đều bằng $L_w(1)$, và $w$ chỉ có một dạng rút gọn.
:::

::: lean thm:pres-reduced-unique
:::

Ta viết $\operatorname{red}(w)$ cho dạng rút gọn của $w$. Ngay lập tức có hai hệ quả. Nếu $w$ rút gọn được về $w'$ bằng các phép rút gọn sơ cấp, thì $\operatorname{red}(w) = \operatorname{red}(w')$. Và $\operatorname{red}(u v) = \operatorname{red}(\operatorname{red}(u) \operatorname{red}(v))$, vì bạn có thể rút gọn hai nửa trước rồi làm tiếp.

## Rút gọn bằng một ngăn xếp

Bạn không cần tìm kiếm các cặp. Hãy đọc từ từ trái sang phải và giữ các chữ cái đã đọc trên một ngăn xếp.

::: algorithm alg:pres-reduce (Rút gọn tự do)
Đầu vào: một từ $w = x_1 \cdots x_n$. Đầu ra: $\operatorname{red}(w)$.

1. Bắt đầu với một ngăn xếp rỗng.
2. Với $i = 1, \dots, n$: nếu đỉnh ngăn xếp là $x_i^{-1}$ thì bỏ nó đi. Nếu không, đặt $x_i$ lên đỉnh.
3. Trả về ngăn xếp, đọc từ đáy lên đỉnh.
:::

Ngăn xếp là một từ rút gọn ở mọi bước: một chữ cái mới chỉ được đặt lên đỉnh khi nó không phải là chữ cái đối của đỉnh cũ. Mỗi lần bỏ đi là một phép rút gọn sơ cấp của từ “ngăn xếp, rồi các chữ cái chưa đọc”. Vậy đầu ra là một dạng rút gọn của $w$, và theo @thm:pres-reduced-unique nó chính là dạng rút gọn. Thuật toán chạy trong $n$ bước. Gói `toddcoxeter` viết một chữ cái như một số nguyên khác 0, với $-x$ là chữ cái đối của $x$.

```go file=examples/A3/toddcoxeter/toddcoxeter.go region=reduce
var stack Word
for _, x := range w {
    if n := len(stack); n > 0 && stack[n-1] == -x {
        stack = stack[:n-1] // x cancels the letter on top
    } else {
        stack = append(stack, x)
    }
}
return stack
```

Trên từ của @fig:pres-reduction, ngăn xếp lớn lên thành $a b a^{-1}$, co lại thành $a b$ rồi thành $a$, lớn lên thành $a b^{-1}$, lại co về $a$, và kết thúc là $a a$.

::: check chk:pres-words
1. Rút gọn $a b b^{-1} a^{-1} b$ và $a^{-1} b a b^{-1} b a^{-1}$.
2. Chứng minh rằng một từ và nghịch đảo của nó có các dạng rút gọn là nghịch đảo của nhau.
3. Có bao nhiêu từ rút gọn có độ dài 2 trong các chữ cái $a, a^{-1}, b, b^{-1}$?
:::
