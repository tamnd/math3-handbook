---
title: "Một tín hiệu được khử nhiễu và chứng chỉ của nó"
source: content/C17-convex-analysis/04-fenchel-rockafellar/01-frdl-opening.md
source_hash: "fd134305"
translator: agent
reviewed_by: ""
---

Một cảm biến cho bốn giá trị $b = (0, 0, 3, 3)$. Ta tìm một tín hiệu $u \in \mathbb{R}^4$ gần $b$ và có ít bước nhảy, và ta đo các bước nhảy bằng tổng độ lớn của chúng. Vậy ta cực tiểu hóa
$$ P(u) = \frac12 \lVert u - b \rVert^2 + \lambda \sum_{i=1}^{3} \lvert u_{i+1} - u_i \rvert $$ {#eq:frdl-opening-primal}
với trọng số $\lambda = 1$. Ký hiệu $D \colon \mathbb{R}^4 \to \mathbb{R}^3$ là ánh xạ lấy hiệu, $(Du)_i = u_{i+1} - u_i$. Khi đó số hạng thứ hai là $\lambda \lVert Du \rVert_1$, dạng rời rạc của [[total-variation|biến phân toàn phần]] của tín hiệu.

Ứng viên $u = (\frac12, \frac12, \frac52, \frac52)$ có $u - b = (\frac12, \frac12, -\frac12, -\frac12)$ và $Du = (0, 2, 0)$. Vậy $P(u) = \frac12 + 2 = \frac52$. Làm sao bạn chứng minh được rằng không $u$ nào khác tốt hơn?

## Một cận dưới từ một vectơ giá

Lấy một $p \in \mathbb{R}^3$ bất kỳ với $\lvert p_i \rvert \le \lambda$ với mọi $i$. Khi đó $\lambda \lvert t \rvert \ge p_i t$ với mọi số thực $t$, nên $\lambda \lVert Du \rVert_1 \ge \langle Du, p \rangle = \langle u, D^{\mathsf T} p \rangle$. Đặt $w = D^{\mathsf T} p$. Hàm $z \mapsto \frac12 \lVert z - b \rVert^2 + \langle z, w \rangle$ đạt giá trị nhỏ nhất tại $z = b - w$, nên
$$ P(u) \ge \frac12 \lVert u - b \rVert^2 + \langle u, w \rangle \ge \langle b, w \rangle - \frac12 \lVert w \rVert^2 = Q(p) , $$
trong đó
$$ Q(p) = \frac12 \lVert b \rVert^2 - \frac12 \lVert b - D^{\mathsf T} p \rVert^2 . $$ {#eq:frdl-opening-dual}
Vậy mỗi $p$ chấp nhận được đều cho một cận dưới. Ở đây $D^{\mathsf T} p = (-p_1, p_1 - p_2, p_2 - p_3, p_3)$.

Lấy $p = (\frac12, 1, \frac12)$. Khi đó $D^{\mathsf T} p = (-\frac12, -\frac12, \frac12, \frac12)$ và $b - D^{\mathsf T} p = (\frac12, \frac12, \frac52, \frac52)$. Với vectơ này, $\frac12 \lVert \cdot \rVert^2 = \frac{13}{2}$, và $\frac12 \lVert b \rVert^2 = 9$. Vậy $Q(p) = 9 - \frac{13}{2} = \frac52 = P(u)$, và $u$ là một điểm cực tiểu.

Dấu có vai trò quan trọng: $-p$ cũng chấp nhận được, nhưng $b + D^{\mathsf T} p = (-\frac12, -\frac12, \frac72, \frac72)$ chỉ cho cận $Q(-p) = 9 - \frac{25}{2} = -\frac72$. Vậy $p$ là một chứng chỉ: ai cũng có thể kiểm tra $\lvert p_i \rvert \le 1$ và tính $Q(p)$.

## Hai hệ thức

Bất đẳng thức thứ nhất ở trên là đẳng thức khi và chỉ khi $p_i (Du)_i = \lambda \lvert (Du)_i \rvert$ với mỗi $i$. Bất đẳng thức thứ hai là đẳng thức khi và chỉ khi $u = b - w$. Vậy hai cận trùng nhau khi và chỉ khi

$$ u = b - D^{\mathsf T} p , \qquad \lvert p_i \rvert \le \lambda \quad \text{và} \quad p_i (Du)_i = \lambda \lvert (Du)_i \rvert \ \text{với mọi } i . $$ {#eq:frdl-opening-relations}

Ở đây $(Du)_2 = 2 > 0$ buộc $p_2 = \lambda = 1$. Ở những chỗ $(Du)_i = 0$, hệ thức cuối đúng với mọi $p_i$ trong $[-\lambda, \lambda]$.

Có thể hình dung các hệ thức này như sau. Đặt $B_j = b_1 + \dots + b_j$ và $S_j = u_1 + \dots + u_j$. Cộng các tọa độ của $u = b - D^{\mathsf T} p$, ta được $S_j = B_j + p_j$ với $j = 1, 2, 3$, và $S_4 = B_4$. Vậy đường gấp khúc $S$ chạy giữa hai vách $B \pm \lambda$ (@fig:frdl-signal). Độ dốc của $S$ thay đổi tại $j$ khi và chỉ khi $(Du)_j \ne 0$, và khi đó $p_j = \pm \lambda$. Vậy đường này chỉ gãy ở chỗ nó chạm một vách, ở đây là tại $j = 2$.

::: figure fig:frdl-signal {fig=c17-frdl-signal width=0.95}
(a) Dữ liệu $b = (0, 0, 3, 3)$ và điểm cực tiểu $u = (\frac12, \frac12, \frac52, \frac52)$. (b) Các tổng $S_j$ của $u$ nằm giữa các vách $B_j \pm 1$, trong đó $B_j$ là các tổng của $b$. Đường gấp khúc chỉ gãy tại $j = 2$, nơi nó chạm vách trên, và ở đó $p_2 = 1$.
:::

## Một chương trình tìm chứng chỉ

Giá trị $Q$ lõm theo $p$, và gradient của nó là $D(b - D^{\mathsf T} p) = Du$ với $u = b - D^{\mathsf T} p$. Hàm `Denoise` đi một bước tăng theo gradient, rồi cắt mỗi tọa độ về đoạn $[-\lambda, \lambda]$. Gradient có hằng số Lipschitz $\lVert D \rVert^2 \le 4$, nên bước $\frac14$ là an toàn. Chương trình dừng khi khe $P(u) - Q(p)$, một cận trên của $P(u) - \min P$, không vượt quá một dung sai. Vậy việc dừng lại chính là một chứng minh.

```go file=examples/C17/tvdual/tvdual.go region=step
du := Diff(u) // the gradient of the dual value at p
for i := range p {
    p[i] = math.Max(-lambda, math.Min(lambda, p[i]+du[i]/4))
}
```

Từ $p = 0$, chương trình đạt một khe nhỏ hơn $10^{-8}$ sau 28 bước, với $p \approx (\frac12, 1, \frac12)$. Trên 200 tín hiệu ngẫu nhiên, các phép kiểm thử cho thấy giá trị gốc và giá trị đối ngẫu bằng nhau trong phạm vi dung sai.

Bài toán đối ngẫu từ đâu mà có, và có phải lúc nào cũng có một chứng chỉ chính xác? @sec:frdl-perturbation dựng một bài toán đối ngẫu cho mọi bài toán lồi, và @thm:frdl-fenchel-rockafellar trả lời câu hỏi thứ hai.

::: check chk:frdl-opening
(a) Với $u = b$ và $p = 0$, tính $P(u)$, $Q(p)$ và khe. (b) Lấy $\lambda = 1$ và dữ liệu $b = (0, 2)$, nên chỉ có một hiệu. Dùng @eq:frdl-opening-relations để tìm $u$ và $p$.
:::
