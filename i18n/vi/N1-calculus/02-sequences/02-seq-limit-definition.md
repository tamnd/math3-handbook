---
title: Định nghĩa giới hạn
source: content/N1-calculus/02-sequences/02-seq-limit-definition.md
source_hash: "6a5dc1d5"
translator: agent
reviewed_by: ""
---

Lấy $a_n = (2n + 1)/(n + 1)$. Các số hạng $\tfrac32, \tfrac53, \tfrac74, \dots, \tfrac{21}{11}, \dots$ của nó tiến gần tới 2, và ta nói được chúng gần tới mức nào:
$$ \left\lvert a_n - 2 \right\rvert = \left\lvert \frac{2n + 1 - 2n - 2}{n + 1} \right\rvert = \frac{1}{n + 1} . $$ {#eq:seq-error}
Vậy khoảng cách tới 2 nhỏ hơn $0.25$ khi $n + 1 > 4$, tức là với mọi $n \ge 4$. Nó nhỏ hơn $0.1$ với mọi $n \ge 10$, và nhỏ hơn $0.001$ với mọi $n \ge 1000$. Dù bạn đưa ra một dung sai nhỏ đến đâu, các số hạng cũng nằm trong dung sai đó kể từ một chỉ số nào đó. Đó là nội dung của định nghĩa.

::: definition def:sequence-limit (Giới hạn của dãy)
Cho $(a_n)$ là một dãy số thực và $L \in \mathbb{R}$. Dãy dần tới $L$, và $L$ là **giới hạn** của $(a_n)$, nếu với mọi $\varepsilon > 0$ có một chỉ số $N$ sao cho
$$ \lvert a_n - L \rvert < \varepsilon \quad \text{với mọi } n \ge N . $$
Ta viết $a_n \to L$ hoặc $\lim_{n \to \infty} a_n = L$.
:::

::: lean def:sequence-limit
:::

Viết bằng ký hiệu, $a_n \to L$ có nghĩa là
$$ \forall \varepsilon > 0 \;\; \exists N \;\; \forall n \ge N : \;\; \lvert a_n - L \rvert < \varepsilon . $$ {#eq:seq-limit-quantifiers}
Theo @eq:reals-abs-interval, bất đẳng thức $\lvert a_n - L \rvert < \varepsilon$ nói rằng $L - \varepsilon < a_n < L + \varepsilon$: số hạng nằm trong dải mở nửa bề rộng $\varepsilon$ quanh $L$. @fig:seq-epsilon-band vẽ dải này với hai giá trị của $\varepsilon$. Khi $\varepsilon$ càng nhỏ, chỉ số $N$ mà từ đó các số hạng nằm yên trong dải càng muộn.

::: figure fig:seq-epsilon-band {fig=n1-epsilon-band width=1}
Dãy $a_n = (2n + 1)/(n + 1)$ và dải nửa bề rộng $\varepsilon$ quanh giới hạn 2 của nó. (a) Với $\varepsilon = 0.25$, mọi số hạng từ $N = 4$ trở đi nằm trong dải. (b) Với $\varepsilon = 0.1$, dải hẹp hơn và $N = 10$. Các số hạng màu xám đứng trước $N$ không ảnh hưởng gì.
:::

::: definition def:convergent-sequence (Dãy hội tụ và dãy phân kỳ)
Một dãy **hội tụ** nếu nó có một giới hạn $L \in \mathbb{R}$; khi đó ta gọi nó là một **dãy hội tụ**. Một dãy không có giới hạn thì **phân kỳ**, và ta gọi nó là một **dãy phân kỳ**.
:::

::: lean def:convergent-sequence
:::

## Định nghĩa như một trò chơi

Hãy đọc @eq:seq-limit-quantifiers như một trò chơi giữa hai người. Người thách đấu đưa ra một dung sai $\varepsilon > 0$. Người chứng minh đáp lại bằng một chỉ số $N$. Sau đó người thách đấu chọn một $n \ge N$ bất kỳ, và người chứng minh thắng ván đó nếu $\lvert a_n - L \rvert < \varepsilon$. Mệnh đề $a_n \to L$ nói rằng người chứng minh có thể thắng mọi ván: dù $\varepsilon$ là bao nhiêu, vẫn có một câu trả lời $N$ đúng với mọi $n$ về sau. Một chứng minh của $a_n \to L$ là một quy tắc tính một $N$ thắng cuộc từ $\varepsilon$. @fig:seq-epsilon-game vẽ hai ván, mỗi người thắng một ván.

::: figure fig:seq-epsilon-game {fig=n1-epsilon-game width=1}
Hai ván của trò chơi, mỗi người thắng một ván. (a) Với $a_n = 1/\sqrt{n}$ và $L = 0$, người thách đấu đưa ra $\varepsilon = 0.2$. Người chứng minh đáp $N = 26$: vì $1/\sqrt{n} < 0.2$ đúng khi $n > 25$, mọi số hạng từ $n = 26$ trở đi nằm trong dải. (b) Với $a_n = (-1)^n$ và khẳng định $L = 1$, người thách đấu đưa ra $\varepsilon = \tfrac12$. Dù người chứng minh đáp $N$ nào, số $n$ lẻ tiếp theo cho $a_n = -1$, nằm ngoài dải.
:::

::: example ex:seq-limit-proofs (Giới hạn từ định nghĩa)
1. $1/n \to 0$. Cho $\varepsilon > 0$, @cor:reals-one-over-n cho một $N$ với $1/N < \varepsilon$. Với $n \ge N$, ta có $\lvert 1/n - 0 \rvert = 1/n \le 1/N < \varepsilon$.
2. $(3n + 1)/(n + 2) \to 3$. Ở đây $\lvert a_n - 3 \rvert = 5/(n + 2) < 5/n$. Cho $\varepsilon > 0$, lấy một số nguyên $N > 5/\varepsilon$. Với $n \ge N$, $\lvert a_n - 3 \rvert < 5/n \le 5/N < \varepsilon$. Với $\varepsilon = 0.01$, chứng minh này đáp $N = 501$. Câu trả lời đúng nhỏ nhất là $N = 499$, vì $5/(n + 2) < 0.01$ đúng khi và chỉ khi $n \ge 499$. Chứng minh không cần tìm $N$ nhỏ nhất; bất kỳ $N$ nào đúng cũng được.
3. Một dãy hằng $a_n = c$ dần tới $c$: mọi $N$ đều đúng, vì $\lvert a_n - c \rvert = 0$.
4. $1/\sqrt{n} \to 0$. Cho $\varepsilon > 0$, lấy một số nguyên $N > 1/\varepsilon^2$. Với $n \ge N$, $\sqrt{n} \ge \sqrt{N} > 1/\varepsilon$, nên $1/\sqrt{n} < \varepsilon$.
:::

Các chứng minh trên có chung một khuôn mẫu. Trước hết rút gọn $\lvert a_n - L \rvert$ và chặn trên nó bằng một biểu thức đơn giản theo $n$, như $5/n$. Sau đó chọn $N$ sao cho biểu thức đơn giản này nhỏ hơn $\varepsilon$ với $n \ge N$. Cận này có thể thô: nó chỉ cần dần tới 0.

## Cách chứng minh một dãy phân kỳ

Để phủ định @eq:seq-limit-quantifiers, F1, Chương 2 dạy bạn đổi từng lượng từ và phủ định bất đẳng thức. Vậy $(a_n)$ không dần tới $L$ khi
$$ \exists \varepsilon > 0 \;\; \forall N \;\; \exists n \ge N : \;\; \lvert a_n - L \rvert \ge \varepsilon . $$ {#eq:seq-not-limit}
Nói bằng lời: có một dải quanh $L$ mà dãy cứ ra khỏi nó hết lần này đến lần khác, dù bạn bắt đầu muộn đến đâu. Hình (b) của @fig:seq-epsilon-game minh họa điều này.

::: example ex:seq-alternating-diverges (Dãy $(-1)^n$ phân kỳ)
Cho $L$ là một số thực bất kỳ và lấy $\varepsilon = 1$. Theo bất đẳng thức tam giác,
$$ 2 = \lvert 1 - (-1) \rvert \le \lvert 1 - L \rvert + \lvert L - (-1) \rvert , $$
nên ít nhất một trong hai số $1$ và $-1$ cách $L$ một khoảng ít nhất bằng 1. Mọi phần đuôi của $(-1)^n$ đều chứa cả hai giá trị, nên với mọi $N$ có một $n \ge N$ thỏa $\lvert (-1)^n - L \rvert \ge 1$. Theo @eq:seq-not-limit, không số $L$ nào là giới hạn, và dãy phân kỳ.
:::

::: pitfall pit:seq-quantifier-order
Thứ tự của các lượng từ là quan trọng. Trong @eq:seq-limit-quantifiers, chỉ số $N$ đứng sau $\varepsilon$ và có thể phụ thuộc vào nó. Nếu bạn đổi chỗ chúng thành “$\exists N \; \forall \varepsilon > 0 \; \forall n \ge N$”, thì một $N$ phải đúng với mọi $\varepsilon$. Khi đó $\lvert a_n - L \rvert$ nhỏ hơn mọi số dương, nên $a_n = L$ với mọi $n \ge N$. Đó là một mệnh đề mạnh hơn nhiều, và $1/n \to 0$ không thỏa nó.
:::

## Những thay đổi nhỏ trong định nghĩa

Hai thay đổi sau không làm đổi nghĩa của định nghĩa, và các chứng minh thường dùng chúng.

::: remark rem:seq-c-epsilon (Bội nào của epsilon cũng được)
Giả sử có một hằng số $C > 0$ sao cho với mọi $\varepsilon > 0$ có một $N$ để $\lvert a_n - L \rvert \le C \varepsilon$ với mọi $n \ge N$. Khi đó $a_n \to L$. Thật vậy, cho $\varepsilon > 0$, áp dụng điều kiện cho $\varepsilon' = \varepsilon/(2C)$: kể từ một chỉ số nào đó, $\lvert a_n - L \rvert \le \varepsilon/2 < \varepsilon$. Vậy trong một chứng minh, bạn có thể kết thúc với $3\varepsilon$, hoặc với $\le \varepsilon$ thay cho $< \varepsilon$.
:::

::: remark rem:seq-tails (Giới hạn chỉ phụ thuộc vào phần đuôi)
Nếu $(a_n)$ và $(b_n)$ trùng nhau kể từ một chỉ số $K$ nào đó, thì $a_n \to L$ khi và chỉ khi $b_n \to L$: cho $\varepsilon$, nếu chỉ số $N$ đúng với một dãy thì $\max(N, K)$ đúng với dãy kia. Đặc biệt, một phép dịch chỉ số không làm đổi giới hạn: $a_n \to L$ khi và chỉ khi $a_{n+1} \to L$.
:::

## Tính chỉ số

Với một dãy số hữu tỉ có giới hạn đã biết, một chương trình có thể tìm chỉ số $N$. Nó không thể kiểm tra vô số số hạng, nên nó xét các số hạng tới một cận, và trả về $N$ nhỏ nhất mà từ đó mọi số hạng trong phạm vi này đều nằm trong dải. Câu trả lời chỉ là một dấu hiệu, không phải một chứng minh: với $(-1)^n$ và $L = 1$, với cận 50, số hạng cuối bằng $1$ và phép tìm trả lời $N = 50$, một câu trả lời sai.

::: algorithm alg:seq-index (Chỉ số ứng với một dung sai)
1. cho một dãy $(a_n)$, một số $L$, một dung sai $\varepsilon > 0$ và một cận $m$
2. đặt $N = m + 1$
3. với $n = m, m - 1, \dots, 1$
4. | nếu $\lvert a_n - L \rvert \ge \varepsilon$ thì dừng
5. | đặt $N = n$
6. trả về $N$
:::

Hàm Go dưới đây làm việc này bằng số học hữu tỉ chính xác, với `math/big`. Với $a_n = (3n + 1)/(n + 2)$, $L = 3$ và cận $10^5$, nó trả về $49$, $499$ và $4999$ cho $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$. Các kết quả này khớp với các câu trả lời chính xác suy từ $5/(n + 2) < \varepsilon$.

```go file=examples/N1/limits/index.go region=index
// Index returns the smallest N <= max such that |a_n - L| < eps for every n with N <= n <= max,
// or max+1 if even a_max fails. It looks only at the terms up to max: a proof must cover the rest.
func Index(a Seq, L, eps *big.Rat, max int64) int64 {
    d := new(big.Rat)
    N := max + 1
    for n := max; n >= 1; n-- {
        d.Sub(a(n), L)
        d.Abs(d)
        if d.Cmp(eps) >= 0 {
            break // a_n is outside the band, so N cannot be n or smaller
        }
        N = n
    }
    return N
}
```

::: check chk:seq-limit-definition
1. Với $a_n = (2n + 1)/(n + 1)$, tìm $N$ nhỏ nhất đúng với $\varepsilon = 0.02$.
2. Chứng minh từ định nghĩa rằng $(n - 1)/(2n) \to \tfrac12$.
3. Viết phủ định của “$a_n \to 0$” bằng lượng từ, và chỉ ra rằng $a_n = 1 + 1/n$ thỏa phủ định đó.
:::
