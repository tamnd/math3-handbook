---
title: "Cá cược về một số ngẫu nhiên"
source: content/T8-diophantine-approximation/11-metric-approximation/01-dmet-opening.md
source_hash: "be069ed7"
translator: agent
reviewed_by: ""
---

Một người bạn chọn ngẫu nhiên $\xi$ trong $[0, 1)$. Bạn thắng nếu $\lvert\xi - \frac pq\rvert < \frac1{q^2\log q}$ với vô hạn phân số $\frac pq$ có $q \geq 2$. Bạn có nhận cược không? Và với $q^2(\log q)^2$ thay cho $q^2\log q$ thì sao? Theo định lý Dirichlet (T1, @prop:cfr-dirichlet), mọi số vô tỉ đều cho phép sai số $\frac1{q^2}$. Cuộc cược đòi hỏi thêm một chút.

Trong chương này, $\alpha$, $\beta$, $\gamma$ và $\xi$ là các số thực, và không có chữ cái nào chỉ một số đại số. Một hàm $\psi$ cho một số $\psi(q) \geq 0$ với mỗi số nguyên $q \geq 1$. Ta viết $\operatorname{leb}(E)$ cho độ đo Lebesgue của $E$, và $\varphi(q)$ cho số các số nguyên từ $1$ đến $q$ nguyên tố cùng nhau với $q$.

