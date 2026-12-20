---
title: Quan hệ bị chặn dưới tốt
source: content/F3-set-theory/04-transfinite-recursion/02-tfr-well-founded.md
source_hash: "f8e738cd"
translator: agent
reviewed_by: ""
---

Chứng minh của quy nạp siêu hạn tìm một phản ví dụ nhỏ nhất. Một phần tử nhỏ nhất cần một thứ tự tuyến tính, nhưng chứng minh chỉ cần một phản ví dụ mà không có phản ví dụ nào nằm dưới nó. Đó là một phần tử tối tiểu, và khái niệm này có nghĩa với mọi quan hệ.

## Định nghĩa

Cho $R$ là một quan hệ trên một tập $A$, tức là $R \subseteq A \times A$, và viết $y \mathrel{R} x$ thay cho $(y, x) \in R$. Các *phần tử đứng trước* của $x \in A$ là các $y \in A$ với $y \mathrel{R} x$, và ta viết $\operatorname{pred}_R(x)$ cho tập của chúng. Một phần tử $m$ của một tập $X \subseteq A$ là *$R$-tối tiểu* trong $X$ nếu không có $y \in X$ nào thỏa $y \mathrel{R} m$.

::: definition def:tfr-well-founded (Quan hệ bị chặn dưới tốt)
Một quan hệ $R$ trên một tập $A$ là một **quan hệ bị chặn dưới tốt** nếu mỗi tập con khác rỗng $X$ của $A$ có một phần tử $R$-tối tiểu.
:::

::: lean def:tfr-well-founded
:::

Một thứ tự tốt là bị chặn dưới tốt, vì một phần tử nhỏ nhất là tối tiểu. Nhưng một quan hệ bị chặn dưới tốt chưa chắc là một thứ tự. Nó có thể không bắc cầu, và hai điểm có thể không so sánh được.

::: example ex:tfr-wf-examples (Bị chặn dưới tốt hay không)
1. Quan hệ $<$ trên $\omega$ là bị chặn dưới tốt, và mọi thứ tự tốt cũng vậy.
2. Quan hệ $<$ trên $\mathbb{Z}$ không bị chặn dưới tốt: $\mathbb{Z}$ không có phần tử tối tiểu.
3. Trên các số nguyên dương, đặt $y \mathrel{R} x$ khi $y$ chia hết $x$ và $y \ne x$. Quan hệ này bị chặn dưới tốt: trong một tập khác rỗng $X$, số nhỏ nhất theo thứ tự thông thường là $R$-tối tiểu. Nó không tuyến tính, vì $2$ và $3$ không so sánh được.
4. Quan hệ bao hàm thực sự trên $\mathcal{P}(\omega)$ không bị chặn dưới tốt. Các tập $X_n = \{k \in \omega : k \ge n\}$ tạo thành một tập không có phần tử tối tiểu, vì $X_{n+1} \subsetneq X_n$.
5. Một quan hệ có vòng, $x \mathrel{R} x$, không bị chặn dưới tốt: tập $\{x\}$ không có phần tử tối tiểu. Một quan hệ có chu trình $x_0 \mathrel{R} x_1 \mathrel{R} \dots \mathrel{R} x_k \mathrel{R} x_0$ cũng vậy.
:::

Nếu $R$ bị chặn dưới tốt, thì không có dãy $x_0, x_1, x_2, \dots$ trong $A$ với $x_{n+1} \mathrel{R} x_n$ với mọi $n$: tập các số hạng của nó sẽ không có phần tử tối tiểu. Một dãy như thế là một dãy giảm vô hạn. Chiều ngược lại cũng đúng, nhưng chứng minh của nó thực hiện vô hạn lần chọn, lần này sau lần kia. Chương 7 đặt tên cho nguyên lý này, tiên đề chọn phụ thuộc, và @exr:tfr-descending dùng nó.

## Quy nạp trên một quan hệ bị chặn dưới tốt

::: proposition prop:tfr-well-founded-induction (Quy nạp bị chặn dưới tốt)
Cho $R$ là một quan hệ bị chặn dưới tốt trên một tập $A$, và $X \subseteq A$. Giả sử với mỗi $x \in A$, nếu $\operatorname{pred}_R(x) \subseteq X$ thì $x \in X$. Khi đó $X = A$.
:::

::: lean prop:tfr-well-founded-induction
:::

Chứng minh là chứng minh phần 1 của @thm:tfr-induction, với một phần tử tối tiểu thay cho một phần tử nhỏ nhất. Bạn viết nó ra trong @exr:tfr-wf-induction-proof. Mỗi thứ tự tốt là một quan hệ bị chặn dưới tốt, và với một thứ tự tốt thì $\operatorname{pred}_<(a) = W_a$, nên mệnh đề này chứa phần 1 của @thm:tfr-induction.

## Quan hệ thuộc là bị chặn dưới tốt

Tiên đề chính quy (@def:zfc-foundation) nói rằng mỗi tập khác rỗng $x$ có một phần tử $y$ với $y \cap x = \emptyset$. Một $y$ như thế là một phần tử $\in$-tối tiểu của $x$. Vậy tiên đề chính quy nói rằng $\in$ bị chặn dưới tốt trên mọi tập. Tiên đề nói về các tập. Mệnh đề sau cho điều tương tự với các lớp.

::: proposition prop:tfr-epsilon-well-founded (Quan hệ thuộc là bị chặn dưới tốt)
1. Với mỗi tập $A$, quan hệ $\in$ trên $A$ là bị chặn dưới tốt.
2. Mỗi lớp khác rỗng $C$ có một phần tử $\in$-tối tiểu: một $m \in C$ nào đó với $m \cap C = \emptyset$.
:::

