---
title: "Định lý Schur-Zassenhaus"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/03-schz-theorem.md
source_hash: "9ff24207"
translator: agent
reviewed_by: ""
---

Bây giờ $N$ không nhất thiết là abel. Ta vẫn giả sử rằng $|N|$ nguyên tố cùng nhau với $|G : N|$. Con đường đến một phần bù đi qua các nhóm nhỏ hơn. Trong một nhóm nhỏ hơn, bài toán được giải bằng quy nạp, và cuối cùng chỉ còn lại một $N$ abel, là trường hợp của mục trước.

## Sự tồn tại

::: theorem thm:schz-existence (Schur-Zassenhaus, sự tồn tại) {lean="none: Mathlib có định lý này với tên Subgroup.exists_right_complement'_of_coprime, và liên kết chưa được tạo"}
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$, và cho $|N|$ nguyên tố cùng nhau với $|G : N|$. Khi đó $N$ có một phần bù trong $G$.
:::

::: proof
Đặt $m = |G : N|$. Theo @lem:schz-coprime-index, ta phải tìm một nhóm con của $G$ có cấp $m$. Ta quy nạp theo $|G|$. Nếu $N = 1$, thì $G$ là một nhóm con như thế. Vậy cho $N \ne 1$. Kế hoạch là xét các nhóm con Sylow của $N$. Nếu một trong số chúng không chuẩn tắc trong $G$, ta chuyển sang chuẩn hóa tử của nó. Nếu tất cả đều chuẩn tắc, ta chia cho tâm của một trong số chúng.

*Trường hợp 1: có một nhóm con Sylow $P$ của $N$ không chuẩn tắc trong $G$.* Cho $M = N_G(P)$, nên $M \ne G$. Lập luận Frattini, @prop:syl-frattini, cho $G = NM$. Nhóm $N \cap M$ chuẩn tắc trong $M$, và
$$
M/(N \cap M) \cong NM/N = G/N .
$$
Vậy $N \cap M$ có chỉ số $m$ trong $M$, và cấp của nó là ước của $|N|$. Theo giả thiết quy nạp, $M$ có một nhóm con cấp $m$.

*Trường hợp 2: mọi nhóm con Sylow của $N$ đều chuẩn tắc trong $G$.* Cho $P \ne 1$ là một trong số chúng, và cho $Z = Z(P)$. Theo @prop:act-p-group-center, $Z \ne 1$. Tâm là đặc trưng trong $P$, nên $Z$ chuẩn tắc trong $G$ theo @lem:prim-characteristic. Nhóm $G/Z$ có nhóm con chuẩn tắc $N/Z$ với chỉ số $m$, và cấp của $N/Z$ là ước của $|N|$. Theo giả thiết quy nạp, $G/Z$ có một nhóm con $K/Z$ cấp $m$. Bây giờ $Z$ là một nhóm con chuẩn tắc abel của $K$ có chỉ số $m$, và $|Z|$ nguyên tố cùng nhau với $m$. Theo @thm:schz-abelian, $Z$ có một phần bù trong $K$, và phần bù này có cấp $m$.
:::

Chứng minh này ngắn vì nó dùng lập luận Frattini để bỏ đi mọi thứ không chuẩn tắc. @fig:schz-induction vẽ hai bước của nó.

::: figure fig:schz-induction {fig=a15-schz-induction width=0.95}
Hai bước của chứng minh. Mỗi đường nối một nhóm con với một nhóm con lớn hơn. Bên trái: $M = N_G(P)$ nhỏ hơn $G$, và nhóm con cấp $m$ được tìm thấy trong $M$. Bên phải: trước hết $K/Z$ được tìm thấy trong $G/Z$, rồi $H$ được tìm thấy trong $K$. Các đường đậm có chỉ số $m$.
:::

## Tính liên hợp

Hai phần bù có luôn liên hợp với nhau không? Với một $N$ abel thì có. Chứng minh tiếp theo quy về trường hợp này nếu $N$ giải được. Nếu $G/N$ giải được, nó dùng định lý Sylow thay cho việc lấy trung bình.

