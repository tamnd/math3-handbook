---
title: "Hệ Sylow và nhóm con Carter"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/07-schz-systems.md
source_hash: "9f27b395"
translator: agent
reviewed_by: ""
---

Một nhóm lũy linh là tích trực tiếp của các nhóm con Sylow của nó. Trong một nhóm giải được, các nhóm con Sylow không nhất thiết chuẩn tắc, nhưng chúng vẫn khớp với nhau. Ta có thể chọn một nhóm con Sylow cho mỗi số nguyên tố sao cho mọi tích của chúng là nhóm con.

## Hệ Sylow

::: definition def:schz-sylow-system (Hệ Sylow) {lean="none: không có trong Mathlib"}
Cho $p_1, \dots, p_k$ là các số nguyên tố là ước của $|G|$. Một **hệ Sylow** của $G$ là một họ $P_1, \dots, P_k$ các nhóm con sao cho $P_i$ là một $p_i$-nhóm con Sylow và $P_iP_j = P_jP_i$ với mọi $i$ và $j$.
:::

Nếu $H$ và $K$ là các nhóm con với $HK = KH$, thì $HK$ là một nhóm con, và ngược lại. Vậy trong một hệ Sylow, tích của các thành viên bất kỳ là một nhóm con, và thứ tự của các nhân tử không quan trọng. Theo @lem:schz-coprime-index, cấp của tích là tích các cấp của chúng. Điều này cho một nhóm con Hall ứng với mỗi tập số nguyên tố.

::: theorem thm:schz-sylow-system (Các hệ Sylow) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn giải được. Khi đó $G$ có một hệ Sylow. Nếu $P_1, \dots, P_k$ và $Q_1, \dots, Q_k$ là hai hệ Sylow của $G$, thì có một phần tử $g \in G$ thỏa mãn $Q_i = gP_ig^{-1}$ với mọi $i$.
:::

::: proof
Kế hoạch là đổi các nhóm con Sylow lấy các phần bù. Cho $p_i^{a_i}$ là lũy thừa lớn nhất của $p_i$ trong $|G|$, và cho $\mathcal{X}_i$ là tập các $p_i$-phần bù của $G$. Theo @thm:schz-hall, $\mathcal{X}_i \ne \varnothing$, và $G$ hoán vị bắc cầu các thành viên của nó bằng phép liên hợp.

*Từ các phần bù đến một hệ.* Chọn $H_i \in \mathcal{X}_i$ với mỗi $i$. Với một tập $I$ các chỉ số dưới, cho $H_I$ là giao của các $H_i$ với $i \notin I$. Các chỉ số $|G : H_i| = p_i^{a_i}$ đôi một nguyên tố cùng nhau. Theo @lem:schz-coprime-index, dùng nhiều lần, $|G : H_I|$ là tích của các $p_i^{a_i}$ với $i \notin I$. Vậy $H_I$ có cấp $\prod_{i \in I} p_i^{a_i}$. Nói riêng, $P_i = H_{\{i\}}$ là một $p_i$-nhóm con Sylow. Với $i \ne j$, tập $P_iP_j$ nằm trong $H_{\{i, j\}}$ và có $p_i^{a_i}p_j^{a_j}$ phần tử. Vậy $P_iP_j = H_{\{i, j\}} = P_jP_i$. Do đó $P_1, \dots, P_k$ là một hệ Sylow.

*Từ một hệ đến các phần bù.* Cho $P_1, \dots, P_k$ là một hệ Sylow. Tích $H_i$ của tất cả các $P_j$ với $j \ne i$ là một nhóm con và là một $p_i$-phần bù. Giao của các $H_j$ với $j \ne i$ chứa $P_i$ và có cùng cấp với $P_i$, nên nó là $P_i$. Do đó mỗi hệ Sylow đến từ một phần tử của $\mathcal{X}_1 \times \dots \times \mathcal{X}_k$.

