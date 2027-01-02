---
title: "Môđun tầm thường về đối đồng điều"
source: content/T6-class-field-theory/01-tate-cohomology/08-tcoh-cohomologically-trivial.md
source_hash: "0415b8fb"
translator: agent
reviewed_by: ""
---

Các môđun cảm sinh không có nhóm Tate khác $0$, trên $G$ và trên mọi nhóm con. Lý thuyết trường lớp gặp thêm các môđun loại này, chẳng hạn nhóm các phần tử khả nghịch của một mở rộng không phân nhánh của các trường địa phương trong Chương 3. Mục này cho một phép thử chỉ dùng hai bậc, $1$ và $2$. Chương 2 dùng phép thử này cho định lý của Tate.

Trong mục này $G$ là một nhóm hữu hạn.

::: definition def:tcoh-cohom-trivial (Môđun tầm thường về đối đồng điều) {lean="none: Mathlib không có đối đồng điều Tate trên các nhóm con với định nghĩa này"}
Một $G$-môđun $M$ là một **môđun tầm thường về đối đồng điều** (cohomologically trivial module) khi $\widehat{H}^q(H, M) = 0$ với mọi $q \in \mathbb{Z}$ và mọi nhóm con $H$ của $G$.
:::

Các môđun cảm sinh là tầm thường về đối đồng điều theo @prop:tcoh-induced-trivial. Nhóm cộng của một mở rộng Galois hữu hạn $L/K$ với nhóm $G$ là tầm thường về đối đồng điều theo @cor:tcoh-additive. Một môđun con hoặc một môđun thương của một môđun tầm thường về đối đồng điều không nhất thiết có tính chất đó. Môđun con $\mathbb{Z} \subseteq \mathbb{Z}[G]$ có $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/\lvert G \rvert$. Môđun thương $J_G = \mathbb{Z}[G]/\mathbb{Z}N_G$ có $\widehat{H}^{-1}(G, J_G) \cong \widehat{H}^0(G, \mathbb{Z})$ theo @prop:tcoh-shift.

::: pitfall pit:tcoh-all-subgroups (Cần mọi nhóm con)
Riêng các nhóm trên $G$ không quyết định được. Cho $G$ là nhóm cyclic cấp $6$ với phần tử sinh $\sigma$, và cho $M = \mathbb{Z}/3$ với $\sigma m = -m$. Trên $G$: nếu $-m = m$, thì $2m = 0$ và $m = 0$, nên $M^G = 0$ và $\widehat{H}^0(G, M) = 0$. Ánh xạ $\sigma - 1$ là phép nhân với $-2$, là song ánh trên $\mathbb{Z}/3$, nên $(\sigma - 1)M = M$ và $\widehat{H}^1(G, M) = 0$. Theo @thm:tcoh-periodic, mọi nhóm Tate của $M$ trên $G$ đều bằng $0$. Nhưng nhóm con $H = \langle \sigma^2 \rangle$ cấp $3$ tác động bằng tác động tầm thường, nên $\widehat{H}^0(H, M) = M/3M \cong \mathbb{Z}/3$. Vậy $M$ không tầm thường về đối đồng điều.
:::

## Định lý với hai bậc

::: theorem thm:tcoh-vanishing (Hai bậc là đủ) {lean="none: Mathlib không có đối đồng điều Tate trên các nhóm con và không có tiêu chuẩn như vậy"}
Cho $M$ là một $G$-môđun sao cho $H^1(H, M) = 0$ và $H^2(H, M) = 0$ với mọi nhóm con $H$ của $G$. Khi đó $M$ là tầm thường về đối đồng điều.
:::

::: proof
Kế hoạch trong bốn dòng:

1. Với một $p$-nhóm $G$ và $q \geq 1$: quy nạp theo $\lvert G \rvert$, với một nhóm con chuẩn tắc $H$ có chỉ số $p$, ánh xạ nâng và ánh xạ hạn chế, và tính tuần hoàn cho $G/H$.
2. Với một $p$-nhóm $G$ và $q = 0$: một phần tử của $M^G$ là một chuẩn từ $M^H$, và một phần tử của $M^H$ là một chuẩn từ $M$.
3. Với một $G$ bất kỳ và $q \geq 0$: hạn chế về các nhóm con Sylow nhờ @cor:tcoh-sylow.
4. Với $q < 0$: môđun $I_G \otimes M$ thỏa mãn cùng điều kiện, và nó chuyển mỗi bậc lên một.

Ta đi theo con đường của [@milne2020, Chapter II, Theorem 3.10], nơi dùng một nhóm giải được thay cho một $p$-nhóm. Giả thiết về $M$ được truyền cho mỗi nhóm con $K$ của $G$, vì các nhóm con của $K$ là các nhóm con của $G$. Nhắc lại rằng $\widehat{H}^q = H^q$ với $q \geq 1$ (@prop:tcoh-agree).

*Bước 1.* Cho $G$ là một $p$-nhóm. Ta chứng minh $\widehat{H}^q(G, M) = 0$ với $q \geq 1$ và với $q = 0$, bằng quy nạp theo $\lvert G \rvert$. Với $\lvert G \rvert = 1$, mọi nhóm Tate đều bằng $0$. Cho $\lvert G \rvert > 1$. Theo @prop:jh-p-group-series, $G$ có một nhóm con chuẩn tắc $H$ có chỉ số $p$. Theo giả thiết quy nạp, $\widehat{H}^q(H, M) = 0$ với $q \geq 0$. Vậy @prop:tcoh-inf-res áp dụng được ở mọi bậc $q \geq 1$, và nó cho các dãy khớp
$$ 0 \to H^q(G/H, M^H) \xrightarrow{\ \operatorname{inf}\ } H^q(G, M) \to H^q(H, M) = 0 . $$
Vậy $H^q(G/H, M^H) \cong H^q(G, M)$ với $q \geq 1$. Với $q = 1$ và $q = 2$, vế phải bằng $0$ theo giả thiết. Nhóm $G/H$ là cyclic, nên theo @thm:tcoh-periodic mọi nhóm Tate của nó với giá trị trong $M^H$ đều bằng $0$. Do đó $H^q(G, M) = 0$ với mọi $q \geq 1$.

