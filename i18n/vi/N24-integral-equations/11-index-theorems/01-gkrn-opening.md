---
title: "Một đường cong và một con số"
source: content/N24-integral-equations/11-index-theorems/01-gkrn-opening.md
source_hash: "b4f4184b"
translator: agent
reviewed_by: ""
---

Cho $a(z) = z^2 + \frac12 z$ trên đường tròn đơn vị $\mathbb{T}$. Toán tử Toeplitz $T(a)$ của @sec:tplz-toeplitz nhân các hàm của không gian Hardy $H^2$ với $a$. Ma trận của nó có phần tử 1 trên đường chéo thứ hai ở phía dưới đường chéo chính, phần tử $\frac12$ trên đường chéo thứ nhất ở phía dưới, và 0 ở mọi vị trí khác. Với một số $\lambda$, ta đặt hai câu hỏi về toán tử $T(a) - \lambda = T(a - \lambda)$. Hạt nhân của nó có bao nhiêu vectơ độc lập? Hàm $g$ phải thỏa mãn bao nhiêu điều kiện độc lập để $(T(a) - \lambda) f = g$ có nghiệm? Một hình vẽ trả lời cả hai câu hỏi.

## Các vectơ của hạt nhân trong ba miền

Khi $z$ đi một vòng quanh đường tròn, $a(z)$ chạy dọc theo đường cong kín trong @fig:gkrn-regions. Đường cong quay hai vòng quanh 0. Nó quay một vòng quanh mỗi điểm của một dải ở phía ngoài, và không quay vòng nào quanh các điểm ở ngoài đường cong.

::: example ex:gkrn-opening (Các vectơ của hạt nhân với z² + z/2)
*Hạt nhân bằng 0.* Nếu $(a - \lambda) f = 0$ với $f \in H^2$, thì $f = 0$ hầu khắp nơi, vì đa thức $a - \lambda$ có nhiều nhất hai không điểm. Vậy hạt nhân của $T(a) - \lambda$ chỉ gồm vectơ 0, với mỗi $\lambda$.

