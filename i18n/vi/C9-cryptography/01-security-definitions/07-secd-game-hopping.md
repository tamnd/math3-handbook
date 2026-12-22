---
title: "Đi từ trò chơi này sang trò chơi khác"
source: content/C9-cryptography/01-security-definitions/07-secd-game-hopping.md
source_hash: "78229124"
translator: agent
reviewed_by: ""
---

## Đi từ trò chơi này sang trò chơi khác {#sec:secd-game-hopping}

Một người thách đấu phải gửi $q$ xâu ngẫu nhiên khác nhau, mỗi xâu $\lambda$ bit, nhưng anh ta lười và chọn chúng độc lập. Kẻ tấn công có nhận ra không? Chỉ khi một xâu xuất hiện hai lần. Cho đến lúc đó, hai người thách đấu làm như nhau. Bổ đề tiếp theo biến nhận xét này thành một chặn.

::: lemma lem:secd-difference (Bổ đề về hiệu)
Cho $A$, $B$ và $F$ là các biến cố trong cùng một không gian xác suất với $A \setminus F = B \setminus F$. Khi đó $\lvert \Pr[A] - \Pr[B] \rvert \le \Pr[F]$.
:::

Chứng minh là @exr:secd-difference. Khi áp dụng, $A$ và $B$ là các biến cố $\mathcal{A}$ trả lời 1 trong hai trò chơi. Hai trò chơi chạy trên cùng các lựa chọn ngẫu nhiên, và chúng diễn ra như nhau chừng nào biến cố xấu $F$ chưa xảy ra.

