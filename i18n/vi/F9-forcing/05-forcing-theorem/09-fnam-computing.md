---
title: "Tính toán với các tên"
source: content/F9-forcing/05-forcing-theorem/09-fnam-computing.md
source_hash: "e9193640"
translator: agent
reviewed_by: ""
---

Với ba điều kiện của Mục 5.1, bạn đã tìm mọi giá trị bằng tay. Một chương trình làm được việc đó cho mỗi poset hữu hạn và mỗi tên hữu hạn. Nó cũng có thể thử định lý forcing: nó tính “$p$ cưỡng bức $\varphi$” theo hai cách rồi so sánh. Các chương trình nằm trong `examples/F9/names`. Hàm `NewPoset` dựng các poset là cây. Với một poset khác, bạn hãy tự điền trường `Below`.

## Đây là mô hình nào?

Cho $\mathbb{P}$ là một poset hữu hạn có thứ tự phản đối xứng, được cho dưới dạng một tập hữu hạn di truyền, và cho $M$ là một mô hình bắc cầu đếm được bất kỳ của ZFC. Khi đó $\mathbb{P} \in M$, và mọi tập con của $\mathbb{P}$ thuộc $M$. Vậy một bộ lọc là generic trên $M$ khi và chỉ khi nó gặp *mọi* tập con trù mật của $\mathbb{P}$. Một bộ lọc $G$ như vậy thuộc $M$, và $M[G] = M$ theo phần 4 của @thm:fnam-extension.

Một tập trù mật chứa mỗi điều kiện tối tiểu $m$, vì $m$ là mở rộng duy nhất của $m$. Và tập các điều kiện tối tiểu là trù mật. Vậy một bộ lọc generic $G$ chứa một điều kiện tối tiểu $m$. Mỗi $p \in G$ có một mở rộng chung với $m$, và mở rộng này là $m$. Vậy các bộ lọc generic là các tập $\{p : m \le p\}$ với các điều kiện tối tiểu $m$. Chương trình liệt kê các bộ lọc này.

Các tên trong chương trình là hữu hạn: mỗi tên là một danh sách hữu hạn các mục, và các tên trong những mục này cũng hữu hạn. Giá trị của chúng là các tập hữu hạn di truyền. Các phát biểu là các công thức bị chặn, nên chúng đúng trong $M[G]$ khi và chỉ khi chúng đúng trong $\mathbf{V}$. Vậy chương trình không làm việc với một bản sao nhỏ của forcing. Nó tính chính quan hệ cưỡng bức của chương này, cho các poset hữu hạn, các tên hữu hạn và các công thức bị chặn. Điều nó không thể cho thấy là một bộ lọc không thuộc $M$.

## Giá trị

Một giá trị được lưu dưới dạng mã Ackermann của nó (@thm:zfc-ackermann). Mã của $\emptyset$ là $0$, và bit số $y$ trong mã của $x$ là $1$ nếu tập có mã $y$ là một phần tử của $x$. Các tập $0, 1, 2$ có mã $0, 1, 3$.

::: algorithm alg:fnam-evaluate (Giá trị của một tên)
Đầu vào: một tên hữu hạn $\tau$ và một bộ lọc $G$. Đầu ra: mã của $\tau_G$.

1. Đặt $v = 0$.
2. Với mỗi mục $(\sigma, p) \in \tau$ có $p \in G$:
   1. tính mã $y$ của $\sigma_G$ bằng chính thuật toán này;
   2. đặt bit $y$ của $v$ bằng $1$.
3. Đưa ra $v$.
:::

Phép đệ quy kết thúc, vì $\sigma$ có tầng nhỏ hơn $\tau$. Nếu hai mục cho cùng một $y$, thì bit đó được đặt hai lần, và giá trị có phần tử đó một lần. Trong chương trình, `t` là tên, còn bộ lọc là một số mà các bit của nó cho biết những điều kiện thuộc bộ lọc.

```go file=examples/F9/names/names.go region=evaluate
value := uint64(0)
for _, e := range t {
    if filter>>e.Cond&1 == 1 {
        value |= 1 << e.Name.Value(filter)
    }
}
return value
```

