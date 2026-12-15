---
title: Chuỗi đan dấu
source: content/N1-calculus/04-series/05-series-alternating.md
source_hash: "04d404f9"
translator: agent
reviewed_by: ""
---

Chuỗi điều hòa phân kỳ. Hãy đổi dấu các số hạng ở vị trí chẵn và nhìn các tổng riêng của
$$ 1 - \frac12 + \frac13 - \frac14 + \frac15 - \cdots . $$
Chúng là $s_1 = 1$, $s_2 = 0.5$, $s_3 = 0.833$, $s_4 = 0.583$, $s_5 = 0.783$, $s_6 = 0.617$. Mỗi bước đi theo chiều ngược với bước trước, và mỗi bước ngắn hơn bước trước, vì các số hạng $1/n$ giảm. Vậy các tổng dao động qua lại trong một dải ngày càng hẹp, như ở @fig:ser-alternating-zigzag. Các tổng lẻ đi xuống, các tổng chẵn đi lên, và mỗi tổng chẵn nằm dưới mỗi tổng lẻ. Chúng dồn lại về một số, và hóa ra số đó là $\ln 2 \approx 0.6931$ (Chương 16 chứng minh điều này).

::: figure fig:ser-alternating-zigzag {fig=n1-alternating-zigzag width=1}
Các tổng riêng $s_n$ của $1 - \tfrac12 + \tfrac13 - \cdots$ với $n \le 16$. Các tổng lẻ (chấm đặc) giảm, các tổng chẵn (chấm rỗng) tăng, và tổng $L = \ln 2$ (nét đứt; Chương 16) nằm giữa hai tổng liền nhau bất kỳ. Dấu ngoặc nhọn chỉ $|L - s_6| \le a_7 = \tfrac17$.
:::

Một chuỗi có dạng $\sum_{n=1}^\infty (-1)^{n+1} a_n = a_1 - a_2 + a_3 - \cdots$, trong đó $a_n \ge 0$ với mọi $n$, là một **chuỗi đan dấu**. Các số hạng của nó đổi dấu ở mỗi bước.

