---
title: "Phân thớ đường trong họ"
source: content/G14-cohomology-of-schemes/08-base-change/05-cohb-seesaw.md
source_hash: "dc41ecbf"
translator: agent
reviewed_by: ""
---

## Tầm thường trên mỗi thớ

Cho $\mathcal{L}$ là một bó khả nghịch trên một tích $X \times T$. Với mỗi $t \in T$, nó cho ta một bó khả nghịch trên thớ $X_t$. Vậy $\mathcal{L}$ là một họ phân thớ đường với tham số $t$. Giả sử mọi thành viên của họ đều tầm thường. Khi đó $\mathcal{L}$ có tầm thường không? Không phải lúc nào cũng vậy: $\mathcal{L}$ có thể là kéo lùi của một phân thớ đường trên $T$, và kéo lùi này tầm thường trên mỗi thớ. Định lý tiếp theo nói rằng trên một cơ sở rút gọn, không còn khả năng nào khác.

::: theorem thm:cohb-seesaw (Định lý bập bênh) {lean="none: phát biểu dùng các phân thớ đường trên một tích các lược đồ và các ảnh trực tiếp của chúng, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường, $X$ là một lược đồ riêng và nguyên hình học trên $k$, và $T$ là một lược đồ Noether địa phương trên $k$. Gọi $p : X \times_k T \to T$ là phép chiếu, và cho $\mathcal{L}$ là một bó khả nghịch trên $X \times_k T$. Với $t \in T$, gọi $\mathcal{L}_t$ là thu hẹp của bó này lên $X_t = X \times_k \operatorname{Spec}\kappa(t)$.

1. Tập $T_1 = \{t \in T : \mathcal{L}_t \cong \mathcal{O}_{X_t}\}$ là đóng trong $T$.
2. Nếu $T$ là rút gọn và $T_1 = T$ thì $\mathcal{M} = p_\ast\mathcal{L}$ là một bó khả nghịch trên $T$, và ánh xạ tự nhiên $p^\ast\mathcal{M} \to \mathcal{L}$ là một đẳng cấu.
3. Nếu $\mathcal{L} \cong p^\ast\mathcal{M}'$ với một bó khả nghịch $\mathcal{M}'$ trên $T$ thì $\mathcal{M}' \cong p_\ast\mathcal{L}$.
:::

Đây là **định lý bập bênh**. Một phân thớ đường tầm thường dọc theo $X$ chỉ có thể chuyển động dọc theo $T$.

::: proof
Cấu xạ $p$ là riêng và phẳng, vì nó nhận được từ $X \to \operatorname{Spec} k$ bằng một phép đổi cơ sở. Vậy $\mathcal{L}$ là phẳng trên $T$. Mỗi $X_t$ là nguyên. Theo @prop:vlc-constants và @thm:cech-flat-base-change, ta có $H^0(X_t, \mathcal{O}_{X_t}) = \kappa(t)$.

*Một tiêu chuẩn dùng lát cắt.* Ta khẳng định rằng $\mathcal{L}_t$ là tầm thường khi và chỉ khi cả $\mathcal{L}_t$ và $\mathcal{L}_t^\vee$ đều có một lát cắt khác không. Với bó tầm thường, điều này là rõ ràng. Ngược lại, cho $s \neq 0$ và $s' \neq 0$ là hai lát cắt như vậy. Tích $s \otimes s'$ là một lát cắt của $\mathcal{O}_{X_t}$. Nó khác $0$ vì $X_t$ là nguyên, nên nó là một hằng số khác không. Do đó $s$ không triệt tiêu tại điểm nào, và $s : \mathcal{O}_{X_t} \to \mathcal{L}_t$ là một đẳng cấu.

*Khẳng định 1.* Theo tiêu chuẩn trên, $T_1$ là tập mà trên đó $h^0(t, \mathcal{L}) \geq 1$ và $h^0(t, \mathcal{L}^\vee) \geq 1$. Tập này là đóng theo @thm:cohb-semicontinuity.

*Khẳng định 2.* Bây giờ $h^0(t, \mathcal{L}) = 1$ với mọi $t$, và $T$ là rút gọn. Theo @thm:cohb-grauert, $\mathcal{M}$ là khả nghịch, và $\mathcal{M} \otimes \kappa(t) \to H^0(X_t, \mathcal{L}_t)$ là một đẳng cấu với mỗi $t$. Thu hẹp của $p^\ast\mathcal{M} \to \mathcal{L}$ lên $X_t$ là ánh xạ $H^0(X_t, \mathcal{L}_t) \otimes \mathcal{O}_{X_t} \to \mathcal{L}_t$. Đó là một đẳng cấu, vì $\mathcal{L}_t$ là tầm thường. Vậy $p^\ast\mathcal{M} \to \mathcal{L}$ là toàn ánh trên thớ thặng dư của các bó tại mỗi điểm của $X \times_k T$, và nó là toàn ánh theo @prop:qcoh-nakayama. Một toàn ánh từ một bó khả nghịch lên một bó khả nghịch khác là một đẳng cấu.

*Khẳng định 3.* Theo @thm:cech-flat-base-change với $T \to \operatorname{Spec} k$, ta có $p_\ast\mathcal{O}_{X \times T} = \mathcal{O}_T$. Vậy $p_\ast p^\ast\mathcal{M}' = \mathcal{M}'$ theo công thức chiếu (@prop:cech-projection).
:::

Giả sử $X$ có một điểm hữu tỉ $x$. Điểm này cho ta một lát cắt $\sigma : T \to X \times_k T$ của $p$, và $\sigma^\ast p^\ast\mathcal{M} = \mathcal{M}$. Vậy với $T$ rút gọn, một phân thớ đường trên $X \times_k T$ là tầm thường nếu nó tầm thường trên mọi $X_t$ và trên $\{x\} \times T$.

Trong @ex:cohb-elliptic-complex, ta đã thấy một tập $T_1$ như vậy: với họ $\mathcal{O}_E(P - O)$, đó là tập chỉ gồm một điểm $O$. Giả thiết “rút gọn” trong khẳng định 2 là cần thiết. Cho $T = \operatorname{Spec} k[\varepsilon]$ với $\varepsilon^2 = 0$, và giả sử $H^1(X, \mathcal{O}_X) \neq 0$. Trong mục tiếp theo, ta tìm được các phân thớ đường không tầm thường trên $X \times_k T$ mà tầm thường trên thớ duy nhất $X$. Chúng không phải là kéo lùi từ $T$, vì $\operatorname{Pic} T = 0$.

## Phân thớ đường trên một phân thớ xạ ảnh

Nếu $H^1(X_t, \mathcal{O}) = 0$ thì ngay cả giả thiết “rút gọn” cũng có thể bỏ đi. Ta chứng minh điều này cho các không gian xạ ảnh, và ta được nhóm Picard của mỗi phân thớ xạ ảnh. Với $\mathbb{P}^n$ trên một trường, nhóm đó là $\mathbb{Z}$ (@cor:lbd-pic-pn).

::: corollary cor:cohb-projective-bundle-picard (Nhóm Picard của một phân thớ xạ ảnh) {lean="none: phát biểu dùng các phân thớ xạ ảnh trên một lược đồ, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, liên thông và khác rỗng, $\mathcal{E}$ là một bó tự do địa phương hạng $r \geq 2$ trên $Y$, và $\pi : \mathbb{P}(\mathcal{E}) \to Y$. Khi đó
$$ \mathbb{Z} \times \operatorname{Pic} Y \to \operatorname{Pic}\mathbb{P}(\mathcal{E}) , \qquad (d, \mathcal{M}) \mapsto \mathcal{O}(d) \otimes \pi^\ast\mathcal{M} $$ {#eq:cohb-projective-bundle-picard}
là một đẳng cấu nhóm.
:::

::: proof
*Đơn ánh.* Giả sử $\mathcal{O}(d) \otimes \pi^\ast\mathcal{M}$ là tầm thường. Trên thớ nằm trên một điểm $y$, nó là $\mathcal{O}(d)$ trên $\mathbb{P}^{r-1}_{\kappa(y)}$, và $r - 1 \geq 1$. Vậy $d = 0$. Khi đó $\mathcal{M} = \pi_\ast\pi^\ast\mathcal{M} \cong \pi_\ast\mathcal{O}_{\mathbb{P}(\mathcal{E})} = \mathcal{O}_Y$ theo @thm:cpsp-projective-bundle.

*Toàn ánh.* Cho $\mathcal{L}$ là một bó khả nghịch trên $\mathbb{P}(\mathcal{E})$. Với mỗi $y \in Y$ có một số nguyên $d(y)$ sao cho $\mathcal{L}$ có thu hẹp là $\mathcal{O}(d(y))$ trên thớ nằm trên $y$. Cố định một điểm $y$ và đặt $\mathcal{N} = \mathcal{L} \otimes \mathcal{O}(-d(y))$. Bó này tầm thường trên thớ $F$ nằm trên $y$, và $H^1(F, \mathcal{O}_F) = 0$ (@thm:cpsp-cohomology). Theo @cor:cohb-vanishing với $i = 0$, bó $\pi_\ast\mathcal{N}$ là tự do địa phương ở gần $y$ và giao hoán với phép đổi cơ sở ở đó. Hạng của nó tại $y$ là $h^0(\mathcal{O}_F) = 1$. Vậy có một lân cận mở $V$ của $y$ và một lát cắt $s$ của $\mathcal{N}$ trên $\pi^{-1}(V)$ sinh ra $\pi_\ast\mathcal{N}|_V$. Thu hẹp của $s$ lên $F$ sinh ra $H^0(F, \mathcal{N}|_F)$, nên nó không triệt tiêu tại điểm nào của $F$. Tập $Z \subseteq \pi^{-1}(V)$ gồm các không điểm của $s$ là đóng, vì một cách địa phương $\mathcal{N}$ là $\mathcal{O}$ và $s$ là một hàm. Vì $\pi$ là riêng nên $\pi(Z)$ là đóng trong $V$, và $y \notin \pi(Z)$. Ta thay $V$ bằng $V \setminus \pi(Z)$. Bây giờ $s : \mathcal{O} \to \mathcal{N}$ là một đẳng cấu trên $\pi^{-1}(V)$.

Từ đó suy ra $d(y') = d(y)$ với mọi $y' \in V$. Vậy hàm $d$ là hằng địa phương, và nó là hằng vì $Y$ liên thông. Do đó một bó chung $\mathcal{N} = \mathcal{L} \otimes \mathcal{O}(-d)$ dùng được cho mọi điểm $y$. Một cách địa phương trên $Y$, bó này là tầm thường. Vậy $\mathcal{M} = \pi_\ast\mathcal{N}$ là khả nghịch và $\pi^\ast\mathcal{M} \to \mathcal{N}$ là một đẳng cấu, vì $\pi_\ast\mathcal{O}_{\mathbb{P}(\mathcal{E})} = \mathcal{O}_Y$. Như vậy $\mathcal{L} \cong \mathcal{O}(d) \otimes \pi^\ast\mathcal{M}$.
:::

::: example ex:cohb-product-picard (Tích của các không gian xạ ảnh)
Cho $k$ là một trường và $m, n \geq 1$. Tích $\mathbb{P}^n_k \times \mathbb{P}^m_k$ là phân thớ $\mathbb{P}(\mathcal{O}^{n+1})$ trên $\mathbb{P}^m_k$. Vậy $\operatorname{Pic}(\mathbb{P}^n_k \times \mathbb{P}^m_k) = \mathbb{Z}^2$, và mỗi phân thớ đường là $\mathcal{O}(a, b) = \mathcal{O}(a) \boxtimes \mathcal{O}(b)$ với một cặp $(a, b)$ duy nhất. Với $n = m = 1$, đây là nhóm Picard của một mặt bậc hai có hai họ đường thẳng.

Nói chung, $\operatorname{Pic}(X \times X')$ lớn hơn $\operatorname{Pic} X \times \operatorname{Pic} X'$. Cho $E$ là đường bậc ba của Mục 8.1. Nếu $\mathcal{O}_{E \times E}(\Delta)$ có dạng $p_1^\ast\mathcal{M} \otimes p_2^\ast\mathcal{M}'$ thì các thu hẹp $\mathcal{O}_E(P)$ của nó lên các thớ của $p_2$ đều đẳng cấu với $\mathcal{M}$. Nhưng $\mathcal{O}_E(P) \not\cong \mathcal{O}_E(O)$ với $P \neq O$.
:::

::: check chk:cohb-seesaw

1. Cho $X = \mathbb{P}^1_k$ và cho $T$ là liên thông và Noether địa phương. Với những $\mathcal{L}$ nào trên $X \times T$ thì tập $T_1$ của @thm:cohb-seesaw khác rỗng? Khi đó $T_1$ là gì?
2. Chứng minh khẳng định 1 của định lý bập bênh dùng giả thiết $X_t$ là nguyên ở chỗ nào? Tìm một đường cong riêng, liên thông và rút gọn có một phân thớ đường không tầm thường $\mathcal{L}$ sao cho $\mathcal{L}$ và $\mathcal{L}^\vee$ có các lát cắt khác không.
3. Vì sao trong @cor:cohb-projective-bundle-picard ta cần $Y$ là liên thông?
:::