Với 8 tên của Mục 5.1, chương trình cho đúng bảng ở mục đó. Với tên $\rho$ của @ex:fnam-level-two, chương trình cho mã $3$ đối với cả hai bộ lọc, tức là tập $2$. Ở đây một mã có 64 bit, nên tầng của một tên không thể vượt quá $4$. Tập gồm cả 16 tập của $V_4$ có mã $2^{16} - 1$, và nếu thêm một tầng thì cần $2^{16}$ bit.

## Quan hệ cưỡng bức cho các công thức bị chặn

Điều khoản 5 của @def:fnam-star nói về mọi tên, và có vô hạn tên. Với một lượng từ bị chặn, chỉ các tên trong một miền xác định là cần xét.

::: proposition prop:fnam-bounded (Lượng từ bị chặn)
Cho $\tau \in M^{\mathbb{P}}$, cho $\varphi(x)$ là một phát biểu của ngôn ngữ forcing với một biến tự do $x$, và cho $p \in \mathbb{P}$.

1. Ta có $p \Vdash \forall x \in \tau\ \varphi(x)$ khi và chỉ khi $q \Vdash \varphi(\sigma)$ với mỗi mục $(\sigma, r) \in \tau$ và mỗi $q$ thỏa mãn $q \le p$ và $q \le r$.
2. Ta có $p \Vdash \exists x \in \tau\ \varphi(x)$ khi và chỉ khi tập các $q \le p$ có tính chất sau là trù mật dưới $p$: có một mục $(\sigma, r) \in \tau$ với $q \le r$ và $q \Vdash \varphi(\sigma)$.
:::

::: proof
*Phần 1.* Giả sử $p$ cưỡng bức phát biểu này, và cho $(\sigma, r) \in \tau$ và $q \le p, r$. Khi đó $q \Vdash \sigma \in \tau$ và $q \Vdash \forall x \in \tau\ \varphi(x)$, nên $q \Vdash \varphi(\sigma)$. Với chiều ngược lại, cho $G$ là một bộ lọc generic với $p \in G$, và cho $x \in \tau_G$. Khi đó $x = \sigma_G$ với một mục $(\sigma, r) \in \tau$ có $r \in G$. Một mở rộng chung $q \in G$ của $p$ và $r$ cưỡng bức $\varphi(\sigma)$. Vậy $\varphi(x)$ đúng trong $M[G]$.

*Phần 2.* Phát biểu này là $\neg \forall x \in \tau\ \neg \varphi(x)$. Theo quy tắc 2 của @cor:fnam-rules, nó được $p$ cưỡng bức khi và chỉ khi không có $s \le p$ nào cưỡng bức $\forall x \in \tau\ \neg \varphi(x)$. Theo phần 1, điều này nói rằng: với mỗi $s \le p$ có một mục $(\sigma, r)$ và một $q' \le s, r$ sao cho $q'$ không cưỡng bức $\neg \varphi(\sigma)$. Khi đó một $q \le q'$ nào đó cưỡng bức $\varphi(\sigma)$. Vậy tập này trù mật dưới $p$. Nếu tập này trù mật dưới $p$, thì ta có thể lấy $q' = q$.
:::

Vậy với một poset hữu hạn, các tên hữu hạn và một công thức bị chặn, mỗi điều khoản đặt hữu hạn câu hỏi, và quan hệ này tính được.

::: algorithm alg:fnam-force (Quan hệ cưỡng bức không cần bộ lọc)
Đầu vào: một điều kiện $p$ và một phát biểu bị chặn với các tên hữu hạn. Đầu ra: “có” nếu $p$ cưỡng bức phát biểu đó, và “không” trong trường hợp còn lại. Các chữ $q$ và $s$ chỉ các điều kiện.

1. Với $\sigma = \tau$: trả lời “có” nếu với mọi $q \le p$ và mọi $\pi$ trong hai miền xác định, $q$ cưỡng bức $\pi \in \sigma$ đúng khi $q$ cưỡng bức $\pi \in \tau$.
2. Với $\pi \in \tau$: trả lời “có” nếu với mỗi $s \le p$ có một $q \le s$ và một mục $(\sigma, r) \in \tau$ với $q \le r$ sao cho $q$ cưỡng bức $\pi = \sigma$.
3. Với $\neg \varphi$: trả lời “có” nếu không có $q \le p$ nào cưỡng bức $\varphi$.
4. Với $\varphi \wedge \psi$: trả lời “có” nếu $p$ cưỡng bức cả hai.
5. Với $\forall x \in \tau\ \varphi(x)$: dùng phần 1 của @prop:fnam-bounded.
:::

