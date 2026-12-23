---
title: "Các đường thẳng trên mặt"
source: content/G7-algebraic-varieties/10-grassmannians/05-grsm-lines.md
source_hash: "b89281a7"
translator: agent
reviewed_by: ""
---

## Đếm các điều kiện

Một mặt phẳng trong $\mathbb{P}^3$ chứa một $\mathbb{P}^2$ các đường thẳng. Mặt bậc hai $x_0x_3 = x_1x_2$ chứa hai họ đường thẳng, mỗi họ có một tham số (@ex:mrat-quadric). Điều gì xảy ra với các mặt có bậc cao hơn?

Cho $F \ne 0$ là một dạng bậc $d \ge 1$ theo $x_0, x_1, x_2, x_3$, và cho $X = V(F) \subset \mathbb{P}^3$. Một đường thẳng $L$ nằm trong $X$ khi và chỉ khi thu hẹp của $F$ lên $L$ bằng $0$. Thu hẹp này là một dạng bậc $d$ theo hai biến, với $d + 1$ hệ số. Vậy ta có $d + 1$ điều kiện trên bốn tham số của $L$. Ta chờ đợi một họ có số chiều $3 - d$: một mặt bậc $3$ nên có hữu hạn đường thẳng, và một mặt bậc $4$ nên không có đường thẳng nào.

