---
title: "Nhóm con cốt yếu"
source: content/A15-finite-group-theory/05-fusion/05-fusn-essential.md
source_hash: "bf38a921"
translator: agent
reviewed_by: ""
---

Trong @ex:fusn-s4-alperin, ta đã kiểm tra mọi nhóm con của $P$, và chỉ cần $V$ và $P$. Tính chất nào của $V$ làm cho nó cần thiết? Thương $N_G(V)/C_G(V) \cong S_3$ có nhiều 2-nhóm con Sylow, và hai nhóm bất kỳ trong số đó chỉ giao nhau ở 1. Ta chứng minh rằng một tính chất như thế là cần thiết.

## Các nhóm con p-nhúng mạnh

::: definition def:fusn-strongly-embedded (Nhóm con p-nhúng mạnh) {lean="none: không có trong Mathlib"}
Cho $H$ là một nhóm hữu hạn. Một **nhóm con p-nhúng mạnh** của $H$ là một nhóm con $M < H$ sao cho $p$ là ước của $|M|$, và $p$ không là ước của $|M \cap hMh^{-1}|$ với mỗi $h \in H \setminus M$.
:::

::: example ex:fusn-embedded-small (Các trường hợp nhỏ)
Trong $S_3$, nhóm con $M = \{1, (1\ 2)\}$ là 2-nhúng mạnh, vì các liên hợp của nó chỉ giao nhau ở 1. Trong $A_5$, nhóm con $A_4$ là 2-nhúng mạnh: hai nhóm con ổn định của hai điểm khác nhau trong $A_5$ giao nhau theo một nhóm cấp 3. Nhóm $S_4$ không có nhóm con 2-nhúng mạnh nào. Ta sẽ thấy rằng nhóm con chuẩn tắc $V$ là lý do.
:::

Định nghĩa đòi hỏi một nhóm con $M$. Bổ đề tiếp theo nói phải tìm nó ở đâu. Ta vẽ một đồ thị: các đỉnh của nó là các $p$-nhóm con Sylow của $H$, và hai đỉnh được nối với nhau nếu hai nhóm con ấy có giao lớn hơn 1. Một *phần* của đồ thị gồm tất cả các đỉnh đi đến được từ một đỉnh trong số đó.