Chương trình có đúng năm trường hợp này. Các hàm `each`, `dense`, `all` và `some` của nó nói “với mỗi $q \le p$”, “trù mật dưới $p$”, “với mỗi mục” và “với một mục nào đó”.

```go file=examples/F9/names/force.go region=force
switch f := f.(type) {
case Eq:
    same := func(q int, x Name) bool { return P.Forces(q, In{x, f.A}) == P.Forces(q, In{x, f.B}) }
    return P.each(p, func(q int) bool {
        return all(f.A, func(e Entry) bool { return same(q, e.Name) }) &&
            all(f.B, func(e Entry) bool { return same(q, e.Name) })
    })
case In:
    return P.dense(p, func(q int) bool {
        return some(f.B, func(e Entry) bool { return P.Le(q, e.Cond) && P.Forces(q, Eq{f.A, e.Name}) })
    })
case Not:
    return P.each(p, func(q int) bool { return !P.Forces(q, f.F) })
case And:
    return P.Forces(p, f.F) && P.Forces(p, f.G)
case All:
    return P.each(p, func(q int) bool {
        return all(f.T, func(e Entry) bool { return !P.Le(q, e.Cond) || P.Forces(q, f.Body(e.Name)) })
    })
}
```

## Một phép thử định lý forcing

Lấy poset gồm năm điều kiện $\mathbb{1}, a, b, a_1, a_2$. Ở đây $a$ và $b$ không tương thích và nằm dưới $\mathbb{1}$, còn $a_1$ và $a_2$ không tương thích và nằm dưới $a$. Có ba bộ lọc generic: $\{\mathbb{1}, a, a_1\}$, $\{\mathbb{1}, a, a_2\}$ và $\{\mathbb{1}, b\}$. Đặt $\tau = \{(\emptyset, a_1), (\check{1}, b)\}$. Chương trình tìm được các câu trả lời sau.

| phát biểu | các điều kiện cưỡng bức phát biểu |
|---|---|
| $\tau = \check{0}$ | $a_2$ |
| $\check{0} \in \tau$ | $a_1$ |
| $\check{1} \in \tau$ | $b$ |
| $\neg\, \tau = \check{0}$ | $b$, $a_1$ |
| $\tau = \check{0} \vee \check{0} \in \tau$ | $a$, $a_1$, $a_2$ |
| $\exists x \in \tau\ (x = \check{0})$ | $a_1$ |
| $\forall x \in \tau\ (x = \check{0})$ | $a$, $a_1$, $a_2$ |

Ở hàng thứ năm, $a$ cưỡng bức tuyển này nhưng không cưỡng bức phần nào của nó. Tập ở mỗi hàng là một giá trị Boole: khi chứa một điều kiện thì nó chứa mọi điều kiện mạnh hơn, và nó chứa $a$ nếu nó chứa $a_1$ và $a_2$.

Cách tính thứ hai dùng định nghĩa: $p$ cưỡng bức $\varphi$ nếu $\varphi$ đúng với các giá trị của các tên, đối với mỗi bộ lọc generic chứa $p$. Một phép thử so sánh hai cách cho một danh sách gồm 3237 phát biểu bị chặn về 8 tên và cho cả năm điều kiện. Hai cách luôn cho cùng kết quả, đúng như định lý forcing nói.

Đây là một phép kiểm tra chương trình chứ không phải là một chứng minh của định lý. Với một poset hữu hạn, cả hai cách đều kết thúc. Với $\operatorname{Fn}(\omega, 2)$, cách thứ hai nói về một họ không đếm được các bộ lọc, và chỉ cách thứ nhất có thể đọc được trong $M$. Đó là lý do ta cần Mục 5.4 và Mục 5.5.

::: check chk:fnam-computing
1. Giá trị của $\{(\check{1}, \mathbb{1}), (\check{2}, \mathbb{1})\}$ có mã nào?
2. Dùng bảng để tìm các điều kiện cưỡng bức $\tau = \check{1}$.
3. Vì sao chương trình không cần tập mọi tập con trù mật của $\mathbb{P}$?
:::
