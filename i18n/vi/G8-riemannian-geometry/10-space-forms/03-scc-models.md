---
title: "Các mô hình"
source: content/G8-riemannian-geometry/10-space-forms/03-scc-models.md
source_hash: "01c29434"
translator: agent
reviewed_by: ""
---

## Phép đẳng cự và không gian con

Theo @prop:rmet-models-symmetric, nhóm $O(n+1)$, nhóm các phép đẳng cự $x \mapsto Ax + b$ với $A \in O(n)$, và nhóm $O^+(n, 1)$ tác động lên $S^n$, $\mathbb{R}^n$ và $\mathbb{H}^n$. Chúng biến mỗi cơ sở trực chuẩn tại một điểm thành mỗi cơ sở trực chuẩn khác. Theo @thm:rgeo-isometry-rigidity, đây là mọi phép đẳng cự. Ở đây $O^+(n, 1)$ là nhóm các ánh xạ tuyến tính của $\mathbb{R}^{n,1}$ bảo toàn tích Lorentz và tầng $\mathbb{H}^n$. Ta viết $M$ cho không gian mô hình có độ cong $1$, $0$ hoặc $-1$, nằm trong $\mathbb{R}^{n+1}$, $\mathbb{R}^n$ hoặc $\mathbb{R}^{n,1}$.

::: proposition prop:scc-subspaces (Các không gian con hoàn toàn trắc địa)
Cho $1 \le m \le n$. Các đa tạp con hoàn toàn trắc địa, đầy đủ, liên thông, có số chiều $m$ của $M$ là

- các mặt cầu $S^n \cap U$, với $U \subseteq \mathbb{R}^{n+1}$ là không gian con tuyến tính có số chiều $m + 1$;
- các không gian con afin của $\mathbb{R}^n$ có số chiều $m$;
- các tập khác rỗng $\mathbb{H}^n \cap U$, với $U \subseteq \mathbb{R}^{n,1}$ là không gian con tuyến tính có số chiều $m + 1$.

Mỗi tập đẳng cự với mô hình có số chiều $m$. Với $p \in M$ và một không gian con $T \subseteq T_pM$ có số chiều $m$, có đúng một tập trong số đó đi qua $p$ với không gian tiếp xúc $T$.
:::

::: proof
Cho $N = M \cap U$ là một tập của danh sách và $p \in N$. Với $\mathbb{H}^n$, không gian con $U$ chứa vectơ kiểu thời gian $p$, nên tích là xác định dương trên $U^\perp$, và $\mathbb{R}^{n,1} = U \oplus U^\perp$. Vậy có một ánh xạ tuyến tính $s$ (một ánh xạ afin với $\mathbb{R}^n$) bằng $1$ trên $U$ và bằng $-1$ trên các hướng trực giao. Nó là một phép đẳng cự của $M$, vì nó bảo toàn tích và cố định $p$. Các điểm bất động của nó là các điểm của $N$. Một cơ sở trực chuẩn của $U$ cho một phép đẳng cự từ $N$ đến mô hình có số chiều $m \ge 1$, nên $N$ liên thông. Theo @prop:rgeo-fixed-set, tập $N$ hoàn toàn trắc địa và đóng, và theo @prop:hori-submanifold, nó đầy đủ.

Bây giờ cho $N$ là một đa tạp con bất kỳ, hoàn toàn trắc địa, đầy đủ, liên thông và có số chiều $m$, cho $p \in N$ và $T = T_pN$. Các đường trắc địa của nó là các đường trắc địa của $M$, nên $\exp_p$ của $N$ là thu hẹp của $\exp_p$ lên $T$. Theo @thm:hori-hopf-rinow, $N = \exp_p(T)$. Vậy $N$ được xác định bởi $p$ và $T$. Tập của danh sách với $U = \mathbb{R}p \oplus T$, hoặc $U = p + T$ với $\mathbb{R}^n$, có cùng $p$ và $T$. Vậy nó là $N$.
:::

Số chiều $0$ cho các điểm. Với $m = 1$, ta được các đường tròn lớn, các đường thẳng và các đường thẳng hyperbolic, như trong @prop:rgeo-model-geodesics. Với $m = n - 1$, ta gọi các không gian con là các *siêu phẳng*.

## Tam giác

