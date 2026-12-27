---
title: "Mất bao nhiêu độ trơn"
source: content/N24-integral-equations/04-abel-radon/03-abeq-loss.md
source_hash: "e9f9af03"
translator: agent
reviewed_by: ""
---

Một sai số trong dữ kiện $f$ lớn lên khi ta giải một phương trình loại một. Với $\int_0^t u(s) \, ds = f(t)$, nghiệm là $f'$, và một sai số $\varepsilon \sin nt$ trong $f$ trở thành $\varepsilon n \cos nt$ trong $u$. Phương trình Abel chứa một tích phân cấp $1 - \alpha$ chứ không phải cấp 1. Vậy ta chờ đợi thừa số $n^{1 - \alpha}$. Mục này làm cho phát biểu ấy chính xác theo hai cách: qua độ trơn của $J^\beta u$ và qua các giá trị kỳ dị.

::: proposition prop:abeq-smoothing (Một tích phân cấp β tăng thêm bao nhiêu độ trơn) {lean="none: Mathlib không có tích phân cấp phân số"}
Cho $0 < \beta < 1$, cho $T = 1$, và đặt $v = J^\beta u$.

1. Với $u \in L^2(0, 1)$ và $0 < h < 1$,
$$ \Big( \int_0^{1 - h} |v(t + h) - v(t)|^2 \, dt \Big)^{1/2} \le \frac{2 h^\beta}{\Gamma(\beta + 1)} \, \lVert u \rVert_2 . $$ {#eq:abeq-square-modulus}
2. Cho $\gamma > 0$ với $\gamma + \beta < 1$, giả sử $|u(t) - u(s)| \le M |t - s|^\gamma$ trên $[0, 1]$, và giả sử $u(0) = 0$. Khi đó $|v(t + h) - v(t)| \le c M h^{\gamma + \beta}$ với $0 \le t < t + h \le 1$. Số $c$ chỉ phụ thuộc vào $\beta$ và $\gamma$.
:::

::: proof
*Phần 1.* Kéo dài $u$ bằng 0 ra $\mathbb{R}$, và đặt $k(x) = \frac{x^{\beta - 1}}{\Gamma(\beta)}$ với $x > 0$ và $k(x) = 0$ với $x \le 0$. Với $0 < t < 1 - h$, ta có $v(t + h) - v(t) = (d * u)(t)$, trong đó $d(x) = k(x + h) - k(x)$. Hàm $k$ không khả tích trên $\mathbb{R}$, nhưng $d$ khả tích, vì $x^{\beta - 1}$ giảm:
$$ \lVert d \rVert_1 = \frac{1}{\Gamma(\beta)} \bigg( \int_{-h}^0 (x + h)^{\beta - 1} \, dx + \int_0^\infty \big( x^{\beta - 1} - (x + h)^{\beta - 1} \big) \, dx \bigg) = \frac{1}{\Gamma(\beta)} \Big( \frac{h^\beta}{\beta} + \frac{h^\beta}{\beta} \Big) . $$
Với tích phân thứ hai, lấy giới hạn của $\frac1\beta (A^\beta - (A + h)^\beta + h^\beta)$ khi $A \to \infty$. Theo bất đẳng thức Young (@prop:lsp-young-convolution), $\lVert d * u \rVert_2 \le \lVert d \rVert_1 \lVert u \rVert_2$, và $\Gamma(\beta) \beta = \Gamma(\beta + 1)$.

*Phần 2.* Với $r = t - s$, ta có $\Gamma(\beta) v(t) = \int_0^t r^{\beta - 1} u(t - r) \, dr$ và $\Gamma(\beta) v(t + h) = \int_{-h}^t (r + h)^{\beta - 1} u(t - r) \, dr$. Viết $u(t - r) = u(t) + w(r)$, nên $|w(r)| \le M |r|^\gamma$. Khi đó $\Gamma(\beta) (v(t + h) - v(t))$ là tổng của ba số hạng:
$$ u(t) \, \frac{(t + h)^\beta - t^\beta}{\beta} + \int_{-h}^0 (r + h)^{\beta - 1} w(r) \, dr - \int_0^t \big( r^{\beta - 1} - (r + h)^{\beta - 1} \big) w(r) \, dr . $$
Số hạng thứ hai có độ lớn không vượt quá $M h^\gamma \cdot \frac{h^\beta}{\beta}$. Trong số hạng thứ ba, đặt $r = h\rho$. Độ lớn của số hạng này không vượt quá $C M h^{\gamma + \beta}$ với $C = \int_0^\infty (\rho^{\beta - 1} - (\rho + 1)^{\beta - 1}) \, \rho^\gamma \, d\rho$. Với $\rho$ lớn, hàm dưới dấu tích phân không vượt quá $(1 - \beta) \rho^{\beta + \gamma - 2}$, và $\beta + \gamma < 1$, nên $C$ hữu hạn.

Với số hạng thứ nhất, $|u(t)| \le M t^\gamma$ vì $u(0) = 0$. Nếu $t \le h$, thì $(t + h)^\beta - t^\beta \le h^\beta$, và số hạng này không vượt quá $\frac{M}{\beta} h^{\gamma + \beta}$. Nếu $t > h$, thì $(t + h)^\beta - t^\beta \le \beta h t^{\beta - 1}$, và số hạng này không vượt quá $M h t^{\gamma + \beta - 1} \le M h^{\gamma + \beta}$, vì số mũ $\gamma + \beta - 1$ âm. Vậy $c = \frac{1}{\Gamma(\beta)} \big( \frac2\beta + C \big)$ là đủ lớn.
:::

Vậy $J^\beta$ cộng thêm $\beta$ vào số mũ của một điều kiện Hölder. Không thể bỏ điều kiện $u(0) = 0$: hàm $J^\beta 1$ là một bội của $t^\beta$, và ở gần 0 hàm này chỉ có số mũ $\beta$.

## Các giá trị kỳ dị

Các giá trị kỳ dị của một toán tử compact cho biết phần còn lại của một hàm theo mỗi hướng lớn đến mức nào (@def:cst-singular-values). Với $J^1 = V$ trên $L^2(0, 1)$, các giá trị này là $s_n(V) = \frac{1}{(n - \frac12) \pi}$ theo @prop:cst-volterra-norm. Định lý tiếp theo nói rằng các giá trị kỳ dị của $J^\beta$ giảm như lũy thừa bậc $\beta$ của dãy này.

::: theorem thm:abeq-singular-values (Giá trị kỳ dị của tích phân cấp β) {lean="none: Mathlib không có giá trị kỳ dị của toán tử compact"}
Cho $0 < \beta \le 1$. Toán tử $J^\beta$ trên $L^2(0, 1)$ là compact, và có các số $c_1, c_2 > 0$ sao cho
$$ c_1 n^{-\beta} \le s_n(J^\beta) \le c_2 n^{-\beta} \qquad \text{với mọi } n \ge 1 . $$ {#eq:abeq-singular-bounds}
Có thể lấy $c_2 = \frac{2^{1 + \beta}}{\Gamma(1 + \beta)}$. Với $\beta < 1$, có thể lấy $c_1 = \frac{2^{\beta - 3} \, \Gamma(2 - \beta)}{\pi}$, và có thể lấy $c_1 = \frac1\pi$ với $\beta = 1$.
:::

Chứng minh cần hai sự kiện từ @lem:hske-approximation-numbers. Phần 1 nói rằng $s_{N + 1}(A)$ là giá trị nhỏ nhất của $\lVert A - F \rVert$ trên tất cả các toán tử $F$ có hạng không vượt quá $N$. Phần 3, với $m = n - 1$ và với $n - 1$ ở vị trí của $n$, cho $s_{2n - 1}(AB) \le s_n(A) \, s_n(B)$.

::: proof
Với $\beta = 1$, cả hai cận suy ra từ $s_n(V) = \frac{2}{(2n - 1)\pi}$, vì $n \le 2n - 1 \le 2n$. Bây giờ cho $0 < \beta < 1$.

*Cận trên.* Nhân của $J^\beta$ có tích phân $\frac{1}{\Gamma(\beta + 1)}$ trên $(0, 1)$, nên bất đẳng thức Young cho $s_1(J^\beta) = \lVert J^\beta \rVert \le \frac{1}{\Gamma(\beta + 1)}$. Chia $(0, 1)$ thành $N$ khoảng $I_j$ có độ dài $\frac1N$, và gọi $P_N v$ là hàm bậc thang mà giá trị trên mỗi khoảng là trung bình của $v$ trên khoảng đó. Toán tử $P_N$ có hạng $N$. Với một hàm $v$ trên $I_j$ có trung bình $m$, ta có
$$ \int_{I_j} |v - m|^2 = \frac N2 \int_{I_j} \! \int_{I_j} |v(t) - v(x)|^2 \, dx \, dt , $$
như ta thấy khi khai triển bình phương. Đặt $v = J^\beta u$ và lấy tổng theo $j$. Hai điểm của cùng một khoảng cách nhau ít hơn $\frac1N$, nên theo @eq:abeq-square-modulus,
$$ \lVert v - P_N v \rVert_2^2 \le N \int_0^{1/N} \! \int_0^{1 - h} |v(t + h) - v(t)|^2 \, dt \, dh \le \frac{4N \lVert u \rVert_2^2}{\Gamma(\beta + 1)^2} \int_0^{1/N} h^{2\beta} \, dh = \frac{4 \lVert u \rVert_2^2}{\Gamma(\beta + 1)^2} \cdot \frac{N^{-2\beta}}{2\beta + 1} . $$
Vậy $\lVert J^\beta - P_N J^\beta \rVert \le \frac{2}{\Gamma(\beta + 1)} N^{-\beta}$. Do đó $J^\beta$ là một giới hạn của các toán tử hạng hữu hạn, và $J^\beta$ compact (@prop:fred-ideal). Theo phần 1 của @lem:hske-approximation-numbers, $s_{N + 1}(J^\beta) \le \frac{2}{\Gamma(\beta + 1)} N^{-\beta}$. Với $n \ge 2$, lấy $N = n - 1 \ge \frac n2$, và ta được $s_n(J^\beta) \le c_2 n^{-\beta}$. Với $n = 1$, ta đã có cận này.

*Cận dưới.* Ta đã chứng minh cận trên cho mọi số mũ trong $(0, 1)$, nên cả cho $1 - \beta$. Theo @eq:abeq-semigroup, $V = J^\beta J^{1 - \beta}$, và phần 3 của @lem:hske-approximation-numbers cho
$$ \frac{1}{2\pi n} \le \frac{2}{(4n - 3)\pi} = s_{2n - 1}(V) \le s_n(J^\beta) \, s_n(J^{1 - \beta}) \le s_n(J^\beta) \cdot \frac{2^{2 - \beta}}{\Gamma(2 - \beta)} \, n^{\beta - 1} . $$
Chia cho hai thừa số cuối.
:::

Chứng minh của cận dưới ngắn, vì cận này có ngay từ cận trên cho $J^{1 - \beta}$ và từ các giá trị kỳ dị đã biết của $V$.

Các hằng số của định lý không phải là tốt nhất. Người ta biết giới hạn chính xác: $n^\beta s_n(J^\beta) \to \pi^{-\beta}$ khi $n \to \infty$. Chúng tôi phát biểu điều này mà không chứng minh; xem [@dostanic1993] cho $\beta \le \frac12$ và [@vugorenflo1995] cho mọi cấp. Chương trình `SingularValues` trong `examples/N24/abel` tính các số này từ một ma trận của $J^\beta$ theo các đa thức Legendre. @fig:abeq-singular vẽ chúng.

| $n$ | 1 | 2 | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- | --- | --- |
| $s_n(V)$ | 0.6366 | 0.2122 | 0.0909 | 0.0424 | 0.0205 | 0.0101 |
| $s_n(J^{1/2})$ | 0.8270 | 0.4591 | 0.3014 | 0.2060 | 0.1433 | 0.1005 |
| $\sqrt n \, s_n(J^{1/2})$ | 0.8270 | 0.6493 | 0.6028 | 0.5826 | 0.5732 | 0.5686 |

Giới hạn của hàng cuối là $\pi^{-1/2} = 0.5642$. Định lý chỉ cho biết rằng các số này nằm giữa $0.0498$ và $3.192$.

::: figure fig:abeq-singular {fig=n24-abeq-singular width=0.72}
Các giá trị kỳ dị của $J^{1/2}$ và của $V = J^1$ với $n = 1, \dots, 32$, với thang lôgarit trên cả hai trục. Các đường nét đứt là $(\pi n)^{-1/2}$ và $(\pi n)^{-1}$.
:::

Với $\alpha = \frac12$, kết quả này có một ý nghĩa đơn giản. Giả sử dữ kiện có một sai số cỡ $\varepsilon$ theo hướng ứng với $s_n$. Trong nghiệm, sai số này có cỡ $\varepsilon / s_n$. Với $n = 32$, phép lấy đạo hàm nhân sai số với 99, còn phép nghịch đảo Abel nhân sai số với 10. Tính theo lũy thừa của $n$, phép nghịch đảo chỉ xấu bằng một nửa phép lấy đạo hàm.

::: check chk:abeq-loss
1. Dùng giới hạn ở trên để ước lượng xem có bao nhiêu $n$ với $s_n(J^{1/2}) \ge 0.01$. So sánh với $V$.
2. Với những $\beta \in (0, 1]$ nào thì $J^\beta$ là một toán tử Hilbert-Schmidt trên $L^2(0, 1)$? Rút ra câu trả lời từ @thm:abeq-singular-values, rồi từ nhân.
3. Với $\beta = 1$, công thức đầu tiên trong chứng minh của @prop:abeq-smoothing có một giá trị khác của $\lVert d \rVert_1$. Đó là giá trị nào?
:::
