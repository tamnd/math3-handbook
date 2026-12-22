---
title: Tập có dấu và phép đối hợp
source: content/D2-combinatorics/01-involutions/02-invol-signed-sets.md
source_hash: "aed2f021"
translator: agent
reviewed_by: ""
---

Nhiều công thức đếm có dấu: các tổng đan dấu của hệ số nhị thức, nguyên lý bao hàm và loại trừ, và công thức của định thức. Một tổng có dấu đếm các số hạng dương trừ đi các số hạng âm. Mục này đưa ra một phương pháp duy nhất để tính một tổng như vậy: ghép từng số hạng dương với một số hạng âm, rồi đếm phần còn lại.

## Tập có dấu

::: definition def:invol-signed-set (Tập có dấu)
Một **tập có dấu** là một tập hữu hạn $A$ cùng một hàm $\operatorname{sgn}: A \to \{1, -1\}$. [Tổng có dấu]{.idx} của nó là
$$ \sum_{a \in A} \operatorname{sgn} a = \lvert A^+ \rvert - \lvert A^- \rvert , $$
trong đó $A^+$ và $A^-$ là các phần tử có dấu $1$ và có dấu $-1$.
:::

::: lean def:invol-signed-set
:::

Với một tập có dấu gồm các tập con của $[n]$, dấu thường dùng là $(-1)^{\lvert S \rvert}$. Với dấu này, tổng có dấu của mọi tập con của $[n]$ là $\sum_k (-1)^k \binom{n}{k}$, bằng $(1 - 1)^n = 0$ khi $n \ge 1$ theo @eq:bin-alternating. Một tập có dấu cũng có thể mang một trọng số, và khi đó hàm sinh của nó là $\sum_{a} \operatorname{sgn}(a)\, x^{w(a)}$, một chuỗi với các hệ số nguyên mang dấu bất kỳ.

## Các phép đối hợp đổi dấu

::: definition def:invol-sign-reversing (Phép đối hợp đổi dấu)
Một **phép đối hợp** của một tập $A$ là một ánh xạ $\iota: A \to A$ với $\iota(\iota(a)) = a$ với mọi $a \in A$. Một phần tử với $\iota(a) = a$ là một [điểm bất động]{.idx} của $\iota$, và $\operatorname{Fix} \iota$ là tập các điểm bất động. Nếu $A$ là một tập có dấu, $\iota$ là một **phép đối hợp đổi dấu** khi
$$ \operatorname{sgn} \iota(a) = -\operatorname{sgn} a \qquad \text{với mọi } a \notin \operatorname{Fix} \iota . $$
:::

::: lean def:invol-sign-reversing
:::

Một phép đối hợp là một song ánh, vì nó là nghịch đảo của chính nó. Nó chia $A$ thành các điểm bất động và các cặp $\{a, \iota(a)\}$ với $a \neq \iota(a)$. Khi $\iota$ đổi dấu, mỗi cặp chứa một phần tử dương và một phần tử âm.