*Các điều kiện.* Cho $\lambda$ là một điểm không nằm trên đường cong. Khi đó $|a - \lambda| \ge \delta > 0$ trên $\mathbb{T}$. Vậy $\lVert (a - \lambda) f \rVert_2 \ge \delta \lVert f \rVert_2$, và ảnh của $T(a) - \lambda$ là đóng. Theo @prop:hilb-perp-perp, ảnh này gồm mọi $g$ trực giao với các vectơ trong hạt nhân của toán tử liên hợp, và toán tử liên hợp là $T(\overline{a} - \overline{\lambda})$ theo @eq:tplz-adjoint. Vậy số điều kiện độc lập là số vectơ độc lập trong hạt nhân của toán tử liên hợp. Trên các hệ số $g_0, g_1, \dots$, toán tử này tác động theo công thức
$$ g_j \; \longmapsto \; -\overline{\lambda} \, g_j + \tfrac12 g_{j+1} + g_{j+2} . $$ {#eq:gkrn-opening-adjoint}
Nếu $w$ là một không điểm của $a - \lambda$ với $|w| < 1$, thì $g_j = \overline{w}^{\,j}$ là một vectơ của hạt nhân, vì vế phải là $\overline{w}^{\,j} \, \overline{(a(w) - \lambda)} = 0$. Vectơ này ứng với hàm
$$ k_w(z) = \sum_{j \ge 0} \overline{w}^{\,j} z^j = \frac{1}{1 - \overline{w} z} . $$ {#eq:gkrn-opening-kernel}
Một không điểm có $|w| > 1$ cho một dãy có môđun tăng, và dãy này không thuộc $\ell^2$. Mọi nghiệm của phương trình sai phân $\frac12 g_{j+1} + g_{j+2} = \overline{\lambda} g_j$ đều là tổ hợp của hai dãy lũy thừa. Nếu $w_1 = w_2 = w$, thì nghiệm thứ hai là $j \overline{w}^{\,j-1}$. Vậy số vectơ độc lập trong hạt nhân của toán tử liên hợp là số không điểm của $z^2 + \frac12 z - \lambda$ trong đĩa đơn vị mở.

*Năm điểm.* Một chương trình so sánh số này với số vòng của đường cong.

| $\lambda$ | không điểm của $a - \lambda$ | số vòng của đường cong | số chiều hạt nhân của $T(a) - \lambda$ | số chiều hạt nhân của toán tử liên hợp |
| --- | --- | --- | --- | --- |
| $0$ | $0$ và $-0.5$ | 2 | 0 | 2 |
| $-\frac12$ | $-0.25 \pm 0.6614i$ | 2 | 0 | 2 |
| $i$ | $0.4795 + 0.6854i$ và $-0.9795 - 0.6854i$ | 1 | 0 | 1 |
| $1$ | $0.7808$ và $-1.2808$ | 1 | 0 | 1 |
| $2$ | $1.1861$ và $-1.6861$ | 0 | 0 | 0 |

Ba cột cuối do các hàm `Winding` và `Nullity` của `examples/N24/index` tính ra.
:::

Trong mỗi hàng, số vectơ độc lập của hạt nhân trừ đi số điều kiện là số *đối* của số vòng. Với một đa thức, lý do là nguyên lý acgumen (@thm:argp-argument-principle). Số vòng quanh $\lambda$ là số không điểm của $a - \lambda$ trong đĩa. Với một ký hiệu liên tục tổng quát, không có không điểm nào trong đĩa để đếm, vì ký hiệu chỉ xác định trên đường tròn. Nhưng đường cong vẫn có số vòng. Chương này chỉ ra rằng số vòng vẫn cho cùng hiệu đó.

## Chương trình tính số chiều của hạt nhân như thế nào

Một vectơ của hạt nhân là một dãy vô hạn, còn một chương trình chỉ thấy hữu hạn phần tử. Gọi $M$ là ma trận gồm $n$ cột đầu của $T(a) - \lambda$. Trong các cột này, mọi phần tử ở dưới hàng $n + 2$ đều bằng 0, nên ta giữ lại $n + 2$ hàng. Khi đó $\lVert M x \rVert$ là chuẩn của $(T(a) - \lambda) f$ với đa thức $f$ có các hệ số $x$, không có sai số nào. Nếu các hệ số ở xa của một vectơ của hạt nhân là nhỏ, thì sau khi cắt, vectơ này cho một vectơ $x$ với $\lVert Mx \rVert < \varepsilon \lVert x \rVert$.

Vậy chương trình tính số chiều của không gian lớn nhất mà trên đó $\lVert Mx \rVert < \varepsilon \lVert x \rVert$ với mọi $x \ne 0$. Đó là số trị riêng âm của $M^* M - \varepsilon^2 I$. Phép khử không đổi hàng viết ma trận này thành $L D L^*$ với một ma trận đường chéo $D$. Cách này dùng được chừng nào không có phần tử trụ nào, tức là không có phần tử nào trên đường chéo của $D$, bằng 0. Vì $L$ khả nghịch, luật quán tính Sylvester (@thm:form-hermitian-inertia) nói rằng số cần tính là số phần tử trụ âm.

```go file=examples/N24/index/index.go region=pivots
count := 0
for c := range g {
    g[c][c] -= complex(tol*tol, 0)
}
for c := range g {
    if real(g[c][c]) < 0 {
        count++
    }
    for i := c + 1; i < len(g); i++ {
        f := g[i][c] / g[c][c]
        for j := c; j < len(g); j++ {
            g[i][j] -= f * g[c][j]
        }
    }
}
return count
```

Ở đây `g` là ma trận $M^* M$ và `tol` là $\varepsilon$. Bảng ở trên được tính với $n = 60$ và $\varepsilon = 10^{-3}$.

Kết quả đếm có đúng không? Gọi $d$ là số chiều của hạt nhân $N$, và giả sử $\lVert (T(a) - \lambda) f \rVert \ge \delta \lVert f \rVert$ với mọi $f$ trực giao với $N$. Nếu $\varepsilon \le \delta$, thì một không gian có số chiều $d + 1$ chứa một $f \ne 0$ như vậy, nên kết quả đếm không vượt quá $d$. Với $n$ lớn, các vectơ của hạt nhân sau khi cắt sinh ra một không gian có số chiều $d$ với $\lVert Mx \rVert$ nhỏ, và kết quả đếm là $d$. Một số $\delta > 0$ như thế tồn tại khi và chỉ khi ảnh là đóng. Tại các điểm trên chính đường cong, không có $\delta$ như vậy, và kết quả đếm phụ thuộc vào $\varepsilon$ và $n$.

## Các dấu

Hiệu trong bảng là chỉ số của N7. Với một toán tử Fredholm $A$, chỉ số là
$$ \operatorname{ind} A = \dim \ker A - \operatorname{codim} \operatorname{ran} A $$ {#eq:gkrn-index}
(@def:fred-operator, @def:fred-index). Tập này có ba họ toán tử có chỉ số, và mỗi họ có một công thức chứa một số vòng quấn. Hai công thức có dấu trừ và một công thức có dấu cộng.

::: remark rem:gkrn-signs (Ba công thức và các dấu của chúng)
Các đường cong chạy theo chiều dương, $\omega$ chạy từ $-\infty$ đến $\infty$, và wind là số vòng quấn quanh 0 (@def:rhpr-index).

| toán tử | chỉ số | ví dụ |
| --- | --- | --- |
| $T(a)$ trên $H^2$ | $-\operatorname{wind} a$ | $T(z)$ là toán tử dịch phải, có chỉ số $-1$ |
| $W_\sigma$ trên $L^2(0, \infty)$ | $-\operatorname{wind} \sigma$ | $\sigma = \frac{\omega - i}{\omega + i}$ cho chỉ số $-1$ |
| $aI + bS$ trên $L^2(\Gamma)$ | $+\operatorname{wind} \frac{a - b}{a + b}$ | $a = 1 + t$, $b = 1 - t$ cho $\frac{a-b}{a+b} = t$ và chỉ số $1$ |

Cả ba dấu đều đến từ cùng một điều. Toán tử nhân các lũy thừa $1, z, z^2, \dots$ với $z$ làm mất các hàm hằng, nên chỉ số của nó là $-1$. Trong hàng thứ ba, tử số của thương là hệ số của nửa *kia*, tức là nửa có các lũy thừa âm. Với $\frac{a+b}{a-b}$ thì dấu cũng sẽ là dấu trừ.
:::

Trong chương này, chữ $S$ chỉ toán tử Cauchy kỳ dị, như trong các Chương 6 đến 8. Toán tử dịch phải được viết là $T(z)$, và toán tử dịch trái là $T(z^{-1})$ (@ex:tplz-shifts).

Mục tiếp theo thay hai số trong @eq:gkrn-index bằng một tính chất: toán tử có một nghịch đảo modulo các toán tử compact. @sec:gkrn-commute chỉ ra rằng các toán tử Toeplitz có ký hiệu liên tục nhân với nhau như các ký hiệu của chúng, modulo các toán tử compact. @sec:gkrn-gohberg-krein nối hai phần này lại và chứng minh công thức ở hàng thứ nhất. Các hàng còn lại có trong @sec:gkrn-half-line và @sec:gkrn-noether.

::: check chk:gkrn-opening
1. Tìm số vòng của đường cong $a(\mathbb{T})$ quanh $\lambda = -\frac34$, và các không điểm của $a - \lambda$ trong đĩa đơn vị.
2. Điểm $\lambda = \frac12$ là $a(-1)$. Dãy $(-1)^j$ thỏa mãn phương trình sai phân của toán tử liên hợp. Vì sao dãy này không phải là một vectơ của hạt nhân trong $H^2$?
3. Cho $a^*(z) = \overline{a(z)}$. Toán tử $T(a^*)$ có bao nhiêu vectơ độc lập trong hạt nhân, và bao nhiêu điều kiện?
:::
