---
title: Xấp xỉ minimax
source: content/C1-numerical-analysis/04-best-approximation/04-bap-minimax.md
source_hash: "923898d7"
translator: agent
reviewed_by: ""
---

Đường cong sai số của @fig:bap-opening có sáu điểm cực trị có cùng độ lớn và dấu xen kẽ. Sau đây là một trường hợp nhỏ hơn mà ta có thể kiểm tra bằng tay. Hằng số tốt nhất cho $f(x) = x^2$ trên $[-1, 1]$ là $\frac{1}{2}$: sai số $x^2 - \frac{1}{2}$ bằng $\frac{1}{2}$ tại $\pm 1$ và bằng $-\frac{1}{2}$ tại $0$, và mọi hằng số khác làm một trong các giá trị này lớn hơn. Cùng sai số đó xen kẽ dấu tại ba điểm, và ta sẽ thấy rằng điều này làm cho $\frac{1}{2}$ cũng là đường thẳng tốt nhất. Mục này chứng minh rằng sự xen kẽ như vậy là dấu hiệu của xấp xỉ tốt nhất theo chuẩn max.

## Định nghĩa và điều kiện xen kẽ

::: definition def:bap-minimax (Xấp xỉ minimax)
Cho $f \in C[a, b]$ và $n \ge 0$. Một đa thức $p^* \in \mathcal{P}_n$ với $\lVert f - p^* \rVert_\infty = E_n(f)$ là một **xấp xỉ minimax** bậc $n$ cho $f$. Tên gọi đến từ $E_n(f) = \min_{p} \max_{x} \lvert f(x) - p(x) \rvert$.
:::

::: lean def:bap-minimax
:::