::: theorem thm:schz-conjugacy (Schur-Zassenhaus, tính liên hợp) {lean="none: Mathlib có sự tồn tại của một phần bù và không có tính liên hợp"}
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$, và cho $|N|$ nguyên tố cùng nhau với $|G : N|$. Giả sử $N$ hoặc $G/N$ là giải được. Nếu $H$ và $K$ là hai phần bù của $N$ trong $G$, thì $K = nHn^{-1}$ với một $n \in N$ nào đó.
:::

::: proof
Chỉ cần tìm $g \in G$ với $K = gHg^{-1}$. Vì khi đó $g = nh$ với $n \in N$ và $h \in H$, và $gHg^{-1} = nHn^{-1}$.

*Trường hợp 1: $N$ giải được.* Ta quy nạp theo $|N|$. Nếu $N$ là abel, ta áp dụng @thm:schz-abelian. Nếu không, cho $N'$ là [[commutator-subgroup|nhóm con hoán tử]] của $N$. Nó đặc trưng trong $N$ nên chuẩn tắc trong $G$, và $1 \ne N' \ne N$ vì $N$ giải được. Các nhóm $HN'/N'$ và $KN'/N'$ có cấp $|G : N|$. Vậy chúng là các phần bù của nhóm abel $N/N'$ trong $G/N'$. Theo @thm:schz-abelian, có $g \in G$ với $gHg^{-1}N' = KN'$. Trong nhóm $KN'$, nhóm con chuẩn tắc $N'$ có các phần bù $gHg^{-1}$ và $K$. Theo giả thiết quy nạp, chúng liên hợp trong $KN'$.

*Trường hợp 2: $G/N$ giải được.* Ta quy nạp theo $|G|$. Nếu $G = N$, thì $H = K = 1$. Nếu không, cho $L/N$ là một [[minimal-normal-subgroup|nhóm con chuẩn tắc tối tiểu]] của $G/N$. Theo @thm:prim-minimal-normal, nó là một tích của các nhóm đơn đẳng cấu với nhau. Các nhóm đơn này giải được, nên chúng có cấp nguyên tố theo @lem:solv-simple. Vậy $L/N$ là một $p$-nhóm với một số nguyên tố $p$, và $p$ không là ước của $|N|$.

Theo @lem:schz-dedekind, $L = N(L \cap H)$. Vậy $L \cap H \cong L/N$ là một $p$-nhóm con Sylow của $L$. Tương tự, $L \cap K$ cũng là một $p$-nhóm con Sylow của $L$. Theo định lý Sylow, chúng liên hợp trong $L$. Ta thay $H$ bằng một liên hợp của nó, liên hợp này cũng là một phần bù, và có thể giả sử $L \cap H = L \cap K$. Gọi nhóm này là $D$. Nó khác 1. Vì $L$ chuẩn tắc trong $G$, nhóm $D$ chuẩn tắc trong $H$ và trong $K$. Vậy $H$ và $K$ nằm trong $J = N_G(D)$.

Đặt $N_1 = N \cap J$. Vì $H \le J$, @lem:schz-dedekind cho $J = N_1H$ và cũng cho $J = N_1K$. Trong nhóm $J/D$, xét nhóm con chuẩn tắc $N_1D/D$. Cấp của nó là $|N_1|$, vì $N \cap D = 1$. Các nhóm $H/D$ và $K/D$ có cấp $|G : N|/|D|$, và đây là chỉ số của $N_1D/D$ trong $J/D$. Vậy cả hai là phần bù của nó. Thương của $J/D$ theo $N_1D/D$ đẳng cấu với $H/D$, và thương này giải được vì $H \cong G/N$ giải được. Theo giả thiết quy nạp, $H/D$ và $K/D$ liên hợp trong $J/D$. Cả $H$ và $K$ đều chứa $D$, nên $H$ và $K$ liên hợp trong $J$.
:::

