---
title: "Tính các tần suất"
source: content/N16-ergodic-theory/05-invariant-measures/09-uqe-computing.md
source_hash: "c6d2e508"
translator: agent
reviewed_by: ""
---

Một chương trình có thể đếm các từ có độ dài $l$ trong từ $\zeta^n(a)$, nhưng từ này tăng như $r^n$. Tốt hơn là đếm các chữ cái của phép thế $\zeta_l$, vì khi đó từ ấy không bao giờ phải viết ra.

::: algorithm alg:uqe-word-frequencies (Tần suất các từ của một phép thế)
Đầu vào: một phép thế nguyên thủy $\zeta$, một từ $w$ có độ dài $l$ trong ngôn ngữ của nó, và $n \ge 0$.

Đầu ra: một bảng gồm các từ có độ dài $l$ trong $\zeta^n(w)$ bắt đầu ở bên trong khối $\zeta^n(w_0)$, và số các vị trí của mỗi từ.

1. Bắt đầu với bảng chỉ có $w$, với số đếm $1$.
2. Lặp lại $n$ lần: tạo một bảng mới còn rỗng. Với mỗi từ $v$ của bảng cũ có số đếm $c$, và với mỗi từ $u$ trong hàng $\zeta_l(v)$, cộng $c$ vào số đếm của $u$.
:::

Bước 2 nhân vectơ của các số đếm với $Q_l$. Vì $\zeta_l$ là nguyên thủy, với $n$ lớn bảng có mọi từ có độ dài $l$ trong ngôn ngữ. Theo chứng minh của @thm:uqe-substitution các số đếm chia cho tổng của chúng dần tới các tần suất. Nếu có $K$ từ và không $\zeta(a)$ nào dài hơn $b$, thì chương trình xét nhiều nhất $nKb$ từ. Trong chương trình, `Row` tính $\zeta_l(v)$.

```go file=examples/N16/invariant/invariant.go region=frequencies
// WordCounts returns the number of places at which each word as long as w
// starts in the first block of the image of w after n steps.
func (z Substitution) WordCounts(w string, n int) map[string]int {
    count := map[string]int{w: 1}
    for range n {
        next := map[string]int{}
        for v, c := range count {
            for _, u := range z.Row(v) {
                next[u] += c
            }
        }
        count = next
    }
    return count
}
```

Với phép thế Thue-Morse và $w = 001$, các số đếm khi $n = 10$ là $170$ hoặc $171$ cho mỗi từ trong sáu từ, với tổng $1024$ (@fig:uqe-words). Để có các tần suất chính xác, ta kiểm tra $Q_l p = rp$ với một vectơ $p$ gồm các số hữu tỉ.

::: figure fig:uqe-words {fig=n16-uqe-words width=0.95}
Các từ có độ dài $3$ bắt đầu trong $2^n$ ký hiệu đầu tiên của dãy Thue-Morse. Trái: các số đếm của cả tám từ với $n = 4$. Phải: tỉ lệ nhỏ nhất và tỉ lệ lớn nhất của sáu từ có xuất hiện, với $n$ từ $3$ đến $12$, và giới hạn $\frac16$ là đường nét đứt.
:::

Cỡ của bảng là số các từ. Dãy Thue-Morse lần lượt có $2, 4, 6, 10, 12, 16, 20, 22$ từ với các độ dài từ $1$ đến $8$, còn phép dịch đầy đủ có $2^l$ từ (@exr:uqe-word-count).

## Các quỹ đạo của tích lệch

Với độ chính xác kép, tích $n^2\sqrt2$ khi $n = 10^6$ có thể có sai số $0.0002$. Ánh xạ $F$ của @ex:uqe-squares tránh được tích này. Ta lưu một điểm của $[0, 1)$ dưới dạng một số nguyên nhỏ hơn $2^{64}$ đếm các bội của $2^{-64}$. Phép cộng bỏ đi số nhớ cuối cùng chính là phép cộng modulo $1$. Nếu giá trị được lưu của $\alpha$ có sai số $\delta < 2^{-64}$, thì điểm thứ $n$ có sai số $n^2\delta$. Với $n = 10^6$ sai số này nhỏ hơn $10^{-7}$. Các độ lệch trong @sec:uqe-weyl đến từ các điểm này và @alg:erg-discrepancy. Với $N = 10^6$ ta được $0.0006$.

Một con số như vậy không cho thấy sự phân bố đều: một số hữu tỉ đủ gần $\alpha$ có độ lệch gần như giống hệt. Và @thm:erg-unique-uniform không nói $N$ phải lớn đến mức nào.

::: check chk:uqe-computing
1. @alg:uqe-word-frequencies tạo ra những bảng nào cho phép thế Fibonacci, $w = ab$ và $n = 1, 2$?
2. Thuật toán xét nhiều nhất bao nhiêu từ với phép thế Thue-Morse, $l = 3$ và $n = 10$?
3. Quỹ đạo trong các số nguyên 64 bit là tuần hoàn, vì chỉ có hữu hạn trạng thái. Vì sao nó vẫn hữu ích với $N = 10^6$?
:::
