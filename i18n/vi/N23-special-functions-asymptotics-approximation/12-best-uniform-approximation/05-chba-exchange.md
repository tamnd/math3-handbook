---
title: "Phương pháp thay điểm"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/05-chba-exchange.md
source_hash: "f94bd9ba"
translator: agent
reviewed_by: ""
---

## Xấp xỉ tốt nhất trên $n + 1$ điểm

Cho $V$ là một không gian Haar có số chiều $n$ trên $K = [a, b]$, và cho $f \in C[a, b]$ với $f \notin V$. Ta biết rằng xấp xỉ tốt nhất có một bộ điểm luân phiên $x_0 < \dots < x_n$, nhưng ta không biết các điểm này. Vì vậy ta bắt đầu với những điểm bất kỳ, rồi cải thiện chúng.

::: lemma lem:chba-leveled (Sai số san bằng) {lean="none: Mathlib không có phương pháp thay điểm; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $x_0 < \dots < x_n$ là các điểm của $[a, b]$, với các trọng số $c_i$ của @lem:chba-weights và $c_0 > 0$. Có đúng một $p \in V$ và đúng một $h \in \mathbb{R}$ với
$$ f(x_i) - p(x_i) = (-1)^i \, h \qquad (0 \le i \le n) , \qquad \text{và} \quad h = \frac{\sum_i c_i f(x_i)}{\sum_i |c_i|} . $$ {#eq:chba-leveled}
Hơn nữa $|h| \le \operatorname{dist}(f, V)$.
:::

::: proof
Đây là $n + 1$ phương trình tuyến tính cho $n$ hệ số của $p$ và cho $h$. Ta nhân phương trình thứ $i$ với $c_i$ rồi cộng lại. Vì $(-1)^i c_i = |c_i|$, tổng là $\sum c_i f(x_i) = h \sum |c_i|$. Vậy $h$ được xác định, và khi đó $p$ là hàm nội suy các giá trị $f(x_i) - (-1)^i h$ tại $x_1, \dots, x_n$. Hệ phương trình có nhiều nhất một nghiệm với mỗi vế phải, nên có đúng một nghiệm. Cận của $|h|$ có được từ @prop:chba-lower-bound.
:::

Ta gọi $|h|$ là *mức* của các điểm. Hàm $p$ là xấp xỉ tốt nhất của $f$ trên tập hữu hạn $\{x_0, \dots, x_n\}$. Nếu tại mọi điểm, giá trị tuyệt đối của sai số $e = f - p$ không vượt quá $|h|$, thì $p$ là xấp xỉ tốt nhất trên $[a, b]$ theo @thm:chba-alternation. Nếu có chỗ lớn hơn, thì điểm có sai số lớn nhất là điểm nên đưa vào. **Phương pháp thay điểm** lặp lại bước này.

::: algorithm alg:chba-exchange (Phương pháp thay từng điểm một)
Đầu vào: $f \in C[a, b]$ với $f \notin V$, các điểm $x_0 < \dots < x_n$ và một dung sai $\tau \ge 0$. Đầu ra: $p \in V$ với các cận $|h| \le \operatorname{dist}(f, V) \le M$.

1. Tìm $p$ và $h$ từ @eq:chba-leveled, và đặt $e = f - p$.
2. Tìm một điểm $t \in [a, b]$ với $|e(t)| = M = \lVert e \rVert$. Dừng nếu $M \le (1 + \tau) |h|$.
3. Đưa $t$ vào tập các điểm và lấy ra một điểm:
   - nếu $x_j < t < x_{j+1}$, thì trong hai điểm $x_j$, $x_{j+1}$, lấy ra điểm mà tại đó $e$ có cùng dấu với $e(t)$;
   - nếu $t < x_0$, lấy ra $x_0$ khi $e(x_0)$ có cùng dấu với $e(t)$, và lấy ra $x_n$ khi khác dấu;
   - nếu $t > x_n$, lấy ra $x_n$ khi $e(x_n)$ có cùng dấu với $e(t)$, và lấy ra $x_0$ khi khác dấu.
4. Đánh số các điểm mới theo thứ tự, rồi quay lại bước 1.

Nếu $h = 0$, trong bước 3 hãy dùng $(-1)^i$ làm dấu của $e$ tại $x_i$.
:::

Sau bước 3, sai số $e$ của hàm $p$ cũ có dấu xen kẽ tại các điểm mới nếu $h \ne 0$. Khi $h = 0$, sai số này bằng 0 tại $n$ điểm cũ còn lại. Giá trị tuyệt đối của nó là $|h|$ tại $n$ điểm trong số các điểm mới, và là $M > |h|$ tại $t$. @fig:chba-exchange cho thấy hai bước.

::: figure fig:chba-exchange {fig=n23-chba-exchange width=1}
Hai bước của phương pháp thay điểm cho $e^x$ và các đa thức bậc 2, xuất phát từ $-1$, $-\frac13$, $\frac13$, $1$. Các chấm đánh dấu các điểm hiện tại, và các đường nét đứt đánh dấu các mức hiện tại. (a) Sai số thứ nhất có mức $0.0391$, và giá trị tuyệt đối lớn nhất của nó là $0.0525$ tại $0.5585$ (ô vuông). Điểm $\frac13$ bị lấy ra. (b) Sai số thứ hai có mức $0.0443$ và giá trị tuyệt đối lớn nhất $0.0466$ tại $-0.4355$ (ô vuông). Điểm $-\frac13$ bị lấy ra.
:::

Đoạn chương trình sau là bước 3 viết bằng Go. Lát cắt `x` chứa các điểm, và `positive` là dấu của sai số tại `t`.

```go file=examples/N23/bestapprox/exchange.go region=exchange
n := len(x) - 1
same := func(i int) bool { // does the error have the same sign at x[i] and at t?
    return (i%2 == 0) == (positive == (level >= 0))
}
j := sort.SearchFloat64s(x, t) // x[j-1] < t <= x[j]
switch {
case j == 0 && !same(0):
    copy(x[1:], x[:n]) // the last point goes
    x[0] = t
case j == n+1 && !same(n):
    copy(x[:n], x[1:]) // the first point goes
    x[n] = t
case j <= n && same(j):
    x[j] = t
default:
    x[j-1] = t
}
```

## Vì sao phương pháp hội tụ

Mức mới là một trung bình có trọng số của các số $|h|$ và $M$. Vì vậy nó lớn hơn mức cũ. Để thấy nó lớn hơn bao nhiêu, ta cần một cận dưới cho trọng số của điểm mới.

::: theorem thm:chba-exchange (Sự hội tụ của phương pháp thay điểm) {lean="none: Mathlib không có phương pháp thay điểm; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $V$ là một không gian Haar có số chiều $n$ trên $[a, b]$, cho $f \in C[a, b]$ với $f \notin V$, và đặt $d = \operatorname{dist}(f, V)$ và $p^* = Pf$. Chạy @alg:chba-exchange với $\tau = 0$ từ những điểm bất kỳ. Gọi $p_k$ và $|h_k|$ là xấp xỉ và mức trong bước $k = 0, 1, 2, \dots$, và đặt $M_k = \lVert f - p_k \rVert$. Khi đó $|h_k| \le d \le M_k$. Hoặc phương pháp dừng với $p_k = p^*$, hoặc các mức tăng nghiêm ngặt, và có các số $C$ và $q < 1$, phụ thuộc $f$, $V$ và các điểm đầu tiên, với
$$ d - |h_k| \le C q^k , \qquad M_k - d \le C q^k , \qquad \lVert p_k - p^* \rVert \le C q^k \qquad (k \ge 0) . $$
:::

::: proof
Các cận $|h_k| \le d \le M_k$ có được từ @lem:chba-leveled và từ định nghĩa của $d$. Nếu phương pháp dừng, thì $|h_k| = d = M_k$, và $p_k = p^*$ theo @thm:chba-haar. Giả sử phương pháp không dừng.

*Bước 1: mức mới là một trung bình có trọng số.* Gọi $c_i$ là các trọng số của các điểm trong bước $k + 1$, và đặt $\theta_k = |c_j| / \sum |c_i|$ với $j$ là chỉ số của điểm mới $t$. Với $e = f - p_k$ ta có $\sum c_i f(x_i) = \sum c_i e(x_i)$ tại các điểm mới. Mọi số hạng $c_i e(x_i)$ đều cùng dấu hoặc bằng 0, vì cả hai thừa số có dấu xen kẽ, hoặc $e(x_i) = 0$ nếu $h_k = 0$. Vậy @eq:chba-leveled cho
$$ |h_{k+1}| = \frac{\sum_i |c_i| \, |e(x_i)|}{\sum_i |c_i|} = (1 - \theta_k) \, |h_k| + \theta_k \, M_k . $$ {#eq:chba-new-level}
Vì $M_k > |h_k|$ và $\theta_k > 0$, các mức tăng nghiêm ngặt. Nói riêng, $|h_k| \ge \eta$ với mọi $k \ge 1$, trong đó $\eta = |h_1| > 0$.

*Bước 2: các điểm luôn cách xa nhau.* Có một $\delta > 0$ sao cho các điểm có mức ít nhất là $\eta$ thỏa mãn $x_{i+1} - x_i \ge \delta$ với mọi $i$. Nếu không có $\delta$ như vậy, thì có những bộ điểm loại này $x_0^{(m)} < \dots < x_n^{(m)}$ với $m = 1, 2, \dots$ mà một hiệu nào đó tiến tới 0. Do tính compact của $[a, b]^{n+1}$, ta có thể giả sử rằng $x_i^{(m)} \to y_i$ với mỗi $i$. Trong số $y_0, \dots, y_n$ có nhiều nhất $n$ điểm khác nhau. Vậy có một $v \in V$ sao cho $v(y_i) = f(y_i)$ với mọi $i$ (@lem:chba-interpolation). Theo @eq:chba-weights, ta có thể thay $f$ bằng $f - v$ trong công thức của $h$, nên mức của các điểm không vượt quá $\max_i |(f - v)(x_i^{(m)})|$. Số này tiến tới $\max_i |(f - v)(y_i)| = 0$, mâu thuẫn với $\eta > 0$.

*Bước 3: các trọng số không tiến gần 0.* Cho $v_1, \dots, v_n$ là một cơ sở của $V$, và gọi $D_i$ là định thức của $n$ hàng $(v_1(x_l), \dots, v_n(x_l))$ với $l \ne i$. Các số $c_i = (-1)^i D_i$ là nghiệm của @eq:chba-weights: tổng ứng với $v = v_j$ là khai triển của một định thức cấp $n + 1$ có hai cột bằng nhau. Theo @lem:chba-interpolation, $D_i \ne 0$. Vậy $|c_i| / \sum_l |c_l| = |D_i| / \sum_l |D_l|$ là một hàm liên tục và dương của các điểm. Tập mọi bộ $a \le x_0 \le \dots \le x_n \le b$ với $x_{i+1} - x_i \ge \delta$ là compact. Vậy các hàm này có một giá trị nhỏ nhất $\theta > 0$ trên tập đó. Theo bước 2, $\theta_k \ge \theta$ với mọi $k \ge 0$, vì các điểm trong bước $k + 1$ có mức ít nhất là $\eta$.

*Bước 4: tốc độ.* Vì $M_k \ge d$, @eq:chba-new-level cho $|h_{k+1}| - |h_k| \ge \theta (d - |h_k|)$, tức là
$$ d - |h_{k+1}| \le (1 - \theta) \, (d - |h_k|) . $$
Đặt $q = 1 - \theta$. Khi đó $d - |h_k| \le d \, q^k$. Lại theo @eq:chba-new-level,
$$ M_k - d \le M_k - |h_k| = \frac{|h_{k+1}| - |h_k|}{\theta_k} \le \frac{d - |h_k|}{\theta} \le \frac{d}{\theta} \, q^k . $$
Cuối cùng, $\gamma \lVert p_k - p^* \rVert \le M_k - d$ với số $\gamma$ của $f$ (@thm:chba-strong). Vậy ba cận đúng với một $C$ chung. Ở đây $q < 1$, và $q > 0$ vì các trọng số khác cũng dương.
:::

Chứng minh này không chỉ cho thấy sự hội tụ. Mỗi bước cho hai cận $|h_k| \le d \le M_k$, nên bản thân phương pháp cho biết nó còn cách xấp xỉ tốt nhất bao xa. Cùng phương pháp và chứng minh này dùng được cho một không gian Haar trên một đường tròn. Trong trường hợp đó, một điểm mới luôn nằm giữa hai điểm kề nhau, nên hai trường hợp còn lại của bước 3 không xảy ra.

::: example ex:chba-exchange-steps (Năm bước cho $e^x$)
Cho $V = \mathcal{P}_2$, xuất phát từ $-1$, $-\frac13$, $\frac13$, $1$. Trong mỗi hàng, $t$ là điểm có sai số lớn nhất.

| $k$ | các điểm | $\lvert h_k \rvert$ | $M_k$ | $t$ |
| --- | --- | --- | --- | --- |
| 0 | $-1$, $-0.333333$, $0.333333$, $1$ | $0.0391449$ | $0.0525322$ | $0.558493$ |
| 1 | $-1$, $-0.333333$, $0.558493$, $1$ | $0.0443125$ | $0.0466167$ | $-0.435475$ |
| 2 | $-1$, $-0.435475$, $0.558493$, $1$ | $0.0450170$ | $0.0450177$ | $0.560058$ |
| 3 | $-1$, $-0.435475$, $0.560058$, $1$ | $0.0450172$ | $0.0450177$ | $-0.436958$ |
| 4 | $-1$, $-0.436958$, $0.560058$, $1$ | $0.0450174$ | $0.0450174$ | |

Trong bước 4, hai cận khác nhau ít hơn $10^{-13}$. Khi cả hai điểm ở bên trong đã được dời một lần, sai số giảm mạnh hơn hẳn so với khi chỉ nhân với một thừa số không đổi. Đối với hàm $f$ trơn, điều này thường xảy ra. Định lý cho một bảo đảm đối với mọi hàm liên tục $f$.
:::

::: pitfall pit:chba-exchange-signs (Lấy ra đúng điểm)
Điểm mới $t$ phải thay một điểm mà tại đó sai số có *cùng* dấu. Nếu ta lấy ra điểm gần nhất mà không xét đến các dấu, thì sai số của hàm $p$ cũ không nhất thiết có dấu xen kẽ tại các điểm mới. Khi đó @eq:chba-new-level không còn đúng, và mức có thể giảm. Trong bước 1 của @ex:chba-exchange-steps, lựa chọn đúng là lấy ra $-\frac13$. Nếu lấy ra $-1$ thay cho điểm ấy, thì mức tiếp theo chỉ là $0.0112$.
:::

Các chương trình thường thay mọi điểm cùng một lúc: chúng lấy một điểm cực trị từ mỗi đoạn mà trên đó sai số giữ một dấu. Nếu có nhiều hơn $n + 1$ đoạn, chúng giữ lại $n + 1$ điểm liên tiếp, trong đó có điểm với sai số lớn nhất. Đó là bước trong @alg:sw-remez. Khi đó @eq:chba-new-level có một trung bình có trọng số của $n + 1$ số, tất cả đều ít nhất bằng $|h_k|$ và một trong số đó là $M_k$. Vậy định lý cũng đúng cho dạng này, với cùng chứng minh, nếu mức đầu tiên khác 0. Đối với $e^x$ và $\mathcal{P}_2$, xuất phát từ $-1$, $-\frac12$, $\frac12$, $1$, các mức là $0.0443369$, $0.0450171$ và $0.0450174$.

::: check chk:chba-exchange
1. Các điểm hiện tại là $x_0 < x_1 < x_2$ với các sai số $h$, $-h$, $h$, trong đó $h > 0$. Sai số lớn nhất đạt tại $t < x_0$, và sai số tại đó âm. Điểm nào bị lấy ra?
2. Trong một bước, mức là $0.10$ và sai số lớn nhất là $0.16$. Bạn biết gì về khoảng cách $d$?
3. Mức đầu tiên có thể bằng 0 không? Điều gì xảy ra trong bước tiếp theo?
:::
