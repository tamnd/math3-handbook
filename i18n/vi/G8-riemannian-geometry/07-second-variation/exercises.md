---
title: "Bài tập"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/exercises.md
source_hash: "f0bef89d"
translator: agent
reviewed_by: ""
---

::: exercise exr:svar-length-four {level=1}
Một cung có độ dài $4$ trên $S^2$ được đẩy đi $0.1 \sin\frac{\pi t}{4}$. Tính độ thay đổi của độ dài của nó, sai khác $O(\varepsilon^4)$, và so sánh với độ dài đúng $3.996175$.
:::

::: exercise exr:svar-sphere-radius {level=1}
So sánh cận của @thm:svar-bonnet-myers với đường kính cho mặt cầu bán kính $r$ trong $\mathbb{R}^{n+1}$.
:::

::: exercise exr:svar-index-seven {level=1}
Chỉ số của một đường trắc địa có độ dài $7$ trên $S^4$ là bao nhiêu? Từ độ dài nào trở đi thì chỉ số ít nhất là $10$?
:::

::: exercise exr:svar-which {level=1}
Trong các đa tạp $S^1 \times S^3$, $S^2 \times S^2$ và $T^3$, những đa tạp nào có một mêtric với $\operatorname{Ric} > 0$?
:::

::: exercise exr:svar-surface {level=2}
Cho $\gamma$ là một đường trắc địa có tốc độ đơn vị và có độ dài $L$ trên một mặt. Cho $E$ là một trường đơn vị song song dọc theo nó, $E \perp \gamma'$, và $V = fE$ với $f(0) = f(L) = 0$.

