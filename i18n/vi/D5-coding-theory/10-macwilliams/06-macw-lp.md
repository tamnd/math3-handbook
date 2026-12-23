---
title: "Cận quy hoạch tuyến tính"
source: content/D5-coding-theory/10-macwilliams/06-macw-lp.md
source_hash: "06a550d8"
translator: agent
reviewed_by: ""
---

Một mã độ dài $n$ với khoảng cách tối thiểu $d$ có thể lớn đến đâu? Mã không nhất thiết tuyến tính, nên ta đếm các cặp từ mã.

::: definition def:macw-distance-distribution (Phân bố khoảng cách)
Cho $C$ là một tập khác rỗng gồm các từ độ dài $n$ trên một bảng chữ cái có $q \ge 2$ chữ cái. Phân bố khoảng cách của nó là $(A_0, \dots, A_n)$, trong đó $A_i$ bằng $1/|C|$ nhân với số cặp $(u, u') \in C \times C$ có $d(u, u') = i$.
:::

::: lean def:macw-distance-distribution
:::

Lại có $A_0 = 1$ và $\sum_i A_i = |C|$. Các số $A_i$ là các giá trị trung bình, nên chúng không nhất thiết là số nguyên. Với một mã tuyến tính, $d(u, u') = \operatorname{wt}(u - u')$, và mỗi từ mã là một hiệu theo đúng $|C|$ cách. Vậy phân bố khoảng cách chính là phân bố trọng số. Một mã không tuyến tính không có mã đối ngẫu, nhưng phép biến đổi vẫn có nghĩa.

::: proposition prop:macw-lp-nonnegative (Phép biến đổi không âm)
Cho $(A_i)$ là phân bố khoảng cách của một mã khác rỗng độ dài $n$ trên $q$ chữ cái. Khi đó $\sum_{i=0}^{n} A_i K_k(i) \ge 0$ với $0 \le k \le n$.
:::

