---
title: Phép co Mostowski
source: content/F3-set-theory/04-transfinite-recursion/06-tfr-mostowski.md
source_hash: "1cedb33e"
translator: agent
reviewed_by: ""
---

Mỗi thứ tự tốt đẳng cấu với một số thứ tự (@thm:wo-ordinal-type), nên quan hệ thuộc trên các tập bắc cầu là một mô hình của mọi thứ tự tốt. Mục này mở rộng kết quả từ thứ tự tốt sang quan hệ bị chặn dưới tốt. Mỗi quan hệ bị chặn dưới tốt phân biệt các điểm của nó bằng các phần tử đứng trước đều đẳng cấu với quan hệ thuộc trên một tập bắc cầu.

## Quan hệ ngoại diên

Quan hệ thuộc trên một tập bắc cầu $T$ có một tính chất suy ra từ tiên đề ngoại diên. Với $x \in T$, các phần tử đứng trước $x$ theo $\in$ là các phần tử của $x$, nên $\operatorname{pred}_\in(x) = x$. Hai điểm có cùng các phần tử đứng trước là hai tập bằng nhau.

::: definition def:tfr-extensional (Quan hệ ngoại diên)
Một quan hệ $R$ trên một tập $A$ có tính *ngoại diên* nếu với mọi $x, y \in A$, $\operatorname{pred}_R(x) = \operatorname{pred}_R(y)$ kéo theo $x = y$.
:::

::: lean def:tfr-extensional
:::

::: example ex:tfr-extensional-examples (Ngoại diên hay không)
1. Quan hệ thuộc trên một tập bắc cầu có tính ngoại diên, theo tiên đề ngoại diên.
2. Một thứ tự tốt có tính ngoại diên. Nếu $x < y$, thì $x$ là một phần tử đứng trước $y$ nhưng không đứng trước $x$.
3. Quan hệ thuộc trên tập $A = \{\emptyset, \{\{\emptyset\}\}\}$ không có tính ngoại diên. Hai phần tử của nó không có phần tử đứng trước nào trong $A$, vì $\{\emptyset\} \notin A$. Tập $A$ không bắc cầu.
4. Quan hệ trên $\{a, b, c\}$ với $a \mathrel{R} c$ và $b \mathrel{R} c$ không có tính ngoại diên: cả $a$ và $b$ đều không có phần tử đứng trước nào.
:::

## Phép co

::: theorem thm:tfr-mostowski (Phép co Mostowski)
Cho $R$ là một quan hệ bị chặn dưới tốt và ngoại diên trên một tập $A$. Có đúng một tập bắc cầu $T$ và đúng một song ánh $\pi : A \to T$ sao cho
$$ y \mathrel{R} x \iff \pi(y) \in \pi(x) \quad \text{với mọi } x, y \in A . $$
Nó được cho bởi phép đệ quy $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$.
:::

::: lean thm:tfr-mostowski
:::

Ánh xạ $\pi$ là **phép co Mostowski** của $(A, R)$, và $T$ là tập bắc cầu mà $R$ co về. @fig:tfr-mostowski tính nó cho một quan hệ trên năm điểm.

::: figure fig:tfr-mostowski {fig=f3-tfr-mostowski width=0.75}
Bên trái: một quan hệ bị chặn dưới tốt và ngoại diên $R$, với một mũi tên từ $y$ đến $x$ khi $y \mathrel{R} x$. Bên phải, tô màu: phép co của nó. Điểm $a$ không có phần tử đứng trước nào và đi tới $0 = \emptyset$. Sau đó $b$ đi tới $\{0\} = 1$, $c$ tới $\{1\}$, $d$ tới $\{0, 1\} = 2$ và $e$ tới $\{\{1\}, 2\}$. Ở bên phải mỗi mũi tên có nghĩa là $\in$.
:::

::: proof
Theo @thm:tfr-recursion-wf có đúng một hàm $\pi$ trên $A$ với $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$, ứng với $G(x, g) = \operatorname{ran} g$. Đặt $T = \pi[A]$, một tập theo tiên đề thay thế.

*$T$ là bắc cầu.* Một phần tử của $\pi(x) \in T$ là $\pi(y)$ với một $y \mathrel{R} x$ nào đó, và $\pi(y) \in T$.

*$\pi$ là toàn ánh lên $T$*, theo định nghĩa của $T$.

*$y \mathrel{R} x$ kéo theo $\pi(y) \in \pi(x)$*, theo định nghĩa của $\pi$.

Phần còn lại của chứng minh dùng việc $R$ có tính ngoại diên: $\pi$ là đơn ánh, $\pi(y) \in \pi(x)$ kéo theo $y \mathrel{R} x$, và $T$ và $\pi$ là duy nhất. Bạn chứng minh các điều này trong @exr:tfr-mostowski-proof, bằng @prop:tfr-well-founded-induction.
:::

Không có tính ngoại diên thì phép đệ quy vẫn định nghĩa $\pi$, và $T = \pi[A]$ vẫn là một tập bắc cầu. Nhưng $\pi$ có thể không đơn ánh. @fig:tfr-non-extensional cho trường hợp nhỏ nhất.