Gọi $\mathrm{cs}_k$ là đạo hàm của $\mathrm{sn}_k$ (@eq:rmet-sn), tức là $\cos \sqrt{k}\,r$, $1$ và $\cosh \sqrt{-k}\,r$. Khi đó $\mathrm{cs}_k^2 + k\,\mathrm{sn}_k^2 = 1$ và $\mathrm{cs}_k(r) = 1 - 2k\,\mathrm{sn}_k(\frac{r}{2})^2$. Một tam giác trong $M_k^2$ có ba đỉnh không cùng nằm trên một đường trắc địa, và các cạnh của nó là các đường trắc địa ngắn nhất. Vậy khi $k > 0$, mỗi cạnh nhỏ hơn $\pi/\sqrt{k}$. Cạnh $a$ đối diện với góc $\alpha$, và cứ như vậy.

::: proposition prop:scc-cosine (Hai định lý côsin)
Với mỗi tam giác trong $M_k^2$ và mỗi $k \in \mathbb{R}$,
$$ \mathrm{sn}_k\big(\tfrac{c}{2}\big)^2 = \mathrm{sn}_k\big(\tfrac{a - b}{2}\big)^2 + \mathrm{sn}_k(a)\,\mathrm{sn}_k(b) \sin^2 \tfrac{\gamma}{2} , $$ {#eq:scc-side-law}
$$ \cos \gamma = -\cos\alpha \cos\beta + \sin\alpha \sin\beta \ \mathrm{cs}_k(c) . $$ {#eq:scc-angle-law}
Với $k \ne 0$, định lý thứ nhất tương đương với $\mathrm{cs}_k(c) = \mathrm{cs}_k(a)\,\mathrm{cs}_k(b) + k\,\mathrm{sn}_k(a)\,\mathrm{sn}_k(b)\cos\gamma$.
:::

::: proof
Sự tương đương suy ra từ $\mathrm{cs}_k(a - b) = \mathrm{cs}_k(a)\,\mathrm{cs}_k(b) + k\,\mathrm{sn}_k(a)\,\mathrm{sn}_k(b)$, $\mathrm{cs}_k(r) = 1 - 2k\,\mathrm{sn}_k(\frac{r}{2})^2$ và $\cos\gamma = 1 - 2\sin^2\frac{\gamma}{2}$.

*Định lý thứ nhất.* Với $k = 0$, nó là $c^2 = (a - b)^2 + 4ab\sin^2\frac{\gamma}{2} = a^2 + b^2 - 2ab\cos\gamma$, chia cho $4$. Với $k = 1$, gọi $p$ là đỉnh có góc $\gamma$, và gọi $u$, $v$ là các hướng của hai cạnh tại đó. Theo @eq:rgeo-models, hai đỉnh kia là $\cos a\,p + \sin a\,u$ và $\cos b\,p + \sin b\,v$. Tích của chúng là $\cos c = \cos a\cos b + \sin a\sin b\cos\gamma$. Với $k = -1$, mặt hyperboloid cho định lý theo cùng cách đó (@exr:scc-hyperboloid). Với các $k$ khác, ta nhân mêtric với $1/|k|$. Các độ dài được chia cho $\sqrt{|k|}$, các góc không đổi, và mỗi số hạng của @eq:scc-side-law được chia cho $|k|$.

*Định lý thứ hai.* Với $k = 0$, nó nói rằng $\cos\gamma = -\cos(\alpha + \beta)$, và điều này đúng vì $\alpha + \beta + \gamma = \pi$. Cho $k \ne 0$, và viết $A$, $B$, $C$ cho $\mathrm{cs}_k$ của $a$, $b$, $c$ và $s_a$, $s_b$, $s_c$ cho $\mathrm{sn}_k$. Theo định lý thứ nhất,
$$ \cos\alpha = \frac{A - BC}{k\,s_b s_c} , \qquad \cos\beta = \frac{B - AC}{k\,s_a s_c} , \qquad \cos\gamma = \frac{C - AB}{k\,s_a s_b} . $$
Vì $k\,s_a^2 = 1 - A^2$, ta được $k^2 s_a^2 s_b^2 \sin^2\gamma = (1 - A^2)(1 - B^2) - (C - AB)^2 = \Delta$ với $\Delta = 1 - A^2 - B^2 - C^2 + 2ABC$, và biểu thức này đối xứng theo ba chữ. Sin của các góc của một tam giác là dương, nên $\sin\alpha\sin\beta = \Delta / (k^2 s_a s_b s_c^2)$. Khai triển hai vế cho thấy $\Delta C - (A - BC)(B - AC) = (1 - C^2)(C - AB)$. Vậy
$$ \sin\alpha\sin\beta\,C - \cos\alpha\cos\beta = \frac{(1 - C^2)(C - AB)}{k^2 s_a s_b s_c^2} = \frac{C - AB}{k\,s_a s_b} = \cos\gamma . $$
:::

Trong một chương trình, định lý thứ nhất viết với $a - b$ cũng giữ được các chữ số có nghĩa với các tam giác nhỏ, như trong @eq:chad-half. Trong mặt phẳng, định lý thứ hai chỉ nói rằng các góc có tổng $\pi$. Định lý thứ nhất cũng là @eq:rtop-half. Chứng minh ở trên làm cho chương này độc lập với Chương 9. Với $k \ne 0$, ba góc xác định các cạnh, nên không có các tam giác đồng dạng.

Theo @thm:lgb-angle-sum, các góc của một tam giác có tổng $\pi + k \cdot \text{diện tích}$ (@fig:scc-models).

::: figure fig:scc-models {fig=g8-scc-models width=1.0}
Ba tam giác đều có diện tích $1$, trong $S^2$, $\mathbb{R}^2$ và $\mathbb{H}^2$. Mỗi tam giác được vẽ trong phép chiếu từ tâm của nó, trong đó các góc tại tâm và các khoảng cách đến tâm là đúng. Các góc là $79.1°$, $60°$ và $40.9°$. Tổng các góc trừ đi $\pi$ là $1$, $0$ và $-1$: nó bằng $k$ lần diện tích.
:::

::: example ex:scc-regular (Đa giác đều)
Cho một đa giác đều có $N$ cạnh trong $M_k^2$, $k \ne 0$, có góc $\theta$, bán kính ngoại tiếp $R$, bán kính nội tiếp $r$ và cạnh $s$. Tâm, một đỉnh và trung điểm của một cạnh tạo thành một tam giác có các góc $\frac{\pi}{N}$, $\frac{\theta}{2}$ và $\frac{\pi}{2}$. Dùng ba lần @eq:scc-angle-law:
$$ \mathrm{cs}_k(R) = \cot\frac{\pi}{N}\cot\frac{\theta}{2} , \qquad \mathrm{cs}_k(r) = \frac{\cos\frac{\theta}{2}}{\sin\frac{\pi}{N}} , \qquad \mathrm{cs}_k\big(\tfrac{s}{2}\big) = \frac{\cos\frac{\pi}{N}}{\sin\frac{\theta}{2}} . $$ {#eq:scc-regular}
Cho $k = -1$ và $0 < \theta < \pi - \frac{2\pi}{N}$. Khi đó $\cot\frac{\pi}{N}\cot\frac{\theta}{2} > 1$, nên có một $R$ với giá trị này của $\cosh R$. Lấy $N$ điểm cách một điểm cho trước một khoảng $R$, theo các hướng cách đều nhau. Chúng tạo thành một đa giác đều, và cũng theo công thức đó, góc của nó là $\theta$. Với $N = 8$ và $\theta = \frac{\pi}{4}$, ta được $\cosh R = (1 + \sqrt{2})^2$, nên $R = 2.44845$. Hơn nữa $\cosh r = \cosh\frac{s}{2} = 1 + \sqrt{2}$, nên $s = 2r = 3.05714$. Theo @thm:lgb-angle-sum, diện tích là $6\pi - 8 \cdot \frac{\pi}{4} = 4\pi$.
:::

::: check chk:scc-models
1. Có bao nhiêu siêu phẳng của $\mathbb{H}^3$ chứa một đường thẳng hyperbolic cho trước?
2. Đặt $\gamma = \frac{\pi}{2}$ trong định lý thứ nhất với $k = 1$. Bạn được công thức nào?
3. Một tam giác đều trong $\mathbb{H}^2$ có các góc $\frac{\pi}{4}$. Tìm $\cosh$ của cạnh của nó.
:::
