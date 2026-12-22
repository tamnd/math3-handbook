---
title: "Nâng nghiệm"
source: content/A7-commutative-algebra/08-completion-artin-rees/08-acmp-hensel.md
source_hash: "cbb6a8e5"
translator: agent
reviewed_by: ""
---

Mục mở đầu đã giải $x^2 = -1$ trong $\mathbb{Z}_5$ lần lượt từng chữ số một. Trong một vành địa phương đầy đủ, cách làm này áp dụng được cho mọi nghiệm đơn. Phương pháp Newton $a \mapsto a - f(a)/f'(a)$ còn nhân đôi số chữ số đúng sau mỗi bước.

Cho $f = \sum c_jx^j$ là một đa thức trên một vành $A$, và $f' = \sum jc_jx^{j-1}$ là đạo hàm của nó. Định lý nhị thức cho
$$ f(a + h) = f(a) + f'(a)h + g\,h^2 \qquad \text{với } a, h \in A , $$ {#eq:acmp-taylor}
với một phần tử $g \in A$ phụ thuộc vào $a$ và $h$. Không cần chia cho $2$.

::: proposition prop:acmp-hensel (Bổ đề Hensel cho vành địa phương đầy đủ)
Cho $A$ là một vành địa phương đầy đủ với iđêan tối đại $\mathfrak{m}$, cho $f \in A[x]$, và cho $a \in A$ thỏa mãn
$$ f(a) \in \mathfrak{m} \qquad \text{và} \qquad f'(a) \notin \mathfrak{m} . $$
Khi đó có đúng một $b \in A$ với $f(b) = 0$ và $b \equiv a \pmod{\mathfrak{m}}$.
:::

::: proof
Đặt $a_0 = a$ và $a_{n+1} = a_n - f(a_n)/f'(a_n)$. Ta chứng minh bằng quy nạp rằng $a_n \equiv a \pmod{\mathfrak{m}}$ và $f(a_n) \in \mathfrak{m}^{2^n}$. Điều này đúng với $n = 0$. Giả sử nó đúng với $n$. Khi đó $f'(a_n) \equiv f'(a) \not\equiv 0 \pmod{\mathfrak{m}}$, nên $f'(a_n)$ khả nghịch, và $a_{n+1}$ được xác định. Bước nhảy $h = -f(a_n)/f'(a_n)$ nằm trong $\mathfrak{m}^{2^n}$. Vậy $a_{n+1} \equiv a \pmod{\mathfrak{m}}$, và theo @eq:acmp-taylor
$$ f(a_{n+1}) = f(a_n) + f'(a_n)h + gh^2 = gh^2 \in \mathfrak{m}^{2^{n+1}} . $$
Vì $a_{n+1} - a_n \in \mathfrak{m}^{2^n}$ và $A$ đầy đủ, có một $b \in A$ với $b \equiv a_n \pmod{\mathfrak{m}^{2^n}}$ với mọi $n$. Khi đó $f(b) \equiv f(a_n) \equiv 0 \pmod{\mathfrak{m}^{2^n}}$ với mọi $n$, nên $f(b) \in \bigcap \mathfrak{m}^n = 0$.

Về tính duy nhất, cho $f(b) = f(b') = 0$ với $b \equiv b' \equiv a \pmod{\mathfrak{m}}$, và đặt $h = b' - b \in \mathfrak{m}$. Theo @eq:acmp-taylor, $0 = h(f'(b) + gh)$. Nhân tử thứ hai không nằm trong $\mathfrak{m}$, nên nó khả nghịch, và $h = 0$.
:::

::: lean prop:acmp-hensel
:::

Ở đây $a$ modulo $\mathfrak{m}$ là một nghiệm đơn của $f$ trên trường thặng dư. Nhiều sách phát biểu bổ đề cho $f$ đơn khởi, nhưng chứng minh không dùng điều này. Với $\mathbb{Z}_p$, đây là bổ đề cổ điển của Hensel. Điều kiện $f'(a) \notin \mathfrak{m}$ là quan trọng: $x^2 - 5$ có nghiệm $0$ modulo $5$, nhưng không có nghiệm trong $\mathbb{Z}_5$. Bổ đề cũng cho thấy một khác biệt giữa một vành và đầy đủ hóa của nó. Trong $\mathbb{Z}_{(5)}$, đa thức $x^2 + 1$ có nghiệm đơn $2$ modulo $5$ nhưng không có nghiệm nào.

::: algorithm alg:acmp-newton (Phương pháp Newton modulo $p^n$)
Đầu vào: một đa thức $f$ trên $\mathbb{Z}$, một số nguyên tố $p$, một số nguyên $a$ với $f(a) \equiv 0$ và $f'(a) \not\equiv 0 \pmod p$, và $n \ge 1$. Đầu ra: nghiệm $b$ của $f$ modulo $p^n$ với $b \equiv a \pmod p$.