*Tính liên hợp.* Còn phải chứng minh rằng $G$ bắc cầu trên $\mathcal{X}_1 \times \dots \times \mathcal{X}_k$. Số $|\mathcal{X}_i|$ là chỉ số của chuẩn hóa tử của $H_i$, và nó là ước của $|G : H_i| = p_i^{a_i}$. Vậy các số $|\mathcal{X}_i|$ đôi một nguyên tố cùng nhau. Cho $\mathcal{O}$ là quỹ đạo của một bộ. Phép chiếu $\mathcal{O} \to \mathcal{X}_i$ tương thích với tác động, và $G$ bắc cầu trên $\mathcal{X}_i$, nên mọi thớ của phép chiếu có cùng cỡ. Do đó $|\mathcal{X}_i|$ là ước của $|\mathcal{O}|$ với mỗi $i$, và tích của tất cả các số này cũng vậy. Vậy $\mathcal{O}$ là toàn bộ tích.
:::

::: example ex:schz-system (Một hệ gồm ba nhóm con Sylow)
Trong $G = S_3 \times D_5$, lấy $P_2 = \langle t \rangle \times \langle s \rangle$, $P_3 = \mathbb{Z}/3$ và $P_5 = \mathbb{Z}/5$. Các tích là $P_2P_3 = S_3 \times \langle s \rangle$, $P_2P_5 = \langle t \rangle \times D_5$ và $P_3P_5 = \mathbb{Z}/15$. Cùng với 1 và $G$, ta có tám nhóm con, là các đỉnh của hình lập phương trong @fig:schz-system. Có 15 hệ Sylow, mỗi $P_2$ cho một hệ, vì $P_3$ và $P_5$ chuẩn tắc.
:::

::: figure fig:schz-system {fig=a15-schz-system width=0.8}
Tám tích của các thành viên của một hệ Sylow của $S_3 \times D_5$, cùng với cấp của chúng. Mỗi đường đi lên từ một tích đến tích có thêm một nhân tử. Các đường cùng hướng có cùng chỉ số.
:::

## Các nhóm con Carter

Một $p$-nhóm con Sylow $P$ thỏa mãn $N_G(N_G(P)) = N_G(P)$ theo @prop:syl-normalizer-self. Vậy mỗi nhóm có những nhóm con là chuẩn hóa tử của chính nó. Trong một nhóm giải được, các nhóm con như thế mà lũy linh tạo thành đúng một lớp liên hợp.

::: definition def:schz-carter (Nhóm con Carter) {lean="none: không có trong Mathlib"}
Một **nhóm con Carter** của một nhóm hữu hạn $G$ là một nhóm con [[nilpotent-group|lũy linh]] $C$ với $N_G(C) = C$.
:::

::: theorem thm:schz-carter (Carter) {lean="none: không có trong Mathlib"}
Mọi nhóm hữu hạn giải được đều có một nhóm con Carter, và tất cả các nhóm con Carter của nó liên hợp với nhau.
:::

::: proof
Ta quy nạp theo $|G|$. Vậy giả sử định lý đúng cho mọi nhóm giải được có cấp nhỏ hơn. Một nhóm lũy linh $G$ là nhóm con Carter duy nhất của chính nó, vì một nhóm con thực sự nhỏ hơn chuẩn hóa tử của nó theo @prop:solv-normalizers-grow. Kế hoạch là trước hết chứng minh rằng các nhóm con Carter chuyển được sang các thương, rồi so sánh $G$ với $G/M$, trong đó $M$ là một nhóm con chuẩn tắc tối tiểu.

*Bước 1: ảnh.* Cho $C$ là một nhóm con Carter của $G$, và cho $1 \ne N \trianglelefteq G$. Ta khẳng định rằng $CN/N$ là một nhóm con Carter của $G/N$. Nó lũy linh, và với $CN = G$ thì thế là đủ. Cho $CN \ne G$, và cho $gN$ chuẩn hóa $CN/N$. Khi đó $C$ và $gCg^{-1}$ nằm trong $CN$, và cả hai là các nhóm con Carter của $CN$. Theo giả thiết quy nạp, $gCg^{-1} = xCx^{-1}$ với $x \in CN$. Vậy $x^{-1}g \in N_G(C) = C$, và $g \in CN$.

Bây giờ cho $G$ không lũy linh, và cho $M$ là một nhóm con chuẩn tắc tối tiểu của $G$. Nó là một $p$-nhóm abel sơ cấp.

