---
title: "Các nhóm p-giải được"
source: content/A15-finite-group-theory/07-fitting-subgroups/06-gfit-p-solvable.md
source_hash: "c0c424f3"
translator: agent
reviewed_by: ""
---

Nếu ta chỉ quan tâm đến một số nguyên tố $p$, một nhóm có thể giống như một nhóm giải được dù nó không giải được. Trong $A_5$, số nguyên tố 7 không có vai trò gì. Trong một nhóm như $A_5 \times S_4$ với $p = 7$, không có gì để nói. Đáng chú ý hơn là các nhóm mà trong đó số nguyên tố $p$ có xuất hiện, nhưng không bao giờ ở bên trong một mảnh đơn không abel. Với các nhóm này, $p$-lõi kiểm soát nhóm còn mạnh hơn cả $F(G)$.

## Hai loại bước

Một nhóm hữu hạn có cấp nguyên tố cùng nhau với $p$ là một *$p'$-nhóm*. Tích của hai $p'$-nhóm con chuẩn tắc là một $p'$-nhóm con chuẩn tắc, vì $|MN|$ là ước của $|M| \cdot |N|$. Vậy $G$ có một $p'$-nhóm con chuẩn tắc lớn nhất. Ta viết $O_{p'}(G)$.

::: definition def:gfit-p-solvable (Nhóm p-giải được) {lean="none: không có trong Mathlib"}
Cho $p$ là một số nguyên tố. Một nhóm hữu hạn $G$ là một **nhóm p-giải được** nếu nó có một dãy
$$
1 = G_0 \le G_1 \le \dots \le G_n = G
$$ {#eq:gfit-p-series}
các nhóm con chuẩn tắc của $G$ sao cho mỗi thương $G_i/G_{i-1}$ là một $p$-nhóm hoặc một $p'$-nhóm.
:::

Mọi nhóm giải được đều $p$-giải được với mỗi $p$: lấy một dãy chính. Nhóm $A_5 \times \mathbb{Z}/7$ là $7$-giải được và không giải được. Nhóm $S_5$ không $2$-giải được, vì $A_5$ sẽ phải là một bước. Nếu ta lấy giao của dãy với một nhóm con, hoặc lấy ảnh của dãy trong một nhóm thương, thì các bước vẫn là các $p$-nhóm hoặc các $p'$-nhóm. Vậy các nhóm con và các thương của các nhóm $p$-giải được là $p$-giải được. Với một nhóm con $H$, ta lấy giao với $H$, và $H \cap G_i$ chuẩn tắc trong $H$.

Cho $N$ là một nhóm con chuẩn tắc tối tiểu của một nhóm $p$-giải được $G$. Cho $i$ là số nhỏ nhất với $N \cap G_i \ne 1$. Khi đó $N \cap G_i = N$ và $N \cap G_{i-1} = 1$, nên $N$ nhúng vào $G_i/G_{i-1}$. Vậy
$$
\text{một nhóm con chuẩn tắc tối tiểu của một nhóm } p\text{-giải được là một } p\text{-nhóm hoặc một } p'\text{-nhóm.}
$$ {#eq:gfit-p-minimal}
Nói riêng, $O_p(G) \ne 1$ hoặc $O_{p'}(G) \ne 1$, nếu $G \ne 1$.

Bây giờ ta có thể đi lên bằng những bước lớn nhất có thể. Cho $O_{p',p}(G)$ là nghịch ảnh trong $G$ của $O_p(G/O_{p'}(G))$. Phía trên nó, ta lại lấy $p'$-nhóm con chuẩn tắc lớn nhất của nhóm thương, và cứ thế tiếp tục. Trong một nhóm $p$-giải được, dãy này đi tới $G$.

::: example ex:gfit-order-72 (Nhóm $A_4 \times S_3$)
Cho $G = A_4 \times S_3$, một nhóm cấp 72, và viết $A_3 = \langle (1\ 2\ 3) \rangle$ cho nhóm con chuẩn tắc cấp 3 trong $S_3$.

*Số nguyên tố 2.* Nhóm con chuẩn tắc cấp lẻ lớn nhất là $1 \times A_3$. Thương là $A_4 \times \mathbb{Z}/2$, và 2-lõi của nó là $V_4 \times \mathbb{Z}/2$ cấp 8. Vậy $O_{2',2}(G) = V_4 \times S_3$ có cấp 24. Bước tiếp theo có cấp 3 và đi tới $G$.

*Số nguyên tố 3.* Bây giờ $O_{3'}(G) = V_4 \times 1$. Thương là $\mathbb{Z}/3 \times S_3$, và 3-lõi của nó có cấp 9. Vậy $O_{3',3}(G) = A_4 \times A_3$ có cấp 36. Bước cuối cùng có cấp 2. @fig:gfit-p-solvable cho thấy cả hai dãy.
:::

::: figure fig:gfit-p-solvable {fig=a15-gfit-p-solvable width=0.8}
Hai dãy của $A_4 \times S_3$, với $p = 2$ ở bên trái và $p = 3$ ở bên phải. Các con số bên cạnh các đường là cấp của các bước. Các bước là $p$-nhóm được vẽ bằng đường đậm.
:::

## Bổ đề Hall-Higman

Trong thương $\bar{G} = G/O_{2'}(G) = A_4 \times \mathbb{Z}/2$ của ví dụ, 2-lõi $V_4 \times \mathbb{Z}/2$ là tâm hóa tử của chính nó. Đây là một sự kiện tổng quát.

::: theorem thm:gfit-hall-higman (Hall và Higman) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm $p$-giải được.

1. Nếu $O_{p'}(G) = 1$, thì $C_G(O_p(G)) \le O_p(G)$.
2. Trong trường hợp tổng quát, cho $P$ là một $p$-nhóm con Sylow của $O_{p',p}(G)$. Khi đó $C_G(P) \le O_{p',p}(G)$.
:::

Chứng minh của phần 1 lại là lập luận của @thm:gfit-solvable. Trường hợp mới là khi $M/Z$ là một $p'$-nhóm. Khi đó $M$ tách ra, và $p'$-phần của nó sẽ là một $p'$-nhóm con chuẩn tắc của $G$.

::: proof
*Phần 1.* Cho $P = O_p(G)$, $C = C_G(P)$ và $Z = C \cap P$. Chúng là các nhóm con chuẩn tắc của $G$, và $Z$ nằm trong tâm của $C$. Giả sử $C \ne Z$, và cho $M/Z$ là một nhóm con chuẩn tắc tối tiểu của $G/Z$ nằm trong $C/Z$. Nhóm $G/Z$ là $p$-giải được, nên theo @eq:gfit-p-minimal có hai trường hợp.

Nếu $M/Z$ là một $p$-nhóm, thì $M$ là một $p$-nhóm con chuẩn tắc của $G$. Vậy $M \le P$ và $M \le C \cap P = Z$, điều này sai.

Cho $M/Z$ là một $p'$-nhóm. Khi đó $Z$ là một nhóm con chuẩn tắc abel của $M$, và $|Z|$ nguyên tố cùng nhau với $|M/Z|$. Theo @thm:schz-abelian, nó có một phần bù $K$ trong $M$. Vì $Z$ nằm trong tâm của $M$, ta có $M = Z \times K$. Vậy $K$ là tập mọi phần tử của $M$ có cấp nguyên tố cùng nhau với $p$. Nó đặc trưng trong $M$ và chuẩn tắc trong $G$. Do đó $K \le O_{p'}(G) = 1$ và $M = Z$, điều này sai.

*Phần 2.* Cho $\bar{G} = G/O_{p'}(G)$. Đây là một nhóm $p$-giải được với $O_{p'}(\bar{G}) = 1$, vì nghịch ảnh của $O_{p'}(\bar{G})$ là một $p'$-nhóm con chuẩn tắc của $G$. Ảnh của $P$ là $O_p(\bar{G})$, vì $P$ là một $p$-nhóm con Sylow của $O_{p',p}(G)$. Nếu $g$ giao hoán với mọi phần tử của $P$, thì ảnh của nó giao hoán với mọi phần tử của $O_p(\bar{G})$. Theo phần 1, ảnh này nằm trong $O_p(\bar{G})$, nên $g \in O_{p',p}(G)$.
:::

Nếu không có giả thiết rằng $G$ là $p$-giải được, bổ đề sai. Với $G = A_5$ và $p = 2$, cả $O_2(G)$ và $O_{2'}(G)$ đều là $1$, và tâm hóa tử của $1$ là $G$. Điều kiện $O_{p'}(G) = 1$ cũng cần thiết: với $S_3$ và $p = 2$, ta có $O_2(S_3) = 1$.

Với một nhóm giải được $G$ có $O_{p'}(G) = 1$, định lý không nói điều gì mới, vì khi đó $F(G) = O_p(G)$. Với các nhóm $p$-giải được, nó nói nhiều hơn @thm:gfit-bender. Nếu $O_{p'}(G) = 1$, một thành phần sẽ giao hoán với $O_p(G)$ theo @eq:gfit-ef, nên nó sẽ nằm trong $O_p(G)$. Điều này không thể xảy ra với một nhóm hoàn hảo khác $1$. Vậy không có thành phần nào, và $F^*(G) = O_p(G)$.

## Hai nhóm cùng tác động

Cho một $p'$-nhóm $A$ tác động lên một $p$-nhóm $P$. Để thấy rằng tác động là tầm thường, có khi chỉ cần xét một phần nhỏ của $P$. Ta đã biết một kết quả như thế: $A$ tác động như phép đồng nhất lên $P$ nếu nó tác động như thế lên các nhân tử của một dãy $A$-bất biến (@cor:schz-trivial-series). Bổ đề tiếp theo dùng một nhóm thứ hai, là một $p$-nhóm $B$ tác động lên $P$ và giao hoán với $A$. Nếu $A$ giữ cố định các điểm mà $B$ giữ cố định, thì nó giữ cố định tất cả.

::: lemma lem:gfit-thompson (Bổ đề Thompson về $A \times B$) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm hữu hạn và cho nhóm $A \times B$ tác động lên $P$ bằng các tự đẳng cấu, trong đó $A$ là một $p'$-nhóm và $B$ là một $p$-nhóm. Nếu $A$ tác động như phép đồng nhất lên $C_P(B)$, thì $A$ tác động như phép đồng nhất lên $P$.
:::

Chứng minh so sánh hai nhóm con của $P$: hoán tử $[P, A]$ (nhóm con này đo tác động của $A$) và $[P, B]$. Nếu một trong hai nhỏ hơn $P$, ta có thể dùng quy nạp trong nhóm con đó.

::: proof
Ta tính trong tích nửa trực tiếp $P \rtimes (A \times B)$ và quy nạp theo $|P|$. Với $P = 1$ thì không có gì phải chứng minh. Nếu một nhóm con $R$ của $P$ bất biến dưới $A$ và $B$, thì $C_R(B) \le C_P(B)$. Vậy $A$ tác động như phép đồng nhất lên $C_R(B)$, và bổ đề đúng với $R$ theo giả thiết quy nạp nếu $R < P$.

*Trường hợp $[P, A] < P$.* Nhóm $[P, A]$ chuẩn tắc trong $P$ và bất biến dưới $A$. Nó cũng bất biến dưới $B$, vì $B$ giao hoán với $A$ và biến $P$ thành chính nó. Theo giả thiết quy nạp, $A$ tác động như phép đồng nhất lên nó, nên $[[P, A], A] = 1$. Các cấp của $P$ và $A$ nguyên tố cùng nhau và $P$ giải được, nên @thm:schz-coprime-action cho $[[P, A], A] = [P, A]$. Vậy $[P, A] = 1$.

*Trường hợp $[P, A] = P$.* Ta chứng minh rằng trường hợp này không xảy ra. Nhóm $PB$ là một $p$-nhóm nên lũy linh, và $P \ne 1$ chuẩn tắc trong nó. Nếu $[P, PB] = P$, thì $P$ nằm trong mọi số hạng của dãy tâm dưới của $PB$, điều này sai. Vậy $[P, B] \le [P, PB] < P$. Nhóm $[P, B]$ chuẩn tắc trong $P$ và bất biến dưới $B$ và $A$. Theo giả thiết quy nạp, $A$ tác động như phép đồng nhất lên nó:
$$
[[P, B], A] = 1 \quad \text{và} \quad [[B, A], P] = 1 .
$$ {#eq:gfit-ab}
Đẳng thức thứ hai đúng vì $A$ và $B$ giao hoán với nhau. Theo @lem:pgrp-three-subgroups, ta được $[[A, P], B] = 1$. Vì $[A, P] = P$, nhóm $B$ tác động như phép đồng nhất lên $P$. Vậy $C_P(B) = P$, và $A$ tác động như phép đồng nhất lên nó theo giả thiết. Khi đó $[P, A] = 1 \ne P$, mâu thuẫn.
:::

Giả thiết rằng $B$ là một $p$-nhóm chỉ được dùng để có $[P, B] < P$. Giả thiết này là cần. Cho $P = \mathbb{F}_4$ với $p = 2$, và cho $A = B = \mathbb{F}_4^\times$ tác động bằng phép nhân. Tác động của $A \times B$ xác định tốt, vì hai bản sao giao hoán với nhau. Khi đó $C_P(B) = 0$, và $A$ tác động như phép đồng nhất lên nó, nhưng không tác động như phép đồng nhất lên $P$.

## Các nhóm con địa phương

Chuẩn hóa tử của một $p$-nhóm con $R \ne 1$ là một nhóm con $p$-địa phương. Nó thường nhỏ hơn $G$ và dễ nghiên cứu hơn. Trong một nhóm $p$-giải được, $p'$-nhóm con chuẩn tắc lớn nhất của nó không mang lại điều gì mới.

::: theorem thm:gfit-local-core (Các nhóm con địa phương của các nhóm $p$-giải được) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm $p$-giải được và $R$ là một $p$-nhóm con của $G$. Khi đó $O_{p'}(N_G(R)) \le O_{p'}(G)$.
:::

::: proof
Cho $Q = O_{p'}(N_G(R))$. Trước hết ta chứng minh định lý cho trường hợp $O_{p'}(G) = 1$, rồi ta đưa trường hợp tổng quát về trường hợp này.

*Trường hợp $O_{p'}(G) = 1$.* Cả $Q$ và $R$ chuẩn tắc trong $N_G(R)$, và cấp của chúng nguyên tố cùng nhau. Vậy $Q \cap R = 1$, và $Q$ và $R$ giao hoán với nhau (@lem:sdp-commute). Cho $P = O_p(G)$. Nhóm $Q \times R$ tác động lên $P$ bằng phép liên hợp.

Nhóm $C_P(R)$ nằm trong $N_G(R)$, mà $N_G(R)$ chuẩn hóa $Q$. Vậy $[C_P(R), Q] \le Q$. Ta cũng có $[C_P(R), Q] \le P$, vì $P$ chuẩn tắc trong $G$. Vì $P \cap Q = 1$, nhóm $Q$ giao hoán với $C_P(R)$. Theo @lem:gfit-thompson với $A = Q$ và $B = R$, nó giao hoán với $P$. Khi đó @thm:gfit-hall-higman cho $Q \le C_G(P) \le P$. Vậy $Q = 1$.

*Trường hợp tổng quát.* Cho $N = O_{p'}(G)$ và $\bar{G} = G/N$. Ta khẳng định rằng ảnh của $N_G(R)$ trong $\bar{G}$ là $N_{\bar{G}}(\bar{R})$, trong đó $\bar{R} = RN/N$. Cho $H$ là nghịch ảnh của $N_{\bar{G}}(\bar{R})$, tức là chuẩn hóa tử của $RN$ trong $G$. Nhóm $R$ là một $p$-nhóm con Sylow của $RN$, và $RN$ chuẩn tắc trong $H$. Theo lập luận Frattini (@prop:syl-frattini), ta được $H = RN \cdot N_H(R) = N \cdot N_H(R)$. Vậy $H = N \cdot N_G(R)$, và điều này chứng minh khẳng định.

Do đó ảnh $\bar{Q}$ của $Q$ là một $p'$-nhóm con chuẩn tắc của $N_{\bar{G}}(\bar{R})$, và nó nằm trong $O_{p'}(N_{\bar{G}}(\bar{R}))$. Nhóm $\bar{G}$ là $p$-giải được với $O_{p'}(\bar{G}) = 1$. Theo trường hợp thứ nhất, $\bar{Q} = 1$, nên $Q \le N = O_{p'}(G)$.
:::

::: pitfall pit:gfit-local-core (Định lý cần một nhóm $p$-giải được)
Cho $G = S_5$, $p = 2$ và $R = \langle (1\ 2) \rangle$. Khi đó $N_G(R) = \langle (1\ 2) \rangle \times \operatorname{Sym}(\{3, 4, 5\})$, và $O_{2'}(N_G(R)) = \langle (3\ 4\ 5) \rangle$ có cấp 3. Nhưng $O_{2'}(S_5) = 1$. Vậy một nhóm con chuẩn tắc cấp lẻ trong một nhóm con 2-địa phương có thể đến từ một nhóm đơn.
:::

::: check chk:gfit-p-solvable
1. Với những số nguyên tố $p$ nào thì $S_5$ là một nhóm $p$-giải được?
2. Tìm $O_{3'}(S_4)$ và $O_{3',3}(S_4)$, và cấp của bước tiếp theo.
3. Trong $A_4 \times S_3$, cho $R$ được sinh bởi một chuyển vị của $S_3$. Tìm $O_{2'}(N_G(R))$ và so sánh nó với @thm:gfit-local-core.
:::
