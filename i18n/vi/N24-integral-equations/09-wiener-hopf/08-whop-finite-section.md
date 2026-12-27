---
title: "Cắt tại T"
source: content/N24-integral-equations/09-wiener-hopf/08-whop-finite-section.md
source_hash: "6632a90f"
translator: agent
reviewed_by: ""
---

Một máy tính không thể làm việc với một khoảng vô hạn. Ý tưởng tự nhiên là cắt nửa đường thẳng tại một số lớn $T$ và giải
$$ u(x) - \int_0^T k(x - y) \, u(y) \, dy = g(x) , \qquad 0 < x < T . $$ {#eq:whop-cut}
Phương trình này có nghiệm $u_T$ không, và $u_T$ có hội tụ tới nghiệm trên nửa đường thẳng khi $T \to \infty$ không? Cách giải một phương trình như vậy là **phương pháp cắt hữu hạn** (finite section method). Với các phương trình Wiener-Hopf, câu trả lời phụ thuộc vào số vòng quấn.

::: example ex:whop-cut (Các phương trình cắt khi λ = 3/8)
Cho $k(x) = \frac38 e^{-|x|}$ và $g = 1$. Như trong @sec:whop-opening, phương trình @eq:whop-cut là phương trình vi phân $u'' = \frac14 u - 1$ với $u'(0) = u(0) - 1$, nhưng bây giờ có thêm điều kiện thứ hai $u'(T) = 1 - u(T)$. Nghiệm là
$$ u_T(x) = 4 - \frac{6}{3 + e^{-T/2}} \big( e^{-x/2} + e^{-(T - x)/2} \big) . $$
Nghiệm trên nửa đường thẳng là $u(x) = 4 - 2e^{-x/2}$. Ta so sánh hai nghiệm này tại mép và ở giữa.

| $T$ | $u_T(0)$ | $u(0)$ | $u_T(\frac T2)$ | $u(\frac T2)$ |
| --- | --- | --- | --- | --- |
| 2 | 1.5631 | 2 | 1.8389 | 2.7869 |
| 4 | 1.8273 | 2 | 2.5920 | 3.2642 |
| 8 | 1.9757 | 2 | 3.4619 | 3.7293 |

Trên mỗi khoảng cố định $[0, a]$, ta có $u_T \to u$. Nhưng ở đầu xa, $u_T(T) = u_T(0) \to 2$, trong khi $u(T) \to 4$. Nhát cắt tạo ra một mép thứ hai, và ảnh hưởng của mép này lên $u_T$ kéo dài trên một đoạn có độ dài khoảng 2. Đối với hạt trong @sec:whop-opening, bây giờ có hai mép mà ở đó hạt có thể bị mất.
:::

::: algorithm alg:whop-cut (Giải phương trình cắt bằng công thức trung điểm)
Đầu vào: nhân $k$, vế phải $g$, độ dài $T$ và một số $n$. Đầu ra: các giá trị gần đúng $u_i$ của $u_T$ tại các trung điểm $(i + \frac12) h$ với $h = \frac Tn$. Thay tích phân bằng công thức trung điểm, và giải hệ tuyến tính.

```go file=examples/N24/wienerhopf/wienerhopf.go region=cut
h := T / float64(n)
a, b := make([][]float64, n), make([]float64, n)
for i := range a {
    a[i] = make([]float64, n)
    for j := range a[i] {
        a[i][j] = -h * k(float64(i-j)*h)
    }
    a[i][i]++
    b[i] = g((float64(i) + 0.5) * h)
}
return Solution{k, g, h, layers.Solve(a, b)}
```

Ma trận này có cùng một số trên mỗi đường chéo, nên nó là một ma trận Toeplitz như trong Chương 10. Tại các điểm khác, chính phương trình cho $u_T(x) \approx g(x) + h \sum_j k(x - x_j) u_j$. Với @ex:whop-cut và $T = 4$, chương trình tìm được các giá trị sau của $u_T(0)$; giá trị đúng là 1.827342.

| $n$ | 50 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| $u_T(0)$ | 1.828128 | 1.827538 | 1.827391 | 1.827354 |
:::

## Hai nhân tử tam giác

Với $T > 0$, gọi $P_T$ là toán tử nhân một hàm trên $(0, \infty)$ với hàm chỉ thị của $(0, T)$. Ta viết $L^p(0, T)$ cho không gian con gồm các hàm thuộc $L^p(0, \infty)$ và bằng 0 trên $(T, \infty)$. Toán tử của @eq:whop-cut là
$$ A_T = P_T W_\sigma P_T \quad \text{trên } L^p(0, T) . $$ {#eq:whop-section}

Với $p < \infty$, ta có $P_T g \to g$ trong $L^p(0, \infty)$ khi $T \to \infty$. Với $p = \infty$, điều này sai, chẳng hạn khi $g = 1$. Vậy ta đặt $X_p = L^p(0, \infty)$ khi $p < \infty$, và gọi $X_\infty$ là không gian gồm mọi $g \in L^\infty(0, \infty)$ với $\lVert g - P_T g \rVert_\infty \to 0$. Đây là một không gian con đóng của $L^\infty(0, \infty)$. Với $\tau \in \mathcal{W}$, toán tử $W_\tau$ biến $X_\infty$ vào chính nó. Để thấy điều này, chỉ cần xét $g$ thỏa mãn $g = P_S g$ với một $S$ nào đó. Khi đó $\int_0^S f(x - y) g(y) \, dy$ có giá trị tuyệt đối không vượt quá $\lVert g \rVert_\infty \int_{x - S}^\infty |f| \, dt$, và số này tiến tới 0.

Cho $\kappa = 0$ và $\sigma = \sigma_- \sigma_+$. Các toán tử ứng với hai nhân tử có dạng tam giác. Giá trị $W_{\sigma_+} u(x)$ chỉ phụ thuộc vào $u$ trên $(0, x)$, và $W_{\sigma_-} u(x)$ chỉ phụ thuộc vào $u$ trên $(x, \infty)$. Vậy
$$ P_T W_{\sigma_+} = P_T W_{\sigma_+} P_T , \qquad W_{\sigma_-} P_T = P_T W_{\sigma_-} P_T , $$ {#eq:whop-triangular}
và điều tương tự đúng với $\frac{1}{\sigma_+}$ và $\frac{1}{\sigma_-}$. Trong $W_\sigma = W_{\sigma_-} W_{\sigma_+}$, thứ tự này không thích hợp cho việc cắt: $P_T W_{\sigma_-} W_{\sigma_+} P_T$ không phải là tích của hai toán tử cắt. Với thứ tự kia, $P_T W_{\sigma_+} W_{\sigma_-} P_T$ đúng là tích của hai toán tử cắt. Vì thế ta so sánh $W_\sigma$ với $W_{\sigma_+} W_{\sigma_-}$.

::: lemma lem:whop-hankel (Cái giá của thứ tự sai là một toán tử compact) {lean="none: dựa trên eq:whop-general-operator"}
Cho $1 \le p \le \infty$. Toán tử $K = W_\sigma - W_{\sigma_+} W_{\sigma_-}$ là compact trên $L^p(0, \infty)$, và nó biến $L^p(0, \infty)$ vào $X_p$.
:::

::: proof
Đặt $\sigma_+ = 1 + \hat f_+$ và $\sigma_- = 1 + \hat f_-$. Theo @eq:whop-defect, với $\sigma_+$ và $\sigma_-$ theo thứ tự này, $K = R C_{\sigma_+} Q C_{\sigma_-} E$. Với $u \in L^p(0, \infty)$ và $s > 0$, gọi $w(s)$ là giá trị của $C_{\sigma_-} E u$ tại $-s$. Khi đó
$$ w(s) = \int_0^\infty f_-(-s - y) \, u(y) \, dy , \qquad K u(x) = \int_0^\infty f_+(x + s) \, w(s) \, ds . $$ {#eq:whop-hankel}
Vậy $K$ là tích của hai toán tử có dạng $H_f w(x) = \int_0^\infty f(x + s) w(s) \, ds$ với $f \in L^1(0, \infty)$. Theo bất đẳng thức Young, $\lVert H_f w \rVert_p \le \lVert f \rVert_1 \lVert w \rVert_p$. Với $f(x) = e^{-nx}$, ta có $H_f w(x) = e^{-nx} \int_0^\infty e^{-ns} w(s) \, ds$. Toán tử này có hạng 1, và ảnh của nó là tập con của $X_p$. Theo @lem:whop-approximation, mỗi $f$ là giới hạn trong $L^1$ của các tổng hữu hạn các hàm như vậy. Vậy $H_f$ là giới hạn của các toán tử hạng hữu hạn, và nó là compact (@prop:fred-ideal). Ảnh của nó là tập con của $X_p$, vì $X_p$ đóng.
:::

## Sự hội tụ

::: theorem thm:whop-finite-section (Phương pháp cắt hữu hạn) {lean="none: dựa trên thm:whop-krein"}
Giả sử $\sigma = 1 - \hat k$ với $k \in L^1(\mathbb{R})$ không có không điểm trên $\mathbb{R}$ và có số vòng quấn 0, và cho $1 \le p \le \infty$.

1. Có các số $T_0$ và $M$ sao cho với mọi $T \ge T_0$ và mỗi $g \in L^p(0, T)$, phương trình @eq:whop-cut có đúng một nghiệm $u_T \in L^p(0, T)$, và $\lVert u_T \rVert_p \le M \lVert g \rVert_p$.
2. Cho $p < \infty$, cho $g \in L^p(0, \infty)$, và cho $u \in L^p(0, \infty)$ là nghiệm của $W_\sigma u = g$. Gọi $u_T$ là nghiệm của @eq:whop-cut, với $u_T = 0$ trên $(T, \infty)$. Khi đó $\lVert u_T - u \rVert_p \to 0$ khi $T \to \infty$. Điều này cũng đúng với $p = \infty$ và $g \in X_\infty$.
3. Cho $p = \infty$ và $g \in L^\infty(0, \infty)$. Khi đó $u_T \to u$ đều trên $(0, a)$ với mỗi $a$.
:::

::: proof
Kế hoạch như sau: toán tử cắt của $B = W_{\sigma_+} W_{\sigma_-}$ là tích của hai toán tử tam giác, và ta có thể viết ra nghịch đảo của nó. Phần còn lại là $P_T K P_T$ với một toán tử compact $K$. Một toán tử compact biến sự hội tụ từng điểm của các toán tử thành sự hội tụ theo chuẩn, nên nghịch đảo của $A_T$ tồn tại và gần với nghịch đảo của $W_\sigma$.

*Bước 1: toán tử cắt của $B$.* Đặt $B_T = P_T B P_T$ trên $L^p(0, T)$. Theo @eq:whop-triangular, $B_T$ là tích của $P_T W_{\sigma_+} P_T$ và $P_T W_{\sigma_-} P_T$. Cũng theo @eq:whop-triangular,
$$ (P_T W_{\sigma_+} P_T)(P_T W_{1/\sigma_+} P_T) = P_T W_{\sigma_+} W_{1/\sigma_+} P_T = P_T , $$
và tương tự cho thứ tự kia và cho $\sigma_-$. Vậy $B_T$ khả nghịch. Toán tử $D_T = B_T^{-1} P_T$ trên $L^p(0, \infty)$ là
$$ D_T = P_T W_{1/\sigma_-} P_T W_{1/\sigma_+} P_T , \qquad \lVert D_T \rVert \le N = \Big\lVert \frac{1}{\sigma_-} \Big\rVert \, \Big\lVert \frac{1}{\sigma_+} \Big\rVert . $$

*Bước 2: hội tụ mạnh.* Đặt $D = W_{1/\sigma_-} W_{1/\sigma_+}$, là nghịch đảo của $B$. Ta khẳng định rằng $D_T g \to D g$ trong $L^p$ với mỗi $g \in X_p$. Đặt $v = W_{1/\sigma_+} g$. Theo @eq:whop-triangular, $P_T W_{1/\sigma_+} P_T g = P_T v$. Vậy
$$ D_T g - D g = P_T W_{1/\sigma_-} (P_T v - v) + (P_T - I) D g . $$
Cả hai số hạng tiến tới 0, vì $v$ và $Dg$ thuộc $X_p$.

*Bước 3: hội tụ theo chuẩn.* Đặt $C_T = I + D_T K$ và $C = I + DK$ trên $L^p(0, \infty)$. Tập $\{K w : \lVert w \rVert_p \le 1\}$ có bao đóng compact trong $X_p$ theo @lem:whop-hankel. Các toán tử $D_T$ bị chặn bởi $N$ và hội tụ tại mỗi điểm của $X_p$, nên chúng hội tụ đều trên tập compact này. Do đó $\lVert C_T - C \rVert = \lVert (D_T - D) K \rVert \to 0$. Ta có $C = D(B + K) = D W_\sigma$. Toán tử này khả nghịch theo @thm:whop-krein, vì $\kappa = 0$. Vậy có một $T_0$ sao cho $C_T$ khả nghịch khi $T \ge T_0$ với $\lVert C_T^{-1} \rVert \le 2 \lVert C^{-1} \rVert$, và $C_T^{-1} \to C^{-1}$ theo chuẩn.

*Bước 4: phương trình cắt.* Cho $T \ge T_0$ và $g \in L^p(0, \infty)$. Ta có $A_T = B_T + P_T K P_T$. Cho $u \in L^p(0, T)$. Ta nhân $A_T u = P_T g$ với $B_T^{-1}$ và được phương trình tương đương $u + D_T K u = D_T g$, tức là $C_T u = D_T g$. Vậy
$$ u_T = C_T^{-1} D_T g $$ {#eq:whop-section-solution}
là nghiệm duy nhất có thể có. Đây đúng là một nghiệm, vì $u_T = D_T g - D_T K u_T$ thuộc $L^p(0, T)$. Cận trong phần 1 đúng với $M = 2N \lVert C^{-1} \rVert$. Nếu $g \in X_p$, thì $u_T \to C^{-1} D g$ theo Bước 2 và Bước 3. Từ $C = D W_\sigma$, ta được $C^{-1} D g = W_\sigma^{-1} g = u$. Đây là phần 2.

*Bước 5: $g$ bị chặn.* Cho $p = \infty$ và $g \in L^\infty(0, \infty)$. Ta nói rằng $w_T \to w$ *địa phương* nếu các chuẩn $\lVert w_T \rVert_\infty$ bị chặn và $w_T \to w$ đều trên mỗi $(0, a)$. Giả sử $w_T \to w$ địa phương. Khi đó hai khẳng định sau đúng.

- Với $\tau \in \mathcal{W}$, ta cũng có $W_\tau w_T \to W_\tau w$ địa phương. Với $x < a$ và $b > a$, phần của tích phân với $y < b$ tiến tới 0 đều theo $x$, và phần với $y > b$ không vượt quá $C \int_{-\infty}^{a - b} |f| \, dt$. Số này nhỏ khi $b$ lớn.
- Ta có $\lVert K(w_T - w) \rVert_\infty \to 0$. Toán tử $K$ là tích của hai toán tử có dạng $H_f$, và cả hai bị chặn trên $L^\infty$. Vậy chỉ cần chỉ ra điều này cho toán tử tác động trước. Với $H_f$, tích phân $\int_0^\infty |f(x + s)| \, |w_T(s) - w(s)| \, ds$ không vượt quá $\lVert f \rVert_1 \sup_{s < b} |w_T(s) - w(s)|$ cộng với $C \int_b^\infty |f| \, dt$ với mỗi $x$.

Vì cũng có $P_T w_T \to w$ địa phương, khẳng định thứ nhất cho $D_T g \to D g$ địa phương. Đặt $b_T = D_T g$ và $b_\infty = D g$. Khi đó $u = C^{-1} b_\infty$ và
$$ u_T - u = (C_T^{-1} - C^{-1}) b_\infty + C_T^{-1} (b_T - b_\infty) , \qquad C_T^{-1} (b_T - b_\infty) = (b_T - b_\infty) - C_T^{-1} D_T K (b_T - b_\infty) . $$
Số hạng thứ nhất tiến tới 0 trong $L^\infty$ theo Bước 3. Số hạng cuối cũng vậy theo khẳng định thứ hai. Hàm $b_T - b_\infty$ tiến tới 0 địa phương. Vậy $u_T \to u$ địa phương.
:::

Phần bên trái của @fig:whop-cut cho thấy sự hội tụ với nhân đầu tiên của ta. Phần bên phải cho thấy một ký hiệu với $\kappa = -1$, là trường hợp mà định lý không cho phép.

::: figure fig:whop-cut {fig=n24-whop-cut width=0.95}
Các nghiệm của phương trình cắt khi $T = 2, 4, 8$ (các đường mảnh). Bên trái: nhân $\frac38 e^{-|x|}$ với $g = 1$ và $\kappa = 0$. Các nghiệm hội tụ tới $4 - 2e^{-x/2}$ (đường đậm) trên mỗi khoảng cố định. Bên phải: ký hiệu $\frac{\omega + i}{\omega - i}$ với $g = e^{-x}$ và $\kappa = -1$. Các nghiệm tăng theo $T$ và không có giới hạn.
:::

## Các số vòng quấn khác

Với $\kappa \ne 0$, phương trình cắt có thể có một nghiệm duy nhất với mỗi $T$, và việc tính số không cho một dấu hiệu cảnh báo nào. Nhưng các nghiệm không hội tụ.

::: example ex:whop-cut-wrong (Các phương trình cắt khi κ = 1 và κ = -1)
Lấy hai ký hiệu trong @ex:whop-mobius và $g = e^{-x}$. Cả hai phương trình cắt đều là phương trình Volterra, nên chúng có đúng một nghiệm với mỗi $T$.

Với $\sigma = \frac{\omega - i}{\omega + i}$, nghiệm là $u_T(x) = e^x$. Phương trình trên nửa đường thẳng không có nghiệm trong bất kỳ $L^p(0, \infty)$ nào. Với $\sigma = \frac{\omega + i}{\omega - i}$, phương trình cắt là
$$ u(x) - 2 \int_x^T e^{x - y} \, u(y) \, dy = e^{-x} , $$
và nghiệm của nó là $u_T(x) = \big( 1 + 2(T - x) \big) e^{-x}$. Phương trình trên nửa đường thẳng có các nghiệm $(1 - 2x)e^{-x} + c \, e^{-x}$. Phương trình cắt chọn nghiệm với $c = 2T$.

| $T$ | $\kappa = 1$: $u_T(T)$ | $\kappa = -1$: $u_T(0)$ |
| --- | --- | --- |
| 2 | 7.3891 | 5 |
| 4 | 54.598 | 9 |
| 8 | 2980.96 | 17 |
:::

::: proposition prop:whop-cut-converse (Chỉ khi số vòng quấn bằng 0) {lean="none: dựa trên thm:whop-krein"}
Giả sử $\sigma = 1 - \hat k$ không có không điểm trên $\mathbb{R}$, và cho $1 \le p \le \infty$. Giả sử phần 1 của @thm:whop-finite-section đúng với một $T_0$ và một $M$ nào đó. Khi đó $\kappa = 0$.
:::

::: proof
Giả sử $\kappa < 0$. Theo @thm:whop-krein, có một hàm $v \ne 0$ với $W_\sigma v = 0$, và $v = W_{1/\sigma_+} e^{-x}$ thuộc $X_p$. Vậy $P_T v \to v$, và $A_T P_T v = P_T W_\sigma P_T v \to W_\sigma v = 0$. Nhưng $\lVert P_T v \rVert_p \le M \lVert A_T P_T v \rVert_p$ khi $T \ge T_0$. Qua giới hạn, $\lVert v \rVert_p \le 0$, một mâu thuẫn.

Giả sử $\kappa > 0$. Đặt $\tilde\sigma(\omega) = \sigma(-\omega)$ và $\tilde A_T = P_T W_{\tilde\sigma} P_T$, và gọi $q$ là số mũ liên hợp. Với $w \in L^q(0, T)$, chuẩn $\lVert w \rVert_q$ là cận trên đúng của $\big| \int w h \, dx \big|$ trên mọi $h \in L^p(0, T)$ với $\lVert h \rVert_p \le 1$. Ta viết $h = A_T u$ với $\lVert u \rVert_p \le M$. Theo @eq:whop-transpose, $\int w \, (A_T u) \, dx = \int (\tilde A_T w) \, u \, dx$, nên $\lVert w \rVert_q \le M \lVert \tilde A_T w \rVert_q$. Số vòng quấn của $\tilde\sigma$ là $-\kappa < 0$, và trường hợp thứ nhất với $\tilde\sigma$ và $q$ cho một mâu thuẫn.
:::

Vậy ta phải biết $\kappa$ trước khi tin vào một phương trình cắt. Nếu $\kappa \ne 0$, ta có thể chia ký hiệu cho $t^\kappa$ và làm việc với các nhân tử khả nghịch trong @eq:whop-three-factors. Định lý cũng có thể được đọc theo chiều ngược lại. Nếu một bài toán có một khoảng dài $(0, T)$ và $\kappa = 0$, thì ở gần mép 0, nghiệm của bài toán gần với nghiệm trên nửa đường thẳng, và các nhân tử cho ta nghiệm ấy. Gohberg và Feldman đã viết một cuốn sách về phương pháp này cho các phương trình tích chập [@gohbergfeldman1974].

::: check chk:whop-finite-section
1. Trong @ex:whop-cut, $u(x) - u_T(x)$ tại $x = 0$ lớn bao nhiêu khi $T$ lớn? So sánh tốc độ giảm với các không điểm của $\sigma$.
2. Cho $k = 0$ trên $(-\infty, 0)$. Các nghiệm $u_T$ và nghiệm $u$ trên nửa đường thẳng liên hệ với nhau như thế nào? Điều này có đúng với mỗi $\kappa \ge 0$ không?
3. Chỉ ra rằng $P_T W_{\sigma_+} W_{\sigma_-} P_T$ là $(P_T W_{\sigma_+} P_T)(P_T W_{\sigma_-} P_T)$, và tìm một $\sigma$ sao cho $P_T W_{\sigma_-} W_{\sigma_+} P_T$ không phải là tích của các toán tử cắt.
:::
