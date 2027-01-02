---
title: Luật điều khiển tối ưu chịu được sai số
source: content/C24-control-theory/06-linear-quadratic-regulator/07-lqrg-margin.md
source_hash: "7e7e4717"
translator: agent
reviewed_by: ""
---

Một động cơ không bao giờ cho đúng lực mà luật điều khiển đòi hỏi. Nếu lực thực là $\mu u$ thay vì $u$ thì vòng kín có còn ổn định không? Với $x' = x + u$, $q = 3$ và $r = 1$, luật điều khiển tối ưu là $u = -3x$, và vòng kín thực là $x' = (1 - 3\mu) x$. Vòng kín này ổn định với mỗi $\mu > 1/3$: động cơ có thể cho một phần bất kỳ của lực lớn hơn một phần ba, hoặc nhiều hơn bao nhiêu cũng được. Luật điều khiển $u = -1.1 x$ cũng làm ổn định $x' = x + u$, nhưng với hệ số $\mu = 0.9$ thì nó thất bại. Mục này chỉ ra rằng luật điều khiển tối ưu luôn có một độ dự trữ loại này.

::: definition def:lqrg-gain-margin (Độ dự trữ biên độ) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $A + BK$ là ma trận Hurwitz. **Độ dự trữ biên độ** của luật điều khiển $u = Kx$ là khoảng gồm mọi $\mu$ trong thành phần liên thông chứa $1$ của $\{ \mu \in \mathbb{R} : A + \mu B K \text{ là ma trận Hurwitz} \}$.
:::

Tập này mở, vì các trị riêng phụ thuộc liên tục vào $\mu$, nên độ dự trữ biên độ là một khoảng mở chứa $1$.

::: theorem thm:lqrg-margin (Độ dự trữ biên độ của bộ điều chỉnh) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $(A, B)$ ổn định hóa được, cho $(Q, A)$ phát hiện được, và cho $K = -R^{-1} B^{\mathsf T} P$ là độ lợi tối ưu của @thm:lqrg-infinite.

1. Với mỗi số thực $\mu > \frac12$, ma trận $A + \mu B K$ là ma trận Hurwitz. Vậy độ dự trữ biên độ chứa $(\frac12, \infty)$.
2. Cho $R$ là ma trận đường chéo, và cho $M = \operatorname{diag}(\mu_1, \dots, \mu_m)$ với mỗi $\mu_j > \frac12$. Khi đó $A + B M K$ là ma trận Hurwitz.
:::

::: proof
Ta chứng minh cả hai phần cùng một lúc. Cho $M$ là ma trận đường chéo với $M R = R M$: ở phần 1, $M = \mu I$ giao hoán với mọi $R$, và ở phần 2 cả hai ma trận đều là ma trận đường chéo. Đặt $F = A + B M K$. Vì $B^{\mathsf T} P = -R K$ và $A^{\mathsf T} P + P A = -Q + P G P = -Q + K^{\mathsf T} R K$,
$$ F^{\mathsf T} P + P F = -Q + K^{\mathsf T} R K - K^{\mathsf T} M R K - K^{\mathsf T} R M K = -Q - K^{\mathsf T} R (2M - I) K . $$ {#eq:lqrg-margin}
Ma trận $R (2M - I)$ đối xứng và xác định dương: ở phần 2, cả hai thừa số đều là ma trận đường chéo với các phần tử dương, và ở phần 1 nó là $(2\mu - 1) R$. Cho $F v = \lambda v$ với $v \ne 0$ và $\operatorname{Re} \lambda \ge 0$. Nhân @eq:lqrg-margin với $v^*$ và $v$:
$$ 2 \operatorname{Re} \lambda \; v^* P v = -v^* Q v - v^* K^{\mathsf T} R (2M - I) K v . $$
Vì $P \succeq 0$ nên cả hai số hạng ở vế phải đều bằng $0$, do đó $Q v = 0$ và $K v = 0$. Khi đó $A v = F v = \lambda v$ với $Q v = 0$, mâu thuẫn với @thm:obsv-detectable (b). Vậy $F$ là ma trận Hurwitz.
:::

Vậy khi $R$ là ma trận đường chéo, mỗi kênh đầu vào của luật điều khiển tối ưu có thể mất một phần bất kỳ nhỏ hơn một nửa lực của nó, hoặc có thêm bao nhiêu cũng được, từng kênh một hoặc tất cả cùng lúc. Chứng minh chỉ dùng @eq:lqrg-are, $P \succeq 0$ và tính phát hiện được, và không cần biết các nghiệm của vòng kín nằm ở đâu.

::: example ex:lqrg-margin-sharp (Số một phần hai là tốt nhất có thể)
Cho $x' = x + u$ với $r = 1$ và $q > 0$. Khi đó @eq:lqrg-are có dạng $2p - p^2 + q = 0$, nên $p = 1 + \sqrt{1 + q}$ và $K = -p$. Vòng kín $x' = (1 - \mu p) x$ ổn định khi và chỉ khi $\mu > 1/p$, nên độ dự trữ biên độ là $(1/p, \infty)$. Bảng sau cho $1/p$ với bốn trọng số của trạng thái.

| $q$ | $0.01$ | $1$ | $3$ | $100$ |
|---|---|---|---|---|
| $1/p$ | $0.49876$ | $0.41421$ | $0.33333$ | $0.09050$ |

Khi $q \to 0$, $p \to 2$ và $1/p \to \frac12$. Vậy ở phần 1 không có số nào nhỏ hơn $\frac12$ đúng với mọi dữ liệu.
:::

## Khi tính phát hiện được không được thỏa mãn

Không có tính phát hiện được thì luật điều khiển tối ưu có thể hoàn toàn không làm ổn định. Với $x' = x + u$ và $Q = 0$, @sec:lqrg-infinite cho $P = 0$ và $K = 0$, và $A + \mu B K = 1$ với mỗi $\mu$. Độ dự trữ của một luật điều khiển làm ổn định nhưng không tối ưu có thể nhỏ. Luật điều khiển $u = -1.1 x$ cho $x' = x + u$ có độ dự trữ biên độ $(1/1.1, \infty) = (0.909\ldots, \infty)$. Nó không tối ưu với bất kỳ $q \ge 0$ nào khi $r = 1$. Với $q > 0$, độ lợi tối ưu có độ lớn $p = 1 + \sqrt{1 + q} > 2$, và với $q = 0$ độ lợi tối ưu bằng $0$.

Độ dự trữ của @thm:lqrg-margin đúng khi luật điều khiển đo toàn bộ trạng thái. Chương 7 chỉ ra rằng độ dự trữ này có thể mất khi trạng thái được ước lượng từ một đầu ra.

::: check chk:lqrg-margin
1. Với $x' = x + u$, $q = 8$ và $r = 1$, tìm độ dự trữ biên độ của luật điều khiển tối ưu.
2. Chứng minh của @thm:lqrg-margin dùng tính phát hiện được ở đâu?
3. Với bộ tích phân kép và $\rho = 1$, luật điều khiển là $u = -x_1 - \sqrt2 \, x_2$. Với những $\mu$ nào thì $A + \mu B K$ là ma trận Hurwitz?
:::