Theo @thm:bap-existence, xấp xỉ minimax tồn tại. Ta nói rằng $e = f - p$ dao động đều tại $m$ điểm nếu có các điểm $a \le x_1 < x_2 < \dots < x_m \le b$ và một dấu $\sigma = \pm 1$ với
$$ e(x_i) = \sigma \, (-1)^{i} \, \lVert e \rVert_\infty \qquad (i = 1, \dots, m) . $$ {#eq:bap-alternation}

::: theorem thm:bap-equioscillation (Định lý dao động đều) {lean="none: Mathlib không có lý thuyết xấp xỉ đều tốt nhất bằng đa thức, và chứng minh dài"}
Cho $f \in C[a, b]$ và $p \in \mathcal{P}_n$. Khi đó $p$ là một xấp xỉ minimax bậc $n$ cho $f$ khi và chỉ khi $f - p$ dao động đều tại $n + 2$ điểm của $[a, b]$. Xấp xỉ minimax là duy nhất.
:::

Đây là **định lý dao động đều**, còn gọi là định lý xen kẽ của Chebyshev.

::: proof
Đặt $e = f - p$ và $E = \lVert e \rVert_\infty$. Nếu $E = 0$ thì $f = p \in \mathcal{P}_n$ và cả ba khẳng định đều đúng, nên giả sử $E > 0$.

*Điều kiện đủ.* Giả sử $e$ dao động đều tại $x_1 < \dots < x_{n + 2}$, và giả sử một $q \in \mathcal{P}_n$ nào đó có $\lVert f - q \rVert_\infty < E$. Tại mỗi $x_i$,
$$ (q - p)(x_i) = e(x_i) - (f - q)(x_i) , $$
và vì $\lvert (f - q)(x_i) \rvert < E = \lvert e(x_i) \rvert$, dấu của $(q - p)(x_i)$ là dấu của $e(x_i)$. Các dấu này xen kẽ tại $n + 2$ điểm, nên $q - p \in \mathcal{P}_n$ có $n + 1$ không điểm và $q = p$, điều này sai.

*Điều kiện cần.* Cho $p$ là một xấp xỉ minimax. Vì $e$ liên tục đều, ta có thể cắt $[a, b]$ thành các khoảng đóng $I_1, \dots, I_N$, theo thứ tự, trên mỗi khoảng đó $e$ biến thiên ít hơn $E/2$. Gọi $I_j$ là được đánh dấu nếu $\lvert e \rvert$ đạt $E$ trên nó. Trên một khoảng được đánh dấu, $\lvert e \rvert > E/2$, nên $e$ có một dấu duy nhất ở đó, và hai khoảng được đánh dấu có dấu ngược nhau không thể kề nhau. Gộp các khoảng được đánh dấu thành các nhóm liên tiếp cực đại trong đó dấu không đổi, và gọi $k$ là số nhóm. Nếu $k \ge n + 2$, mỗi nhóm cho một điểm có $\lvert e \rvert = E$, và các điểm này cho sự xen kẽ, nên giả sử $k \le n + 1$. Giữa hai nhóm liên tiếp có một khoảng không được đánh dấu, và ta chọn một điểm $z_i$ bên trong nó, $i = 1, \dots, k - 1$. Đa thức
$$ q(x) = \pm (z_1 - x)(z_2 - x) \cdots (z_{k - 1} - x) $$
có bậc $k - 1 \le n$, và với dấu thích hợp, nó có dấu của $e$ trên mọi khoảng được đánh dấu. Trên hợp các khoảng được đánh dấu, $\lvert q \rvert \ge \mu > 0$, và trên các khoảng không được đánh dấu, $\lvert e \rvert \le E' < E$, cả hai đều theo định lý giá trị cực trị. Với $0 < \varepsilon < E/(2 \lVert q \rVert_\infty)$, xét $p + \varepsilon q$. Trên một khoảng được đánh dấu, $\varepsilon \lvert q \rvert < E/2 < \lvert e \rvert$ với cùng dấu, nên $\lvert e - \varepsilon q \rvert = \lvert e \rvert - \varepsilon \lvert q \rvert \le E - \varepsilon \mu$. Trên một khoảng không được đánh dấu, $\lvert e - \varepsilon q \rvert \le E' + \varepsilon \lVert q \rVert_\infty$, nhỏ hơn $E$ khi $\varepsilon$ nhỏ. Vậy $\lVert f - (p + \varepsilon q) \rVert_\infty < E$, mâu thuẫn với cách chọn $p$.

*Tính duy nhất.* Cho $p$ và $q$ là các xấp xỉ minimax. Khi đó $r = (p + q)/2$ cũng là một xấp xỉ minimax, vì $\lVert f - r \rVert_\infty \le \frac{1}{2} \lVert f - p \rVert_\infty + \frac{1}{2} \lVert f - q \rVert_\infty = E$. Theo điều kiện cần, $f - r$ dao động đều tại $n + 2$ điểm $x_i$. Tại mỗi điểm, $\frac{1}{2} \bigl( (f - p)(x_i) + (f - q)(x_i) \bigr) = \pm E$ với cả hai số hạng có độ lớn không quá $E$, nên cả hai bằng $\pm E$ và $p(x_i) = q(x_i)$. Do đó $p - q \in \mathcal{P}_n$ có $n + 2$ không điểm, và $p = q$.
:::

Một phản ví dụ: dao động đều tại ít điểm hơn là không đủ. Với $f = x^2$ trên $[0, 1]$, sai số của đường thẳng $p = x$ là $x^2 - x$, nó đạt giá trị cực trị $-\frac{1}{4}$ chỉ tại một điểm. Đường thẳng $x - \frac{1}{8}$ cho sai số $x^2 - x + \frac{1}{8}$, bằng $\frac{1}{8}, -\frac{1}{8}, \frac{1}{8}$ tại $0, \frac{1}{2}, 1$, nên nó là đường thẳng minimax và $E_1(x^2) = \frac{1}{8}$ trên $[0, 1]$.

## Một cận dưới

Lập luận cho điều kiện đủ chứng minh được nhiều hơn: mọi sự xen kẽ dấu, kể cả với độ lớn không bằng nhau, đều cho một cận dưới của $E_n(f)$.

::: proposition prop:bap-de-la-vallee-poussin (Cận dưới de la Vallée Poussin) {lean="none: chứng minh cần xấp xỉ đều tốt nhất E_n của f, mà Mathlib không có"}
Cho $p \in \mathcal{P}_n$, và cho $a \le x_1 < \dots < x_{n + 2} \le b$ là các điểm tại đó $f - p$ khác không với dấu xen kẽ. Khi đó
$$ \min_{i} \lvert f(x_i) - p(x_i) \rvert \le E_n(f) \le \lVert f - p \rVert_\infty . $$
:::

::: proof
Bất đẳng thức bên phải là định nghĩa của $E_n(f)$. Nếu một $q \in \mathcal{P}_n$ có $\lVert f - q \rVert_\infty < \min_i \lvert (f - p)(x_i) \rvert$, lập luận của điều kiện đủ lại cho $q - p$ có dấu xen kẽ tại $n + 2$ điểm, nên $q = p$, điều này sai.
:::

Với $e^{x}$ trên $[-1, 1]$ và $n = 1$, chọn đường thẳng với $e^{x_i} - (a + b x_i) = (-1)^{i} h$ tại $x_0, x_1, x_2 = -1, 0, 1$. Khi đó $b = \sinh 1$ và $h = (e + e^{-1} - 2)/4 = 0.2715$, và sai số lớn nhất của đường thẳng này là $0.2861$, tại $x = \log \sinh 1$. Vậy $0.2715 \le E_1(e^{x}) \le 0.2861$. Giá trị đúng là $0.2788$, với các điểm xen kẽ $-1$, $0.1614$ và $1$ của @fig:bap-norms.

## Ví dụ

*Lũy thừa.* Sai số $x^{n + 1} - p$ với $p \in \mathcal{P}_n$ là một đa thức monic bậc $n + 1$, nên theo @thm:bap-chebyshev-minimal, $p$ tốt nhất là $x^{n + 1} - 2^{-n} T_{n + 1}$, với $E_n(x^{n + 1}) = 2^{-n}$ trên $[-1, 1]$. Sai số $2^{-n} T_{n + 1}$ dao động đều tại $n + 2$ điểm cực trị của $T_{n + 1}$, và tính duy nhất trong @thm:bap-equioscillation chỉ ra rằng $2^{-n} T_{n + 1}$ là đa thức monic duy nhất có chuẩn nhỏ nhất.

*Hàm chẵn.* Nếu $f$ chẵn trên $[-1, 1]$ và $p$ là xấp xỉ minimax của nó, thì $p(-x)$ cũng là một xấp xỉ minimax, vì $\lvert f(x) - p(-x) \rvert = \lvert f(-x) - p(-x) \rvert$. Theo tính duy nhất, $p$ là hàm chẵn.

*Giá trị tuyệt đối.* Với $f = \lvert x \rvert$ và $n = 2$, ứng viên $x^2 + \frac{1}{8}$ có sai số $\lvert x \rvert - x^2 - \frac{1}{8}$, bằng $-\frac{1}{8}, \frac{1}{8}, -\frac{1}{8}, \frac{1}{8}, -\frac{1}{8}$ tại $-1, -\frac{1}{2}, 0, \frac{1}{2}, 1$ và nằm giữa các giá trị này. Đó là năm điểm, nên $x^2 + \frac{1}{8}$ là xấp xỉ minimax bậc 2 và cũng là xấp xỉ minimax bậc 3, với $E_2 = E_3 = \frac{1}{8}$. Với bậc 6, @fig:bap-equioscillation cho thấy sai số của xấp xỉ minimax, được tính bằng thuật toán dưới đây.

::: figure fig:bap-equioscillation {fig=c1-bap-equioscillation width=0.9}
Sai số $\lvert x \rvert - p^*(x)$ của xấp xỉ minimax bậc 6 cho $\lvert x \rvert$ trên $[-1, 1]$. Nó dao động đều tại chín điểm (các chấm), $0$, $\pm 0.1954$, $\pm 0.5726$, $\pm 0.8831$ và $\pm 1$, nhiều hơn $n + 2 = 8$ điểm mà @thm:bap-equioscillation đòi hỏi, với $E_6 = 0.045929$.
:::

Các tích $n E_n(\lvert x \rvert)$ với $n = 2, 4, 6, 8, 10$ là $0.250$, $0.270$, $0.276$, $0.278$ và $0.278$. Vậy $E_n(\lvert x \rvert)$ chỉ giảm như $1/n$, tức là chậm, vì điểm gãy tại $0$.

## Thuật toán Remez

Định lý dao động đều biến việc tìm $p^*$ thành việc tìm $n + 2$ điểm. **Thuật toán Remez** [@remez1934] luân phiên giữa các điểm và đa thức.

1. Chọn một tập tham chiếu $a \le x_0 < x_1 < \dots < x_{n + 1} \le b$, ví dụ $n + 2$ điểm cực trị của $T_{n + 1}$ được chuyển sang $[a, b]$.
2. Giải hệ tuyến tính $p(x_i) + (-1)^{i} E = f(x_i)$, $i = 0, \dots, n + 1$, để tìm $n + 1$ hệ số của $p$ và sai số san bằng $E$.
3. Tìm các không điểm của $f - p$ giữa các điểm tham chiếu liên tiếp, và trong mỗi khoảng trong $n + 2$ khoảng mà chúng xác định, tìm một điểm nơi $\lvert f - p \rvert$ lớn nhất. Các điểm này tạo thành tập tham chiếu mới.
4. Dừng khi $\lVert f - p \rVert_\infty - \lvert E \rvert$ nhỏ so với $\lVert f - p \rVert_\infty$; nếu không, quay lại bước 2.

Hệ của bước 2 khả nghịch: nếu $p(x_i) + (-1)^{i} E = 0$ với mọi $i$ và $E \ne 0$, thì $p$ có dấu xen kẽ tại $n + 2$ điểm nên có $n + 1$ không điểm, vậy $p = 0$ và khi đó $E = 0$. Sau bước 2, $f - p$ có các giá trị xen kẽ $(-1)^{i} E$ tại tập tham chiếu, nên @prop:bap-de-la-vallee-poussin cho
$$ \lvert E \rvert \le E_n(f) \le \lVert f - p \rVert_\infty $$ {#eq:bap-remez-bracket}
ở mọi bước. Thuật toán tự xác nhận độ chính xác của nó. Với $f$ khả vi hai lần, nó hội tụ bậc hai khi tập tham chiếu đã gần tập tối ưu [@trefethen2019, Chapter 10].

Hàm Go làm theo các bước này. Nó dùng cơ sở Chebyshev trên $[a, b]$ cho $p$, tìm các không điểm bằng phương pháp chia đôi và các điểm cực trị bằng cách lấy mẫu và phép tìm kiếm lát cắt vàng:

```go file=examples/C1/approx/remez.go region=remez
for it := 0; it < steps; it++ {
    // solve p(x_i) + (-1)^i E = f(x_i), i = 0, ..., n+1, for p and E
    A := make([][]float64, m)
    r := make([]float64, m)
    for i, x := range ref {
        A[i] = append(ChebyshevT(n, s(x)), float64(1-2*(i%2)))
        r[i] = f(x)
    }
    sol := solve(A, r)
    c, lev = sol[:n+1], sol[n+1]
    e := func(x float64) float64 { return f(x) - Clenshaw(c, s(x)) }
    // e changes sign between neighbouring points of the reference: one zero in each gap
    z := []float64{a}
    for i := 0; i+1 < m; i++ {
        z = append(z, bisect(e, ref[i], ref[i+1]))
    }
    z = append(z, b)
    // the new reference: the point of largest |e| between neighbouring zeros
    maxErr = 0
    for i := range ref {
        ref[i] = argmaxAbs(e, z[i], z[i+1])
        maxErr = math.Max(maxErr, math.Abs(e(ref[i])))
    }
    if maxErr-math.Abs(lev) <= rel*maxErr {
        break
    }
}
```

@fig:bap-remez cho thấy ba bước với $f(x) = \sqrt{x + 1}$ trên $[-1, 1]$ và $n = 4$. Căn bậc hai có độ dốc vô hạn tại $-1$, nên sai số đầu tiên còn xa mức san bằng ở đó. Các khoảng kẹp @eq:bap-remez-bracket là $[0.0224, 0.0798]$, $[0.04808, 0.05407]$ và $[0.04904, 0.04907]$, và lần chạy kết thúc với $E_4 = 0.049059$.

::: figure fig:bap-remez {fig=c1-bap-remez width=0.95}
Ba bước của thuật toán Remez cho $\sqrt{x + 1}$ bậc 4 trên $[-1, 1]$, bắt đầu từ các điểm cực trị của $T_5$. Mỗi ô cho thấy sai số $f - p$ (màu nhấn), sai số san bằng $\pm \lvert E \rvert$ (nét đứt) và tập tham chiếu (các chấm). (a) $\lvert E \rvert = 0.0224$, sai số lớn nhất $0.0798$. (b) $0.04808$ so với $0.05407$. (c) $0.04904$ so với $0.04907$.
:::

::: pitfall pit:bap-levelled
Sai số san bằng $E$ của một bước là một cận dưới của $E_n(f)$, không phải sai số của đa thức ở bước đó. Hãy báo cáo khoảng kẹp @eq:bap-remez-bracket, và nhớ rằng đầu trên chỉ tốt bằng việc tìm sai số lớn nhất ở bước 3. Một phép tìm thô bỏ sót một đỉnh sẽ cho một khoảng kẹp sai.
:::

::: check chk:bap-minimax
1. Chứng minh rằng xấp xỉ hằng số tốt nhất cho $f \in C[a, b]$ là $(\max f + \min f)/2$.
2. Sai số của một đường thẳng nào đó cho $f$ trên $[0, 1]$ nhận các giá trị $0.1$, $-0.12$, $0.09$ tại $0$, $0.5$, $1$. Điều này nói gì về $E_1(f)$?
3. Vì sao thuật toán Remez cần $n + 2$ điểm tham chiếu chứ không phải $n + 1$?
:::