::: example ex:secd-repeats (Các xâu khác nhau và các xâu độc lập)
Trong trò chơi 0, người thách đấu chọn $q$ xâu $\lambda$ bit độc lập và phân phối đều. Trong trò chơi 1, anh ta làm như vậy, nhưng khi một xâu lặp lại một xâu trước đó, anh ta chọn lại cho đến khi được một xâu mới. Cho $F$ là biến cố có một xâu lặp lại trong các lần chọn đầu tiên. Ngoài $F$, cả hai trò chơi gửi cùng các xâu. Với một cặp lần chọn, xác suất lặp lại là $2^{-\lambda}$, và có $q(q - 1)/2$ cặp. Cận hợp và @lem:secd-difference cho, với mọi kẻ tấn công,
$$ \lvert \Pr[A] - \Pr[B] \rvert \le \Pr[F] \le \frac{q(q - 1)}{2^{\lambda + 1}} . $$ {#eq:secd-repeats}
Với $\lambda = 128$ và $q = 2^{32}$ xâu, chặn này khoảng $2^{-65}$.
:::

Một chứng minh bằng trò chơi là một dãy các trò chơi $\mathsf{G}_0, \ldots, \mathsf{G}_r$. Trò chơi đầu là trò chơi của định nghĩa, và ở trò chơi cuối ta đọc được ngay lợi thế, thường là 0. Mỗi bước thuộc một trong ba loại. Nó viết cùng một phân phối theo cách khác. Hoặc nó thay đổi điều gì đó ở ngoài một biến cố xấu, và tốn $\Pr[F]$. Hoặc nó thay một phân phối bằng một phân phối không phân biệt được, và tốn lợi thế của một bộ phân biệt. Bất đẳng thức tam giác cộng các chi phí lại.

Phương pháp thứ hai của mục này làm cho một kẻ tấn công yếu trở nên mạnh. Một thuật toán trả lời có hoặc không, và nó đúng với xác suất $0.6$. Hãy hỏi nó nhiều lần và lấy câu trả lời của đa số.

::: theorem thm:secd-amplify (Khuếch đại bằng bỏ phiếu theo đa số)
Cho $x$ là một đầu vào cố định có câu trả lời đúng là $a \in \{0, 1\}$, và cho $\mathcal{D}$ là một thuật toán xác suất có $\Pr[\mathcal{D}(x) = a] \ge \frac12 + \varepsilon$, trong đó $0 < \varepsilon \le \frac12$. Cho $\mathcal{D}(x)$ chạy $n$ lần với các lựa chọn ngẫu nhiên độc lập. Khi đó xác suất để không quá một nửa số lần chạy trả về $a$ không vượt quá
$$ e^{-2\varepsilon^2 n} . $$ {#eq:secd-amplify}
Với $0 < \delta < 1$ và $n \ge \log(1/\delta) / (2\varepsilon^2)$, số này không quá $\delta$.
:::

::: proof
Cho $Z_i = 1$ nếu lần chạy $i$ sai và $Z_i = 0$ nếu nó đúng. Các $Z_i$ độc lập và nhận giá trị trong $[0, 1]$, và tổng $S$ của chúng có kỳ vọng $\mathbb{E}[S] \le n(\frac12 - \varepsilon)$. Nếu không quá một nửa số lần chạy đúng, thì $S \ge n/2$, và do đó $S - \mathbb{E}[S] \ge \varepsilon n$. Bất đẳng thức Hoeffding (@thm:hoeffding) chặn xác suất của điều này bởi $e^{-2(\varepsilon n)^2/n} = e^{-2\varepsilon^2 n}$. Khẳng định cuối có được bằng cách giải $e^{-2\varepsilon^2 n} \le \delta$ theo $n$.
:::

::: algorithm alg:secd-majority (Bỏ phiếu theo đa số)
1. đầu vào: một thuật toán $\mathcal{D}$ trả về một bit, một đầu vào $x$, một số $\varepsilon > 0$, và một chặn $\delta$ cho xác suất sai
2. $n := \lceil \log(1/\delta)/(2\varepsilon^2) \rceil$ và $s := 0$
3. lặp $n$ lần:
4. $\quad$ cộng $\mathcal{D}(x)$ vào $s$, với các lựa chọn ngẫu nhiên mới
5. trả về 1 nếu $2s > n$, và 0 nếu không
:::

```go file=examples/C9/games/games.go region=majority
// Majority runs a guess n times and returns the answer of more than
// half of the runs, or 0 when there is a tie.
func Majority(guess func() int, n int) int {
    ones := 0
    for i := 0; i < n; i++ {
        ones += guess()
    }
    if 2*ones > n {
        return 1
    }
    return 0
}

// Runs returns the number of runs that Hoeffding's bound needs for an
// error of at most 2^-bits, when a guess is right with 1/2 + eps.
func Runs(eps float64, bits int) int {
    return int(math.Ceil(float64(bits) * math.Ln2 / (2 * eps * eps)))
}
```

::: example ex:secd-majority (Bao nhiêu lần chạy)
Cho $\varepsilon = 0.1$ và $\delta = 2^{-40}$. Khi đó $n \ge 40 \log 2 / 0.02 = 1386.3$, nên 1387 lần chạy là đủ. Chặn @eq:secd-amplify khi đó là $8.97 \cdot 10^{-13}$, và $2^{-40} = 9.09 \cdot 10^{-13}$. Xác suất sai chính xác với 1387 lần chạy là $2.6 \cdot 10^{-14}$, và 1217 là số lần chạy nhỏ nhất mà vẫn đủ. @fig:secd-majority so sánh xác suất sai chính xác với chặn. Chi phí tăng theo $1/\varepsilon^2$ và chỉ tăng theo lôgarit của $1/\delta$.
:::

::: figure fig:secd-majority {fig=c9-secd-majority width=0.86}
Xác suất sai của phép bỏ phiếu theo đa số, theo số lẻ $n$ lần chạy, khi mỗi lần chạy đúng với xác suất $0.6$. Thang của xác suất sai là thang lôgarit. Đường thẳng là chặn từ bất đẳng thức Hoeffding, $e^{-n/50}$, chạm tới $2^{-40}$ ở $n = 1387$. Xác suất sai chính xác nằm dưới nó.
:::

Nếu $\varepsilon \ge 1/p(\lambda)$ với một đa thức $p$, thì $\lambda\, p(\lambda)^2$ lần chạy đưa xác suất sai xuống dưới $e^{-2\lambda}$. Đây là thời gian đa thức, và đó là một lý do vì sao các định nghĩa đòi một lợi thế không đáng kể.

::: pitfall pit:secd-average (Trung bình trên các thể hiện)
@thm:secd-amplify nói về một đầu vào cố định $x$. Lợi thế trong một trò chơi là trung bình theo các khóa và các lựa chọn khác của người thách đấu. Một kẻ tấn công luôn đúng trên một tỷ lệ $2\varepsilon$ các khóa, và tung đồng xu trên phần còn lại, đúng với xác suất $\frac12 + \varepsilon$. Lặp lại không giúp gì cho nó trên phần còn lại. Điều vẫn đúng là: một tỷ lệ ít nhất $\varepsilon$ các thể hiện có xác suất thành công ít nhất $\frac12 + \frac{\varepsilon}{2}$. Trên các thể hiện này, phép bỏ phiếu có tác dụng, nếu có thể hỏi lại cùng một thể hiện. Để thấy điều đó, gọi $g$ là tỷ lệ này. Khi đó $\frac12 + \varepsilon \le g + (1 - g)(\frac12 + \frac{\varepsilon}{2})$, và với $\varepsilon < 1$, điều này cho $g \ge \varepsilon/(1 - \varepsilon) \ge \varepsilon$.
:::

::: check chk:secd-game-hopping
1. Trong @ex:secd-repeats, cho $\lambda = 64$ và $q = 2^{32}$. Chặn cho gì, và nó có ích không?
2. Một chứng minh có năm trò chơi. Bốn bước tốn $2^{-80}$, $0$, $2^{-80}$ và $2^{-79}$. Hãy chặn hiệu giữa trò chơi đầu và trò chơi cuối.
3. Số lần chạy trong @thm:secd-amplify thay đổi thế nào khi chia $\varepsilon$ cho 10, và thế nào khi bình phương $\delta$?
:::
