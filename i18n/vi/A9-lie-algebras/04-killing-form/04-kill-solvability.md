---
title: "Tiêu chuẩn Cartan cho tính giải được"
source: content/A9-lie-algebras/04-killing-form/04-kill-solvability.md
source_hash: "888850f3"
translator: agent
reviewed_by: ""
---

Từ đây trở đi $k$ là một trường con của $\mathbb{C}$. Ta hỏi khi nào một đại số Lie $L$ các toán tử là giải được. Định lý Lie nói rằng một $L$ giải được là tam giác trên $\mathbb{C}$. Trong một cơ sở tam giác hóa, một phần tử của $[L, L]$ là tam giác ngặt, nên tích của nó với mọi phần tử của $L$ có vết $0$. Tiêu chuẩn Cartan nói rằng các vết bằng không này là đủ.

## Bổ đề vết

::: lemma lem:kill-trace-lemma (Bổ đề vết) {lean="none: Mathlib has only an auxiliary form of the trace lemma for Cartan's criterion"}
Cho $V$ là một không gian vectơ hữu hạn chiều trên $\mathbb{C}$, và cho $A \subseteq B$ là các không gian con của $\mathfrak{gl}(V)$. Đặt
$$ M = \{x \in \mathfrak{gl}(V) : [x, B] \subseteq A\} . $$
Nếu $x \in M$ và $\operatorname{tr}(xy) = 0$ với mọi $y \in M$, thì $x$ lũy linh.
:::

::: proof
Ta có thể lấy $V \neq 0$. Theo @thm:minp-jordan-chevalley, $x = s + n$ với $s$ chéo hóa được, $n$ lũy linh và $sn = ns$. Chọn một cơ sở của $V$ trong đó $s = \operatorname{diag}(a_1, \dots, a_m)$. Ta chứng minh rằng mọi $a_i$ bằng $0$. Cho $E \subseteq \mathbb{C}$ là không gian sinh bởi $a_1, \dots, a_m$ trên $\mathbb{Q}$. Chỉ cần chứng minh rằng mọi ánh xạ $\mathbb{Q}$-tuyến tính $f \colon E \to \mathbb{Q}$ bằng $0$.

