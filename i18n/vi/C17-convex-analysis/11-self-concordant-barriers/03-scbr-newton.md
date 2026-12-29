---
title: "Phương pháp Newton với thước đo này"
source: content/C17-convex-analysis/11-self-concordant-barriers/03-scbr-newton.md
source_hash: "3c08ded5"
translator: agent
reviewed_by: ""
---

Trong C4, cận cho phương pháp Newton tắt dần trên một hàm lồi mạnh phụ thuộc vào các hằng số $\mu$, $M$ và $L$ của ma trận Hesse (@thm:qnwt-damped). Các hằng số này thay đổi theo hệ tọa độ, nhưng phương pháp Newton thì không: nó đi đúng các bước đó sau một phép đổi biến tuyến tính. Ta có thể đếm số bước bằng các con số cũng không thay đổi hay không?

Trong mục này $\phi$ đóng, tự tương hợp và không suy biến trên $Q$, nên $\phi''(x)$ xác định dương với mọi $x \in Q$. *Bước Newton* tại $x$ là $n(x) = -\phi''(x)^{-1} \phi'(x)$, và [[newton-decrement|độ giảm Newton]] (@def:qnwt-decrement) là
$$ \lambda(x) = \langle \phi'(x), \phi''(x)^{-1} \phi'(x) \rangle^{1/2} = \lVert n(x) \rVert_x = \max \{ \langle \phi'(x), h \rangle : \lVert h \rVert_x \le 1 \} . $$
Dạng cuối suy ra từ bất đẳng thức Cauchy-Schwarz cho tích trong $\langle \phi''(x) u, v \rangle$, vì $\langle \phi'(x), h \rangle = -\langle \phi''(x) n(x), h \rangle$. Cả ba đại lượng không đổi qua một phép đổi biến tuyến tính.

Ta dùng một sự kiện về ma trận. Nếu $A$ và $B$ xác định dương và $A \preceq B$ thì $B^{-1} \preceq A^{-1}$. Thật vậy, $C = A^{-1/2} B A^{-1/2} \succeq I$, nên $C^{-1} \preceq I$, và $C^{-1} = A^{1/2} B^{-1} A^{1/2}$.

::: theorem thm:scbr-newton (Các bước Newton) {lean="none: Mathlib không có các hàm tự tương hợp"}
Cho $x \in Q$, $\lambda = \lambda(x)$ và $n = n(x)$.

1. Bước tắt dần $x^+ = x + n/(1 + \lambda)$ nằm trong $Q$, và $\phi(x^+) \le \phi(x) - \omega(\lambda)$.
2. Nếu $\lambda < 1$ thì bước đầy đủ $y = x + n$ nằm trong $Q$, và $\lambda(y) \le \big( \lambda/(1 - \lambda) \big)^2$.
:::

::: proof
Phần 1. Bước $h = n/(1 + \lambda)$ có $\lVert h \rVert_x = r = \lambda/(1 + \lambda) < 1$, nên $x^+ \in Q$ theo @thm:scbr-dikin. Ngoài ra $\langle \phi'(x), h \rangle = -\lambda^2/(1 + \lambda)$. Phần 4 của định lý đó cho
$$ \phi(x^+) - \phi(x) \le -\frac{\lambda^2}{1 + \lambda} - \frac{\lambda}{1 + \lambda} - \log \Big( 1 - \frac{\lambda}{1 + \lambda} \Big) = -\lambda + \log(1 + \lambda) = -\omega(\lambda) . $$

Phần 2. Vì $\lVert n \rVert_x = \lambda < 1$, ta có $y \in Q$. Đặt $H = \phi''(x)$ và
$$ G = \int_0^1 \big( \phi''(x + tn) - H \big) \, dt . $$
Khi đó $\phi'(y) = \phi'(x) + \int_0^1 \phi''(x + tn) n \, dt = \phi'(x) + H n + G n = G n$. Phần 2 của @thm:scbr-dikin tại điểm $x + tn$, với $r = t\lambda$, cho
$$ \big( (1 - t\lambda)^2 - 1 \big) H \preceq \phi''(x + tn) - H \preceq \big( (1 - t\lambda)^{-2} - 1 \big) H . $$
Ta lấy tích phân theo $t \in [0, 1]$. Vế phải cho $\frac{1}{1 - \lambda} - 1 = \frac{\lambda}{1 - \lambda} = \alpha$, và vế trái cho $-(\lambda - \lambda^2/3) \ge -\alpha$. Vậy $-\alpha H \preceq G \preceq \alpha H$. Khi đó ma trận đối xứng $H^{-1/2} G H^{-1/2}$ có các trị riêng nằm trong $[-\alpha, \alpha]$, nên
$$ \langle G n, H^{-1} G n \rangle = \lvert H^{-1/2} G H^{-1/2} (H^{1/2} n) \rvert^2 \le \alpha^2 \lvert H^{1/2} n \rvert^2 = \alpha^2 \lambda^2 . $$
Theo @thm:scbr-dikin ta cũng có $\phi''(y) \succeq (1 - \lambda)^2 H$, nên $\phi''(y)^{-1} \preceq (1 - \lambda)^{-2} H^{-1}$. Do đó
$$ \lambda(y)^2 = \langle G n, \phi''(y)^{-1} G n \rangle \le \frac{\alpha^2 \lambda^2}{(1 - \lambda)^2} = \frac{\lambda^4}{(1 - \lambda)^4} . $$
:::

::: proposition prop:scbr-minimum (Khi nào có điểm cực tiểu) {lean="none: Mathlib không có các hàm tự tương hợp"}
Hàm $\phi$ có điểm cực tiểu khi và chỉ khi $\lambda(x) < 1$ với một $x \in Q$ nào đó. Khi đó điểm cực tiểu $x^*$ là duy nhất, và $\phi(x) - \phi(x^*) \le \omega_*(\lambda(x))$ tại mọi $x$ có $\lambda(x) < 1$.
:::

::: proof
Tại một điểm cực tiểu $\phi' = 0$, nên $\lambda = 0$. Ngược lại, giả sử $\lambda = \lambda(x) < 1$. Với $y \in Q$, đặt $r = \lVert y - x \rVert_x$. Phần 3 của @thm:scbr-dikin và $\langle \phi'(x), y - x \rangle \ge -\lambda r$ cho
$$ \phi(y) \ge \phi(x) - \lambda r + \omega(r) . $$ {#eq:scbr-min-lower}
Hàm $\chi(r) = \omega(r) - \lambda r$ có $\chi'(r) = r/(1 + r) - \lambda$, và đạo hàm này tiến tới $1 - \lambda > 0$. Vậy $\chi(r) \to \infty$, và có $R$ sao cho $\chi(r) > 0$ với $r > R$. Khi đó tập $S = \{ y \in Q : \phi(y) \le \phi(x) \}$ nằm trong $\{ \lVert y - x \rVert_x \le R \}$, và tập này bị chặn vì $\phi''(x)$ xác định dương. Tập $S$ đóng trong $\mathbb{R}^n$, vì $(y, \phi(x))$ thuộc trên đồ thị đóng khi và chỉ khi $y \in S$. Vậy $S$ compact và khác rỗng, và $\phi$ đạt giá trị nhỏ nhất trên $S$; đó cũng là giá trị nhỏ nhất trên $Q$. Điểm cực tiểu là duy nhất, vì $\phi'' \succ 0$ làm cho $\phi$ lồi ngặt.

Theo @eq:scbr-min-lower, $\phi(x) - \phi(x^*) \le \max_{r \ge 0} (\lambda r - \omega(r))$. Đạo hàm $\lambda - r/(1 + r)$ triệt tiêu tại $r = \lambda/(1 - \lambda)$, và giá trị tại đó là $\frac{\lambda^2 - \lambda}{1 - \lambda} + \log \frac{1}{1 - \lambda} = \omega_*(\lambda)$.
:::

## Đếm số bước

Xét phương pháp đi bước tắt dần chừng nào $\lambda > \frac14$, rồi đi bước đầy đủ từ đó về sau.

- Mỗi bước tắt dần làm $\phi$ giảm ít nhất $\omega(\frac14) = \frac14 - \log \frac54 > 0.0268$. Vậy có không quá $(\phi(x_0) - \phi(x^*))/0.0268$ bước tắt dần.
- Một khi $\lambda_k \le \frac14$, phần 2 cho $\lambda_{k+1} \le \frac{16}{9} \lambda_k^2 \le \frac19$. Với $\mu_k = \frac{16}{9} \lambda_k \le \frac49$, điều này có nghĩa là $\mu_{k+1} \le \mu_k^2$, nên $\lambda_{k+j} \le \frac{9}{16} (\frac49)^{2^j}$.

Theo @prop:scbr-minimum, điểm cực tiểu tồn tại ngay khi có một $\lambda_k < 1$. Nếu không có điểm cực tiểu, $\lambda$ luôn $\ge 1$ và mỗi bước làm $\phi$ giảm ít nhất $\omega(1) > 0.3$, nên $\phi$ không bị chặn dưới. Mọi hằng số đều tuyệt đối. Trong C4, cùng phép đếm đó chứa các hằng số $\mu$, $M$ và $L$ của hàm.

Chương trình của chương này chạy phương pháp. Vòng lặp tính $n(x)$ và $\lambda(x)$ từ gradient và ma trận Hesse, rồi đi bước sau.

```go file=examples/C17/barriers/centre.go region=damped
t := 1.0
if lam > 0.25 {
    t = 1 / (1 + lam) // the damped step: φ falls by at least λ − log(1 + λ)
}
x = [2]float64{x[0] + t*n[0], x[1] + t*n[1]}
```

::: example ex:scbr-volume-centre (Tâm giải tích của đa giác của cuốn sách)
Lấy đa giác $x_1 + x_2 \le 4$, $x_1 + 3x_2 \le 6$, $x_1 \le 3$, $x_1 \ge 0$, $x_2 \ge 0$, với hàm chắn $\phi(x) = -\sum_{i=1}^5 \log (b_i - \langle a_i, x \rangle)$. Bắt đầu tại $x_0 = (1, 1)$, nơi các phần bù là $2, 2, 2, 1, 1$ và $\phi(x_0) = -3 \log 2 \approx -2.0794$. Chương trình cho các giá trị sau, đã làm tròn. Giá trị $\lambda$ cuối cùng được tính với nhiều chữ số hơn, vì trong float64 nó chỉ là nhiễu làm tròn cỡ $10^{-15}$.

| $k$ | $x_k$ | $\phi(x_k)$ | $\lambda(x_k)$ | bước |
| --- | --- | --- | --- | --- |
| 0 | $(1, 1)$ | $-2.0794$ | $0.563$ | tắt dần |
| 1 | $(0.9064, 0.8440)$ | $-2.2224$ | $0.265$ | tắt dần |
| 2 | $(0.8516, 0.7415)$ | $-2.2563$ | $5.86 \cdot 10^{-2}$ | đầy đủ |
| 3 | $(0.8334, 0.7141)$ | $-2.2580$ | $3.47 \cdot 10^{-4}$ | đầy đủ |
| 4 | $(0.8333, 0.7143)$ | $-2.2580$ | $4.58 \cdot 10^{-8}$ | đầy đủ |
| 5 | $(0.8333, 0.7143)$ | $-2.2580$ | $8.0 \cdot 10^{-16}$ | dừng |

Bước đầu tiên làm $\phi$ giảm $0.143$, nhiều hơn $\omega(0.563) \approx 0.116$. Từ $k = 2$ trở đi, $\lambda_{k+1} \le (\lambda_k/(1 - \lambda_k))^2$: với $k = 2$ cận này là $3.9 \cdot 10^{-3}$, và giá trị thật nhỏ hơn mười lần. Số chữ số đúng tăng gấp đôi sau mỗi bước đầy đủ (@fig:scbr-newton). Tại $k = 2$, cận của @prop:scbr-minimum nói rằng $\phi(x_2) - \phi(x^*) \le \omega_*(0.0586) \approx 0.0018$, và khe thật là $0.0017$.
:::

::: figure fig:scbr-newton {fig=c17-scbr-newton width=0.65}
Độ giảm $\lambda(x_k)$ của @ex:scbr-volume-centre trên thang lôgarit, cùng với cận $(\lambda/(1 - \lambda))^2$ của mỗi bước đầy đủ. Đường cong ngày càng dốc cho thấy sự hội tụ bậc hai.
:::

::: example ex:scbr-no-minimum (Không có điểm cực tiểu)
Với $\phi(x) = -\log x$ trên $(0, \infty)$, ta có $n(x) = x$ và $\lambda(x) = 1$ tại mọi $x$. Không có điểm cực tiểu, và @prop:scbr-minimum cho thấy $\lambda < 1$ là phép thử đúng. Bước tắt dần đưa $x$ tới $\frac32 x$ và làm $\phi$ giảm $\log \frac32 \approx 0.405 \ge \omega(1) \approx 0.307$. Một bước đầy đủ đi tới $2x$.

Khi không có tính tự tương hợp, phần 2 của @thm:scbr-newton sai. Hàm $\phi(x) = x^4$ trên $\mathbb{R}$ lồi, nhưng $\lvert \phi''' \rvert / \phi''^{3/2} = 24 \lvert x \rvert/(12 x^2)^{3/2}$ không bị chặn gần $0$. Ở đây $n(x) = -x/3$ và $\lambda(x) = 2x^2/\sqrt3$. Bước đầy đủ cho $\lambda(\frac23 x) = \frac49 \lambda(x)$ với mọi $x \ne 0$. Đây là hội tụ tuyến tính, không phải hội tụ bậc hai.
:::

::: check chk:scbr-newton
1. Tính $n(x)$ và $\lambda(x)$ cho $\phi(x) = x - \log x$ trên $(0, \infty)$. Ở đâu thì $\lambda < 1$?
2. Trong phần 2 của @thm:scbr-newton, bạn được cận nào cho $\lambda(y)$ khi $\lambda = \frac12$?
3. Hằng số nào trong cận của C4 (@thm:qnwt-damped) thay đổi qua phép $x \mapsto 2x$, và vì sao $\lambda$ không đổi?
:::