1. Đặt $e = 1$, số chữ số đúng.
2. Khi $e < n$, thay $e$ bởi $\min(2e, n)$ và thay $a$ bởi $a - f(a)f'(a)^{-1} \bmod p^e$.
3. Trả về $a \bmod p^n$.
:::

```go file=examples/A7/completion/completion.go region=newton
for e := 1; e < n; { // a is a root modulo p^e
    e = min(2*e, n)
    q := new(big.Int).Exp(p, big.NewInt(int64(e)), nil)
    y, d := Eval(f, a, q)
    d.ModInverse(d, q)              // f'(a) is a unit modulo p, so modulo q as well
    a.Sub(a, y.Mul(y, d)).Mod(a, q) // the Newton step a - f(a)/f'(a)
}
```

::: example ex:acmp-newton (Hai căn bậc hai)
Với $f = x^2 + 1$ và $p = 5$, bắt đầu với $a = 2$. Bước thứ nhất làm việc modulo $25$: $f(2) = 5$ và $f'(2) = 4$ với $4 \cdot 19 = 76 \equiv 1$, nên $a = 2 - 5 \cdot 19 = -93 \equiv 7$. Bước thứ hai làm việc modulo $625$: $f(7) = 50$ và $14^{-1} \equiv 134$, nên $a = 7 - 50 \cdot 134 = -6693 \equiv 182$. Hai bước cho bốn chữ số, và bước thứ ba cho tám chữ số (@fig:acmp-newton). Với $f = x^2 - 2$ và $p = 7$, nghiệm $3$ nâng lên thành $10$ modulo $7^2$ và thành $108$ modulo $7^3$, vì $108^2 - 2 = 34 \cdot 7^3$.
:::

::: figure fig:acmp-newton {fig=a7-acmp-newton width=0.85}
Phương pháp Newton cho $x^2 + 1$ xuất phát từ nghiệm $2$ modulo $5$. Mỗi hàng cho các chữ số cơ số 5 của $a_n$, với chữ số thấp nhất ở bên phải. Các chữ số đúng được tô đậm. Số lượng của chúng nhân đôi sau mỗi bước: $1$, $2$, $4$, $8$.
:::

Bổ đề cho ta các phần tử mới của các vành đầy đủ. Trong $k[[x]]$ với $2 \neq 0$ trong $k$, đa thức $T^2 - (1 + x)$ có nghiệm đơn $1$ modulo $(x)$. Vậy $1 + x$ có một căn bậc hai trong $k[[x]]$, đúng như @ex:acmp-quotient cần. Trong $\mathbb{Z}_p$, đa thức $x^{p-1} - 1$ có $p - 1$ nghiệm đơn modulo $p$. Vậy $\mathbb{Z}_p$ chứa $p - 1$ nghiệm phân biệt của $x^{p-1} - 1$, mỗi nghiệm ứng với một lớp thặng dư khác không.

## Định lý cấu trúc của Cohen

Có bao nhiêu vành địa phương đầy đủ? Cohen đã chỉ ra rằng các vành chuỗi lũy thừa cho ta mọi vành Noether trong số đó dưới dạng thương [@cohen1946]. Cho $A$ là một vành địa phương Noether đầy đủ với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k$, và giả sử $\mathfrak{m}$ được sinh bởi $n$ phần tử.

1. Nếu $A$ chứa một trường, thì $A$ chứa một trường ánh xạ đẳng cấu lên $k$, và $A \cong k[[x_1, \dots, x_n]]/J$ với một iđêan $J$ nào đó.
2. Nếu $A$ không chứa trường nào, thì $k$ có đặc số $p > 0$. Khi đó có một vành định giá rời rạc đầy đủ $W$ với iđêan tối đại $(p)$ và trường thặng dư $k$, và $A \cong W[[x_1, \dots, x_n]]/J$ với một iđêan $J$ nào đó.

Một vành định giá rời rạc đầy đủ là một miền địa phương đầy đủ, không phải là trường, có iđêan tối đại là iđêan chính. Với $k = \mathbb{F}_p$ ta có $W = \mathbb{Z}_p$. Chương 10 nghiên cứu các vành định giá rời rạc, và Chương 11 nghiên cứu các vành địa phương chính quy. Giả sử $A$ chính quy có chiều $n$ và chứa một trường, và $n$ phần tử sinh đã được chọn. Khi đó $J = 0$ và $A \cong k[[x_1, \dots, x_n]]$. @exr:acmp-cohen chứng minh phần 1 khi $k$ có đặc số $0$. Ở đó bổ đề Hensel tìm ra trường nằm bên trong $A$. Trường hợp tổng quát cần nhiều công cụ hơn và không được chứng minh trong sách này.

::: check chk:acmp-hensel
1. Trong các số $2$, $6$ và $11$, số nào là bình phương trong $\mathbb{Z}_5$?
2. Nâng nghiệm $1$ của $x^3 - 6$ modulo $5$ thành một nghiệm modulo $25$.
3. Đa thức $x^4 - 1$ có bao nhiêu nghiệm trong $\mathbb{Z}_5$, và modulo $5$ chúng là gì?
:::
