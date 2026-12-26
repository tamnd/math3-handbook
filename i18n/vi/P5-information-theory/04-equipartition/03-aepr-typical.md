---
title: "Các từ điển hình"
source: content/P5-information-theory/04-equipartition/03-aepr-typical.md
source_hash: "fce218e4"
translator: agent
reviewed_by: ""
---

Định lý mô tả một từ ngẫu nhiên. Bây giờ ta nhìn vào tập tất cả các từ có số mũ đúng như định lý nói. Ta đặt tên cho tập này và đếm các từ của nó.

::: definition def:aepr-typical (Tập điển hình) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$, $n \ge 1$ và $\varepsilon > 0$. **Tập điển hình** $T_\varepsilon^n$ là tập tất cả các từ $x^n \in \mathcal{X}^n$ thỏa mãn $p(x^n) > 0$ và
$$ \Bigl\lvert \frac1n \log \frac1{p(x^n)} - H(p) \Bigr\rvert \le \varepsilon . $$ {#eq:aepr-typical}
Nói cách khác, $2^{-n(H(p) + \varepsilon)} \le p(x^n) \le 2^{-n(H(p) - \varepsilon)}$.
:::

Với đồng xu có xác suất $0.1$ và $n = 1000$, tập $T_{0.05}^{1000}$ là dải của @sec:aepr-opening: tất cả các từ có từ $85$ đến $115$ chữ số $1$. Với $n = 100$ và cùng $\varepsilon$ đó, tập điển hình chỉ gồm các từ có $9$, $10$ hoặc $11$ chữ số $1$, và xác suất của tập là $0.382$. Với $n = 5000$, tập này gồm các từ có từ $422$ đến $578$ chữ số $1$, và xác suất của tập là $0.9998$.

::: theorem thm:aepr-typical-set (Kích thước và xác suất của tập điển hình) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ với $H = H(p)$ và $V = V(p)$, và cho $\varepsilon > 0$.

1. Ta có $p^n(T_\varepsilon^n) \ge 1 - \frac V{n \varepsilon^2}$ với mọi $n \ge 1$. Vậy xác suất này tiến tới $1$.
2. Tập $T_\varepsilon^n$ có nhiều nhất $2^{n(H + \varepsilon)}$ từ, với mọi $n \ge 1$.
3. Cho $0 < \delta < 1$. Nếu $n \ge \frac V{\delta \varepsilon^2}$, thì $T_\varepsilon^n$ có ít nhất $(1 - \delta) \, 2^{n(H - \varepsilon)}$ từ.
:::

::: proof
Phần 1 là @eq:aepr-chebyshev, vì một từ nằm ngoài $T_\varepsilon^n$ có xác suất $0$ hoặc có số mũ tính trên mỗi chữ cái lệch so với $H$ hơn $\varepsilon$.

Với phần 2, mỗi từ của tập điển hình có xác suất ít nhất $2^{-n(H + \varepsilon)}$, và tổng xác suất của chúng không vượt quá $1$. Vậy số các từ này nhân với $2^{-n(H + \varepsilon)}$ không vượt quá $1$.

Với phần 3, điều kiện về $n$ nói rằng $\frac V{n \varepsilon^2} \le \delta$. Khi đó, theo phần 1, tổng xác suất của các từ trong tập ít nhất là $1 - \delta$. Mỗi từ có xác suất không vượt quá $2^{-n(H - \varepsilon)}$. Vậy số các từ này nhân với $2^{-n(H - \varepsilon)}$ ít nhất là $1 - \delta$.
:::

Với đồng xu có $n = 1000$ và $\varepsilon = 0.05$, phần 2 cho nhiều nhất $2^{519.0}$ từ. Số từ đúng là $2^{510.4}$. Không thể thay số mũ $H + \varepsilon$ trong cận này bằng $H$, vì phần lớn các từ của tập là các từ có $115$ chữ số $1$.

@fig:aepr-typical so sánh hai cách nhìn các từ. Nếu mỗi từ được tính như nhau, thì hầu hết các từ có khoảng $500$ chữ số $1$. Nếu mỗi từ được tính theo xác suất của nó, thì khối lượng nằm gần $100$ chữ số $1$. Tập điển hình gần như không là gì trong hình thứ nhất, và gần như là tất cả trong hình thứ hai.

::: figure fig:aepr-typical {fig=p5-aepr-typical width=1.0 panels=2}
Các từ gồm $1000$ bit, xếp theo số chữ số $1$ của chúng. Bên trái: mỗi từ được tính như nhau, và phân phối là phân phối của một đồng xu cân đối. Bên phải: mỗi từ được tính theo xác suất của nó với đồng xu có xác suất $0.1$. Dải từ $85$ đến $115$ chữ số $1$ là tập điển hình $T_{0.05}^{1000}$. Tập này chứa phần $2^{-489.6}$ của tất cả các từ, và có xác suất $0.898$.
:::

## Số từ ít nhất

Tập điển hình là một tập tốt, vì nó nhỏ và có xác suất lớn. Có tập nào nhỏ hơn nhiều không? Với $0 < \delta < 1$, gọi
$$ N_n(\delta) = \min \{ \lvert A \rvert : A \subseteq \mathcal{X}^n, \ p^n(A) \ge 1 - \delta \} $$ {#eq:aepr-least}
là số ít nhất các từ có tổng xác suất ít nhất $1 - \delta$.

Số này có ý nghĩa trực tiếp với việc lưu trữ. Giả sử ta lưu mỗi từ gồm $n$ chữ cái dưới dạng một trong $M$ số, và đọc lại một từ từ số đó. Dù phương pháp là gì, có nhiều nhất $M$ từ được đọc lại không có lỗi, mỗi số ứng với một từ. Vậy một phương pháp có xác suất lỗi không vượt quá $\delta$ cần $M \ge N_n(\delta)$. Và $M = N_n(\delta)$ là đủ: gán cho mỗi từ của một tập tốt nhất một số riêng. Để ghi số này cần $\lceil \log N_n(\delta) \rceil$ bit.

::: theorem thm:aepr-source-coding (Định lý mã hóa nguồn cho các khối) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ với $H = H(p)$ và $V = V(p)$. Với mọi $n \ge 1$ và $0 < \delta < 1$,
$$ nH - \sqrt{\frac{2nV}{1 - \delta}} - \log \frac2{1 - \delta} \ \le \ \log N_n(\delta) \ \le \ nH + \sqrt{\frac{nV}\delta} . $$ {#eq:aepr-source-coding}
Vậy $\frac1n \log N_n(\delta) \to H(p)$ với mỗi $\delta$ cố định trong $(0, 1)$.
:::

::: proof
*Một tập tốt.* Đặt $s = \sqrt{nV/\delta}$. Gọi $A$ là tập các từ có $p(x^n) > 0$ và $\log \frac1{p(x^n)} \le nH + s$. Nếu $V > 0$, thì @eq:aepr-chebyshev với $\varepsilon = s/n$ cho $p^n(A) \ge 1 - \frac{nV}{s^2} = 1 - \delta$. Nếu $V = 0$, thì $\log \frac1{p(X^n)} = nH$ với xác suất một, và $p^n(A) = 1$. Mỗi từ của $A$ có xác suất ít nhất $2^{-(nH + s)}$, nên $A$ có nhiều nhất $2^{nH + s}$ từ.

*Không tập nào nhỏ hơn nhiều.* Đặt $t = \sqrt{2nV/(1 - \delta)}$. Gọi $B$ là tập các từ có $p(x^n) > 0$ và $\log \frac1{p(x^n)} \ge nH - t$. Tương tự, $p^n(B) \ge 1 - \frac{nV}{t^2} = 1 - \frac{1 - \delta}2$ nếu $V > 0$, và $p^n(B) = 1$ nếu $V = 0$. Bây giờ cho $A$ là một tập bất kỳ với $p^n(A) \ge 1 - \delta$. Khi đó
$$ p^n(A \cap B) \ge (1 - \delta) - \frac{1 - \delta}2 = \frac{1 - \delta}2 . $$
Mỗi từ của $B$ có xác suất không vượt quá $2^{-(nH - t)}$. Vậy $A \cap B$ có ít nhất $\frac{1 - \delta}2 \, 2^{nH - t}$ từ, và $A$ có số từ ít nhất cũng bằng thế. Điều này cũng đúng với một tập $A$ nhỏ nhất.

Chia cho $n$. Cả hai cận tiến tới $H$.
:::

Giới hạn không phụ thuộc vào $\delta$. Vậy tốc độ $H + 0.01$ bit cho mỗi chữ cái là đủ cho mọi xác suất lỗi nhỏ tùy ý, nếu $n$ lớn. Với $H - 0.01$ bit, xác suất lỗi không chỉ dương mà còn tiến tới $1$, vì $2^{n(H - 0.01)}$ nhỏ hơn $N_n(\delta)$ với mỗi $\delta < 1$ cố định và mọi $n$ đủ lớn.

Định lý này là một định lý đã biết dưới một dạng mới. Gọi $q$ là phân phối đều trên $\mathcal{X}$. Khi đó $q^n(A) = \lvert A \rvert/\lvert \mathcal{X} \rvert^n$, nên tập từ nhỏ nhất chính là kiểm định tốt nhất giữa $p$ và $q$. Bổ đề Stein (@thm:mutu-stein) cho số mũ $D(p \,\Vert\, q) = \log \lvert \mathcal{X} \rvert - H(p)$, và đây là cùng một khẳng định.

Với đồng xu có $n = 1000$ và $\delta = 0.01$, hai cận là $425.2$ và $769.7$. Giá trị chính xác của $\log N$ là $531.5$. Chương trình tìm giá trị này như sau. Tập tốt nhất lấy các từ theo thứ tự xác suất giảm dần. Vậy với $a < \frac12$, trước hết là từ không có chữ số $1$ nào, rồi đến tất cả các từ có một chữ số $1$, và cứ thế tiếp tục.

```go file=examples/P5/typical/typical.go region=least
// LogLeast returns log N, where N is the least number of words of n bits that
// have the probability 1 - da/db together. A bit is 1 with the chance
// a/b < 1/2. It also returns the number of ones in the last words of the set.
func LogLeast(n, a, b, da, db int64) (float64, int64) {
    // The set needs the weight ceil((db - da) b^n / db) in units of 1/b^n.
    need := ceilDiv(new(big.Int).Mul(big.NewInt(db-da), power(b, n)), big.NewInt(db))
    size := new(big.Int)
    for k := int64(0); ; k++ {
        c := new(big.Int).Binomial(n, k)
        one := wordWeight(n, k, a, b)
        all := new(big.Int).Mul(c, one)
        if all.Cmp(need) >= 0 {
            return Log2(size.Add(size, ceilDiv(need, one))), k
        }
        need.Sub(need, all)
        size.Add(size, c)
    }
}
```

Vậy tập tốt nhất cho $\delta = 0.01$ gồm tất cả các từ có không quá $122$ chữ số $1$, và một phần các từ có $123$ chữ số $1$.

::: pitfall pit:aepr-most-likely (Tập điển hình không phải là tập các từ có xác suất lớn nhất)
Từ $00 \ldots 0$ là từ có xác suất lớn nhất, và nó thuộc mỗi tập tốt nhất. Từ này không thuộc $T_{0.05}^{1000}$, vì số mũ tính trên mỗi chữ cái của nó là $0.152$, không gần $0.469$. Nói chung, tập điển hình bỏ ra ngoài các từ có xác suất quá lớn cũng như các từ có xác suất quá nhỏ. Việc này tốn ít: các từ có ít hơn $85$ chữ số $1$ có xác suất $0.049$. Và việc này cũng tiết kiệm được ít: số các từ đó nhỏ hơn $2^{412}$ trong số $2^{510}$ từ. Ưu điểm của tập điển hình là mọi từ của nó có số mũ gần bằng nhau.
:::

Các chứng minh chỉ dùng một tính chất của nguồn: $\frac1n \log \frac1{p(X^n)}$ hội tụ theo xác suất tới một hằng số.

::: remark rem:aepr-transfer (Các nguồn khác)
Cho $X_1, X_2, \ldots$ là các chữ cái ngẫu nhiên bất kỳ, gọi $p(x^n)$ là xác suất của từ $x^n$, và giả sử $\frac1n \log \frac1{p(X^n)} \to H$ theo xác suất với một số $H$. Định nghĩa $T_\varepsilon^n$ và $N_n(\delta)$ như trước với $p$ này và $H$ này. Khi đó xác suất của $T_\varepsilon^n$ tiến tới $1$. Với mỗi $\delta$ và mọi $n$ đủ lớn, tập này có nhiều nhất $2^{n(H + \varepsilon)}$ và ít nhất $(1 - \delta) 2^{n(H - \varepsilon)}$ từ, và $\frac1n \log N_n(\delta) \to H$. Để thấy điều này, hãy lặp lại các chứng minh, với “với $n$ đủ lớn, xác suất ít nhất là $1 - \delta$” thay cho bất đẳng thức Chebyshev. Mục 4.7 và 4.8 dùng nhận xét này cho các nguồn có nhớ.
:::

::: check chk:aepr-typical
1. Chỉ ra rằng với phân phối đều trên $\mathcal{X}$, tập điển hình $T_\varepsilon^n$ là $\mathcal{X}^n$, với mỗi $\varepsilon > 0$.
2. Một nguồn gồm các chữ cái độc lập có entropy bằng $2.1$ bit. Các khối gồm $n$ chữ cái được lưu bằng $2n$ bit. Điều gì xảy ra với xác suất lỗi khi $n \to \infty$?
3. Chỉ ra rằng phần chung của một tập $A$ có $p^n(A) \ge 1 - \delta$ và tập $T_\varepsilon^n$ có xác suất ít nhất $1 - \delta - \frac V{n \varepsilon^2}$.
:::