*Toán tử thử.* Cho trước $f$, đặt $y = \operatorname{diag}(f(a_1), \dots, f(a_m))$ trong cùng cơ sở ấy. Với các đơn vị ma trận,
$$ [s, E_{ij}] = (a_i - a_j)E_{ij}, \qquad [y, E_{ij}] = (f(a_i) - f(a_j))E_{ij} . $$ {#eq:kill-test}
Vì $f$ tuyến tính, $f(a_i) - f(a_j) = f(a_i - a_j)$ chỉ phụ thuộc vào số $a_i - a_j$. Bằng phép nội suy có một đa thức $r \in \mathbb{C}[t]$ với $r(a_i - a_j) = f(a_i - a_j)$ với mọi $i$ và $j$. Trường hợp $i = j$ cho $r(0) = 0$. Theo @eq:kill-test, $\operatorname{ad} y = r(\operatorname{ad} s)$.

*Toán tử $y$ nằm trong $M$.* Ta có $\operatorname{ad} x = \operatorname{ad} s + \operatorname{ad} n$. Ánh xạ $\operatorname{ad} s$ chéo hóa được theo @eq:kill-test, và $\operatorname{ad} n$ lũy linh theo @lem:nsol-ad-of-nilpotent. Chúng giao hoán, vì $[\operatorname{ad} s, \operatorname{ad} n] = \operatorname{ad}[s, n] = 0$. Vậy đây là phân tích Jordan-Chevalley của $\operatorname{ad} x$, và $\operatorname{ad} s = p(\operatorname{ad} x)$ với một đa thức $p$. Áp dụng cả hai vế cho $x$. Vì $[s, x] = 0$ và $[x, x] = 0$, ta được $0 = p(0)x$. Nếu $x = 0$, không có gì phải chứng minh, còn nếu không thì $p(0) = 0$. Vậy $\operatorname{ad} y = r(p(\operatorname{ad} x))$ là một đa thức theo $\operatorname{ad} x$ không có hạng tử tự do. Vì $x \in M$, $\operatorname{ad} x$ đưa $B$ vào $A \subseteq B$, và mỗi lũy thừa $(\operatorname{ad} x)^j$ với $j \ge 1$ cũng vậy. Do đó $[y, B] \subseteq A$, và $y \in M$.

*Vết.* Bằng phép nội suy $y$ là một đa thức theo $s$, nên $y$ giao hoán với $n$, và $ny$ lũy linh với vết $0$. Giả thiết cho
$$ 0 = \operatorname{tr}(xy) = \operatorname{tr}(sy) = \sum_{i=1}^{m} a_i f(a_i) . $$
Các số $f(a_i)$ là hữu tỉ. Vậy ta có thể áp dụng ánh xạ $\mathbb{Q}$-tuyến tính $f$ cho tổng này và được $\sum_i f(a_i)^2 = 0$. Do đó $f(a_i) = 0$ với mọi $i$, và $f = 0$ trên $E$.
:::

Ánh xạ $f$ làm công việc của phép liên hợp phức, và nó tồn tại trong mọi trường có đặc số $0$.

::: example ex:kill-trace-lemma (Một toán tử thử)
Cho $x = \operatorname{diag}(\sqrt2, 1, -1 - \sqrt2)$. Không gian $E$ có cơ sở $1, \sqrt2$ trên $\mathbb{Q}$. Lấy $f$ với $f(1) = 0$ và $f(\sqrt2) = 1$. Khi đó $y = \operatorname{diag}(1, 0, -1)$, và $\operatorname{tr}(xy) = 1 + 2\sqrt2 \neq 0$. Áp dụng $f$ cho vết này ta được $2 = 1^2 + 0^2 + (-1)^2$, tổng các bình phương của chứng minh.
:::

## Tiêu chuẩn

::: theorem thm:kill-cartan-solvable (Tiêu chuẩn Cartan cho tính giải được) {lean="none: Mathlib has only an auxiliary form of Cartan's criterion, not the criterion for solvability"}
Cho $V$ là một không gian vectơ hữu hạn chiều trên $k \subseteq \mathbb{C}$, và cho $L$ là một đại số Lie con của $\mathfrak{gl}(V)$. Nếu $\operatorname{tr}(xy) = 0$ với mọi $x \in [L, L]$ và $y \in L$, thì $L$ giải được.
:::

Định lý này là **tiêu chuẩn Cartan cho tính giải được**.

::: proof
Ta có thể lấy $V \neq 0$. Ta chứng minh rằng mọi $x \in [L, L]$ lũy linh. Khi đó $[L, L]$ là một đại số Lie lũy linh theo @cor:nsol-strict-triangular, nên nó giải được theo @prop:nsol-nilpotent-solvable. Vì $L/[L, L]$ là abel, $L$ giải được theo @prop:nsol-solvable-closed.

Trước hết cho $k = \mathbb{C}$. Dùng @lem:kill-trace-lemma với $A = [L, L]$ và $B = L$. Khi đó $M = \{z : [z, L] \subseteq [L, L]\}$ chứa $L$, và do đó nó chứa $x$. Ta phải chứng minh $\operatorname{tr}(xz) = 0$ với mọi $z \in M$. Ở đây $M$ có thể lớn hơn $L$. Nhưng $x$ là một tổng các móc $[u, v]$ với $u, v \in L$, và dạng vết trên $\mathfrak{gl}(V)$ là bất biến: $\operatorname{tr}([u, v]z) = \operatorname{tr}(u[v, z])$. Ở đây $[v, z] = -[z, v] \in [L, L]$ và $u \in L$, nên giả thiết nói rằng số này bằng $0$. Theo bổ đề, $x$ lũy linh.

Bây giờ cho $k$ là một trường con bất kỳ của $\mathbb{C}$. Một cơ sở của $V$ biến $L$ thành một đại số Lie các ma trận trên $k$. Cho $L' \subseteq \mathfrak{gl}_m(\mathbb{C})$ là tập mọi tổ hợp tuyến tính phức của các phần tử của $L$. Nó là một đại số Lie, và $[L', L']$ là không gian sinh phức của $[L, L]$, vì móc là song tuyến tính. Cũng vì lý do ấy $\operatorname{tr}(xy) = 0$ với $x \in [L', L']$ và $y \in L'$. Theo trường hợp đầu mỗi $x \in [L, L] \subseteq [L', L']$ lũy linh.
:::

@fig:kill-proof-chain cho thấy các bước, và các kết quả của A2 và của Chương 3 được dùng đến.

::: figure fig:kill-proof-chain {fig=a9-kill-proof-chain width=0.95}
Chứng minh của @thm:kill-cartan-solvable từ trên xuống dưới, trong năm ô nối với nhau bằng các mũi tên, với kết quả mà mỗi bước dùng ở bên phải. Ô có viền nét đứt là chiều ngược lại, vốn dùng định lý Lie.
:::

::: corollary cor:kill-solvable-killing (Tính giải được từ dạng Killing)
Cho $L$ là một đại số Lie trên $k \subseteq \mathbb{C}$. Nếu $\kappa(x, y) = 0$ với mọi $x \in [L, L]$ và $y \in L$, thì $L$ giải được. Nói riêng $L$ giải được khi $\kappa = 0$.
:::

::: proof
Đại số $\operatorname{ad} L \subseteq \mathfrak{gl}(L)$ có đại số dẫn xuất $\operatorname{ad} [L, L]$, và $\operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) = \kappa(x, y)$. Vậy $\operatorname{ad} L$ giải được theo @thm:kill-cartan-solvable. Hạt nhân của $\operatorname{ad}$ là $Z(L)$, một đại số abel, và $L/Z(L) \cong \operatorname{ad} L$. Vậy $L$ giải được theo @prop:nsol-solvable-closed.
:::

