---
title: "Tính toán"
source: content/F13-proof-theory/03-ordinal-notations/09-onot-computing.md
source_hash: "a716d30c"
translator: agent
reviewed_by: ""
---

Gói `ordinals` chứa các mã của chương này, và các chương trình của Chương 4 đến 6 dùng gói đó. Một mã được lưu dưới dạng danh sách các số mũ của nó, `type Code []Code`. Vậy $0$ là danh sách rỗng, `Pow(a)` là $\omega^a$, và `Nat(n)` là số $n$.

## Phép so sánh

Đây là @alg:onot-compare, đúng từng chữ:

```go file=examples/F13/ordinals/code.go region=compare
// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:onot-compare).
func Compare(a, b Code) int {
    for i := 0; i < len(a) && i < len(b); i++ {
        if c := Compare(a[i], b[i]); c != 0 {
            return c // the first exponents that differ decide
        }
    }
    return cmp.Compare(len(a), len(b)) // one sum continues the other
}
```

Kiểu này cũng có những giá trị không phải là mã, chẳng hạn $1 + \omega$. Hàm `IsCode` tìm ra chúng. Các hàm cho các phép toán đòi hỏi đầu vào là các mã, và chúng trả về các mã.

## Các phép toán

::: algorithm alg:onot-arithmetic (Số học của các mã) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Đầu vào: các mã $\alpha$ và $\beta$ với các số mũ $\alpha_1, \dots, \alpha_k$ và $\beta_1, \dots, \beta_l$, và một số $n$.

1. *Tổng tự nhiên* $\alpha \oplus \beta$: trong khi cả hai danh sách còn số hạng, so sánh hai số hạng đầu tiên của chúng và chuyển số hạng lớn hơn xuống cuối kết quả. Sau đó thêm phần còn lại.
2. *Tổng thông thường* $\alpha + \beta$: nếu $\beta = 0$, trả về $\alpha$. Nếu không, bỏ khỏi phần cuối của $\alpha$ mọi số hạng có $\alpha_i < \beta_1$, và thêm các số hạng của $\beta$.
3. *Tích thông thường* $\alpha \cdot \beta$: nếu $\alpha = 0$, trả về $0$. Nếu không, bắt đầu với $0$. Với $j = 1, \dots, l$, cộng thêm $\alpha$ nếu $\beta_j = 0$, và cộng thêm $\omega^{\alpha_1 + \beta_j}$ nếu $\beta_j > 0$; trong cả hai trường hợp, hãy cộng theo bước 2.
4. *Chuẩn* $N(\alpha)$: trả về $k + N(\alpha_1) + \dots + N(\alpha_k)$.
5. *Bước* $\alpha[n]$: nếu $\alpha = 0$, trả về $0$. Nếu $\alpha_k = 0$, bỏ số hạng cuối. Nếu $\alpha_k$ là một số thứ tự kế tiếp $\eta + 1$, thay số hạng cuối bằng $n + 1$ số hạng $\omega^\eta$. Nếu $\alpha_k$ là một số thứ tự giới hạn, thay số hạng cuối bằng $\omega^{\alpha_k[n]}$.
:::

Bước 1 đúng vì nó là phép trộn hai danh sách đã sắp. Bước 2 là @eq:onot-ordinary-sum. Bước 3 dùng việc phép nhân phân phối đối với một tổng ở bên phải (phần 3 của @prop:oar-mul-laws) và tích với một lũy thừa, @lem:oar-normal-arith. Bước 5 là @def:onot-fundamental-sequence, và đoạn chương trình cho bước này ngắn:

```go file=examples/F13/ordinals/walk.go region=walk
// At returns a[n], the n-th member of the fundamental sequence of a limit a (def:onot-fundamental-sequence).
func At(a Code, n int) Code {
    k := len(a) - 1
    front, e := a[:k], a[k] // a = front + w^e
    if IsSucc(e) {
        return join(front, repeat(e[:len(e)-1], n+1))
    }
    return join(front, Pow(At(e, n)))
}

// Step goes one step down with the number n: from b+1 to b, and from a limit a to a[n]. The code 0 has no step, and Step
// returns it again.
func Step(a Code, n int) Code {
    switch {
    case IsSucc(a):
        return a[:len(a)-1]
    case IsLimit(a):
        return At(a, n)
    }
    return a
}

// Walk returns the walk down from a with the number n: a, its step, the next step, and so on to 0. It ends early after
// limit steps, since many walks are too long for any machine.
func Walk(a Code, n, limit int) []Code {
    w := []Code{a}
    for len(a) > 0 && len(w) <= limit {
        a = Step(a, n)
        w = append(w, a)
    }
    return w
}
```

Gói còn có nhiều hơn: `Exp2` cho các lũy thừa $2^\alpha$ của @exr:onot-two-power, `Otimes` cho tích của @exr:onot-natural-product, và `Number` cho số của một mã trong @eq:onot-number.

## Mọi mã có chuẩn cho trước

Một mã có chuẩn $n \ge 1$ có số hạng đầu tiên $\omega^\xi$ và phần còn lại $\rho$, với $N(\xi) + N(\rho) = n - 1$. Vậy các danh sách cho các chuẩn $0, \dots, n - 1$ cho ta danh sách cho $n$: lấy mỗi cặp $\xi, \rho$ có các chuẩn thích hợp, và giữ cặp đó nếu $\rho = 0$ hoặc $\xi$ ít nhất bằng số mũ đầu tiên của $\rho$. Hàm `Codes` làm việc này rồi sắp kết quả. Nó cho ta các số đếm của @sec:onot-norm. Một phép kiểm thử so sánh chúng với một công thức đếm các cây có gốc mà không dùng đến mã.

Các phép kiểm thử dùng các danh sách này làm nguồn ví dụ. Với mọi bộ ba mã có chuẩn nhiều nhất là 4, chúng kiểm tra các luật trong các phần 1 đến 3 của @prop:onot-natural-sum. Với mọi cặp mã có chuẩn nhiều nhất là 5, chúng kiểm tra phần 2 của @lem:onot-norm-step, và chúng kiểm tra phần 3 cho các đường đi có nhiều nhất 200 bước. Làm một phép kiểm thử như vậy trước khi bắt đầu một chứng minh là một thói quen tốt. Nhờ đó ta thấy ngay nếu một cận quá yếu: với $N(\beta) \le n + 2$ ở chỗ của $N(\beta) \le n$, phần 2 của bổ đề đã sai với $\beta = 2$, $\lambda = \omega$ và $n = 0$, vì $\omega[0] = 1$.

::: check chk:onot-computing

1. Chạy từng bước `Compare` cho $\omega^2 + 1$ và $\omega^2 + \omega$. Có bao nhiêu lời gọi?
2. Những phép toán nào cần phép so sánh các mã, và những phép toán nào không cần?
3. Nhân $(\omega + 1) \cdot (\omega + 2)$ bằng bước 3 của @alg:onot-arithmetic.
:::