::: theorem thm:invol-signed-sum (Tổng có dấu bằng số đếm có dấu của các điểm bất động)
Cho $\iota$ là một phép đối hợp đổi dấu của một tập có dấu $A$. Khi đó
$$ \sum_{a \in A} \operatorname{sgn} a = \sum_{a \in \operatorname{Fix} \iota} \operatorname{sgn} a . $$ {#eq:invol-signed-sum}
Nếu $A$ còn có một trọng số và $w(\iota(a)) = w(a)$ với mọi $a$, thì điều tương tự vẫn đúng với $\operatorname{sgn}(a)\, x^{w(a)}$ thay cho $\operatorname{sgn} a$. Đặc biệt, nếu mọi điểm bất động đều dương, tổng có dấu bằng $\lvert \operatorname{Fix} \iota \rvert$.
:::

::: proof
Tập $A \setminus \operatorname{Fix} \iota$ là một hợp rời của các cặp $\{a, \iota(a)\}$. Trong mỗi cặp, hai dấu ngược nhau, nên cặp đó góp $\operatorname{sgn} a + \operatorname{sgn} \iota(a) = 0$ vào tổng. Khi có trọng số, cặp đó góp $(\operatorname{sgn} a + \operatorname{sgn} \iota(a))\,x^{w(a)} = 0$, vì hai phần tử có cùng trọng số. Chỉ còn lại các điểm bất động.
:::

::: lean thm:invol-signed-sum
:::

Định lý biến một câu hỏi đại số thành một cuộc tìm kiếm: để tính một tổng đan dấu, hãy tìm một tập mà tổng đó đếm có dấu, và một phép đối hợp triệt tiêu được nhiều nhất có thể. Một phép đối hợp tốt để lại ít điểm bất động, và tất cả cùng một dấu. Ví dụ đầu tiên không có điểm bất động nào.

::: example
Trên các tập con của $[n]$ với $n \ge 1$, đặt $\iota(S) = S \triangle \{n\}$: thêm $n$ vào $S$ khi nó vắng mặt, và bỏ nó đi khi nó có mặt. Khi đó $\iota(\iota(S)) = S$, và $\lvert \iota(S) \rvert = \lvert S \rvert \pm 1$, nên $\iota$ đổi dấu $(-1)^{\lvert S \rvert}$. Nó không có điểm bất động, nên $\sum_k (-1)^k \binom{n}{k} = 0$. Đây là chứng minh của @eq:bin-alternating bằng một ánh xạ. Ta gọi ánh xạ này là [phép bật tắt]{.idx} của $n$.
:::

Một tổng dừng lại giữa chừng thì khó hơn với định lý nhị thức, nhưng không khó hơn với một phép đối hợp.

::: proposition prop:invol-alternating-binomial (Một tổng đan dấu riêng phần)
Với $n \ge 1$ và $0 \le m \le n - 1$,
$$ \sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m} . $$ {#eq:invol-alternating-binomial}
:::

::: proof
Cho $A$ là tập các tập con $S \subseteq [n]$ với $\lvert S \rvert \le m$, với dấu $(-1)^{\lvert S \rvert}$. Tổng có dấu của nó là vế trái. Bật tắt $n$ khi kết quả vẫn nằm trong $A$:
$$ \iota(S) = \begin{cases} S \triangle \{n\} & \text{nếu } \lvert S \triangle \{n\} \rvert \le m , \\ S & \text{trong các trường hợp khác.} \end{cases} $$
Nếu $\iota(S) = S \triangle \{n\} = T$, thì $T \triangle \{n\} = S$ nằm trong $A$, nên $\iota(T) = S$. Vậy $\iota$ là một phép đối hợp, và nó thay đổi kích thước đi một ở ngoài các điểm bất động. Một tập $S$ là bất động đúng khi việc thêm $n$ sẽ cho $m + 1$ phần tử, tức là khi $n \notin S$ và $\lvert S \rvert = m$. Đó là các tập con $m$ phần tử của $[n - 1]$, mỗi tập mang dấu $(-1)^m$. Giờ áp dụng @thm:invol-signed-sum.
:::

::: lean prop:invol-alternating-binomial
:::

@fig:invol-pairing vẽ chứng minh với $n = 4$ và $m = 2$. Tổng $1 - 4 + 6 = 3$ là số các tập được khoanh tròn.

::: figure fig:invol-pairing {fig=d2-invol-pairing width=1.0}
11 tập con của $\{1, 2, 3, 4\}$ có nhiều nhất hai phần tử, tô màu theo dấu $(-1)^{\lvert S \rvert}$ của chúng. Phép bật tắt 4 ghép mỗi tập ở hàng trên với tập ở hàng dưới có thêm 4. Ba tập được khoanh tròn sẽ có thêm một phần tử thứ ba, nên chúng bất động, và $1 - 4 + 6 = 3 = \binom{3}{2}$.
:::

## Khi nào một ánh xạ là một phép đối hợp

Các chứng minh trong chương này đều theo một khuôn mẫu. Tìm một phần tử, một vị trí hay một tính chất mà phần tử $a$ xác định, rồi thay đổi $a$ tại vị trí đó. Khuôn mẫu này cần cẩn thận: sự thay đổi không được làm dịch chuyển vị trí mà lần áp dụng tiếp theo sẽ chọn.

::: pitfall
"Bỏ phần tử nhỏ nhất của $S$ nếu $S \neq \varnothing$, và thêm 1 trong trường hợp ngược lại" không phải là một phép đối hợp trên các tập con của $[n]$. Nó gửi $\{1, 2\}$ tới $\{2\}$, rồi gửi $\{2\}$ tới $\varnothing$, chứ không quay về $\{1, 2\}$. Sau bước thứ nhất, phần tử nhỏ nhất là một số khác, nên bước thứ hai thay đổi một vị trí khác. Phép bật tắt $n$ dùng được vì vị trí, tức là số $n$, là như nhau với $S$ và với $\iota(S)$.
:::

Một chương trình có thể thử một phép đối hợp được đề xuất trên mọi phần tử của một tập có dấu nhỏ. Hàm `Check` trong `examples/D2/involution` nhận tập, dấu và ánh xạ, kiểm tra $\iota(a) \in A$, $\iota(\iota(a)) = a$ và sự đổi dấu, rồi trả về tổng có dấu và các điểm bất động. Phép thử của nó chạy phép đối hợp của @prop:invol-alternating-binomial với mọi $n \le 10$ và mọi $m < n$.

```go file=examples/D2/involution/involution.go region=check
for _, x := range set {
    sum += sign(x)
    y := f(x)
    switch {
    case !in[y]:
        return 0, nil, fmt.Errorf("f(%v) = %v is not in the set", x, y)
    case f(y) != x:
        return 0, nil, fmt.Errorf("f(f(%v)) = %v, not %v", x, f(y), x)
    case y == x:
        fixed = append(fixed, x)
    case sign(y) != -sign(x):
        return 0, nil, fmt.Errorf("f keeps the sign of %v", x)
    }
}
```

::: check chk:invol-signed-sets
1. Với $n = 5$ và $m = 3$, hãy tìm cả hai vế của @eq:invol-alternating-binomial và liệt kê các điểm bất động của phép đối hợp.
2. Trên các tập con của $[3]$, quy tắc "bật tắt 1 nếu $2 \notin S$, ngược lại bật tắt 3" có phải là một phép đối hợp không? Nó có đổi dấu không?
:::
