---
title: Cặp ghép Weil và môđun Tate
source: content/T4-elliptic-curves/09-isogenies/06-isog-weil.md
source_hash: "57455e7c"
translator: agent
reviewed_by: ""
---

Trong mục này $n \geq 2$ và $p \nmid n$, nên $E[n] \cong (\mathbb{Z}/n)^2$ theo @prop:isog-deg-n. Chứng minh của @thm:ecff-structure đã tạm thừa nhận một cặp ghép trên $E[n]$ nhận giá trị trong các căn của đơn vị. Giờ ta định nghĩa nó, nhưng ta trích dẫn tính song tuyến tính và tính không suy biến của nó.

## Các hàm Miller

Với các điểm $R$ và $S$ của $E$, gọi $\ell_{R,S}$ là đường thẳng đi qua $R$ và $S$, là tiếp tuyến nếu $R = S$, được viết dưới dạng $y - \lambda x - c$. Khi $R = -S \neq O$, đường thẳng này thẳng đứng, và ta đặt $\ell_{R,S} = x - x_R$. Đặt $v_R = x - x_R$ với $R \neq O$, và $v_O = 1$. Cố định $P \in E[n]$ có cấp $n$. *Các hàm Miller* là
$$ f_{1,P} = 1 , \qquad f_{i+1,P} = f_{i,P} \, \frac{\ell_{iP,P}}{v_{(i+1)P}} \quad (1 \leq i < n) . $$ {#eq:isog-miller}
Đường thẳng $\ell_{iP,P}$ cắt $E$ tại $iP$, $P$ và $-(i+1)P$, còn $v_{(i+1)P}$ cắt nó tại $\pm(i+1)P$. Vậy thừa số mới có các không điểm tại $iP$ và $P$ và các cực điểm tại $(i + 1)P$ và $O$. Bằng quy nạp, $f_{i,P}$ có một không điểm cấp $i$ tại $P$, một cực điểm tại $iP$ và một cực điểm cấp $i - 1$ tại $O$. Với $i = n$ ta có $nP = O$, nên $f_{n,P}$ có một không điểm cấp $n$ tại $P$, một cực điểm cấp $n$ tại $O$, và không có không điểm hay cực điểm nào khác.

::: definition def:isog-weil-pairing (Cặp ghép Weil)
Cho $P, Q \in E[n]$ đều có cấp $n$, với $Q \notin \langle P \rangle$. **Cặp ghép Weil** của $P$ và $Q$ là
$$ e_n(P, Q) = (-1)^n \frac{f_{n,P}(Q)}{f_{n,Q}(P)} . $$ {#eq:isog-weil}
:::

Vì $Q \notin \langle P \rangle$, điểm $Q$ không phải là không điểm hay cực điểm của thừa số nào trong @eq:isog-miller. Ngoài ra $P \notin \langle Q \rangle$, nên thương này được xác định. Phần 1 của định lý tiếp theo mở rộng $e_n$ ra toàn bộ $E[n]$.

::: theorem thm:isog-weil-properties (Các tính chất của cặp ghép Weil)
Cho $E$ là một đường cong eliptic trên $K$ và $p \nmid n$. Gọi $\mu_n \subseteq \overline{K}^{\times}$ là nhóm các căn bậc $n$ của 1.

1. $e_n$ mở rộng thành một ánh xạ $E[n] \times E[n] \to \mu_n$ song tuyến tính theo $P$ và theo $Q$. Với $P \in E[mn]$ và $Q \in E[n]$, $e_{mn}(P, Q) = e_n(mP, Q)$.
2. $e_n(P, P) = 1$, nên $e_n(Q, P) = e_n(P, Q)^{-1}$.
3. Nếu $e_n(P, Q) = 1$ với mọi $Q \in E[n]$ thì $P = O$. Các giá trị lấp đầy $\mu_n$.
4. Với mọi tự đẳng cấu $\sigma$ của $\overline{K}$ trên $K$, $e_n(\sigma P, \sigma Q) = \sigma(e_n(P, Q))$.
5. Nếu $\phi : E \to E'$ là một đẳng giống, $P \in E[n]$ và $Q' \in E'[n]$, thì $e'_n(\phi P, Q') = e_n(P, \hat{\phi}Q')$. Đặc biệt $e_n(\alpha P, \alpha Q) = e_n(P, Q)^{\deg \alpha}$ với $\alpha \in \operatorname{End}(E)$.
:::

::: proof
Phần 4 suy ra từ định nghĩa. Các hệ số của $E$ nằm trong $K$, nên $\sigma$ biến các đường thẳng ứng với $P$ thành các đường thẳng ứng với $\sigma P$. Do đó $f_{n,\sigma P}(\sigma Q) = \sigma(f_{n,P}(Q))$, và điều tương tự đúng khi hoán đổi $P$ và $Q$.

Khẳng định thứ hai của phần 5 suy ra từ khẳng định thứ nhất: $e_n(\alpha P, \alpha Q) = e_n(P, \hat{\alpha}\alpha Q) = e_n(P, Q)^{\deg \alpha}$, theo tính song tuyến tính. Khẳng định thứ hai của phần 3 suy ra từ khẳng định thứ nhất. Lấy một cơ sở $P_1, Q_1$ của $E[n]$ và đặt $\zeta = e_n(P_1, Q_1)$. Theo các phần 1 và 2, mọi giá trị đều là $\zeta^{ad - bc}$ với các số nguyên $a, b, c, d$ nào đó, nên ảnh là $\langle \zeta \rangle$, giả sử có cấp $m$. Khi đó $e_n(mP, Q) = e_n(P, Q)^m = 1$ với mọi $Q$, nên $mP = O$ với mọi $P \in E[n]$, và $m = n$. Trong phần 2, khẳng định thứ hai suy ra từ khẳng định thứ nhất bằng cách khai triển $e_n(P + Q, P + Q) = 1$.

Ta trích dẫn phần 1 và các khẳng định thứ nhất của các phần 2, 3 và 5 từ [@silverman2009, Propositions III.8.1 and III.8.2] và [@washington2008, Theorem 11.7]. Ở đó cặp ghép của $S$ và $T$ là $g(X + S)/g(X)$, với một hàm $g$ thỏa $g(X)^n = f_{n,T}(nX)$. Nó là @eq:isog-weil hoặc nghịch đảo của nó [@miller2004], và các khẳng định được trích dẫn đúng cho cả hai.
:::

Với tự đồng cấu Frobenius của một đường cong trên $\mathbb{F}_q$, phần 5 cho $e_n(\varphi P, \varphi Q) = e_n(P, Q)^{\deg \varphi} = e_n(P, Q)^q$. Cùng với tính song tuyến tính và phần 3, đây chính là điều mà @thm:ecff-structure đã dùng.

::: algorithm alg:isog-miller (Cặp ghép Weil bằng các hàm Miller)
Đầu vào: $P, Q \in E[n]$ có cấp $n$ với $Q \notin \langle P \rangle$.
1. với $(A, B)$ lần lượt là $(P, Q)$ và $(Q, P)$:
2. | $h \gets 1$; $R \gets A$
3. | với $i = 1, \dots, n - 1$: $h \gets h \cdot \ell_{R,A}(B)/v_{R + A}(B)$; $R \gets R + A$
4. | ghi lại $h$ làm $f_{n,A}(B)$
5. trả về $(-1)^n f_{n,P}(Q)/f_{n,Q}(P)$
:::

Vòng lặp cần $n - 1$ bước. Thuật toán gốc của Miller đi theo các chữ số nhị phân của $n$ và cần $O(\log n)$ bước [@miller2004], điều này làm cho tấn công MOV của Chương 7 khả thi trong thực tế.

```go file=examples/T4/isogeny/miller.go region=miller
// MillerF returns f_{n,P}(Q), where f_{1,P} = 1 and f_{i+1,P} =
// f_{i,P} l_{iP,P}/v_{(i+1)P}. The divisor of f_{n,P} is n(P) - n(O)
// when nP = O.
func MillerF[E any](c *ellcurve.Curve[E], n int, P, Q ellcurve.Point[E]) (E, error) {
    F := c.F
    val, R := F.One(), P
    for i := 1; i < n; i++ {
        if R.Inf {
            return val, ErrOrder
        }
        s, err := step(c, R, P, Q)
        if err != nil {
            return val, err
        }
        if F.Equal(s, F.Zero()) {
            return val, ErrDependent
        }
        val = F.Mul(val, s)
        if R, err = c.Add(R, P); err != nil {
            return val, err
        }
    }
    if !R.Inf {
        return val, ErrOrder
    }
    return val, nil
}

```

Xét $y^2 = x^3 + 2$ trên $\mathbb{F}_7$. Nó có 9 điểm $O$, $(0, 3)$, $(0, 4)$, $(3, 1)$, $(3, 6)$, $(5, 1)$, $(5, 6)$, $(6, 1)$ và $(6, 6)$, và mỗi điểm có cấp chia hết 3, nên $E(\mathbb{F}_7) = E[3]$. Đặt $P = (0, 3)$ và $Q = (3, 1)$, nên $P + Q = (6, 1)$. Vì $2P = -P$, ta có $\ell_{2P,P} = v_{2P}$, nên $f_{3,P} = \ell_{P,P}$ là tiếp tuyến tại $P$. Hệ số góc tại đó là $3x_P^2/(2y_P) = 0$, nên $f_{3,P} = y - 3$. Tiếp tuyến tại $Q$ có hệ số góc $27/2 = 3$, nên $f_{3,Q} = y - 3x + 1$. Khi đó
$$ e_3(P, Q) = - \frac{f_{3,P}(Q)}{f_{3,Q}(P)} = - \frac{1 - 3}{3 - 0 + 1} = \frac{2}{4} = 4 , $$
là một căn bậc ba nguyên thủy của 1 trong $\mathbb{F}_7$. Theo tính song tuyến tính, $e_3(aP + bQ, cP + dQ) = 4^{ad - bc}$, và @fig:isog-weil cho thấy các giá trị trên ba điểm.

::: figure fig:isog-weil {fig=t4-isog-weil width=0.55}
Các giá trị $e_3(S, T)$ trên $y^2 = x^3 + 2$ trên $\mathbb{F}_7$, với $S$ và $T$ lấy trong $P = (0, 3)$, $Q = (3, 1)$ và $P + Q = (6, 1)$. Đường chéo chứa 1, và sáu ô còn lại là $4$ và $2$, mỗi giá trị ba ô.
:::

::: proposition prop:isog-roots-of-unity (Điểm xoắn kéo theo các căn của đơn vị)
Nếu $E[n] \subseteq E(K)$ với $p \nmid n$ thì $\mu_n \subseteq K$. Vậy $E[n] \not\subseteq E(\mathbb{Q})$ với $n \geq 3$, và $n \mid q - 1$ khi $E[n] \subseteq E(\mathbb{F}_q)$ và $p \nmid n$.
:::

Chứng minh là @exr:isog-roots-of-unity. Trong ví dụ trên, $3 \mid 7 - 1$.

## Môđun Tate

Cho $\ell \neq p$ là một số nguyên tố. Ánh xạ $\ell : E[\ell^{k+1}] \to E[\ell^k]$ là toàn ánh, vì $E[\ell^{k+1}] \cong (\mathbb{Z}/\ell^{k+1})^2$.

::: definition def:isog-tate-module (Môđun Tate)
**Môđun Tate** của $E$ tại $\ell$ là giới hạn ngược
$$ T_\ell(E) = \varprojlim E[\ell^k] = \{ (P_1, P_2, \dots) : P_k \in E[\ell^k], \ \ell P_{k+1} = P_k \} , $$
với phép cộng theo từng tọa độ. Nó là một $\mathbb{Z}_\ell$-môđun: với $c = (c_k)$ trong $\mathbb{Z}_\ell = \varprojlim \mathbb{Z}/\ell^k$, đặt $c(P_k) = (c_kP_k)$.
:::

Chọn một cơ sở $P_1, Q_1$ của $E[\ell]$. Khi đã có một cơ sở $P_k, Q_k$ của $E[\ell^k]$, chọn $P_{k+1}, Q_{k+1}$ với $\ell P_{k+1} = P_k$ và $\ell Q_{k+1} = Q_k$, nên $\ell^kP_{k+1} = P_1$ và $\ell^kQ_{k+1} = Q_1$. Nhóm $H$ do chúng sinh ra có ảnh là toàn bộ $E[\ell^k]$ và chứa hạt nhân $E[\ell]$, nên $\#H = \ell^{2k + 2}$ và $H = E[\ell^{k+1}]$. Với các cơ sở tương thích này, $(c_k, d_k) \mapsto (c_kP_k + d_kQ_k)$ là một đẳng cấu $\mathbb{Z}_\ell^2 \to T_\ell(E)$. @fig:isog-tate-tower vẽ ba nhóm đầu tiên với $\ell = 2$.

::: figure fig:isog-tate-tower {fig=t4-isog-tate-tower width=0.9}
Các nhóm $E[2]$, $E[4]$ và $E[8]$ đứng sau $T_2(E)$, dưới dạng các lưới gồm 4, 16 và 64 chấm, trong đó $(a, b)$ chỉ $aP_k + bQ_k$. Hai mũi tên là phép nhân với 2. Trong mỗi lưới, 4 chấm được tô màu tạo thành $E[2]$.
:::

Bây giờ cho $E$ được định nghĩa trên $\mathbb{Q}$ và $\sigma$ thuộc nhóm Galois tuyệt đối $G_{\mathbb{Q}}$ của @sec:igal-absolute. Nó giao hoán với luật nhóm, nên nó tác động lên $T_\ell(E)$ bằng các ánh xạ $\mathbb{Z}_\ell$-tuyến tính. Ma trận của nó trong cơ sở trên, với các ảnh làm cột, là $\rho_\ell(\sigma) \in \operatorname{GL}_2(\mathbb{Z}_\ell)$.

::: proposition prop:isog-galois-gl2 (Biểu diễn Galois trên môđun Tate)
Ánh xạ $\rho_\ell : G_{\mathbb{Q}} \to \operatorname{GL}_2(\mathbb{Z}_\ell)$ là một đồng cấu. Nó liên tục đối với tôpô Krull của @def:igal-krull và tôpô $\ell$-adic, và $\det \rho_\ell = \chi_\ell$. Ở đây đặc trưng chia đường tròn $\chi_\ell$ là phép hạn chế $G_{\mathbb{Q}} \to \operatorname{Gal}(\mathbb{Q}(\zeta_{\ell^\infty})/\mathbb{Q})$, tiếp theo là đẳng cấu lên $\mathbb{Z}_\ell^{\times}$ của @thm:igal-cyclotomic.
:::

::: proof
Tác động là bởi các tự đẳng cấu nhóm, nên $\rho_\ell$ là một đồng cấu. Các nhóm con mở cơ bản của $\operatorname{GL}_2(\mathbb{Z}_\ell)$ là các nhóm ma trận đồng dư với $I$ modulo $\ell^k$. Nghịch ảnh của chúng là $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}(E[\ell^k]))$, nhóm này mở theo nghĩa của @def:igal-krull, vì $\mathbb{Q}(E[\ell^k])$ là mở rộng hữu hạn và Galois theo @prop:ctor-galois-torsion.

