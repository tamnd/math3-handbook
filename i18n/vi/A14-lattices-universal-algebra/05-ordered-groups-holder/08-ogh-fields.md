---
title: "Trường sắp thứ tự"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/08-ogh-fields.md
source_hash: "43546d73"
translator: agent
reviewed_by: ""
---

Một [[ordered-field|trường sắp thứ tự]] $K$ là một nhóm sắp thứ tự với phép cộng (@def:reals-ordered-field). Ta gọi $K$ là trường Archimedes khi nhóm này là nhóm Archimedes: với mọi $a > 0$ và $b$ trong $K$, có một $n \ge 1$ thỏa mãn $na > b$. Khi đó định lý Hölder đặt $K$ vào trong $\mathbb{R}$.

::: proposition prop:ogh-archimedean-field (Các trường Archimedes) {lean="none: Mathlib has Real.nonemptyOrderRingHom for the existence and OrderRingHom.subsingleton for the uniqueness at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Cho $K$ là một trường sắp thứ tự Archimedes. Chỉ có đúng một đồng cấu vành $\varphi \colon K \to \mathbb{R}$ bảo toàn thứ tự. Nó là đơn ánh.
:::

::: proof
*Sự tồn tại.* Cho $\varphi = \varphi_1$ là ánh xạ của @thm:ogh-holder cho nhóm $(K, +)$ với $e = 1$. Nó là cộng tính và là đơn ánh, nó bảo toàn thứ tự, và $\varphi(1) = 1$. Cố định $a > 0$. Ánh xạ $b \mapsto \varphi(ab)$ là cộng tính và là đơn ánh. Nó bảo toàn thứ tự, vì $b \le b'$ cho $ab \le ab'$ với $a > 0$. Theo @prop:ogh-holder-unique có một $c > 0$ thỏa mãn $\varphi(ab) = c \varphi(b)$ với mọi $b$. Đặt $b = 1$: $c = \varphi(a)$. Vậy $\varphi(ab) = \varphi(a) \varphi(b)$ với $a > 0$. Với $a = 0$, cả hai vế đều bằng $0$. Với $a < 0$, ta được $\varphi(ab) = -\varphi((-a) b) = -\varphi(-a) \varphi(b) = \varphi(a) \varphi(b)$.

*Tính duy nhất.* Cho $\psi \colon K \to \mathbb{R}$ là một đồng cấu vành bảo toàn thứ tự. Hạt nhân của nó là một iđêan của trường $K$ không chứa $1$, nên nó bằng $\{0\}$ và $\psi$ là đơn ánh. Theo @prop:ogh-holder-unique, $\psi = c \varphi$ với ít nhất một $c > 0$, và $c = \psi(1)/\varphi(1) = 1$.
:::

Với một trường sắp thứ tự đầy đủ $K$, tính duy nhất cũng suy ra từ @prop:reals-unique-field.

::: example ex:ogh-rational-functions (Trường ℝ(x))
Cho $\mathbb{R}(x)$ là trường các thương của [[polynomial-ring|vành đa thức]] $\mathbb{R}[x]$. Viết mỗi phần tử dưới dạng $f = p/q$ với $q$ chuẩn hóa. Đặt $f > 0$ khi $p \ne 0$ và hệ số cao nhất $\mathrm{LC}(p)$ là dương. Điều này không phụ thuộc vào cách chọn: $p/q = p'/q'$ với $q, q'$ chuẩn hóa cho $pq' = p'q$, nên $\mathrm{LC}(p) = \mathrm{LC}(p')$.

Cho $P$ là tập các $f > 0$, cùng với $0$. Cho $f = p/q$ và $g = r/s$ nằm trong $P$ và khác không. Khi đó $fg = pr/qs$ với $\mathrm{LC}(pr) = \mathrm{LC}(p) \mathrm{LC}(r) > 0$. Ngoài ra $f + g = (ps + rq)/qs$. Tùy theo quan hệ giữa các bậc, hệ số cao nhất của $ps + rq$ là hệ số cao nhất của $ps$, của $rq$, hoặc tổng của chúng. Trong mỗi trường hợp, nó là dương. Với $f \ne 0$, chỉ có đúng một trong hai phần tử $f$ và $-f$ nằm trong $P$. Vậy việc đặt $f \le g$ khi $g - f \in P$ làm cho $\mathbb{R}(x)$ thành một trường sắp thứ tự.

Với mỗi số thực $r$, $x - r$ có hệ số cao nhất $1$, nên $x > r$. Nói riêng, $x > n \cdot 1$ với mỗi $n \ge 1$. Vậy $\mathbb{R}(x)$ không phải là trường Archimedes. Nó không có đồng cấu vành $\psi$ nào vào $\mathbb{R}$ bảo toàn thứ tự, vì khi đó $\psi(x) \ge \psi(n \cdot 1) = n$ sẽ đúng với mỗi $n$.
:::

::: check chk:ogh-fields

1. $(x^2 - 3x)/(x + 1)$ có dương trong $\mathbb{R}(x)$ không? Hãy so sánh $x^2$ với $100x$.
2. Trường $\mathbb{Q}(\sqrt{2})$ có một thứ tự thứ hai, kéo lùi từ thứ tự của $\mathbb{R}$ qua $a + b\sqrt{2} \mapsto a - b\sqrt{2}$. @prop:ogh-archimedean-field cho ánh xạ nào với thứ tự này?
:::