::: definition def:dmet-approximable (Tập $W(\psi)$) {lean="none: Mathlib has this set on the circle as AddCircle.addWellApproximable"}
Với $q \geq 1$, gọi $A_q$ là tập mọi $\xi \in [0, 1)$ mà với nó có một số nguyên $a$ nguyên tố cùng nhau với $q$ và thỏa mãn
$$ \Bigl\lvert\xi - \frac aq\Bigr\rvert < \frac{\psi(q)}q . $$ {#eq:dmet-approximable}
Gọi $W(\psi)$ là tập mọi $\xi$ nằm trong $A_q$ với vô hạn $q$. Các số trong tập này được gọi là $\psi$-xấp xỉ được. Trong trường hợp $\psi(q) = q^{1-\tau}$, ta viết $W(\tau)$.
:::

Với $\xi$ và $q$ cho trước, chỉ hữu hạn $a$ thỏa mãn @eq:dmet-approximable. Vậy $W(\psi)$ là tập các $\xi$ có vô hạn phân số tối giản $\frac aq$ thỏa mãn @eq:dmet-approximable. Số nguyên $a$ có thể âm hoặc lớn hơn $q$. Hãy nối hai đầu của $[0, 1)$ thành một đường tròn. Khi đó $A_q$ là hợp của $\varphi(q)$ khoảng có độ dài $2\psi(q)/q$, mỗi khoảng quanh một phân số tối giản (@fig:dmet-intervals). Các tâm cách nhau ít nhất $\frac1q$. Vậy với $\psi(q) \leq \frac12$, các khoảng rời nhau, và
$$ \operatorname{leb}(A_q) = \frac{2\psi(q)\varphi(q)}q . $$ {#eq:dmet-measure}
Với $\psi(q) > \frac12$, chúng có thể chồng lên nhau, và khi đó vế phải chỉ là một cận trên.

::: figure fig:dmet-intervals {fig=t8-dmet-intervals width=0.95}
Các tập $A_q$ với $3 \leq q \leq 12$, mỗi $q$ một hàng. Trái: $\psi(q) = \frac1{q\log q}$. Phải: $\psi(q) = \frac1{q(\log q)^2}$. Một số thắng cược nếu đường thẳng đứng của nó gặp vô hạn hàng tại một khoảng.
:::

::: proposition prop:dmet-convergence (Nửa hội tụ) {lean="none: Mathlib có bổ đề Borel-Cantelli thứ nhất, cơ sở của mệnh đề này, là MeasureTheory.measure_limsup_atTop_eq_zero; chưa có liên kết"}
Nếu $\sum_q \psi(q)\frac{\varphi(q)}q < \infty$ thì $\operatorname{leb}(W(\psi)) = 0$.
:::

::: proof
Theo @eq:dmet-measure, tổng các độ đo $\operatorname{leb}(A_q)$ là hữu hạn. Vậy theo bổ đề Borel-Cantelli (N6, @prop:mct-borel-cantelli), hầu mọi $\xi$ chỉ nằm trong hữu hạn $A_q$.
:::

::: example ex:dmet-bet (Hai tổng của cuộc cược)
Với cuộc cược thứ hai, $\psi(q) = \frac1{q(\log q)^2}$. Vì $\varphi(q) \leq q$, tổng trong @prop:dmet-convergence không quá $\sum\frac1{q(\log q)^2} < \infty$. Đừng nhận cuộc cược này: hầu mọi $\xi$ đều thua.

Với cuộc cược thứ nhất, tổng là $\sum\frac{\varphi(q)}{q^2\log q}$. Thừa số $\frac{\varphi(q)}q$ nhỏ với một số $q$, nhưng không nhỏ theo trung bình. Đặt $\Phi(x) = \sum_{n\leq x}\varphi(n)$. Vì $\Phi(x) = \frac3{\pi^2}x^2 + O(x\log x)$ (T1, @prop:arf-phi-sum), ta có
$$ \Phi(2n) - \Phi(n) \geq \frac{n^2}2 \quad \text{với mọi } n \text{ đủ lớn}, $$ {#eq:dmet-phi-block}
vì $\frac9{\pi^2} = 0.91\ldots$. Vậy các $q$ với $2^k < q \leq 2^{k+1}$ đóng góp ít nhất $\frac{4^k}2 \cdot \frac1{4^{k+1}(k+1)\log2}$, tức là một hằng số nhân với $\frac1{k+1}$. Tổng này phân kỳ. Bây giờ mệnh đề không nói gì.

Dưới đây là tổng các độ dài từ $q = 10$ đến $Q$, và độ đo của hợp các khoảng. Chương trình bên dưới cho một cận dưới và một cận trên, và hai cận này trùng nhau ở mọi chữ số được in.

| $Q$ | tổng, thứ nhất | hợp, thứ nhất | tổng, thứ hai | hợp, thứ hai |
| --- | --- | --- | --- | --- |
| $10$ | $0.0347\ldots$ | $0.0347\ldots$ | $0.0150\ldots$ | $0.0150\ldots$ |
| $30$ | $0.4989\ldots$ | $0.4864\ldots$ | $0.1808\ldots$ | $0.1808\ldots$ |
| $100$ | $0.8649\ldots$ | $0.7254\ldots$ | $0.2735\ldots$ | $0.2711\ldots$ |
| $300$ | $1.1250\ldots$ | $0.8260\ldots$ | $0.3244\ldots$ | $0.3150\ldots$ |
| $1000$ | $1.3578\ldots$ | $0.8833\ldots$ | $0.3615\ldots$ | $0.3442\ldots$ |

```go file=examples/T8/metric/dmet_union.go region=union
// UnionBounds returns a lower and an upper bound for the measure of the union
// of A_q for from <= q <= to. All ends are integers in units of 2^-52, rounded
// inwards for the lower bound and outwards for the upper bound. The intervals
// must lie in (0, 1).
func UnionBounds(from, to int, psi func(int) float64) (lo, hi float64) {
    const unit = 1 << 52
    var in, out [][2]int64
    for q := from; q <= to; q++ {
        w := psi(q) / float64(q) * unit
        less, more := int64(w*(1-1e-12)), int64(w*(1+1e-12))+1
        for a := 1; a < q; a++ {
            if gcd(a, q) == 1 {
                floor := int64(a) * unit / int64(q)
                in = append(in, [2]int64{floor + 1 - less, floor + less})
                out = append(out, [2]int64{floor - more, floor + 1 + more})
            }
        }
    }
    return float64(length(in)) / unit, float64(length(out)) / unit
}

// length returns the length of a union of intervals: sort them by their left
// ends, and add what each interval has to the right of all earlier ones.
func length(v [][2]int64) (sum int64) {
    slices.SortFunc(v, func(x, y [2]int64) int { return cmp.Compare(x[0], y[0]) })
    end := int64(math.MinInt64)
    for _, x := range v {
        sum += max(0, x[1]-max(x[0], end))
        end = max(end, x[1])
    }
    return sum
}
```
:::

Hợp thứ nhất dường như lấp đầy đường tròn. Đây là điều ta phải chứng minh, và một tổng phân kỳ thì chưa đủ. Nếu mọi $A_q$ là cùng một tập có độ đo $\frac12$, tổng sẽ phân kỳ, và một nửa các số sẽ thua. Có hai điều giúp ta. Độ đo của $W(\psi)$ chỉ có thể là $0$ hoặc $1$ (@sec:dmet-zero-one), và các tập $A_q$ và $A_r$ không chồng lên nhau nhiều theo trung bình (@sec:dmet-duffin-schaeffer).

::: check chk:dmet-opening
1. Cho $\psi(q) = 1$ với mọi $q$. Tìm $W(\psi)$.
2. Số $\frac12$ có nằm trong $W(\psi)$ với $\psi(q) = \frac1{q\log q}$, $q \geq 2$, hay không?
3. Cho $\psi(q) = \frac1{100}$ nếu $q$ là một lũy thừa của $2$, và $\psi(q) = 0$ nếu không. Tổng trong @prop:dmet-convergence có hội tụ không?
:::