Đặt $\zeta_k = e_{\ell^k}(P_k, Q_k)$, một căn bậc $\ell^k$ nguyên thủy của 1 theo phần 3 của @thm:isog-weil-properties. Nếu $\sigma P_k = aP_k + cQ_k$ và $\sigma Q_k = bP_k + dQ_k$, các phần 1, 2 và 4 cho
$$ \sigma(\zeta_k) = e_{\ell^k}(aP_k + cQ_k, \ bP_k + dQ_k) = \zeta_k^{ad - bc} . $$
Theo hai khẳng định của phần 1, $\zeta_{k+1}^\ell = e_{\ell^{k+1}}(P_{k+1}, Q_k) = e_{\ell^k}(P_k, Q_k) = \zeta_k$. Vậy $\det \rho_\ell(\sigma)$ là phần tử của $\mathbb{Z}_\ell^{\times}$ mà qua đó $\sigma$ tác động lên mọi căn bậc lũy thừa của $\ell$ của 1, tức là $\chi_\ell(\sigma)$.
:::

::: check chk:isog-weil
1. Trong ví dụ trên $\mathbb{F}_7$, hãy tìm $e_3(2P, Q)$ và $e_3(P + Q, P - Q)$.
2. Có thể có $E[4] \subseteq E(\mathbb{F}_{13})$ không? Có thể có $E[4] \subseteq E(\mathbb{F}_{11})$ không?
3. $\det \rho_\ell(c)$ bằng bao nhiêu với phép liên hợp phức $c$?
:::
