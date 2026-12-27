---
title: "Bài tập"
source: content/C8-classical-mechanics/01-newton-two-body/exercises.md
source_hash: "65345466"
translator: agent
reviewed_by: ""
---

::: exercise exr:nwtn-center-of-mass {level=1}
Ba điểm có khối lượng $1$, $2$ và $3$ xuất phát tại $(0, 0, 0)$, $(3, 0, 0)$ và $(0, 2, 0)$ với các vận tốc $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$. Chúng lập thành một hệ kín, với các lực đi theo từng cặp ngược chiều. Hãy tìm khối tâm của chúng tại mỗi thời điểm $t$.
:::

::: exercise exr:nwtn-escape-speed {level=1}
Cho $m = k = 1$. Hãy tìm tốc độ thoát tại $r = 4$. Một điểm xuất phát tại $r = 4$ với tốc độ $1$ theo một hướng không nằm trên đường thẳng qua tâm. Hãy tìm tốc độ của nó ở xa tâm.
:::

::: exercise exr:nwtn-circular-energy {level=1}
Hãy chỉ ra rằng một quỹ đạo tròn bán kính $r_0$ trong bài toán Kepler có $E = U/2 = -k/(2r_0)$, và động năng của nó là $-E$.
:::

::: exercise exr:nwtn-equal-masses {level=1}
Hai điểm khối lượng $m$ hút nhau với $U = -Gm^2/r$. Chúng chạy trên cùng một đường tròn bán kính $R$ quanh khối tâm của chúng. Hãy chỉ ra rằng chu kỳ là $4\pi\sqrt{R^3/(Gm)}$.
:::

::: exercise exr:nwtn-central-planar {level=2}
Hãy chứng minh phần 3 của @prop:nwtn-central-planar: nếu $\mathbf{M} = \mathbf{0}$, chuyển động nằm trên một đường thẳng qua $\mathbf{0}$.
:::

::: exercise exr:nwtn-third-law {level=2}
Hãy chứng minh $T = 2\pi\sqrt{ma^3/k}$ trong @prop:nwtn-third-law từ @cor:nwtn-areal và diện tích $\pi ab$ của đường elip.
:::

::: exercise exr:nwtn-hyperbola {level=2}
Trong @fig:nwtn-conics, điểm xuất phát với $v = 1.6$ cho một đường hypebol. Hãy tìm $E$, $e$, tốc độ $v_\infty$ ở xa tâm và tham số va chạm $M/v_\infty$. Hãy chỉ ra rằng vận tốc quay đi một góc $\chi$ với $\sin(\chi/2) = 1/e$, và tính $\chi$.
:::

::: exercise exr:nwtn-virial {level=2}
Với một quỹ đạo Kepler bị chặn có $M > 0$, gọi $\langle f \rangle$ là trung bình của $f$ trên một chu kỳ. Hãy lấy đạo hàm $m\,\mathbf{x} \cdot \mathbf{x}'$ để chỉ ra $2\langle \frac12 m\lvert\mathbf{x}'\rvert^2 \rangle = -\langle U \rangle$. Hãy tìm cả hai trung bình cho quỹ đạo xuyên suốt.
:::

::: exercise exr:nwtn-galilean-dimension {level=2}
Ta viết $g(s, \mathbf{u}, \mathbf{b}, R)$ cho ánh xạ @eq:nwtn-galilean. Hãy tìm các tham số của $g(s, \mathbf{u}, \mathbf{b}, R) \circ g(s', \mathbf{u}', \mathbf{b}', R')$ và của $g(s, \mathbf{u}, \mathbf{b}, R)^{-1}$. Với (G4, @prop:sie-orthogonal-group), hãy chỉ ra rằng nhóm Galileo là một đa tạp có số chiều 10 mà trên đó phép nhân và phép nghịch đảo là trơn.
:::

::: exercise exr:nwtn-quartic {level=2}
Một khối lượng đơn vị chuyển động trong $U(x) = x^4/4$ với $E = 1/4$. Hãy chỉ ra rằng chu kỳ của nó là $4K(1/\sqrt2)$, chu kỳ của con lắc có biên độ $\pi/2$ trong @prop:nwtn-pendulum-period. Hãy đổi biến $x = \cos\varphi$.
:::

::: exercise exr:nwtn-runge-lenz {level=3}
Hãy chứng minh phần 1 của @thm:nwtn-runge-lenz. Dùng quy tắc $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = \mathbf{b}(\mathbf{a} \cdot \mathbf{c}) - \mathbf{c}(\mathbf{a} \cdot \mathbf{b})$ của (A1, @exr:double-cross).
:::

::: exercise exr:nwtn-pendulum-elliptic {level=3}
Cho $T(A) = 4K(\sin(A/2))$ như trong @prop:nwtn-pendulum-period. Hãy chỉ ra rằng $T$ tăng trên $(0, \pi)$, rằng $T(A) > 2\pi$, rằng $T(A) \to \infty$ khi $A \to \pi$, và rằng $T(A) = 2\pi(1 + A^2/16) + O(A^4)$.
:::