::: lemma lem:fusn-embedded (Đồ thị các nhóm con Sylow) {lean="none: không có trong Mathlib"}
Cho $p$ là ước của $|H|$, cho $S$ là một $p$-nhóm con Sylow của $H$, và cho
$$
K = \langle h \in H : S \cap hSh^{-1} \ne 1 \rangle .
$$ {#eq:fusn-generated}
Khi đó phần của $S$ trong đồ thị là $\{kSk^{-1} : k \in K\}$. Các mệnh đề sau tương đương.

1. $H$ có một nhóm con $p$-nhúng mạnh.
2. $K \ne H$.
3. Đồ thị có nhiều hơn một phần.

Nếu chúng đúng, thì $K$ là $p$-nhúng mạnh.
:::

::: proof
Cho $D$ là tập các $h \in H$ với $S \cap hSh^{-1} \ne 1$. Nó chứa $N_H(S)$, và nó đóng dưới phép lấy nghịch đảo. Hai nhóm con Sylow $aSa^{-1}$ và $bSb^{-1}$ được nối với nhau hoặc bằng nhau khi và chỉ khi $a^{-1}b \in D$. Vậy một đường đi từ $S$ đi đến được đúng các nhóm con $kSk^{-1}$ với $k$ là một tích của các phần tử của $D$. Đây là khẳng định về phần của $S$. Mọi nhóm con Sylow liên hợp với nhau, và $N_H(S) \le K$. Vậy $S$ được nối bằng đường đi với mọi nhóm con Sylow khác khi và chỉ khi $K = H$. Do đó 2 và 3 tương đương.

*2 kéo theo 1.* Ta chứng minh rằng $K$ là $p$-nhúng mạnh. Nó chứa $S$, nên $p$ là ước của $|K|$. Cho $h \in H$, và cho $x \ne 1$ là một phần tử cấp $p$ trong $K \cap hKh^{-1}$. Vì $S$ là một nhóm con Sylow của $K$, có $a, b \in K$ với $x \in aSa^{-1}$ và $x \in hbSb^{-1}h^{-1}$. Hai nhóm con Sylow này của $H$ có giao lớn hơn 1, nên $a^{-1}hb \in D \subseteq K$. Do đó $h \in K$.

*1 kéo theo 2.* Cho $M$ là $p$-nhúng mạnh, và cho $T$ là một $p$-nhóm con Sylow của $M$. Với $n \in N_H(T)$, nhóm $T \ne 1$ nằm trong $M \cap nMn^{-1}$, nên $n \in M$. Vậy $N_H(T) \le M$. Nếu $T$ không phải là một nhóm con Sylow của $H$, thì nó sẽ nằm trong một $p$-nhóm con $T_1$ lớn hơn của $H$. Chuẩn hóa tử lớn lên, nên $N_{T_1}(T)$ sẽ là một $p$-nhóm con lớn hơn của $M$. Điều này không thể xảy ra. Vậy $T$ là một nhóm con Sylow của $H$, và ta có thể thay $M$ bằng một liên hợp với $S \le M$. Nếu $h \in D$, thì $S \cap hSh^{-1} \ne 1$ nằm trong $M \cap hMh^{-1}$, nên $h \in M$. Do đó $K \le M \ne H$.
:::

@fig:fusn-embedded cho thấy ba ví dụ.

::: figure fig:fusn-embedded {fig=a15-fusn-embedded width=0.95}
Đồ thị các 2-nhóm con Sylow của ba nhóm. Trong $S_3$, không có hai nhóm nào trong ba nhóm con này có giao lớn hơn 1. Nhóm cấp 60 trong @ex:fusn-embedded-graph có 15 nhóm con Sylow trong năm phần. Trong $S_4$, cả ba nhóm con đều chứa $V$.
:::

::: example ex:fusn-embedded-graph (Các phần có nhiều đỉnh)
Cho $\mathbb{Z}/4 = \langle a \rangle$ tác động lên $\mathbb{Z}/5 \times \mathbb{Z}/3$ bởi $a \cdot (u, v) = (2u, -v)$, và cho $H$ là tích nửa trực tiếp, có cấp 60. Một 2-nhóm con Sylow là cyclic cấp 4. Bình phương $a^2$ đưa $(u, v)$ đến $(-u, v)$, nên nó giao hoán với $\mathbb{Z}/3$. Số 2-nhóm con Sylow là 15, nhưng chỉ có năm phần tử cấp 2, mỗi $u$ ứng với một phần tử. Mỗi phần tử này nằm trong ba nhóm con Sylow. Vậy đồ thị có năm phần, mỗi phần có ba đỉnh, xem @fig:fusn-embedded. Nhóm con $K = C_H(a^2)$ cấp 12 là 2-nhúng mạnh.
:::

Từ đó suy ra ba hệ quả.

- Nếu $H$ có một $p$-nhóm con chuẩn tắc $N \ne 1$, thì $H$ không có nhóm con $p$-nhúng mạnh nào, vì $N$ nằm trong mọi $p$-nhóm con Sylow. Điều này áp dụng được cho $S_4$ và cho mỗi $p$-nhóm.
- Nếu $|H|$ chia hết cho $p$ nhưng không chia hết cho $p^2$, thì các nhóm con Sylow khác nhau giao nhau ở 1, nên $K = N_H(S)$. Do đó $H$ có một nhóm con $p$-nhúng mạnh khi và chỉ khi $S$ không chuẩn tắc.
- Nếu $p$ không là ước của $|H|$, thì theo định nghĩa không có nhóm con nào như thế.

## Các nhóm con cốt yếu

Với $Q \le P$, nhóm $N_G(Q)$ tác động lên $Q$ bằng phép liên hợp. Các phần tử của $QC_G(Q)$ tác động như các phần tử của $Q$, và những phần tử này thuộc $P$. Vậy thông tin mới nằm trong thương $N_G(Q)/QC_G(Q)$.

::: definition def:fusn-essential (Nhóm con cốt yếu) {lean="none: không có trong Mathlib"}
Một **nhóm con cốt yếu** (essential subgroup) của $P$ (đối với $G$) là một nhóm con $Q \le P$ có ba tính chất:

1. $Q$ được chuẩn hóa đầy đủ,
2. $C_P(Q) \le Q$, và
3. nhóm $N_G(Q)/QC_G(Q)$ có một nhóm con $p$-nhúng mạnh.
:::

Theo tính chất 3, số nguyên tố $p$ là ước của $|N_G(Q)/QC_G(Q)|$. Với $Q = P$, số này nguyên tố cùng nhau với $p$, nên $P$ không bao giờ cốt yếu. Nếu $P \ne 1$, thì $Q = 1$ không thỏa mãn tính chất 2. Vậy một nhóm con cốt yếu khác 1 và khác $P$. Nếu $P$ là abel, thì tính chất 2 cho $Q = P$, và không có nhóm con cốt yếu nào.

::: theorem thm:fusn-essential (Các nhóm con cốt yếu là đủ) {lean="none: không có trong Mathlib"}
Trong @thm:fusn-alperin, có thể chọn các nhóm con $Q_1, \dots, Q_m$ sao cho mỗi nhóm con ấy bằng $P$ hoặc cốt yếu trong $P$.
:::

Kế hoạch là: ta lấy một bước $c_g : Q \to Q$ của một chuỗi, trong đó $Q$ khác $P$ và không cốt yếu. Ta viết nó thành một tích của các ánh xạ mở rộng được lên các nhóm con lớn hơn của $P$. Sau đó một phép quy nạp loại $Q$ khỏi chuỗi. Nếu tính chất 2 sai, thì chính ánh xạ ấy mở rộng được. Nếu tính chất 3 sai, thì nhóm $N_G(Q)$ được sinh bởi các phần tử có ánh xạ mở rộng được.

::: proof
Ta gọi một ánh xạ $c_g : A \to P$ là *thuần* nếu nó có một chuỗi trong đó mọi $Q_i$ bằng $P$ hoặc cốt yếu. Các sự kiện 1, 2 và 3 trong chứng minh của @thm:fusn-alperin cũng đúng với các ánh xạ thuần. Ta chứng minh bằng quy nạp theo $|P : A|$ rằng mọi ánh xạ $c_g : A \to P$ đều thuần. Với $A = P$, ta lấy $Q_1 = P$.

Cho $A < P$. Theo @thm:fusn-alperin và sự kiện 2, chỉ cần xét một bước, tức là một ánh xạ $c_g : Q \to Q$ với $Q$ được chuẩn hóa đầy đủ, $|Q| \ge |A|$ và $g \in N_G(Q)$. Nếu $|Q| > |A|$, hoặc nếu $Q$ cốt yếu, thì xong. Vậy cho $|Q| = |A|$, và cho $Q$ không cốt yếu. Khi đó $Q \ne P$, và tính chất 2 hoặc 3 sai. Đặt
$$
N = N_G(Q), \qquad C = QC_G(Q) \trianglelefteq N, \qquad S = N_P(Q) .
$$
Ở đây $S$ là một $p$-nhóm con Sylow của $N$, và $S > Q$ vì chuẩn hóa tử lớn lên.

*Trường hợp 1: $C_P(Q) \not\le Q$.* Nhóm $R = S \cap C$ là một $p$-nhóm con Sylow của $C$, và nó chứa $Q$ và $C_P(Q)$. Vậy $R > Q$. Lập luận Frattini (@prop:syl-frattini) cho $N = C\,N_N(R)$. Vì $Q \le R \le N_N(R)$, ta viết được $g = ch$ với $c \in C_G(Q)$ và $h \in N_N(R)$. Trên $Q$, các ánh xạ $c_g$ và $c_h$ bằng nhau, vì $c$ giao hoán với mọi phần tử của $hQh^{-1} = Q$. Ánh xạ $c_h : R \to R \le P$ có miền xác định lớn hơn $A$, nên nó thuần theo giả thiết quy nạp. Theo sự kiện 1, thu hẹp của nó trên $Q$ là thuần.

*Trường hợp 2: $C_P(Q) \le Q$, và $N/C$ không có nhóm con $p$-nhúng mạnh nào.* Bây giờ $S \cap C = Q$. Để thấy điều này, cho $s = qc \in S$ với $q \in Q$ và $c \in C_G(Q)$. Khi đó $c = q^{-1}s$ nằm trong $P$, nên $c \in C_P(Q) \le Q$. Vậy $\bar S = SC/C \cong S/Q$ khác 1, và nó là một $p$-nhóm con Sylow của $\bar N = N/C$. Theo @lem:fusn-embedded, nhóm $\bar N$ được sinh bởi các phần tử $\bar h$ với $\bar S \cap \bar h\bar S\bar h^{-1} \ne 1$.

Cho $\bar h$ là một phần tử như thế, và cho $h \in N$ là một nghịch ảnh của nó. Ta khẳng định rằng có một $c \in C$ sao cho ánh xạ của $ch$ trên $Q$ là thuần. Cho $Y$ là nghịch ảnh trong $N$ của $\bar S \cap \bar h\bar S\bar h^{-1}$. Khi đó $C < Y$, và $Y \le SC$ và $Y \le hSh^{-1}C$. Cho $y = sc$ là một phần tử của $Y$ với $s \in S$ và $c \in C$. Khi đó $s = yc^{-1}$ nằm trong $Y$, vì $C < Y$. Với $hSh^{-1}$ cũng vậy, nên
$$
Y = (Y \cap S)C = (Y \cap hSh^{-1})C .
$$ {#eq:fusn-two-sylows}
Cả $Y \cap S$ và $Y \cap hSh^{-1}$ đều là $p$-nhóm con Sylow của $Y$. Mỗi nhóm có chỉ số $|C : Q|$ trong $Y$. Số này nguyên tố cùng nhau với $p$, vì $Q = S \cap C$ là một nhóm con Sylow của $C$. Vậy chúng liên hợp trong $Y$. Theo @eq:fusn-two-sylows, một phần tử của $Y$ là tích của một phần tử của $Y \cap S$ và một phần tử của $C$. Nhân tử thứ nhất chuẩn hóa $Y \cap S$, nên ta tìm được một $c \in C$ với $Y \cap S = c(Y \cap hSh^{-1})c^{-1}$. Đặt $k = ch$ và $R = k^{-1}(Y \cap S)k$. Khi đó $R \le S \le P$ và $kRk^{-1} = Y \cap S \le P$. Cấp của $R$ là $|Y \cap S|$, và số này lớn hơn $|Q|$ vì $Y > C$. Ngoài ra $Q \le R$, vì $k$ chuẩn hóa $Q$. Vậy ánh xạ $c_k : R \to P$ là thuần theo giả thiết quy nạp, và thu hẹp của nó trên $Q$ là thuần.

Suy ra $g = d\,k_1^{\pm 1} \cdots k_n^{\pm 1}$ với $d \in C$ và các phần tử $k_i$ như thế, vì các phần tử $\bar k_i = \bar h_i$ sinh ra $\bar N$. Viết $d = qe$ với $q \in Q \le P$ và $e \in C_G(Q)$. Ánh xạ của $e$ trên $Q$ là phép đồng nhất, và ánh xạ của $q$ là một bước với $Q_1 = P$. Theo các sự kiện 2 và 3, ánh xạ $c_g : Q \to Q$ là thuần.
:::

Định lý này có một ý nghĩa thực tế. Để biết toàn bộ fusion trong $P$, chỉ cần biết $N_G(P)$ và chuẩn hóa tử của các nhóm con cốt yếu.

## Hai nhóm con parabolic của $\mathrm{GL}_3(2)$

::: example ex:fusn-gl3 (Các nhóm con cốt yếu của $\mathrm{GL}_3(2)$)
Cho $V_1$ và $V_2$ là các nhóm con của $P$ trong @eq:fusn-v1-v2. Một phần tử $g$ của $G = \mathrm{GL}_3(2)$ chuẩn hóa $V_1$ khi và chỉ khi nó giữ cố định vectơ $e_1$. Lý do là $V_1$ gồm tất cả các $v$ có $ve_1 = e_1$ sao cho ảnh của $v - I$ nằm trong $\{0, e_1\}$. Tương tự, $N_G(V_2)$ là nhóm con ổn định của mặt phẳng $\langle e_1, e_2 \rangle$, vì $V_2$ gồm tất cả các phần tử giữ cố định từng vectơ của mặt phẳng này. Vậy
$$
N_G(V_1) = \left\{ \begin{pmatrix} 1 & * \\ 0 & B \end{pmatrix} \right\}, \qquad N_G(V_2) = \left\{ \begin{pmatrix} B & * \\ 0 & 1 \end{pmatrix} \right\}, \qquad B \in \mathrm{GL}_2(2) .
$$ {#eq:fusn-parabolics}
Cả hai có cấp $4 \cdot 6 = 24$. Mỗi $V_i$ là tâm hóa tử của chính nó. Thương $N_G(V_i)/V_i \cong \mathrm{GL}_2(2) \cong S_3$ có một nhóm con 2-nhúng mạnh. Vậy $V_1$ và $V_2$ là cốt yếu. Trong @eq:fusn-parabolics, các ma trận có các số 0 thay cho các dấu sao tạo thành một phần bù của $V_i$ đẳng cấu với $S_3$. Phần bù này hoán vị ba phần tử cấp 2 của $V_i$ theo cả sáu cách. Vậy $N_G(V_i) \cong S_4$.

Không có nhóm con cốt yếu nào khác. Một nhóm con $Q$ cấp 2 có $C_P(Q) \not\le Q$, và nhóm con cyclic cấp 4 có nhóm tự đẳng cấu cấp 2. Vậy các nhóm con cốt yếu là $V_1$ và $V_2$. Trong mặt phẳng Fano, $N_G(V_1)$ là nhóm con ổn định của một điểm và $N_G(V_2)$ là nhóm con ổn định của một đường thẳng đi qua điểm đó, xem @fig:fusn-gl3. Đây là hai lớp nhóm con cấp 24 trong @ex:schz-two-classes.

Một nhóm con $H$ kiểm soát fusion trong $P$ chứa $P$ và cả hai chuẩn hóa tử, vì $C_G(V_i) = V_i$. Vậy $24$ là ước của $|H|$, và $H$ lớn hơn $N_G(V_1)$. Chỉ số của $H$ là ước của 7, nên $H = G$.
:::

::: figure fig:fusn-gl3 {fig=a15-fusn-gl3 width=0.95}
Bên trái: mặt phẳng Fano, với điểm $e_1$ và đường thẳng $\{e_1, e_2, e_1 + e_2\}$ được đánh dấu. Bên phải: nhóm con ổn định $N_G(V_1)$ của điểm và nhóm con ổn định $N_G(V_2)$ của đường thẳng có cấp 24. Giao của chúng là nhóm con ổn định của cả hai, tức là 2-nhóm con Sylow $P$ cấp 8.
:::

Theo định lý, mọi ánh xạ trong fusion của $\mathrm{GL}_3(2)$ là một tích của các ánh xạ đến từ hai nhóm con ổn định này.

::: corollary cor:fusn-dihedral (Ba kiểu) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Cho $P = D_4$ là một 2-nhóm con Sylow của $G$, với các nhóm con $V$ và $U$ của @eq:fusn-two-four-groups. Fusion của $G$ trong $P$ được xác định bởi hai số $|N_G(V)/C_G(V)|$ và $|N_G(U)/C_G(U)|$, và mỗi số này là 2 hoặc 6. Năm phần tử cấp 2 tạo thành ba, hai hoặc một lớp fusion, tùy theo không có số nào, có một số hay cả hai số bằng 6.
:::

::: proof
Các nhóm con $V$ và $U$ chuẩn tắc trong $P$, nên chúng được chuẩn hóa đầy đủ. Nhóm $N_G(P)$ tác động lên $P$ giống như $P$. Thật vậy, một tự đẳng cấu của $P$ đưa $r$ đến $r^{\pm 1}$ và đưa $s$ đến một trong bốn phần tử $r^is$. Vậy $|\operatorname{Aut}(P)| \le 8$, và thương $N_G(P)/PC_G(P)$, vốn có cấp lẻ, có cấp 1. Các nhóm con khác của $P$ không cốt yếu, như trong @ex:fusn-gl3. Nếu $|N_G(V)/C_G(V)| = 2$, thì nhóm này là một 2-nhóm, và $V$ không cốt yếu. Nếu cấp là 6, thì $V$ cốt yếu và cả sáu hoán vị của $r^2, rs, r^3s$ xuất hiện. Với $U$ cũng vậy. Theo @thm:fusn-essential, các ánh xạ này và các ánh xạ của $P$ sinh ra fusion. Từ đó suy ra các lớp: các ánh xạ của $P$ cho $\{r^2\}, \{s, r^2s\}, \{rs, r^3s\}$. Sáu hoán vị của $V$ nối lớp thứ nhất với lớp thứ ba, và sáu hoán vị của $U$ nối lớp thứ nhất với lớp thứ hai.
:::

::: check chk:fusn-essential
1. Những nhóm nào trong các nhóm $S_3$, $A_4$, $A_5$ và $S_4$ có một nhóm con 3-nhúng mạnh?
2. Cho $P$ là một $p$-nhóm con Sylow với $|P| = p^2$. Nó có bao nhiêu nhóm con cốt yếu?
3. Cho $Q < P$ là một nhóm con cyclic và $p = 2$. Vì sao $Q$ không cốt yếu?
:::