::: theorem thm:alternating-series-test (Tiêu chuẩn Leibniz)
Cho $(a_n)$ là một dãy giảm với $a_n \to 0$. Khi đó chuỗi đan dấu $\sum_{n=1}^\infty (-1)^{n+1} a_n$ hội tụ. Tổng $L$ của nó nằm giữa hai tổng riêng liên tiếp bất kỳ, và
$$ |L - s_n| \le a_{n+1} \quad\text{với mọi } n \ge 1 . $$ {#eq:ser-alternating-bound}
:::

::: proof
Xét các tổng riêng chẵn. Vì $s_{2k+2} = s_{2k} + (a_{2k+1} - a_{2k+2})$ và $a_{2k+1} \ge a_{2k+2}$ nên chúng tăng. Các tổng riêng lẻ thỏa $s_{2k+1} = s_{2k-1} - (a_{2k} - a_{2k+1})$, nên chúng giảm. Ngoài ra $s_{2k} = s_{2k-1} - a_{2k} \le s_{2k-1}$. Vậy với mọi $k$,
$$ s_2 \le s_4 \le \dots \le s_{2k} \le s_{2k+1} \le \dots \le s_3 \le s_1 . $$
Các tổng chẵn tăng và bị chặn trên bởi $s_1$, nên theo @thm:monotone-convergence chúng có giới hạn $L_e$. Các tổng lẻ giảm và bị chặn dưới bởi $s_2$, nên chúng có giới hạn $L_o$. Vì $s_{2k+1} - s_{2k} = a_{2k+1} \to 0$ nên $L_o = L_e$; gọi giới hạn chung đó là $L$. Một dãy có các số hạng chẵn và các số hạng lẻ cùng dần tới một giới hạn $L$ thì dần tới $L$, vì với một $\varepsilon$ cho trước, ta có thể lấy chỉ số $N$ lớn hơn trong hai chỉ số. Vậy chuỗi hội tụ về $L$.

Các tổng chẵn tăng tới $L$ và các tổng lẻ giảm tới $L$, nên $s_{2k} \le L \le s_{2k+1}$ và $s_{2k+2} \le L \le s_{2k+1}$ với mọi $k$. Vậy $L$ nằm giữa $s_n$ và $s_{n+1}$ với mọi $n$, và $|L - s_n| \le |s_{n+1} - s_n| = a_{n+1}$.
:::

::: lean thm:alternating-series-test
:::

Cận @eq:ser-alternating-bound là phần thực dụng của định lý: sai số sau $n$ số hạng nhiều nhất bằng số hạng đầu tiên bị bỏ đi. Hơn nữa, $L - s_n$ có cùng dấu với số hạng đầu tiên bị bỏ đi, $(-1)^{n} a_{n+1}$.

::: example ex:ser-alternating (Chuỗi đan dấu và sai số của chúng)
1. $1 - \frac12 + \frac13 - \cdots$ hội tụ theo tiêu chuẩn. Để chắc chắn về tổng với sai số trong phạm vi $10^{-3}$, ta cần $a_{n+1} = \frac{1}{n + 1} \le 10^{-3}$, tức là $n = 999$ số hạng.
2. $1 - \frac14 + \frac19 - \frac1{16} + \cdots$ hội tụ theo tiêu chuẩn; ở đây ngay cả chuỗi các độ lớn $\sum 1/n^2$ cũng hội tụ. Để sai số nhiều nhất là $10^{-6}$, ta cần $\frac{1}{(n+1)^2} \le 10^{-6}$, tức là $n = 999$. Tổng của chuỗi là $\pi^2/12$.
3. $\sum (-1)^{n+1} \frac{1}{\sqrt n}$ hội tụ, mặc dù $\sum \frac{1}{\sqrt n}$ phân kỳ.
4. $1 - \frac{1}{3!} + \frac{1}{5!} - \cdots$ hội tụ nhanh: bốn số hạng cho sai số nhiều nhất là $\frac{1}{9!} < 3 \times 10^{-6}$. Ở Chương 16, tổng này là $\sin 1 \approx 0.841471$.
:::

## Một chương trình với quy tắc dừng

Cận sai số cho ta một quy tắc dừng. Cộng các số hạng với dấu xen kẽ cho tới khi số hạng kế tiếp nhiều nhất bằng dung sai; khi đó tổng riêng cách tổng không quá dung sai. Hàm Go `AlternatingSum` làm việc này.

```go file=examples/N1/series/series.go region=alternating
sign := 1.0
for n = 1; ; n++ {
    s += sign * a(n)
    sign = -sign
    if bound = a(n + 1); bound <= tol {
        return s, bound, n
    }
}
```

Với chuỗi điều hòa đan dấu, hàm trả về các giá trị sau. Sai số thật bằng khoảng một nửa cận, vì $L$ nằm gần giữa bước cuối cùng.

| dung sai | $n$ | tổng riêng $s_n$ | cận $a_{n+1}$ | sai số thật $\lvert \ln 2 - s_n \rvert$ |
|---|---|---|---|---|
| $10^{-1}$ | 9 | 0.745635 | $1.0 \times 10^{-1}$ | $5.2 \times 10^{-2}$ |
| $10^{-2}$ | 99 | 0.698172 | $1.0 \times 10^{-2}$ | $5.0 \times 10^{-3}$ |
| $10^{-3}$ | 999 | 0.693647 | $1.0 \times 10^{-3}$ | $5.0 \times 10^{-4}$ |
| $10^{-4}$ | 9999 | 0.693197 | $1.0 \times 10^{-4}$ | $5.0 \times 10^{-5}$ |

Mỗi chữ số thập phân mới tốn gấp mười lần số số hạng. Hãy so sánh với 14 số hạng cho mười chữ số thập phân của $e$ ở @ex:ser-e-digits: một chuỗi có số hạng nhỏ dần như $1/n$ hội tụ chậm, còn một chuỗi có số hạng nhỏ dần như $1/n!$ hội tụ nhanh.

::: example ex:ser-alternating-not-decreasing (Các số hạng đan dấu nhưng không giảm)
Cho các số hạng là $1, -1, \tfrac12, -\tfrac14, \tfrac13, -\tfrac19, \tfrac14, -\tfrac1{16}, \dots$, sao cho các số hạng dương là $\tfrac1k$ và các số hạng âm là $-\tfrac1{k^2}$. Các dấu xen kẽ và các số hạng dần tới 0, nhưng độ lớn của chúng không giảm. Tổng riêng sau $2k$ số hạng là
$$ \Bigl(1 + \frac12 + \dots + \frac1k\Bigr) - \Bigl(1 + \frac14 + \dots + \frac1{k^2}\Bigr) \ge \Bigl(1 + \frac12 + \dots + \frac1k\Bigr) - 2 , $$
và tổng này dần tới $\infty$. Vậy chuỗi phân kỳ. Tiêu chuẩn cần các số hạng giảm.
:::

::: pitfall pit:ser-alternating-check-decrease
Trước khi dùng @thm:alternating-series-test, bạn hãy kiểm tra cả hai điều kiện: $a_n \to 0$ và $a_n \ge a_{n+1}$. Chỉ cần các số hạng giảm từ một chỉ số nào đó trở đi là đủ, theo @prop:ser-tail, nhưng khi đó cận sai số chỉ đúng từ chỉ số đó. Cận $|L - s_n| \le a_{n+1}$ cũng cần tính giảm; thiếu nó, cận có thể sai.
:::

::: check chk:ser-alternating
1. Chuỗi $\sum (-1)^{n+1} \frac{n}{n^2 + 1}$ có hội tụ không? Các số hạng có giảm không?
2. Để sai số nhiều nhất là $5 \times 10^{-3}$, cận sai số đòi hỏi bao nhiêu số hạng của $1 - \frac12 + \frac13 - \cdots$? Khi đó $s_n$ lớn hơn hay nhỏ hơn $\ln 2$?
3. $\sum (-1)^n \frac{n + 1}{n}$ có phải là một chuỗi đan dấu không? Nó có hội tụ không?
:::