1. Chứng minh rằng biến phân bậc hai của độ dài là $\int_0^L (f'^2 - Kf^2) \, dt$.
2. Xích đạo của ellipsoid tròn xoay có các bán trục $1, 1, c$ có $K = \frac{1}{c^2}$. Đến độ dài nào thì một cung của nó còn ngắn nhất so với các đường cong ở gần? Với $c$ nào thì nửa xích đạo không ngắn nhất?
:::

::: exercise exr:svar-cut-examples {level=2}
Tìm $\operatorname{Cut}(p)$ cho mặt trụ $S^1 \times \mathbb{R}$ và cho $\mathbb{R}P^2$. Trong mỗi trường hợp, $M \setminus \operatorname{Cut}(p)$ là gì?
:::

::: exercise exr:svar-cut-symmetric {level=2}
Cho $M$ đầy đủ và liên thông, và cho $q$ là điểm cắt của $p$ dọc theo $\gamma$. Chứng minh rằng $p$ là điểm cắt của $q$ dọc theo đường trắc địa đi ngược lại.
:::

::: exercise exr:svar-quotients {level=2}
Cho $\Gamma \ne \{1\}$ là một nhóm hữu hạn các phép đẳng cự của $S^n$, $n \ge 2$, trong đó chỉ $1$ có điểm cố định. Chứng minh rằng $\operatorname{diam}(S^n/\Gamma) < \pi$. Vậy $S^n/\Gamma$ không đạt đến cận của @thm:svar-bonnet-myers.
:::

::: exercise exr:svar-two-closed {level=2}
Chứng minh rằng hai đường trắc địa đóng trên một mặt compact và liên thông với $K > 0$ có một điểm chung. Chúng có thể tự cắt, nên @thm:svar-frankel không áp dụng trực tiếp được.
:::

::: exercise exr:svar-ricci-decay {level=3}
Cho $M$ đầy đủ và liên thông, $n \ge 2$, $p \in M$, $c > \frac14$ và $r_0 > 0$. Giả sử $\operatorname{Ric}(v, v) \ge (n - 1) \frac{c}{r^2} |v|^2$ tại mỗi điểm ở khoảng cách $r \ge r_0$ đến $p$. Chứng minh rằng $M$ compact. Dùng hàm $f(t) = \sqrt{t} \sin(\alpha \log\frac{t}{a})$ trên một tia. Dùng @ex:svar-paraboloid, chứng minh rằng $c = \frac14$ không đủ.
:::

::: exercise exr:svar-weinstein {level=3}
Cho $M$ compact, liên thông và được định hướng, có số chiều chẵn, với độ cong thiết diện dương. Cho $\varphi$ là một phép đẳng cự của $M$ bảo toàn định hướng. Chứng minh rằng $\varphi$ có một điểm cố định (Weinstein). Từ đó suy ra phần 1 của @thm:svar-synge.
:::

::: exercise exr:svar-minimal {level=3}
Một siêu mặt là *cực tiểu* nếu vectơ độ cong trung bình của nó bằng $0$. Cho $M$ compact và liên thông với $\operatorname{Ric}(v, v) > 0$ với $v \ne 0$. Chứng minh rằng hai siêu mặt cực tiểu compact, khác rỗng của $M$ có một điểm chung.
:::

::: exercise exr:svar-cpn-index {level=3}
Dùng @ex:jac-cpn để tìm mọi điểm liên hợp dọc theo một đường trắc địa của $\mathbb{C}P^2$ cùng với bội của chúng. Tìm chỉ số của nó tại các độ dài $2$ và $4$, và một công thức cho mọi độ dài.
:::

::: exercise exr:svar-cut-topology {level=3}
Cho $M$ compact và liên thông, $n \ge 2$ và $p \in M$.

1. Chứng minh rằng $\operatorname{Cut}(p)$ liên thông.
2. Chứng minh rằng $\operatorname{Cut}(p)$ là một co rút biến dạng của $M \setminus \{p\}$. Vậy hai không gian này có cùng kiểu đồng luân.
3. Giả sử $\operatorname{Cut}(p)$ là một điểm. Chứng minh rằng $M$ đồng phôi với $S^n$.
:::

::: exercise exr:svar-myers-ricci {level=4 source=myers1941}
Myers đã thay một cận cho $K$ bằng một cận cho $\operatorname{Ric}$. Cho $M$ đầy đủ và liên thông, $n \ge 2$, $k > 0$.

1. Chứng minh rằng $K \ge k$ kéo theo @eq:svar-ric-bound, và điều ngược lại sai.
2. Giả sử $\operatorname{Ric}(\gamma', \gamma') \ge (n - 1)k$ chỉ dọc theo các đường trắc địa $\gamma$ có tốc độ đơn vị từ một điểm $p$. Chứng minh rằng $M$ compact, với $\operatorname{diam} M \le 2\pi/\sqrt{k}$.
3. Giả sử $\int_0^\infty \operatorname{Ric}(\gamma', \gamma') \, dt = \infty$ với mỗi đường trắc địa $\gamma$ có tốc độ đơn vị từ một điểm $p$. Chứng minh rằng $M$ compact. Dùng vết của @eq:jac-radial.
:::

::: exercise exr:svar-negative-closed {level=4 source=synge1936}
Với một đường trắc địa đóng có chu kỳ $L$, dùng $I$ trên các trường pháp tuyến $V$ với $V(L) = V(0)$, và định nghĩa chỉ số bằng các trường này. Cho $M$ là một mặt compact và liên thông.

1. Cho $K < 0$. Chứng minh rằng mỗi lớp đồng luân tự do không tầm thường của các vòng kín chứa đúng một đường trắc địa đóng, sai khác một phép dời của tham số. Với hai đường trắc địa đóng trong cùng một lớp, hãy nâng chúng lên phủ phổ dụng và nối $\tilde\gamma_0(u)$ với $\tilde\gamma_1(u)$ bằng một đường trắc địa. Sau đó nghiên cứu năng lượng của đường này như một hàm của $u$.
2. Cho $K < 0$. Chứng minh rằng mỗi đường trắc địa đóng có chỉ số $0$.
3. Cho $K > 0$, và cho $M$ được định hướng. Chứng minh rằng không đường trắc địa đóng nào có chỉ số $0$.
:::

::: exercise exr:svar-ellipsoid-index {level=2 compute=true}
Lấy ellipsoid và điểm của @sec:svar-computing và mười hướng $\frac{2\pi i}{10}$. Với mỗi hướng, dùng phép chia đôi để tìm độ dài mà tại đó ma trận của $I$ với $200$ đoạn có giá trị riêng âm đầu tiên. So sánh nó với khoảng cách đến điểm liên hợp đầu tiên.
:::

::: exercise exr:svar-lean {level=2 lean=true}
Chứng minh trong Lean rằng biểu thức cuối cùng trong @eq:svar-myers-sum âm với $L > \pi/\sqrt{k}$. Bỏ qua nhân tử $n - 1$.

```lean
example (L k : ℝ) (hk : 0 < k) (hL : Real.pi / Real.sqrt k < L) :
    L * (Real.pi ^ 2 / L ^ 2 - k) / 2 < 0 := by
  sorry
```
:::
