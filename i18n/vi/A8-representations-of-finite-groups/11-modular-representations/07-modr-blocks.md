---
title: "Các khối"
source: content/A8-representations-of-finite-groups/11-modular-representations/07-modr-blocks.md
source_hash: "c04f5a37"
translator: agent
reviewed_by: ""
---

Ma trận $C_{S_3, 2} = \operatorname{diag}(2, 1)$ tách thành hai khối, còn $C_{S_4, 2}$ thì không. Sự tách này đến từ tâm của $k[G]$.

## Các khối của k[G]

Một lũy đẳng trung tâm $f \ne 0$ là nguyên thủy nếu nó không là tổng của hai lũy đẳng trung tâm trực giao khác không. Vì $Z(k[G])$ hữu hạn chiều, ta có $1 = f_1 + \dots + f_s$ với các lũy đẳng trung tâm nguyên thủy trực giao $f_i$. Chúng là duy nhất: với một lũy đẳng trung tâm nguyên thủy $f$, mỗi $ff_i$ bằng $0$ hoặc $f$, và cũng bằng $0$ hoặc $f_i$, nên $f$ là một trong các $f_i$.

::: definition def:modr-block (Khối)
Ta gọi **khối của một đại số nhóm** $k[G]$ ứng với $f_i$ là iđêan hai phía $B_i = k[G]f_i$. Khi đó $k[G] = B_1 \times \dots \times B_s$ như các vành.
:::

::: lean def:modr-block
:::

Một môđun $M$ bằng $f_1M \oplus \dots \oplus f_sM$, nên một môđun không phân tích được nằm trong một khối: một $f_i$ tác động trên nó như $1$, và các lũy đẳng còn lại như $0$. Khi đó $f_i$ tác động như $1$ trên mọi nhân tử hợp thành của nó. Vậy mỗi $P_j$ cùng các nhân tử của nó nằm trong một khối, và $C$ là ma trận chéo khối.

Các khối cũng chia $\operatorname{Irr}(G)$. Cho $\rho$ có các ma trận nằm trong $\mathrm{GL}_d(R)$. Một tổng lớp $z_K$ tác động như vô hướng $\omega_\chi(z_K)$ (@def:chor-central-character), và $\rho(z_K)$ có các phần tử trong $R$, nên $\omega_\chi(z_K) \in R$. Rút gọn của $z_K$ là tổng lớp trong $k[G]$, và nó tác động trên $k^d$ như $\theta(\omega_\chi(z_K))$. Các tổng lớp sinh ra $Z(k[G])$, theo chứng minh của @prop:chor-class-sums. Vậy tâm tác động trên $k^d$ bằng các vô hướng, và có đúng một $f_i$ tác động như $1$. Vậy mọi nhân tử hợp thành của $\bar\chi$ nằm trong một khối, và đó là khối của $\chi$.