*Bước 2: sự tồn tại, khi $G/M$ không lũy linh.* Theo giả thiết quy nạp, $G/M$ có một nhóm con Carter $K/M$, và $K \ne G$. Theo giả thiết quy nạp, $K$ có một nhóm con Carter $C$. Theo Bước 1, áp dụng cho $K$, nhóm $CM/M$ là một nhóm con Carter của $K/M$. Vì $K/M$ lũy linh, $CM = K$. Cho $g \in N_G(C)$. Khi đó $g$ chuẩn hóa $CM = K$, nên $gM \in N_{G/M}(K/M) = K/M$ và $g \in K$. Do đó $g \in N_K(C) = C$, và $C$ là một nhóm con Carter của $G$.

*Bước 3: sự tồn tại, khi $G/M$ lũy linh.* Cho $P$ là một $p$-nhóm con Sylow và $H$ là một $p$-phần bù của $G$. Khi đó $M \le P$. Trong nhóm lũy linh $G/M$, mọi nhóm con Hall đều chuẩn tắc. Vậy $P$ và $HM$ chuẩn tắc trong $G$, và $H \cong HM/M$ lũy linh. Cho $C = N_G(H)$. Ta chứng minh rằng $C$ là một nhóm con Carter.

Vì $G = PH$ và $H \le C$, @lem:schz-dedekind cho $C = (P \cap C)H$. Cả $P \cap C$ và $H$ đều chuẩn tắc trong $C$, và chúng có giao bằng 1. Vậy $C = (P \cap C) \times H$ là một tích của các nhóm lũy linh, nên nó lũy linh. Nhóm $H$ gồm các phần tử của $C$ có cấp nguyên tố cùng nhau với $p$. Vậy $H$ đặc trưng trong $C$, và $N_G(C) \le N_G(H) = C$.

*Bước 4: tính liên hợp.* Cho $C_1$ và $C_2$ là các nhóm con Carter của $G$. Theo Bước 1 và theo giả thiết quy nạp, $C_1M/M$ và $C_2M/M$ liên hợp trong $G/M$. Ta thay $C_2$ bằng một liên hợp của nó, và có thể giả sử $C_1M = C_2M = L$. Nếu $L \ne G$, thì $C_1$ và $C_2$ là các nhóm con Carter của $L$, và chúng liên hợp theo giả thiết quy nạp.

Cho $L = G$. Khi đó $G/M$ lũy linh, và $|G : C_i|$ là một lũy thừa của $p$. Nhóm lũy linh $C_i$ có một $p$-phần bù chuẩn tắc $H_i$, và $H_i$ cũng là một $p$-phần bù của $G$. Theo @thm:schz-hall, ta có thể thay $C_2$ bằng một liên hợp một lần nữa và giả sử $H_1 = H_2 = H$. Vậy $C_1$ và $C_2$ nằm trong $N_G(H)$. Nếu nhóm này không phải là $G$, thì $C_1$ và $C_2$ liên hợp trong đó theo giả thiết quy nạp. Nếu $N_G(H) = G$, thì $H$ chuẩn tắc trong $G$. Như trong Bước 3, nhóm con Sylow $P$ cũng chuẩn tắc, nên $G = P \times H$. Khi đó $G$ lũy linh, trái với giả thiết của ta.
:::

::: example ex:schz-carter (Các nhóm con Carter của những nhóm nhỏ)
Trong $S_4$, một 2-nhóm con Sylow $D_4$ lũy linh. Nó là chuẩn hóa tử của chính nó, vì có ba nhóm con như thế và $24/3 = 8$. Vậy các nhóm con Carter của $S_4$ là các 2-nhóm con Sylow của nó. Trong $A_4$, chuẩn hóa tử của một nhóm con cấp 3 là chính nhóm con ấy. Vậy các nhóm con Carter của $A_4$ là các 3-nhóm con Sylow của nó. Một nhóm con Carter của một nhóm con không nhất thiết nằm trong một nhóm con Carter của cả nhóm.

Nhóm $A_5$ không có nhóm con Carter nào. Các nhóm con lũy linh của nó có các cấp 1, 2, 3, 4 và 5. Các chuẩn hóa tử của chúng lần lượt có các cấp 60, 4, 6, 12 và 10.
:::

::: check chk:schz-systems
1. $S_4$ có bao nhiêu hệ Sylow?
2. Tìm các nhóm con Carter của $S_3 \times D_5$.
3. Cho $C$ là một nhóm con Carter của một nhóm hữu hạn giải được $G$, và cho $C \le H \le G$. Chứng minh rằng $N_G(H) = H$.
:::
