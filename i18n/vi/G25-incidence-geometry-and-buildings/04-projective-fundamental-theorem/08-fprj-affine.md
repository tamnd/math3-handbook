---
title: "Định lý cơ bản afin"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/08-fprj-affine.md
source_hash: "f9853112"
translator: agent
reviewed_by: ""
---

Cho $V$ là một không gian vectơ trên $D$. Xem như một [[affine-space|không gian afin]], các điểm của nó là các vectơ, và các đường thẳng của nó là các tập $x + yD$ với $y \ne 0$. Một đường thẳng có $|D|$ điểm. Nếu $|D| = 2$, thì mỗi cặp điểm là một đường thẳng, nên mỗi song ánh của $V$ biến các đường thẳng lên các đường thẳng. Với $|D| \ge 3$, các song ánh như vậy lại được mô tả bằng đại số.

::: theorem thm:fprj-affine (Định lý cơ bản afin) {lean="none: Mathlib has affine maps and AffineSubspace, but not this converse; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $V$ là một không gian vectơ trên $D$ và $V'$ là một không gian vectơ trên $D'$, với $\dim V \ge 2$ và $|D| \ge 3$. Các số chiều có thể vô hạn. Cho $\varphi \colon V \to V'$ là một song ánh biến mỗi đường thẳng lên một đường thẳng. Khi đó $|D'| = |D|$, và có một đẳng cấu $\sigma \colon D \to D'$, một ánh xạ $\sigma$-nửa tuyến tính song ánh $f \colon V \to V'$ và một vectơ $b \in V'$ với $\varphi(x) = f(x) + b$ với mọi $x$.
:::

Chứng minh mở rộng $\varphi$ lên $\mathbf{P}(V \oplus D)$, với một điểm ở vô cực cho mỗi lớp các đường thẳng song song, và dùng @thm:fprj-fundamental ở đó.

::: proof
*Các đường thẳng theo chiều ngược lại.* Một đường thẳng $L'$ của $V'$ qua $\varphi(p) \ne \varphi(q)$ là ảnh của đường thẳng qua $p$ và $q$. Vậy $\varphi^{-1}$ cũng biến các đường thẳng lên các đường thẳng, và $|D| = |D'|$, vì $\varphi$ biến một đường thẳng song ánh lên một đường thẳng.

*Tập phẳng.* Ta gọi một tập khác rỗng $S \subseteq V$ là một tập phẳng nếu nó chứa đường thẳng qua hai điểm khác nhau bất kỳ của nó. Ta chỉ ra $S = s + U$ với một điểm $s$ và một không gian con $U$. Tịnh tiến $S$ sao cho $0 \in S$. Nếu $x \in S$ và $x \ne 0$, thì đường thẳng $xD$ qua $0$ và $x$ nằm trong $S$. Cho $x, y \in S$ độc lập. Chọn $t \in D$ với $t \ne 0, 1$; việc này cần $|D| \ge 3$. Khi đó $x(1 - t)^{-1}$ và $yt^{-1}$ là hai điểm khác nhau của $S$, và đường thẳng qua chúng chứa $x(1 - t)^{-1}(1 - t) + yt^{-1}t = x + y$. Nếu $x, y$ phụ thuộc và $x \ne 0$, thì $x + y \in xD \subseteq S$. Vậy $S$ là một không gian con.

*Mặt phẳng và đường song song.* Theo bước thứ nhất, $\varphi$ và $\varphi^{-1}$ biến các tập phẳng thành các tập phẳng, nên $\varphi$ biến tập phẳng nhỏ nhất chứa một tập $X$ thành tập phẳng nhỏ nhất chứa $\varphi(X)$. Với một đường thẳng $L$ và một điểm $p \notin L$, tập phẳng này là một mặt phẳng $s + U$ với $\dim U = 2$. Vậy $\varphi$ biến các mặt phẳng lên các mặt phẳng. Hai đường thẳng $x + yD$ và $x' + y'D$ là song song nếu $y'D = yD$. Hai đường thẳng khác nhau là song song khi và chỉ khi chúng nằm trong một mặt phẳng $s + U$ và không cắt nhau. Hai đường thẳng song song khác nhau $x + yD$ và $x' + yD$ nằm trong mặt phẳng $x + yD + (x' - x)D$ và không cắt nhau. Ngược lại, nếu $y, y' \in U$ độc lập, thì chúng sinh ra $U$, và $x' - x = y\alpha - y'\beta$ cho một điểm chung $x + y\alpha = x' + y'\beta$. Vậy $\varphi$ biến các đường thẳng song song thành các đường thẳng song song.

*Bổ sung xạ ảnh.* Ta có thể thay $\varphi$ bởi $x \mapsto \varphi(x) - \varphi(0)$, nên $\varphi(0) = 0$. Khi đó $\varphi$ biến mỗi đường thẳng $yD$ qua $0$ lên đường thẳng $\varphi(y)D'$. Không gian $\mathbf{P}(V \oplus D)$ có các điểm $[(x, 1)]$ với $x \in V$ và các điểm $[(y, 0)]$ với $y \ne 0$. Đặt $\Phi[(x, 1)] = [(\varphi(x), 1)]$ và $\Phi[(y, 0)] = [(\varphi(y), 0)]$. Đây là một song ánh được xác định tốt lên $\mathbf{P}(V' \oplus D')$, vì $\varphi(y\alpha) \in \varphi(y)D'$. Nếu một đường thẳng của $\mathbf{P}(V \oplus D)$ có một điểm $[(x, 1)]$, thì nó là tập các điểm $[(x + ys, 1)]$ với $s \in D$, cùng với $[(y, 0)]$. Ảnh của nó gồm đường thẳng $\varphi(x + yD)$ và điểm $[(\varphi(y), 0)]$. Đường thẳng $\varphi(yD)$ song song với $\varphi(x + yD)$, nên ảnh lại là một đường thẳng. Nếu không, đường thẳng đó là tập mọi $[(u, 0)]$ với $u \in U \setminus 0$ cho một không gian con $U$ có số chiều $2$. Khi đó $\varphi(U)$ là một mặt phẳng qua $0$, nên là một không gian con có số chiều $2$, và ảnh lại là một đường thẳng.

*Kết thúc.* Bây giờ $\dim(V \oplus D) \ge 3$. Theo @thm:fprj-fundamental, $\Phi = \mathbf{P}(F)$ với một ánh xạ $\sigma$-nửa tuyến tính song ánh $F$. Vì $\Phi[(0, 1)] = [(0, 1)]$, ta có $F(0, 1) = (0, c)$ với $c \ne 0$. Theo @ex:fprj-scalar, ta có thể thay $F$ bởi $v \mapsto F(v)c^{-1}$, nên $F(0, 1) = (0, 1)$. Các điểm $[(y, 0)]$ được biến thành các điểm cùng loại, nên $F(y, 0) = (f(y), 0)$ với một ánh xạ nửa tuyến tính song ánh $f \colon V \to V'$. Khi đó $F(x, 1) = (f(x), 1)$, và $[(\varphi(x), 1)] = [(f(x), 1)]$ cho $\varphi(x) = f(x)$.
:::

Trên $\mathbb{R}$, tự đẳng cấu duy nhất là ánh xạ đồng nhất, nên điều này cho @thm:afg-fundamental: một song ánh của $\mathbb{R}^n$, $n \ge 2$, biến các đường thẳng lên các đường thẳng là một ánh xạ afin. Chương trình đếm các song ánh biến các đường thẳng lên các đường thẳng. Với $\mathbb{F}_3^2$, chương trình tìm được $432 = 9 \cdot 48$, và với $\mathbb{F}_4^2$, chương trình tìm được $5760 = 16 \cdot 180 \cdot 2$, trong đó $180 = |\mathrm{GL}_2(\mathbb{F}_4)|$ và thừa số $2$ đến từ tự đẳng cấu Frobenius.

::: check chk:fprj-affine
1. Hãy liệt kê các điểm của đường thẳng của $\mathbb{F}_3^2$ qua $(0, 0)$ và $(1, 2)$.
2. Trong chứng minh, tính chất nào của $\varphi$ cho phép điểm $[(y, 0)]$ được biến thành một điểm ở vô cực của đường thẳng ảnh?
3. Cho $\varphi$ là một song ánh của $\mathbb{R}^2$ biến các đường thẳng lên các đường thẳng và cố định $0$, $e_1$ và $e_2$. $\varphi$ là gì?
:::
