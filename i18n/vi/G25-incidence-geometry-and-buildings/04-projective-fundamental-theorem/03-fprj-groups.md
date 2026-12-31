---
title: "Nhóm các phép cộng tuyến"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/03-fprj-groups.md
source_hash: "a53cdebc"
translator: agent
reviewed_by: ""
---

Định lý cơ bản cho nhóm gồm mọi phép cộng tuyến của $\mathbf{P}(V)$. Nếu $f$ là $\sigma$-nửa tuyến tính và $g$ là $\tau$-nửa tuyến tính, thì $f(g(x\alpha)) = f(g(x)\tau(\alpha)) = f(g(x))\sigma(\tau(\alpha))$. Vậy $f \circ g$ là $\sigma\tau$-nửa tuyến tính.

::: definition def:fprj-pgammal (Các nhóm nửa tuyến tính) {lean="none: Mathlib has the general linear group and the action of PGL on a projective space over a field, but no semilinear groups; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $V$ là một không gian vectơ trên $D$. Nhóm $\Gamma\mathrm{L}(V)$ gồm các ánh xạ nửa tuyến tính song ánh $V \to V$. **Nhóm nửa tuyến tính xạ ảnh** $\mathrm{P}\Gamma\mathrm{L}(V)$ là nhóm gồm các ánh xạ $\mathbf{P}(f)$ với $f \in \Gamma\mathrm{L}(V)$, và $\mathrm{PGL}(V)$ là nhóm con của nhóm này gồm các $\mathbf{P}(f)$ với $f \in \mathrm{GL}(V)$. Với $V = D^n$, ta viết $\Gamma\mathrm{L}_n(D)$, $\mathrm{P}\Gamma\mathrm{L}_n(D)$ và $\mathrm{PGL}_n(D)$.
:::

Nếu $\dim V \ge 3$, thì theo @thm:fprj-fundamental, nhóm $\mathrm{P}\Gamma\mathrm{L}(V)$ gồm mọi phép cộng tuyến của $\mathbf{P}(V)$.

*Điều gì bị chia đi.* Giả sử $\dim V \ge 2$. Ánh xạ $f \mapsto \mathbf{P}(f)$ là một đồng cấu từ $\Gamma\mathrm{L}(V)$ lên $\mathrm{P}\Gamma\mathrm{L}(V)$. Theo phần 2 của @thm:fprj-fundamental, hạt nhân của đồng cấu này là nhóm gồm các ánh xạ $\mu_c(x) = xc$ với $c \in D^{\times}$, và $c \mapsto \mu_{c^{-1}}$ là một đẳng cấu từ $D^{\times}$ lên nhóm này. Ánh xạ $\mu_c$ tuyến tính khi và chỉ khi $c \in Z(D)$ (@ex:fprj-scalar). Vậy
$$ \mathrm{P}\Gamma\mathrm{L}(V) \cong \Gamma\mathrm{L}(V) / \{\mu_c : c \in D^{\times}\}, \qquad \mathrm{PGL}(V) \cong \mathrm{GL}(V) / \{\mu_c : c \in Z(D)^{\times}\} . $$
Với $c$ thuộc tâm, ánh xạ $\mu_c$ của $D^n$ là ma trận $cI$, nên $\mathrm{PGL}_n(D)$ là $\mathrm{GL}_n(D)$ theo modulo các ma trận này, như trong @def:pmap-pgl cho một trường.

Cần cẩn thận: với $c \in D$ không thuộc tâm, ma trận $cI$ cho ánh xạ tuyến tính $x \mapsto cx$. Ánh xạ này không phải là $\mu_c$, và ánh xạ này di chuyển các điểm (@ex:fprj-quaternion-frame).

*Các ma trận.* Theo @eq:fprj-coordinates, mỗi $f \in \Gamma\mathrm{L}_n(D)$ là $x \mapsto A\sigma(x)$ với $A \in \mathrm{GL}_n(D)$ và $\sigma \in \operatorname{Aut}(D)$, và $f$ xác định $A$ và $\sigma$. Tích của $(A, \sigma)$ và $(B, \tau)$ là $x \mapsto A\sigma(B\tau(x)) = A\sigma(B)\,\sigma\tau(x)$, trong đó $\sigma(B)$ áp dụng $\sigma$ vào từng phần tử. Vậy $(A, \sigma)(B, \tau) = (A\sigma(B), \sigma\tau)$, và $\Gamma\mathrm{L}_n(D)$ là tích nửa trực tiếp của $\mathrm{GL}_n(D)$ và $\operatorname{Aut}(D)$.

*Nhóm thương.* Giả sử $n \ge 2$. Nếu $\mathbf{P}(f) = \mathbf{P}(f')$, thì các tự đẳng cấu của $f$ và $f'$ sai khác nhau một tự đẳng cấu trong. Vậy $\mathbf{P}(f) \mapsto \sigma$ là một đồng cấu được xác định tốt từ $\mathrm{P}\Gamma\mathrm{L}_n(D)$ lên $\operatorname{Aut}(D) / \operatorname{Inn}(D)$. Hạt nhân của đồng cấu này là $\mathrm{PGL}_n(D)$. Nếu tự đẳng cấu của $f$ là $\alpha \mapsto c^{-1}\alpha c$, thì $x \mapsto f(x)c^{-1}$ là tuyến tính, và ánh xạ này cho cùng một phép cộng tuyến. Vậy
$$ \mathrm{P}\Gamma\mathrm{L}_n(D) / \mathrm{PGL}_n(D) \cong \operatorname{Aut}(D) / \operatorname{Inn}(D) . $$ {#eq:fprj-quotient}
Với một trường, $\operatorname{Inn}(D) = 1$.

Với số chiều hữu hạn, một giả thiết yếu hơn "các đường thẳng lên các đường thẳng" là đủ.

::: proposition prop:fprj-one-way (Điểm cùng nằm trên một đường thẳng tới điểm cùng nằm trên một đường thẳng) {lean="none: this library has not stated it yet"}
Cho $V$ và $V'$ có cùng số chiều hữu hạn $n \ge 3$, trên $D$ và $D'$. Cho $\varphi \colon \mathbf{P}(V) \to \mathbf{P}(V')$ là một song ánh sao cho các ảnh của ba điểm cùng nằm trên một đường thẳng thì cùng nằm trên một đường thẳng. Khi đó $\varphi$ biến mỗi đường thẳng lên một đường thẳng. Vậy $\varphi = \mathbf{P}(f)$ với một ánh xạ nửa tuyến tính song ánh $f$.
:::

::: proof
*Các không gian sinh ra.* Với một tập hữu hạn $S$ gồm các điểm, ta chỉ ra $\varphi(\langle S \rangle) \subseteq \langle \varphi(S) \rangle$ bằng quy nạp theo $|S|$. Với một điểm, không có gì cần chỉ ra. Cho $S = S_0 \cup \{P\}$. Nếu $P \in \langle S_0 \rangle$, thì không có gì mới. Nếu không, theo @lem:vebl-join, mỗi điểm $R \ne P$ của $\langle S \rangle$ nằm trên một đường thẳng $PQ$ với $Q \in \langle S_0 \rangle$. Theo giả thiết quy nạp, $\varphi(Q) \in \langle \varphi(S_0) \rangle$, và $\varphi(R)$ nằm trên đường thẳng qua $\varphi(P)$ và $\varphi(Q)$. Vậy $\varphi(R) \in \langle \varphi(S) \rangle$.

*Cơ sở đi tới cơ sở.* Cho $B$ là tập các điểm của một cơ sở của $V$. Khi đó $\langle B \rangle = \mathbf{P}(V)$, và $\varphi$ là toàn ánh, nên $\langle \varphi(B) \rangle = \mathbf{P}(V')$. Cho $\varphi(B) = \{[w_1], \dots, [w_n]\}$. Theo @prop:vebl-linear-dimension, $n$ vectơ $w_i$ sinh ra $V'$. Vì $\dim V' = n$, các vectơ này là một cơ sở.

*Các đường thẳng.* Cho $l$ là một đường thẳng với các điểm $P \ne Q$. Các ảnh của các điểm của $l$ nằm trên đường thẳng $l' = \varphi(P)\varphi(Q)$. Cho $R'$ là một điểm của $l'$, và cho $R = \varphi^{-1}(R')$. Nếu $R \notin l$, thì ta mở rộng $P$, $Q$, $R$ thành các điểm của một cơ sở của $V$, và theo bước trước, $\varphi(P)$, $\varphi(Q)$ và $R'$ không cùng nằm trên một đường thẳng. Điều này sai, nên $R \in l$, và $\varphi(l) = l'$. Khẳng định cuối là @thm:fprj-fundamental.
:::

::: corollary cor:fprj-order (Cấp của nhóm các phép cộng tuyến) {lean="none: Mathlib has Projectivization.card_of_finrank for the number of points, but not the collineations; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $q = p^e$ với một số nguyên tố $p$, và cho $n \ge 2$. Khi đó
$$ |\mathrm{PGL}_n(\mathbb{F}_q)| = q^{n(n-1)/2} \prod_{i=2}^{n} (q^i - 1), \qquad |\mathrm{P}\Gamma\mathrm{L}_n(\mathbb{F}_q)| = e \cdot |\mathrm{PGL}_n(\mathbb{F}_q)| . $$
Nếu $n \ge 3$, thì $\mathrm{P}\Gamma\mathrm{L}_n(\mathbb{F}_q)$ là nhóm gồm mọi phép cộng tuyến của $\mathbf{P}^{n-1}(\mathbb{F}_q)$.
:::

::: proof
Một ma trận khả nghịch có $n$ cột độc lập. Cột $i + 1$ có thể là mỗi vectơ nằm ngoài không gian con sinh bởi $i$ cột đầu tiên, nên có $q^n - q^i$ cách chọn. Vậy
$$ |\mathrm{GL}_n(\mathbb{F}_q)| = \prod_{i=0}^{n-1} (q^n - q^i) = q^{n(n-1)/2} \prod_{j=1}^{n} (q^j - 1) . $$
Trường này giao hoán, nên ta chia cho $q - 1$ ma trận $cI$ với $c \ne 0$. Việc này bỏ đi thừa số $q - 1$ ứng với $j = 1$. Mỗi tự đẳng cấu của $\mathbb{F}_q$ cố định trường con nguyên tố $\mathbb{F}_p$, nên theo @thm:ffld-galois-cyclic, có $e$ tự đẳng cấu như vậy. Theo @eq:fprj-quotient, nhóm $\mathrm{P}\Gamma\mathrm{L}_n(\mathbb{F}_q)$ có $e$ lớp kề của $\mathrm{PGL}_n(\mathbb{F}_q)$. Khẳng định cuối là @thm:fprj-fundamental.
:::

Với $n = 3$, ta được $|\mathrm{PGL}_3(\mathbb{F}_q)| = q^3(q^2 - 1)(q^3 - 1)$. Chương trình kiểm tra công thức này với các ma trận cho $q = 2, 3, 4$ và với phép tìm kiếm mọi phép cộng tuyến cho $q = 2, 3, 4$.

| $q$ | $2$ | $3$ | $4$ | $5$ | $7$ |
| --- | --- | --- | --- | --- | --- |
| $\lvert \mathrm{PGL}_3(\mathbb{F}_q) \rvert$ | $168$ | $5616$ | $60480$ | $372000$ | $5630688$ |
| các phép cộng tuyến của $\mathbf{P}^2(\mathbb{F}_q)$ | $168$ | $5616$ | $120960$ | $372000$ | $5630688$ |

Vậy thừa số $2$ của @sec:fprj-opening là $e = 2$ với $q = 2^2$.

::: check chk:fprj-groups
1. Chứng minh rằng $x \mapsto xi$ trên $\mathbb{H}^2$ không tuyến tính, và $x \mapsto ix$ tuyến tính.
2. Vì sao mỗi phép cộng tuyến của mặt phẳng Fano $\mathbf{P}^2(\mathbb{F}_2)$ là một phép biến đổi xạ ảnh?
3. Trong chứng minh của @prop:fprj-one-way, vì sao bước quy nạp xét riêng trường hợp $P \in \langle S_0 \rangle$?
:::