Với $S_3$ tại $p = 2$ có hai khối, $\{1, \operatorname{sgn}\}$ và $\{\chi_2\}$. Với $S_3$ tại $p = 3$ và $S_4$ tại $p = 2$ có một khối, vì $C$ không chéo khối. Với $S_4$ tại $p = 3$, @fig:modr-blocks cho thấy ba khối: $\{1, \operatorname{sgn}, \chi_2\}$, $\{\chi_3\}$ và $\{\chi_3'\}$.

::: figure fig:modr-blocks {fig=a8-modr-blocks width=0.9}
Các đặc trưng bất khả quy của $S_4$, xếp thành các khối với $p = 2$ và với $p = 3$, cùng các môđun đơn của mỗi khối ở bên dưới khối đó.
:::

## Khuyết không

::: theorem thm:modr-defect-zero (Các khối có khuyết không) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Cho $|G| = p^am$ với $p \nmid m$, và cho $\chi \in \operatorname{Irr}(G)$ với $p^a \mid \chi(1)$. Khi đó $\chi$ là đặc trưng bất khả quy duy nhất trong khối của nó. Rút gọn $\bar\chi$ của nó là môđun đơn và xạ ảnh, và đó là môđun đơn duy nhất của khối.
:::

::: proof
Đặt $n = \chi(1)$ và $e = e_\chi$ của @thm:chor-central-idempotents. Theo @thm:bpq-degree-divides, $n/|G| = 1/b$ với $b \mid m$, nên $p \nmid b$. Các giá trị $\overline{\chi(g)} = \chi(g^{-1})$ nằm trong $\mathbb{Z}[\zeta]$, nên $e \in R[G]$. Cho $\rho$ có các ma trận nằm trong $\mathrm{GL}_n(R)$. Với $X \in M_n(R)$, đặt
$$ a_X = \frac{n}{|G|}\sum_{g \in G}\operatorname{tr}\bigl(\rho(g^{-1})X\bigr)\,g \in R[G] . $$
Theo @thm:chor-fourier-inversion, $\rho(a_X) = X$, và $a_X$ tác động như $0$ trên các biểu diễn bất khả quy khác, nên $a_Xe = a_X$. Vậy $\rho$ biến $R[G]e$ lên $M_n(R)$, và nó đơn ánh vì nó đơn ánh trên $\mathbb{C}[G]e$. Vì $e$ là một lũy đẳng trung tâm, $R[G] = R[G]e \times R[G](1 - e)$. Áp dụng $\theta$ cho các hệ số. Hạt nhân của nó trên $R[G]e$ là $\mathfrak{p}R[G]e$, nên $F[G]\bar e \cong M_n(F)$. Khi đó $k[G] = k[G]\bar e \times k[G](1 - \bar e)$, với $k[G]\bar e \cong M_n(k)$. Tâm của nó là $k\bar e$, nên $\bar e$ nguyên thủy. Vậy $k[G]\bar e$ là một khối có một môđun đơn, với số chiều $n$, và môđun này xạ ảnh vì nó là một hạng tử trực tiếp của $k[G]$. Trên $\bar\chi$, $\bar e$ tác động như $\theta(\rho(e)) = I$, nên $\bar\chi$ là môđun này. Với $\psi \ne \chi$, $e$ tác động như $0$ trên $\psi$, nên $\bar e$ tác động như $0$ trên $\bar\psi$.
:::

Ta nói rằng một khối như vậy có khuyết không. Các ví dụ là $\chi_2$ của $S_3$ tại $p = 2$ và $\chi_3$, $\chi_3'$ của $S_4$ tại $p = 3$. Với $S_5$, có cấp $2^3 \cdot 3 \cdot 5$, @fig:modr-defect cho thấy các bậc: không bậc nào chia hết cho $8$, bậc $6$ chia hết cho $3$, và hai bậc $5$ chia hết cho $5$.

::: figure fig:modr-defect {fig=a8-modr-defect width=0.9}
Bảy bậc $1, 1, 4, 4, 5, 5, 6$ của $S_5$, cùng các lũy thừa đầy đủ $8$, $3$ và $5$ của các số nguyên tố. Một bậc được đánh dấu cho $p$ khi lũy thừa đầy đủ chia hết nó.
:::

## Lý thuyết đi tới đâu

Mỗi khối có một nhóm khuyết, một $p$-nhóm con đo xem khối đó cách khuyết không bao xa. Tương ứng Green ghép các môđun không phân tích được của $G$ có đỉnh $Q$, một $p$-nhóm con, với các môđun không phân tích được của $N_G(Q)$. Các định lý chính của Brauer ghép các khối của $G$ có nhóm khuyết $Q$ cho trước với các khối của $N_G(Q)$ [@alperin1986]. Các công cụ này dẫn tới A26, Biểu diễn của các nhóm hữu hạn kiểu Lie (@fig:modr-map).

::: figure fig:modr-map {fig=a8-modr-map width=0.9}
Từ chương này tới tương ứng Green và các định lý chính của Brauer, rồi tiếp tới A26, Biểu diễn của các nhóm hữu hạn kiểu Lie.
:::

::: check chk:modr-blocks
1. $k[C_p]$ có bao nhiêu khối?
2. Những đặc trưng nào của $A_4$ có khuyết không tại $p = 3$?
3. Vì sao đặc trưng tầm thường không bao giờ có khuyết không khi $p$ chia hết $|G|$?
:::