*Bước 2.* Vẫn với $p$-nhóm $G$ này, cho $x \in M^G$. Nhóm $G/H$ tác động lên $M^H$, và $\widehat{H}^0(G/H, M^H) = 0$ theo Bước 1. Vậy có $y \in M^H$ với $x = N_{G/H}y = \sum_{gH \in G/H} gy$. Vì $\widehat{H}^0(H, M) = 0$ theo giả thiết quy nạp, có $z \in M$ với $y = N_Hz$. Khi đó $N_Gz = N_{G/H}N_Hz = x$. Vậy $\widehat{H}^0(G, M) = 0$. Điều này hoàn tất phép quy nạp.

*Bước 3.* Cho $G$ là một nhóm hữu hạn bất kỳ và $q \geq 0$. Với mỗi số nguyên tố $p$, cho $G_p$ là một $p$-nhóm con Sylow. Cặp $(G_p, M)$ thỏa mãn giả thiết, nên $\widehat{H}^q(G_p, M) = 0$ theo các Bước 1 và 2. Theo @cor:tcoh-sylow, $\widehat{H}^q(G, M) = 0$. Điều tương tự đúng với mọi nhóm con của $G$ thay cho $G$.

*Bước 4.* Cho $M' = I_G \otimes M$. Với mỗi nhóm con $K$ của $G$, @prop:tcoh-shift cho
$$ H^1(K, M') \cong \widehat{H}^0(K, M) = 0 , \qquad H^2(K, M') \cong H^1(K, M) = 0 , $$
trong đó $\widehat{H}^0(K, M)$ bằng $0$ theo Bước 3 cho $K$. Vậy $M'$ thỏa mãn giả thiết của định lý. Ta chứng minh bằng quy nạp theo $k \geq 0$ rằng $\widehat{H}^{-k}(K, M) = 0$ với mọi nhóm hữu hạn $G$, mọi môđun $M$ thỏa mãn giả thiết, và mọi nhóm con $K$. Với $k = 0$, đây là Bước 3. Nếu điều này đúng với $k$, thì $\widehat{H}^{-k-1}(K, M) \cong \widehat{H}^{-k}(K, M') = 0$ theo @prop:tcoh-shift và trường hợp $k$ cho $M'$.
:::

Chứng minh cho thấy mỗi bậc đến từ đâu. Các bậc $q \geq 1$ đến từ ánh xạ nâng và ánh xạ hạn chế. Bậc $0$ đến từ các chuẩn, trong hai bước. Các bậc âm đến từ phép dịch chuyển số chiều với $I_G \otimes M$. Ở mỗi bước, chỉ $H^1$ và $H^2$ của các nhóm con tham gia.

::: corollary cor:tcoh-vanishing-shift (Một dãy với môđun ở giữa tầm thường về đối đồng điều) {lean="none: Mathlib không có đối đồng điều Tate trên các nhóm con"}
Cho $0 \to A \to B \to C \to 0$ là một dãy khớp các $G$-môđun với $B$ tầm thường về đối đồng điều. Khi đó các đồng cấu nối $\widehat{H}^q(H, C) \to \widehat{H}^{q+1}(H, A)$ là đẳng cấu với mọi $q$ và mọi nhóm con $H$. Nếu $H^1(H, C) = H^2(H, C) = 0$ với mọi $H$, thì $C$ là tầm thường về đối đồng điều.
:::

::: proof
Khẳng định thứ nhất suy ra từ dãy khớp dài @thm:tcoh-long-exact trên $H$, trong đó các nhóm của $B$ bằng $0$. Khẳng định thứ hai là @thm:tcoh-vanishing cho $C$.
:::

## Một dạng mạnh hơn

::: remark rem:tcoh-nakayama-tate (Hai bậc kề nhau)
Hai bậc không nhất thiết là $1$ và $2$. Với mỗi số nguyên tố $p$, cho $G_p$ là một $p$-nhóm con Sylow của $G$. Khi đó $M$ là tầm thường về đối đồng điều khi và chỉ khi với mỗi $p$ có một $i \in \mathbb{Z}$ với $\widehat{H}^i(G_p, M) = \widehat{H}^{i+1}(G_p, M) = 0$ [@sharifi2026, Theorem 1.11.11]. Ta không chứng minh các phát biểu này, và không chứng minh nào trong tập này dùng chúng.
:::

::: check chk:tcoh-cohomologically-trivial
1. Cho $G$ là nhóm cyclic cấp $p$. Chỉ ra rằng $M$ là tầm thường về đối đồng điều khi và chỉ khi $\widehat{H}^0(G, M) = \widehat{H}^1(G, M) = 0$.
2. Cho $M$ là tầm thường về đối đồng điều. Chỉ ra rằng $I_G \otimes M$ và $J_G \otimes M$ là tầm thường về đối đồng điều.
3. Bước nào của chứng minh @thm:tcoh-vanishing dùng việc $G/H$ là cyclic, và bước nào dùng việc $G$ là một $p$-nhóm?
:::