Hai định lý này gộp lại là **định lý Schur-Zassenhaus**.

Giả thiết về tính giải được trong @thm:schz-conjugacy luôn đúng, nhưng lý do là một định lý có chứng minh dài hơn 250 trang. Hai số $|N|$ và $|G : N|$ nguyên tố cùng nhau, nên một trong hai số là lẻ. Theo định lý cấp lẻ của Feit và Thompson, mỗi nhóm cấp lẻ là giải được [@feitthompson1963]. A3 phát biểu định lý này ở @thm:solv-feit-thompson, và ta không chứng minh nó trong cuốn sách này. Vì vậy ta giữ "$N$ hoặc $G/N$ giải được" làm giả thiết trong mỗi phát biểu cần đến nó. Sự tồn tại không cần giả thiết này.

Điều kiện các cấp nguyên tố cùng nhau là cần thiết. Trong $\mathbb{Z}/4$, nhóm con cấp 2 không có phần bù. Trong $\mathbb{Z}/2 \times \mathbb{Z}/2$, nhân tử thứ nhất có hai phần bù, và chúng không liên hợp với nhau.

## Các nhóm con nằm trong một phần bù

Định lý Sylow thứ hai không chỉ nói rằng các nhóm con Sylow liên hợp với nhau. Nó còn nói rằng mỗi $p$-nhóm con nằm trong một trong số chúng. Ở đây cũng vậy.

::: corollary cor:schz-into-complement (Các nhóm con nhỏ nằm trong các phần bù) {lean="none: không có trong Mathlib"}
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$ với $|N|$ nguyên tố cùng nhau với $|G : N|$, và cho $H$ là một phần bù của $N$. Cho $U \le G$ là một nhóm con với $|U|$ nguyên tố cùng nhau với $|N|$, và cho $N$ hoặc $U$ giải được. Khi đó $U \le nHn^{-1}$ với một $n \in N$ nào đó.
:::

::: proof
Vì $NU$ chứa $N$, @lem:schz-dedekind cho $NU = N(H \cap NU)$. Vậy $H \cap NU$ và $U$ đều là phần bù của $N$ trong $NU$. Thương $NU/N$ đẳng cấu với $U$. Theo @thm:schz-conjugacy, có $n \in N$ với $U = n(H \cap NU)n^{-1} \le nHn^{-1}$.
:::

::: example ex:schz-order-odd (Tất cả các nhóm cấp 1001)
Cho $|G| = 1001 = 7 \cdot 11 \cdot 13$. Số các 13-nhóm con Sylow là ước của 77 và đồng dư với 1 modulo 13, nên nó bằng 1. Vậy có một nhóm con chuẩn tắc $N$ cấp 13. Theo @thm:schz-existence, nó có một phần bù $H$ cấp 77. Một tự đẳng cấu của $N$ có cấp là ước của 12, và 12 nguyên tố cùng nhau với 77. Vậy mọi phần tử của $H$ giao hoán với mọi phần tử của $N$, và $G = N \times H$. Tương tự, $H$ là cyclic: nhóm con Sylow cấp 11 chuẩn tắc trong $H$, vì 7 không đồng dư với 1 modulo 11, và 7 không là ước của 10. Vậy $G \cong \mathbb{Z}/1001$.
:::

::: check chk:schz-theorem
1. Chứng minh của @thm:schz-existence dùng giả thiết $|N|$ nguyên tố cùng nhau với $|G : N|$ ở đâu?
2. Cho $N \trianglelefteq G$ với $|N| = 9$ và $|G : N| = 4$. $G$ có thể có bao nhiêu nhóm con cấp 4?
3. Cho $N \trianglelefteq G$ với $|N|$ nguyên tố cùng nhau với $|G : N|$, và cho $H$ là một phần bù. Chứng minh rằng số phần bù liên hợp với $H$ là $|N : C_N(H)|$.
:::