::: proof
1. Cho $X \subseteq A$ khác rỗng. Tiên đề chính quy cho $m \in X$ với $m \cap X = \emptyset$, và $m$ này là $\in$-tối tiểu trong $X$.
2. Lấy $x \in C$. Nếu $x \cap C = \emptyset$, thì $x$ là $\in$-tối tiểu. Nếu không, ta cần một tập bắc cầu chứa $x$ như một tập con. Theo định lý đệ quy trên $\omega$ (@thm:zrel-recursion) có một dãy với $T_0 = x$ và $T_{n+1} = \bigcup T_n$. Theo tiên đề thay thế và tiên đề hợp, $T = \bigcup_{n \in \omega} T_n$ là một tập. Nó bắc cầu: nếu $u \in v \in T_n$, thì $u \in T_{n+1}$. Bây giờ $T \cap C$ là một tập theo tiên đề tách, và nó khác rỗng, vì nó chứa $x \cap C$. Tiên đề chính quy cho $m \in T \cap C$ với $m \cap (T \cap C) = \emptyset$. Mỗi phần tử của $m$ thuộc $T$, vì $T$ bắc cầu. Vậy $m \cap C = \emptyset$.
:::

::: lean prop:tfr-epsilon-well-founded
:::

Tập $T$ trong chứng minh là bao đóng bắc cầu của $x$, tập bắc cầu nhỏ nhất chứa $x$ như một tập con. Chương 10 nghiên cứu nó, và chứng minh quy nạp và đệ quy trên $\in$ trên toàn bộ vũ trụ. Với chương này, phần 1 là đủ.

## Hạng của một quan hệ hữu hạn

Cho $R$ là một quan hệ bị chặn dưới tốt trên một tập hữu hạn $A$. *Hạng* của $x \in A$ là số
$$ \operatorname{rk}_R(x) = \max \{\operatorname{rk}_R(y) + 1 : y \mathrel{R} x\} , $$
với $\operatorname{rk}_R(x) = 0$ khi $x$ không có phần tử đứng trước. Định nghĩa dùng hạng của các phần tử đứng trước để cho hạng của $x$, nên nó là một phép đệ quy trên $R$. Mục 4.3 cho thấy một phép đệ quy như thế có đúng một nghiệm. @fig:tfr-well-founded vẽ một quan hệ cùng với các hạng của nó.

::: figure fig:tfr-well-founded {fig=f3-tfr-well-founded width=0.6}
Một quan hệ bị chặn dưới tốt trên sáu điểm, với một mũi tên từ $y$ đến $x$ khi $y \mathrel{R} x$. Mỗi điểm nằm ở độ cao bằng hạng của nó. Các điểm $a$ và $b$ không có phần tử đứng trước. Điểm $f$ có hạng $3$, và xích giảm dài nhất từ nó, tô màu, là $f, e, c, a$.
:::

Bằng quy nạp trên $R$, hạng của $x$ là độ dài của xích dài nhất $x = x_0, x_1, \dots, x_k$ với $x_{i+1} \mathrel{R} x_i$ với mọi $i$. Một xích như thế đi từ $x$ xuống một phần tử đứng trước $y$ rồi tiếp tục như một xích từ $y$, nên độ dài lớn nhất của nó là $\max\{\text{độ dài từ } y + 1\}$, cũng là phép đệ quy đó. Một quan hệ hữu hạn là bị chặn dưới tốt khi và chỉ khi nó không có chu trình (@exr:tfr-which-well-founded). Chương trình dưới đây đi theo phép đệ quy. Nó thăm các phần tử đứng trước $x$ trước khi thăm $x$, và nó phát hiện một chu trình khi quay lại một điểm mà nó chưa xử lý xong.

::: algorithm alg:tfr-rank (Hạng của một quan hệ hữu hạn)
1. đánh dấu mọi điểm là chưa thăm
2. để thăm $x$: nếu $x$ đã xong, dừng; nếu $x$ đang xử lý, báo có chu trình
3. đánh dấu $x$ đang xử lý, và đặt $r(x) = 0$
4. với mỗi phần tử đứng trước $y$ của $x$: thăm $y$, rồi đặt $r(x) = \max(r(x), r(y) + 1)$
5. đánh dấu $x$ đã xong
6. thăm mọi điểm, và trả về $r$
:::

```go file=examples/F3/wf/wf.go region=rank
visit = func(x int) error {
    switch state[x] {
    case done:
        return nil
    case busy: // x is below itself: a cycle
        return ErrNotWellFounded
    }
    state[x] = busy
    rank[x] = 0 // the supremum of the empty set
    for _, y := range r.Pred[x] {
        if err := visit(y); err != nil { // first the values below x
            return err
        }
        if rank[y]+1 > rank[x] {
            rank[x] = rank[y] + 1 // rank(x) = sup{rank(y) + 1 : y R x}
        }
    }
    state[x] = done
    return nil
}
```

Các phép thử so sánh các hạng với các xích dài nhất, tìm bằng cách thử mọi xích, trên 300 quan hệ ngẫu nhiên không có chu trình. Chúng cũng kiểm tra rằng với các quan hệ có vòng hoặc chu trình, chương trình báo lỗi.

::: check chk:tfr-well-founded
1. Quan hệ $y \mathrel{R} x \iff y = x + 1$ trên $\omega$ có bị chặn dưới tốt không? Còn $y \mathrel{R} x \iff x = y + 1$ thì sao?
2. Cho biết hạng của các điểm của quan hệ trên $\{0, 1, 2, 3\}$ với $0 \mathrel{R} 1$, $0 \mathrel{R} 2$, $1 \mathrel{R} 3$ và $2 \mathrel{R} 3$.
3. Cho $A$ là một tập bắc cầu. Chứng tỏ rằng $\operatorname{pred}_\in(x) = x$ với mọi $x \in A$.
:::