::: exercise exr:nwtn-rosette {level=3}
Cho $U = -k/r + c/r^2$ với $k > 0$, và $M^2 + 2mc > 0$. Hãy chỉ ra rằng $u = 1/r$ là nghiệm của $\ddot u + \gamma^2 u = mk/M^2$ với $\gamma^2 = 1 + 2mc/M^2$. Hãy chỉ ra rằng trên một quỹ đạo bị chặn không phải là đường tròn, điểm gần nhất quay đi $2\pi/\gamma - 2\pi$ trong mỗi vòng. Với trường của @fig:nwtn-rosette, hãy tìm $\gamma^2$, $r_{\max}$ và góc này.
:::

::: exercise exr:nwtn-kepler-contraction {level=3}
Cho $0 \le e < 1$ và $\varphi(u) = \ell + e\sin u$. Hãy chỉ ra rằng $\lvert \varphi(u) - \varphi(v) \rvert \le e\lvert u - v \rvert$, và rằng $u_{j+1} = \varphi(u_j)$ hội tụ đến nghiệm $u^*$ của phương trình Kepler từ mỗi $u_0$. Với $u_0 = \ell$, hãy chỉ ra $\lvert u_j - u^* \rvert \le e^{j+1}$. Cận này cần bao nhiêu bước để đạt $10^{-12}$ khi $e = 0.44$?
:::

::: exercise exr:nwtn-bertrand {level=4 source=bertrand1873}
Hãy chứng minh @thm:nwtn-bertrand theo các gợi ý của [@arnold1989, §8]. Cho $m = 1$ và $W(x) = x^2/2 + U(M/x)$.

1. Hãy chỉ ra rằng góc từ một điểm gần nhất đến điểm gần nhất tiếp theo là $\Phi = 2\int_{x_1}^{x_2} dx/\sqrt{2(E - W(x))}$, trong đó $W(x_1) = W(x_2) = E$.
2. Hãy chỉ ra rằng với các quỹ đạo gần đường tròn bán kính $r$, nó tiến đến $\Phi_c = 2\pi\sqrt{U'/(3U' + rU'')}$.
3. Khi mọi quỹ đạo bị chặn với $M > 0$ đều đóng, hãy coi là cho trước rằng không phải tất cả đều là đường tròn và $\Phi$ là như nhau cho mọi quỹ đạo. Hãy chỉ ra rằng $U = ar^\alpha$ với $\alpha > -2$, $\alpha \ne 0$, hoặc $U = b\log r$, và $\Phi_c = 2\pi/\sqrt{\alpha + 2}$.
4. Hãy chỉ ra rằng $\Phi \to \pi$ khi $E \to \infty$ với $\alpha > 0$, và $\Phi \to 2\pi/(2 + \alpha)$ khi $E \to 0$ với $\alpha < 0$. Hãy kết luận.
:::

::: exercise exr:nwtn-newton-areas {level=4 source=newton1687}
Newton chứng minh định luật diện tích bằng một đường gấp khúc [@newton1687, Book I, Prop. 1]. Một vật chuyển động đều trong thời gian $h$, nhận một cú đẩy về phía tâm $\mathbf{0}$, lại chuyển động đều, và cứ thế: $\mathbf{x}_{j+1} = \mathbf{x}_j + h\mathbf{v}_j$ và $\mathbf{v}_j = \mathbf{v}_{j-1} + c_j\mathbf{x}_j$ với các số $c_j$.

1. Hãy chỉ ra rằng $\mathbf{x}_j \times \mathbf{v}_j$ là như nhau với mọi $j$, nên các tam giác $\mathbf{0}\mathbf{x}_j\mathbf{x}_{j+1}$ có diện tích bằng nhau.
2. Hãy trình bày dạng lập luận của Newton với các đường thẳng song song và các tam giác có đáy và chiều cao bằng nhau.
3. Hãy chứng minh điều ngược lại trong trường hợp trơn, Quyển I, Mệnh đề 2: nếu $\mathbf{M}$ không đổi và $\mathbf{x} \ne \mathbf{0}$, thì lực song song với $\mathbf{x}$.
:::

::: exercise exr:nwtn-compute {level=2 compute=true}
Bằng `OrbitElements` và `Step` của gói `kepler`, hãy tích phân quỹ đạo xuyên suốt trong mười chu kỳ với $h = T/1000$ và $h = T/4000$. Hãy kiểm tra $T = 14.993321$, và tìm thay đổi lớn nhất của $\mathbf{A}$ và của $E$ cùng khoảng cách đến điểm xuất phát sau mười chu kỳ. Chúng thay đổi theo $h$ thế nào?
:::

::: exercise exr:nwtn-lean-torque {level=2 lean=true}
Trong Mathlib, `crossProduct x y` là tích có hướng của `x y : Fin 3 → ℝ`, song tuyến tính theo `x` và `y`, và `cross_self` nói rằng `crossProduct x x = 0`. Hãy chứng minh bước $\mathbf{x} \times (c\mathbf{x}) = \mathbf{0}$ của @prop:nwtn-central-planar.

```lean
example (x : Fin 3 → ℝ) (c : ℝ) : crossProduct x (c • x) = 0 := by
  sorry
```
:::

::: lean exr:nwtn-lean-torque
:::