::: proof
Đặt tên các chữ cái là $0, 1, \dots, q - 1$, và tính toán với chúng theo modulo $q$. Các khoảng cách không đổi, và $q$ không cần là lũy thừa của một số nguyên tố. Đặt $\omega = e^{2\pi i/q}$. Với $a \not\equiv 0$, tổng cấp số nhân $\sum_{b=0}^{q-1} \omega^{ab}$ bằng 0. Chứng minh của @eq:macw-word-transform không dùng gì khác, nên $\sum_{\operatorname{wt}(v) = k} \omega^{u \cdot v} = K_k(\operatorname{wt}(u))$. Vậy
$$ |C| \sum_{i} A_i K_k(i) = \sum_{u, u' \in C} \; \sum_{\operatorname{wt}(v) = k} \omega^{(u - u') \cdot v} = \sum_{\operatorname{wt}(v) = k} \Bigl| \sum_{u \in C} \omega^{u \cdot v} \Bigr|^2 \ge 0 . $$ {#eq:macw-square}
:::

::: lean prop:macw-lp-nonnegative
:::

Như vậy các số chưa biết $A_d, \dots, A_n$ thỏa các bất đẳng thức tuyến tính. Một bài toán quy hoạch tuyến tính cực đại hóa một hàm tuyến tính, ở đây là tổng của chúng, dưới các ràng buộc là bất đẳng thức tuyến tính.

::: theorem thm:macw-lp (Cận quy hoạch tuyến tính của Delsarte) {lean="none: dựa trên prop:macw-orthogonality"}
Cho $q \ge 2$ và $1 \le d \le n$.

1. Số $A_q(n, d)$ không vượt quá giá trị lớn nhất của $1 + x_d + \dots + x_n$, lấy trên mọi bộ số thực $x_i \ge 0$ thỏa
$$ K_k(0) + \sum_{i=d}^{n} x_i K_k(i) \ge 0 \qquad (1 \le k \le n) . $$ {#eq:macw-lp}
2. Cho $\beta = 1 + \beta_1 K_1 + \dots + \beta_n K_n$ với mọi $\beta_k \ge 0$, và giả sử $\beta(i) \le 0$ với $i = d, \dots, n$. Khi đó $A_q(n, d) \le \beta(0)$.
3. Nếu $q = 2$ và $d$ chẵn thì trong cả hai phần, chỉ cần xét các $i$ chẵn.

Số trong phần 1 là **cận quy hoạch tuyến tính**.
:::

::: proof
1. Cho $C$ là một mã có $A_q(n, d)$ từ và các khoảng cách ít nhất là $d$. Theo @prop:macw-lp-nonnegative, các số $x_i = A_i$ của nó thỏa các bất đẳng thức, và $1 + \sum x_i = |C|$. Giá trị lớn nhất tồn tại. Thật vậy, theo @eq:macw-generating tại $z = 1$, tổng của mọi $K_k(i)$ theo $k$ bằng 0 với $i \ge 1$ và bằng $q^n$ với $i = 0$. Vậy cộng các bất đẳng thức lại, ta được $q^n - (1 + \sum x_i) \ge 0$. Tập nghiệm đóng và bị chặn, và nó chứa $x = 0$.

2. Với cùng mã đó,
$$ |C| = \sum_i A_i K_0(i) \le \sum_i A_i \beta(i) = \beta(0) + \sum_{i=d}^{n} A_i \beta(i) \le \beta(0) . $$ {#eq:macw-dual-certificate}

3. Theo @lem:cbd-change-length, ta có $A_2(n, d) = A_2(n - 1, d - 1)$. Thêm một bit chẵn lẻ vào mỗi từ của một mã lớn nhất độ dài $n - 1$. Mã mới có $A_2(n, d)$ từ trọng số chẵn, nên mọi khoảng cách của nó đều chẵn, và chúng đều ít nhất là $d$. Dùng mã này trong cả hai chứng minh.
:::

Đa thức $\beta$ là một chứng chỉ. Một chương trình có thể tìm ra nó bằng bất kỳ cách nào, rồi một chương trình thứ hai kiểm tra các dấu.

::: example ex:macw-plotkin (Cận Plotkin)
Cho $qd > (q - 1)n$, và lấy $\beta = 1 + K_1/(qd - (q - 1)n)$. Vì $K_1(i) = (q - 1)n - qi$ giảm, ta có $\beta(i) \le \beta(d) = 0$ với $i \ge d$. Với $\theta = 1 - 1/q$, cận là $\beta(0) = d/(d - \theta n)$. Ta lại thu được @thm:cbd-plotkin theo cách này.
:::

::: algorithm alg:macw-lp (Cận quy hoạch tuyến tính)
1. đầu vào: $n$, $q$ và danh sách các khoảng cách được phép
2. viết các bất đẳng thức @eq:macw-lp với một biến mới cho mỗi $k$, đo hiệu của hai vế, và bắt đầu tại $x = 0$
3. trong khi còn một biến bằng 0 mà khi tăng sẽ làm tăng tổng: lấy biến đầu tiên như vậy, và tăng nó cho tới khi một biến khác trở thành 0. Sau đó giải các phương trình cho tập mới các biến khác không
4. đầu ra: giá trị, và các số $\beta_k$ từ dạng cuối cùng của tổng
:::

Đây là phương pháp đơn hình với phân số chính xác. Cách luôn lấy biến đầu tiên, kể cả khi nhiều biến cùng trở thành 0, là quy tắc Bland. Nó ngăn được vòng lặp vô tận. Đoạn mã tiếp theo kiểm tra chứng chỉ, với `y[k]` cho $\beta_k$ và `at(i)` cho $\beta(i)$.

```go file=examples/D5/weights/weights.go region=certify
at := func(i int) *big.Rat {
    s := new(big.Rat)
    for k, c := range y {
        s.Add(s, new(big.Rat).Mul(c, new(big.Rat).SetInt(table[k][i])))
    }
    return s
}
ok = y[0].Cmp(big.NewRat(1, 1)) == 0
for _, c := range y {
    ok = ok && c.Sign() >= 0
}
for _, i := range dist {
    ok = ok && at(i).Sign() <= 0
}
```

Bảng sau cho một số giá trị với $q = 2$, cùng các cận trên tốt nhất đã biết lấy từ bảng của A. E. Brouwer [@brouwer2026].

| $(n, d)$ | $(8, 4)$ | $(9, 4)$ | $(13, 6)$ | $(17, 8)$ | $(20, 8)$ | $(24, 8)$ |
|:--|:--|:--|:--|:--|:--|:--|
| quy hoạch tuyến tính | $16$ | $25.6$ | $40$ | $50.7$ | $290.6$ | $4096$ |
| cận trên tốt nhất | $16$ | $20$ | $32$ | $36$ | $256$ | $4096$ |

Với $(24, 8)$, cận bằng kích thước của $\mathcal{G}_{24}$, nên không có mã nào độ dài 24 với $d = 8$ lớn hơn, dù tuyến tính hay không. Với $(9, 4)$, bài toán cho 25, và chứng minh giá trị 20 trong @fig:cbd-opening cần nhiều hơn thế [@best1978].

## Các mã dài

Một cách chọn $\beta$ cho mọi $n$ cho ta một đường cong. R. J. McEliece và các đồng tác giả đã tìm ra hai đường cong như vậy với $q = 2$. Đường thứ nhất là @prop:cbd-mrrw, và đường thứ hai tốt ít nhất bằng đường thứ nhất.

::: proposition prop:macw-mrrw (Cận thứ hai của McEliece, Rodemich, Rumsey và Welch, chỉ phát biểu) {lean="none: Mathlib không có cận quy hoạch tuyến tính thứ hai của McEliece, Rodemich, Rumsey và Welch; sách không chứng minh kết quả này"}
Đặt $g(s) = h\bigl( \frac{1}{2} (1 - \sqrt{1 - s}) \bigr)$ với $0 \le s \le 1$, trong đó $h$ là hàm entropy nhị phân. Với $0 < \delta < 1/2$,
$$ \alpha_2(\delta) \le \min_{0 \le u \le 1 - 2\delta} \bigl( 1 + g(u^2) - g(u^2 + 2\delta u + 2\delta) \bigr) . $$ {#eq:macw-mrrw}
:::

Tại $u = 1 - 2\delta$, biểu thức trong ngoặc là vế phải của @eq:cbd-mrrw, và tại $u = 0$ nó là cận Elias-Bassalygo. Vậy đường cong mới nằm dưới cả hai. Tính toán của ta cho thấy nó chỉ khác @eq:cbd-mrrw khi $\delta < 0.273$ (@fig:macw-lp). Tại $\delta = 0.1$ nó cho $0.693$, trong khi cận Elias-Bassalygo là $0.702$. Vào tháng 8 năm 2026, cả hai cận đều được cải thiện một lượng nhỏ [@barg2026].

::: figure fig:macw-lp {fig=d5-macw-lp width=1}
Bên trái: bốn cận cho các mã nhị phân dài từ Chương 4, cùng với cận thứ hai của @prop:macw-mrrw. Bên phải: hiệu so với đường cong Elias-Bassalygo, trong đó một giá trị âm nghĩa là một cận tốt hơn.
:::

::: check chk:macw-lp
1. Tính phân bố khoảng cách của mã $\{000, 001, 011\}$.
2. Cho $d$ chẵn, $q = 2$ và $n < 2d$. Đa thức $\beta$ nào chứng minh $A_2(n, d) \le 2d/(2d - n)$?
3. Một chương trình trả về $\beta_1, \dots, \beta_n$, trong đó có một số bằng $-10^{-12}$. Điều này chứng minh được gì?
:::