Đây là một phỏng đoán. **Đa tạp các đường thẳng trên một mặt** $X = V(F)$ là tập $\mathcal{L}(X)$ các đường thẳng $L \in \mathrm{Gr}(2, 4)$ với $L \subset X$. Nó là một thớ của một phép chiếu của đa tạp liên thuộc
$$ J = \{ (L, [F]) \in \mathrm{Gr}(2, 4) \times \mathbb{P}(S_d) : F = 0 \text{ trên } L \} \ \to \ \mathbb{P}(S_d) $$ {#eq:grsm-lines-incidence}
của @prop:grsm-incidence, nên nó là một tập con đóng của $\mathrm{Gr}(2, 4)$. Ở đây $S = k[x_0, x_1, x_2, x_3]$.

::: example ex:grsm-three-lines (Một mặt bậc ba với ba đường thẳng)
Viết $x, y, z, w$ cho các tọa độ của $\mathbb{P}^3$, và cho $X$ là mặt $xyz = w^3$. Trong mặt phẳng $w = 0$ phương trình trở thành $xyz = 0$. Vậy $X$ chứa ba đường thẳng $x = w = 0$, $y = w = 0$ và $z = w = 0$ (@fig:grsm-three-lines). Không có đường thẳng nào khác.

Để thấy điều này, cho $L \subset X$ là một đường thẳng không nằm trong mặt phẳng $w = 0$. Trên $L$ bốn tọa độ là các dạng tuyến tính $x, y, z, w \in k[s, t]$, và $w \ne 0$. Ta có $xyz = w^3$ trong $k[s, t]$. Dạng tuyến tính $w$ bất khả quy, và $k[s, t]$ có tính phân tích duy nhất. Vậy $x$, $y$ và $z$ là các bội hằng số của $w$. Nhưng khi đó cả bốn tọa độ đều bằng $0$ tại không điểm của $w$, và điều này là không thể với một điểm của $\mathbb{P}^3$. Chứng minh này đúng trong mọi đặc số.
:::

::: figure fig:grsm-three-lines {fig=g7-grsm-three-lines width=0.62}
Ba đường thẳng của mặt $xyz = w^3$ là các cạnh của một tam giác trong mặt phẳng $w = 0$. Một đường thẳng nằm ngoài mặt phẳng này không nằm trong mặt.
:::

## Mọi mặt bậc ba đều chứa một đường thẳng

::: theorem thm:grsm-lines-surfaces (Các đường thẳng trên mặt) {lean="none: Mathlib has no incidence variety of lines and surfaces and no theorem on the dimension of fibres, so the lines on surfaces have no statement there"}
Gọi $S_d$ là không gian các dạng bậc $d$ theo bốn biến trên $k$.

1. Với mọi dạng $F \ne 0$ bậc $3$, mặt $V(F) \subset \mathbb{P}^3$ chứa một đường thẳng.
2. Có một tập con mở khác rỗng của $\mathbb{P}(S_3)$ sao cho với mỗi $[F]$ trong đó, mặt $V(F)$ chỉ chứa hữu hạn đường thẳng.
3. Với $d \ge 4$ có một tập con mở khác rỗng của $\mathbb{P}(S_d)$ sao cho với mỗi $[F]$ trong đó, mặt $V(F)$ không chứa đường thẳng nào.
:::

::: proof
Đặt $N = \dim \mathbb{P}(S_d)$. Theo @prop:grsm-incidence với $r = 2$ và $n = 4$, đa tạp $J$ trong @eq:grsm-lines-incidence là xạ ảnh và bất khả quy, và
$$ \dim J = 4 + N - (d + 1) = N + 3 - d . $$
Gọi $\pi : J \to \mathbb{P}(S_d)$ là phép chiếu. Ảnh $\pi(J)$ của nó là tập các $[F]$ mà $V(F)$ chứa một đường thẳng. Nó đóng (@cor:mrat-image). Nó bất khả quy, vì $J$ bất khả quy, và $\dim \pi(J) \le \dim J$ (@thm:vdim-fibres).

*Bậc ít nhất là 4.* Bây giờ $\dim \pi(J) \le N + 3 - d < N$. Vậy $\pi(J) \ne \mathbb{P}(S_d)$, và phần bù của $\pi(J)$ là tập mở của phần 3.

*Bậc 3.* Bây giờ $\dim J = N$. Thớ của $\pi$ trên điểm $[xyz - w^3]$ có đúng ba điểm theo @ex:grsm-three-lines, nên số chiều của nó là $0$. Theo phần 1 của @thm:vdim-fibres, áp dụng cho $J \to \pi(J)$, mỗi thành phần của thớ này có số chiều ít nhất là $\dim J - \dim \pi(J)$. Do đó $\dim \pi(J) \ge \dim J = N$. Một tập con đóng có số chiều $N$ của đa tạp bất khả quy $\mathbb{P}(S_3)$ là toàn bộ không gian. Vậy $\pi$ là toàn ánh, và đây là phần 1. Theo phần 2 của @thm:vdim-fibres có một tập mở khác rỗng mà trên đó các thớ có số chiều thuần $N - N = 0$. Các thớ này là những tập hữu hạn.
:::

Số các đường thẳng trên một mặt bậc ba trơn luôn như nhau. Chương 11 chứng minh điều này và tìm ra con số đó, và chứng minh ở đó bắt đầu từ một đường thẳng, có được nhờ phần 1.

::: pitfall pit:grsm-special (Tổng quát không có nghĩa là mọi)
Phần 3 nói về các điểm của một tập mở, chứ không về mọi mặt có bậc $d \ge 4$. Mặt $x^d + w^d = y^d + z^d$ chứa đường thẳng $x = y$, $w = z$ với mọi $d$. Một mặt phẳng cùng với một mặt bất kỳ bậc $d - 1$ là một mặt bậc $d$ có vô hạn đường thẳng.
:::

Trên các trường khác phần 1 có thể sai. Trong @exr:grsm-f2-cubic bạn tìm một mặt bậc ba trơn trên $\mathbb{F}_2$ không chứa đường thẳng nào có các phương trình trên $\mathbb{F}_2$.

## Các bậc và các số chiều khác

Với $d = 1$ đa tạp các đường thẳng là mặt phẳng $\Pi_h$ trong mặt bậc hai Klein. Với $d = 2$ mọi mặt đều chứa một đường thẳng (@exr:grsm-quadric-line), và với một mặt bậc hai trơn các đường thẳng lập thành hai đường conic trong mặt bậc hai Klein (@exr:grsm-quadric-conics).

::: example ex:grsm-expected (Các đường thẳng trên siêu mặt)
Trong $\mathbb{P}^{n - 1}$ các đường thẳng có $2(n - 2)$ tham số, và một siêu mặt bậc $d$ cho $d + 1$ điều kiện. Vậy số chiều kỳ vọng của họ các đường thẳng của nó là
$$ 2(n - 2) - (d + 1) . $$ {#eq:grsm-expected}
Nếu số này âm thì chứng minh của phần 3 cho thấy một siêu mặt tổng quát bậc $d$ không chứa đường thẳng nào. Số này bằng $0$ với các mặt bậc ba trong $\mathbb{P}^3$, với các siêu mặt bậc $5$ trong $\mathbb{P}^4$, và nói chung với bậc $2n - 5$ trong $\mathbb{P}^{n - 1}$. Trong các trường hợp này ta có thể hỏi về số các đường thẳng. Với bậc $5$ trong $\mathbb{P}^4$ câu trả lời là $2875$ (@exr:grsm-quintic).
:::

::: check chk:grsm-lines
1. Chứng minh của phần 1 đổ vỡ ở đâu với $d = 4$?
2. Mặt $xyz = w^3$ có hữu hạn đường thẳng. Điều này có cho thấy một mặt $V(F)$ gần nó, với $F$ trong một tập mở khác rỗng nào đó chứa $xyz - w^3$, có hữu hạn đường thẳng không? Dùng @cor:vdim-semicontinuous.
3. Số chiều kỳ vọng của họ các đường thẳng trên một siêu mặt bậc $3$ trong $\mathbb{P}^4$ là bao nhiêu?
:::