::: figure fig:tfr-non-extensional {fig=f3-tfr-non-extensional width=0.62}
Một quan hệ bị chặn dưới tốt nhưng không có tính ngoại diên. Các điểm $a$ và $b$ có cùng các phần tử đứng trước, tức là không có phần tử nào, nên phép co gửi cả hai tới $\emptyset$, và nó gửi $c$ tới $\{\emptyset\}$. Phép co không đơn ánh: $c$ có hai phần tử đứng trước, nhưng $\{\emptyset\}$ có một phần tử.
:::

::: example ex:tfr-collapse-well-order (Phép co của một thứ tự tốt)
Cho $(W, <)$ là một thứ tự tốt. Nó bị chặn dưới tốt và ngoại diên, nên nó có một phép co $\pi$ lên một tập bắc cầu $T$. Vì $\pi$ là một đẳng cấu từ $(W, <)$ lên $(T, \in)$, tập $T$ được sắp thứ tự tốt bởi $\in$, nên nó là một số thứ tự: kiểu thứ tự của $W$. Đây là một chứng minh thứ hai của @thm:wo-ordinal-type, và công thức $\pi(x) = \{\pi(y) : y < x\}$ nói rằng số thứ tự của một điểm là tập các số thứ tự của các điểm dưới nó.
:::

## Tính phép co

Với một quan hệ hữu hạn, phép co là một phép tính hữu hạn. Ảnh $\pi(x)$ là một tập hữu hạn di truyền, và ta lưu nó bằng mã Ackermann của nó từ @sec:zfc-hereditarily-finite: mã của một tập $\{s_1, \dots, s_k\}$ gồm các tập khác nhau là $2^{c(s_1)} + \dots + 2^{c(s_k)}$. Chương trình lấy các điểm theo thứ tự của hạng, nên mã của các phần tử đứng trước $x$ đã biết khi nó đến $x$.

::: algorithm alg:tfr-collapse (Phép co Mostowski dưới dạng mã)
1. tính các hạng bằng @alg:tfr-rank; dừng nếu có một chu trình
2. với mỗi điểm $x$, theo thứ tự hạng tăng dần:
3. $\quad$ đặt $c = 0$, mã của $\emptyset$
4. $\quad$ với mỗi phần tử $y$ đứng trước $x$: đặt bit $c(\pi(y))$ của $c$ bằng 1
5. $\quad$ đặt $c(\pi(x)) = c$
6. trả về các mã; $R$ có tính ngoại diên khi và chỉ khi chúng khác nhau
:::

```go file=examples/F3/wf/wf.go region=collapse
for _, x := range order { // increasing rank
    c := new(big.Int) // the code of the empty set
    for _, y := range r.Pred[x] {
        if !pi[y].IsInt64() || pi[y].Int64() >= 1<<24 {
            return nil, ErrTooLarge
        }
        c.SetBit(c, int(pi[y].Int64()), 1) // add the member pi(y)
    }
    pi[x] = c
}
```

Đặt một bit hai lần không thay đổi gì. Vậy hai phần tử đứng trước có cùng ảnh cho một phần tử, như trong @fig:tfr-non-extensional. Với quan hệ của @fig:tfr-mostowski các mã là $0, 1, 2, 3$ và $2^2 + 2^3 = 12$. Các phép kiểm thử lấy quan hệ thuộc trên mỗi tập bắc cầu có mã dưới $2^{16}$, và kiểm tra rằng phép co trả lại mã của các phần tử của nó. Phép co của $\in$ trên một tập bắc cầu là ánh xạ đồng nhất. Chúng cũng kiểm tra trên các quan hệ ngẫu nhiên rằng các mã khác nhau khi và chỉ khi quan hệ có tính ngoại diên.

## Vì sao phép co quan trọng

Định lý nói rằng mỗi quan hệ bị chặn dưới tốt và ngoại diên trên một tập, sai khác một đẳng cấu, là quan hệ thuộc trên một tập bắc cầu. Đây là dạng mà nó đi vào việc nghiên cứu các mô hình của lý thuyết tập hợp. Một mô hình với một quan hệ bị chặn dưới tốt và ngoại diên thay cho $\in$ có thể được thay bằng một tập bắc cầu với quan hệ $\in$ thật. Mathlib không có phép co Mostowski, và Mục 4.7 nói nó có gì thay vào đó.

::: check chk:tfr-mostowski
1. Quan hệ trên $\{a, b, c\}$ với $a \mathrel{R} b$, $a \mathrel{R} c$ và $b \mathrel{R} c$ có tính ngoại diên không? Tính phép co của nó.
2. Tính phép co của quan hệ trên $\{a, b, c, d\}$ với $a \mathrel{R} b$, $b \mathrel{R} c$ và $a \mathrel{R} d$. Phép co có đơn ánh không?
3. Vì sao ảnh của một phép co luôn là một tập bắc cầu, kể cả khi $R$ không có tính ngoại diên?
:::