::: lean cor:kill-solvable-killing
:::

Chiều ngược lại là chỗ định lý Lie được dùng. Nó đúng cho mọi môđun.

::: proposition prop:kill-solvable-converse (Dạng vết của một đại số giải được) {lean="none: needs Lie's theorem in flag form, which Mathlib does not state"}
Cho $L$ là một đại số Lie giải được trên $k \subseteq \mathbb{C}$, và cho $V$ là một $L$-môđun. Khi đó $\beta_V(x, y) = 0$ với mọi $x \in [L, L]$ và $y \in L$. Nói riêng $L$ giải được khi và chỉ khi $\kappa([L, L], L) = 0$.
:::

::: proof
Ta có thể lấy $V \neq 0$. Ảnh của $L$ trong $\mathfrak{gl}(V)$ giải được theo @prop:nsol-solvable-closed. Trong một cơ sở của $V$ nó là một đại số Lie các ma trận trên $k$. Cho $L' \subseteq \mathfrak{gl}_m(\mathbb{C})$ là không gian sinh phức của nó. Dãy dẫn xuất của $L'$ gồm các không gian sinh phức của các số hạng của dãy dẫn xuất của ảnh, nên $L'$ giải được. Theo @cor:nsol-triangular có một ma trận phức khả nghịch $P$ sao cho mọi ma trận của $P^{-1}L'P$ là tam giác trên. Hoán tử của hai ma trận tam giác trên là tam giác trên ngặt. Vậy với $x \in [L, L]$ và $y \in L$, ma trận $P^{-1}x_Vy_VP$ là tích của một ma trận tam giác trên ngặt và một ma trận tam giác trên. Đường chéo của nó bằng $0$, và $\beta_V(x, y) = 0$. Khẳng định cuối là điều này với $V = L$, cùng với @cor:kill-solvable-killing.
:::

Trên $\mathfrak{b}_2$ dạng $\kappa$ triệt tiêu trên $[L, L] \times L$, đúng như phải thế, nhưng không triệt tiêu trên $L \times L$. Vậy một đại số giải được có thể có $\kappa \neq 0$. Mọi đại số lũy linh có $\kappa = 0$ (@exr:kill-heisenberg).

::: pitfall
Bổ đề vết không đúng trong đặc số $p > 0$. Cho $K$ là một trường có đặc số $p$. Lấy $V = K^p$, $A = 0$ và $B = \mathfrak{gl}(V)$. Khi đó $M$ là đường thẳng gồm các ma trận vô hướng, và $\operatorname{tr}(I \cdot cI) = pc = 0$ với mọi $c$. Nhưng $I$ không lũy linh.
:::

::: check chk:kill-solvability
1. Trong chứng minh của bổ đề vết, cho $x = \operatorname{diag}(2, -2)$. Những $f$ nào có thể có, và $y$ là gì khi $f(2) = 1$?
2. Các ma trận chéo trong $\mathfrak{gl}_2$ tạo thành một đại số Lie abel $L$. Có phải $\operatorname{tr}(xy) = 0$ trên $L \times L$ không? Điều này có mâu thuẫn với @prop:kill-solvable-converse không?
3. Chứng minh rằng $\mathfrak{sl}_n$ không giải được với $n \ge 2$, bằng một giá trị của $\kappa$.
:::
