---
title: Lập luận Frattini
source: content/A3-groups/05-sylow/06-syl-frattini.md
source_hash: "d7acbc7e"
translator: agent
reviewed_by: ""
---

Định lý thứ hai có một hệ quả ngắn với nhiều ứng dụng. Cho $H$ là một nhóm con chuẩn tắc của $G$ và $P$ là một nhóm con Sylow của $H$. Phép liên hợp bởi một phần tử của $G$ đưa $P$ tới một nhóm con Sylow khác của $H$, và một phần tử của $H$ có thể đưa nó trở lại. Vậy mỗi phần tử của $G$ là tích của một phần tử của $H$ với một phần tử chuẩn hóa $P$.

::: proposition prop:syl-frattini (Lập luận Frattini)
Cho $G$ là một nhóm hữu hạn, $H$ là một nhóm con chuẩn tắc của $G$ và $P$ là một $p$-nhóm con Sylow của $H$. Khi đó
$$ G = H \, N_G(P) = \{ hx : h \in H, \ x \in N_G(P) \} . $$ {#eq:syl-frattini}
:::

::: proof
Cho $g \in G$. Vì $H$ chuẩn tắc, $gPg^{-1} \subseteq gHg^{-1} = H$. Nó có cùng cấp với $P$, nên nó là một $p$-nhóm con Sylow của $H$. Theo @thm:syl-second, áp dụng trong nhóm $H$, có $h \in H$ với $gPg^{-1} = hPh^{-1}$. Khi đó $(h^{-1}g) P (h^{-1}g)^{-1} = P$, nên $x = h^{-1}g$ nằm trong $N_G(P)$, và $g = hx$.
:::

::: lean prop:syl-frattini
:::

::: example ex:syl-frattini-s4 (Lập luận Frattini trong S4)
Cho $G = S_4$ và $H = A_4$, nhóm con chuẩn tắc có chỉ số 2. Lấy $P = \langle (1\ 2\ 3) \rangle$, một 3-nhóm con Sylow của $A_4$. Chuẩn hóa tử của nó trong $S_4$ là bản sao của $S_3$ gồm các hoán vị giữ cố định 4, vì một hoán vị chuẩn hóa $P$ phải giữ nguyên tập $\{1, 2, 3\}$ các điểm mà $P$ di chuyển. Giao $A_4 \cap S_3$ chính là $P$, có cấp 3. Theo công thức tích (@prop:cos-product-formula),
$$ |A_4 \, S_3| = \frac{12 \cdot 6}{3} = 24 = |S_4| , $$
nên $S_4 = A_4 \, N_{S_4}(P)$, như lập luận Frattini khẳng định (@fig:syl-frattini).
:::

::: figure fig:syl-frattini {fig=a3-syl-frattini width=0.55}
Các nhóm con trong lập luận Frattini. Nhóm con chuẩn tắc $H$ và chuẩn hóa tử $N_G(P)$ cùng nhau cho toàn bộ $G$. Giao của chúng là $N_H(P)$, và $P$ nằm trong cả hai. Với $G = S_4$, $H = A_4$ và $P = \langle (1\ 2\ 3) \rangle$, chuẩn hóa tử là một bản sao của $S_3$, và $|A_4 S_3| = 12 \cdot 6 / 3 = 24$.
:::

## Chuẩn hóa tử của các nhóm con Sylow

::: proposition prop:syl-normalizer-self (Chuẩn hóa tử của một chuẩn hóa tử)
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$, và đặt $N = N_G(P)$. Khi đó $N_G(N) = N$.
:::

::: proof
Đặt $M = N_G(N)$. Khi đó $N$ chuẩn tắc trong $M$, và $P$ là một $p$-nhóm con Sylow của $N$, vì $P \subseteq N$ và $|N|$ chia hết $|G|$. Theo @prop:syl-frattini, áp dụng cho nhóm $M$ và nhóm con chuẩn tắc $N$ của nó, ta được $M = N \, N_M(P)$. Nhưng $N_M(P) \subseteq N_G(P) = N$. Vậy $M = N N \subseteq N$, và vì luôn có $N \subseteq M$, ta được $M = N$.
:::

::: lean prop:syl-normalizer-self
:::

Vậy chuẩn hóa tử của một nhóm con Sylow là chuẩn hóa tử của chính nó. Trong $S_4$, chuẩn hóa tử của một 2-nhóm con Sylow là chính nhóm con đó, một bản sao của $D_4$, và chuẩn hóa tử của $\langle (1\ 2\ 3) \rangle$ là $S_3$, mà chuẩn hóa tử của nó lại là $S_3$. @exr:syl-normalizer-overgroup mở rộng khẳng định này cho mọi nhóm con chứa $N_G(P)$.

Lập luận này mang tên [Giovanni Frattini]{.idx}, người đã dùng nó trong một bài báo năm 1885. Nó là một bước chuẩn trong nghiên cứu các nhóm hữu hạn mỗi khi xuất hiện một nhóm con Sylow của một nhóm con chuẩn tắc.

::: check chk:syl-frattini
1. Trong @ex:syl-frattini-s4, hãy viết phép chuyển vị $(1\ 4)$ dưới dạng $hx$ với $h \in A_4$ và $x \in S_3$.
2. Cho $H$ là một nhóm con chuẩn tắc của $G$ có một $p$-nhóm con Sylow chuẩn tắc $P$. Chứng tỏ rằng $P$ chuẩn tắc trong $G$.
3. @prop:syl-frattini nói gì khi $H = G$?
:::
