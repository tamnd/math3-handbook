---
title: "Tính toán"
source: content/F13-proof-theory/05-provably-total/09-ptot-computing.md
source_hash: "65184b58"
translator: agent
reviewed_by: ""
---

Một máy tính có nói được điều gì về những hàm tăng như thế này không? Về giá trị của chúng thì không nhiều. Nhưng các bước thì đơn giản, và với các đối số nhỏ, ta có thể theo dõi chúng. Gói `examples/F13/fastgrowing` có hai hệ thống phân cấp, các dãy có kiểm soát dài nhất và đường đi sai. Nó dùng các mã của @sec:onot-computing và các tên của @sec:gent-computing. Mọi con số trong chương này mà lời văn không tính ra đều đến từ các phép kiểm thử của gói này.

## Các hệ thống phân cấp

::: algorithm alg:ptot-hierarchy (Đường đi Hardy có giới hạn số bước) {lean="none: chương trình trong examples/F13/fastgrowing kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: một mã $\alpha$, một số $n$ và một giới hạn số bước $L$. Để tính $F_\alpha(n)$, hãy bắt đầu với mã $\omega^\alpha$ ở chỗ của $\alpha$.

1. Đặt $a = \alpha$, $m = n$ và $i = 0$.
2. Nếu $a = 0$ thì dừng với giá trị $m$.
3. Nếu $i$ cộng với số các số hạng của $a$ lớn hơn $L$ thì dừng với câu trả lời “quá lớn”.
4. Nếu $a = b + 1$ thì thay $(a, m)$ bằng $(b, m + 1)$. Nếu $a$ là mã giới hạn thì thay $a$ bằng $a[m]$. Cộng 1 vào $i$ rồi quay về bước 2.
:::

Theo @thm:ptot-hardy, giá trị $m$ được trả ra là giá trị đúng. Trong bước 3, ta được phép dừng vì mỗi số hạng cần thêm ít nhất một bước. Câu trả lời “quá lớn” có nghĩa là đường đi có nhiều hơn $L$ bước. Nó không nói rằng đường đi kéo dài vô tận, và ta biết rằng không phải như vậy. Bước 3 cũng bảo vệ bộ nhớ. Mã $\omega^\omega[m]$ ngắn, nhưng $\omega^3[m]$ có $m + 1$ số hạng, và nếu không có giới hạn số bước thì một mã như vậy có thể làm đầy bộ nhớ chỉ trong một bước.

```go file=examples/F13/fastgrowing/hierarchy.go region=hardy
// A State is a pair of a code and a number. The walk of Hardy goes from one state to the next.
type State struct {
    A Code
    N int
}

// Next is one step: from b+1 to b, and the number grows by 1; or from a limit a to a[n] with the same number n.
func (s State) Next() State {
    if ordinals.IsSucc(s.A) {
        return State{s.A[:len(s.A)-1], s.N + 1}
    }
    return State{ordinals.Step(s.A, s.N), s.N}
}

// Hardy returns H_a(n) of the hierarchy of Hardy (def:ptot-hardy) and the number of steps of the walk from (a, n) to the
// code 0. It answers ErrTooLarge if there are more than limit steps.
func Hardy(a Code, n, limit int) (value, steps int, err error) {
    s := State{a, n}
    for len(s.A) > 0 {
        if steps+len(s.A) > limit { // each term needs a step
            return 0, steps, ErrTooLarge
        }
        s = s.Next()
        steps++
    }
    return s.N, steps, nil
}
```

Đường đi cần ít nhất $F_\alpha(n) - n$ bước, nên nó chỉ đến được các giá trị nhỏ. Với các giá trị lớn hơn, hàm `Fast` dùng các công thức của $F_0$, $F_1$ và $F_2$, và lặp lại $F_2$ để có $F_3$. Các số là số nguyên có độ dài tùy ý, và giới hạn là số chữ số nhị phân.

```go file=examples/F13/fastgrowing/hierarchy.go region=fast
// Fast returns F_a(n) of the fast-growing hierarchy (def:ptot-fast-growing) if this number has at most bits binary
// digits, and ErrTooLarge if it has more.
func Fast(a Code, n *big.Int, bits int) (*big.Int, error) {
    switch {
    case len(a) == 0: // F_0(n) = n + 1
        return fit(new(big.Int).Add(n, one), bits)
    case ordinals.Equal(a, ordinals.One): // F_1(n) = 2n + 1
        return fit(new(big.Int).Add(new(big.Int).Lsh(n, 1), one), bits)
    case ordinals.Equal(a, codeTwo): // F_2(n) = 2^(n+1) (n+1) - 1
        m := new(big.Int).Add(n, one)
        if !m.IsInt64() || m.Int64() >= int64(bits) {
            return nil, ErrTooLarge
        }
        return fit(m.Sub(m.Lsh(m, uint(m.Int64())), one), bits)
    case n.Sign() == 0: // F_a(0) = 1 for each a
        return big.NewInt(1), nil
    case ordinals.Equal(a, ordinals.Omega) && n.Cmp(two) <= 0: // F_ω(n) = F_{n+1}(n)
        return Fast(ordinals.At(a, int(n.Int64())), n, bits)
    case ordinals.Equal(a, ordinals.Nat(3)) && n.Cmp(two) <= 0: // n + 1 repetitions of F_2
        v, err := n, error(nil)
        for i := int64(0); i <= n.Int64() && err == nil; i++ {
            v, err = Fast(codeTwo, v, bits)
        }
        return v, err
    }
    return nil, ErrTooLarge // the value is at least F_3(3), and this has more than 2^69 binary digits
}

// fit returns v if it has at most bits binary digits.
func fit(v *big.Int, bits int) (*big.Int, error) {
    if v.BitLen() > bits {
        return nil, ErrTooLarge
    }
    return v, nil
}
```

Các phép kiểm thử bao gồm những gì? Với các mã có chuẩn nhiều nhất bằng 5, chúng so sánh ba cách tính $F_\alpha(n)$: hàm `Fast`, ba đẳng thức của định nghĩa, và đường đi Hardy từ $\omega^\alpha$. Với $n \le 13$ cho $\alpha$ hữu hạn, $n \le 3$ cho các mã khác và giới hạn là 5000 đẳng thức, có 73 cặp $(\alpha, n)$ để so sánh. Cả ba cách cho cùng kết quả trên các cặp này. Với $\alpha \ge 3$ và chuẩn nhiều nhất bằng 6, chỉ có bốn giá trị với $1 \le n \le 2$ có nhiều nhất $2^{30}$ chữ số nhị phân: $F_3(1)$, $F_3(2)$, $F_\omega(1)$ và $F_\omega(2)$. Chương trình tính $F_3(2)$ với tất cả các chữ số của nó và so sánh số này với @eq:ptot-f3-of-2.

Đây là một phần rất nhỏ của hệ thống phân cấp. Phép kiểm thử cho @thm:ptot-domination lấy các mã có chuẩn nhiều nhất bằng 5, lấy $n \le 8$ và các giá trị có nhiều nhất 5000 chữ số nhị phân. Như vậy còn lại 28 phép so sánh. Với $\alpha \ge \omega + 1$ và $n \ge 1$, không phép kiểm thử nào chạm đến một giá trị của $F_\alpha$. Bảng giá trị của $F_\alpha$ không phải là chỗ mà một máy tính giúp được. Nó giúp được với các đường đi.

## Các đường đi dài nhất

Dãy có kiểm soát dài nhất lấy mã lớn nhất được phép trong mỗi bước. Vậy ta cần một hàm tìm mã lớn nhất $b < a$ có $N(b) \le m$. Hàm này giữ lại nhiều số hạng nhất có thể của $a$, làm cho số mũ tiếp theo nhỏ đi, rồi lấp đầy phần còn lại của hạn mức bằng những số hạng lớn nhất còn vừa.

```go file=examples/F13/fastgrowing/controlled.go region=controlled
// Below returns the largest code b < a with a norm of at most m. The code a is not 0.
func Below(a Code, m int) Code {
    for k := len(a) - 1; ; k-- { // keep the first k terms, and make the next exponent smaller
        front := a[:k:k]
        r := m - ordinals.Norm(front)
        switch {
        case r < 0:
            continue
        case r == 0 || len(a[k]) == 0:
            return front
        }
        return append(front, fill(Below(a[k], r-1), r)...)
    }
}

// fill returns the largest code with the first exponent e and a norm of at most r, where N(e) < r.
func fill(e Code, r int) Code {
    c := Code{e}
    for r -= 1 + ordinals.Norm(e); r > 0; r -= 1 + ordinals.Norm(e) {
        if ordinals.Norm(e) >= r {
            e = Below(e, r-1)
        }
        c = append(c, e)
    }
    return c
}

// Longest returns the longest sequence a > a_1 > a_2 > ... > a_l such that the norm of a_i is at most g(g(...g(n))) with i
// signs g (def:ptot-controlled). Each member is the largest one that is allowed. It gives up with ErrTooLarge if l is
// more than limit.
func Longest(a Code, g func(int) int, n, limit int) ([]Code, error) {
    var s []Code
    for len(a) > 0 {
        if len(s) == limit {
            return s, ErrTooLarge
        }
        n = min(g(n), limit+1) // a larger bound for the norm changes nothing below the limit
        a = Below(a, n)
        s = append(s, a)
    }
    return s, nil
}
```

Phép kiểm thử so sánh `Below` với một phép tìm kiếm trên mọi mã có chuẩn nhiều nhất bằng 6. Nó cũng so sánh `Longest` với một phép tìm kiếm trên mọi dãy có kiểm soát, cho các mã bắt đầu có chuẩn nhiều nhất bằng 5, cho hàm $g(x) = x + 1$ và $n = 0, 1$. Với $n$ lớn hơn, có quá nhiều dãy để xem hết, và ta dựa vào lập luận của @sec:ptot-controlled.

Hãy xem các dãy từ $\omega^2$ và từ $\omega^\omega$ đối với $g(x) = x + 1$ và $n = 2$:
$$ \begin{aligned} & \omega^2 > \omega + 1 > \omega > 5 > 4 > \dots > 0 , \\ & \omega^\omega > \omega^2 > \omega \cdot 2 > \omega + 3 > \omega + 2 > \omega + 1 > \omega > 9 > 8 > \dots > 0 . \end{aligned} $$
Dãy thứ nhất có 8 phần tử, và dãy thứ hai có 16 phần tử. Với $\omega^\omega$, hạn mức 3 là đủ cho $\omega^2$, còn khi bắt đầu từ $\omega^2$ thì mã này không nhỏ hơn mã bắt đầu. Trong khi dãy thứ hai đi xuống qua các mã trên $\omega$, hạn mức tăng lên, nên bước nhảy đến một số lớn hơn. Với mã bắt đầu $\omega^\omega + 1$, phần tử đầu tiên là $\omega^\omega$, và hạn mức lớn hơn một đơn vị khi ta rời khỏi mã này. Độ dài đi từ 16 lên 184.

Điều gì xảy ra nếu $g$ tăng nhanh hơn? Với $g(x) = 2x + 2$, dãy dài nhất từ $\omega \cdot 2$ cho $n = 1$ có 50 phần tử, còn với $g(x) = x + 1$, nó có 5 phần tử. Theo @thm:ptot-controlled, việc chọn một hàm đệ quy nguyên thủy $g$ khác làm thay đổi mã $\beta$ trong cận, nhưng $\beta$ vẫn ở dưới $\varepsilon_0$.

## Đường đi sai

Hàm cuối cùng đi theo đường đi sai của @lem:ptot-false-path. Các tên, các quy tắc cuối của chúng và các phần của chúng đến từ gói của Chương 4.

```go file=examples/F13/fastgrowing/falsepath.go region=falsepath
// FalsePath goes up from a name h without cuts whose last sequent has the formula goal = ∃y A(y), where A has only
// bounded quantifiers, and else only false formulas with bounded quantifiers. At each rule it takes a premise with the
// same property. It stops at the first step for ∃ with a number k such that A(k) is true, and returns the names on the
// path and k (lem:ptot-false-path). It gives up with ErrTooLarge after limit steps.
func FalsePath(h *om.Name, goal *om.Formula, limit int) (path []*om.Name, k int, err error) {
    path = append(path, h)
    for range limit {
        r, n := h.Rule(), 0
        switch r.Kind {
        case om.ExR:
            if r.Main.Eq(goal) && om.Test(Instance(goal, r.K)) {
                return path, r.K, nil
            }
        case om.AndR:
            if om.Test(r.Main.A) {
                n = 1 // the first part is true, so the second one is false
            }
        case om.AllR:
            n, _ = om.Witness(cutelim.Not(r.Main)) // the least n with a false instance
        }
        h = h.Part(n)
        path = append(path, h)
    }
    return path, 0, ErrTooLarge
}
```

Tại mỗi tên, phép kiểm thử kiểm tra bất biến của bổ đề: số thứ tự nhỏ hơn số thứ tự ngay trước, và mọi công thức đều sai, trừ công thức đích. Nó làm việc này cho định lý của @ex:ptot-half với các đầu vào $0, 1, \dots, 6$ và cho cái thang của @ex:ptot-ladder. Đây là hai định lý nhỏ. Với mọi chứng minh khác trong $\mathsf{PA}$, ta có bổ đề.

Đường đi sai là một chương trình có được từ một chứng minh. Đây là khuôn mẫu của một chủ đề lớn hơn: Chương 7 biến các chứng minh thành các chương trình bằng một phương pháp khác.

::: check chk:ptot-computing

1. Hàm `Hardy` trả lời “quá lớn” cho $\omega^3$, $n = 2$ và giới hạn 5000. Từ câu trả lời này, bạn biết gì về $F_3(2)$?
2. Trong bước 3 của @alg:ptot-hierarchy, ta đếm các số hạng của $a$. Vì sao mỗi số hạng thật sự cần một bước của riêng nó?
3. Tính mã lớn nhất dưới $\omega^2$ có chuẩn nhiều nhất bằng 5, trước hết bằng tay rồi bằng quy tắc của `Below`.
4. Đường đi sai cho $n = 6$ trong @ex:ptot-half có 119 tên. Một vòng lặp thử $y = 0, 1, 2, \dots$ cần bốn phép thử. Vì sao ta nghiên cứu con đường dài hơn?
:::
