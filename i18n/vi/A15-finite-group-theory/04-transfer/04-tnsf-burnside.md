---
title: "Định lý Burnside"
source: content/A15-finite-group-theory/04-transfer/04-tnsf-burnside.md
source_hash: "189ecb72"
translator: agent
reviewed_by: ""
---

Bây giờ cho $H$ là một $p$-nhóm con Sylow $P$ của một nhóm hữu hạn. Khi nào phép chuyển đến $P/P'$ không tầm thường? Trong công thức của @lem:tnsf-evaluation, các nhân tử $s_j^{-1}g^{r_j}s_j$ là các liên hợp của các lũy thừa của $g$, và các liên hợp này nằm trong $P$. Nếu $g \in P$ và tất cả các nhân tử này bằng $g^{r_j}$, thì ta được lũy thừa $g^{|G : P|}$, như trong mục trước. Vậy ta phải biết những phần tử nào của $P$ liên hợp trong $G$.

## Phần bù chuẩn tắc

::: definition def:tnsf-normal-complement (p-phần bù chuẩn tắc) {lean="none: Mathlib không có tên cho khái niệm này, định lý chuyển của Mathlib nói về một phần bù của hạt nhân"}
Cho $p$ là một số nguyên tố và $G$ là một nhóm hữu hạn. Một **p-phần bù chuẩn tắc** của $G$ là một nhóm con chuẩn tắc $K$ sao cho $p$ không là ước của $|K|$ và $|G : K|$ là một lũy thừa của $p$.
:::

Nếu $P$ là một $p$-nhóm con Sylow, thì định nghĩa nói rằng $G = KP$ và $K \cap P = 1$. Vậy $G = K \rtimes P$, và $G/K \cong P$, xem @fig:tnsf-complement. Nhóm con $K$ gồm tất cả các phần tử của $G$ có cấp nguyên tố cùng nhau với $p$: một phần tử như thế có ảnh tầm thường trong $p$-nhóm $G/K$. Do đó có nhiều nhất một $p$-phần bù chuẩn tắc. Nếu nó tồn tại, thì tích của hai phần tử có cấp nguyên tố cùng nhau với $p$ cũng có cấp nguyên tố cùng nhau với $p$. Nếu $p$ không là ước của $|G|$, thì $K = G$.

::: figure fig:tnsf-complement {fig=a15-tnsf-complement width=0.85}
2-phần bù chuẩn tắc $K = \langle r^2 \rangle$ của $G = D_6$. Mỗi cột là một lớp kề của $K$ và chứa đúng một phần tử của $P = \{1, r^3, s, r^3s\}$, nằm trong một ô được tô màu. Thương $G/K$, ở hàng bên dưới, là một bản sao của $P$.
:::

::: example ex:tnsf-complements (Những nhóm nào có p-phần bù chuẩn tắc)
Nhóm $S_3$ có 2-phần bù chuẩn tắc $A_3$. Nó không có 3-phần bù chuẩn tắc, vì các phần tử cấp 2 sinh ra cả nhóm. Nhóm $A_4$ có 3-phần bù chuẩn tắc $V_4$ và không có 2-phần bù chuẩn tắc. Một nhóm lũy linh có một $p$-phần bù chuẩn tắc với mỗi $p$, đó là tích các nhóm con Sylow khác của nó (@thm:solv-finite-nilpotent). Một nhóm đơn không abel không có phần bù nào như thế với bất kỳ ước nguyên tố nào của cấp của nó.
:::

## Các phần tử liên hợp trong tâm của một nhóm con Sylow

::: lemma lem:tnsf-burnside-fusion (Burnside) {lean="none: một bước trong chứng minh định lý chuyển của Mathlib, không được phát biểu dưới dạng này"}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$. Nếu hai phần tử của $Z(P)$ liên hợp trong $G$, thì chúng liên hợp trong $N_G(P)$.
:::

::: proof
Cho $x, y \in Z(P)$ và $y = gxg^{-1}$. Ta muốn thay đổi $g$ sao cho nó chuẩn hóa $P$. Ta được phép nhân $g$ từ bên trái với một phần tử giao hoán với $y$.

Vì $y \in Z(P)$, nhóm $P$ nằm trong $C_G(y)$. Vì $x \in Z(P)$, mọi phần tử của nhóm $gPg^{-1}$ giao hoán với $gxg^{-1} = y$, nên nhóm này cũng nằm trong $C_G(y)$. Cả hai nhóm đều là $p$-nhóm con Sylow của $C_G(y)$. Theo @thm:syl-second, có một phần tử $c \in C_G(y)$ với $cgPg^{-1}c^{-1} = P$. Khi đó $n = cg$ nằm trong $N_G(P)$, và $nxn^{-1} = cyc^{-1} = y$.
:::

Nếu $P$ là abel, thì $Z(P) = P$, và bổ đề nói về mọi phần tử của $P$. Với các nhóm khác, hạn chế này là cần thiết. Trong $S_4$, cho $P$ là 2-nhóm con Sylow của @ex:tnsf-s4, với $N_G(P) = P$. Các phần tử $(1\ 2)(3\ 4)$ và $(1\ 3)(2\ 4)$ của $P$ liên hợp trong $S_4$. Chúng không liên hợp trong $P$, vì phần tử thứ hai nằm trong tâm của $P$ còn phần tử thứ nhất thì không. Chương 5 nghiên cứu vấn đề này.

## Định lý

::: theorem thm:tnsf-burnside (Định lý Burnside về p-phần bù chuẩn tắc) {lean="none: Mathlib có định lý này là MonoidHom.ker_transferSylow_isComplement' và MonoidHom.not_dvd_card_ker_transferSylow"}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$. Nếu $P$ nằm trong tâm của $N_G(P)$, thì $G$ có một $p$-phần bù chuẩn tắc.
:::

::: proof
Nhóm $P$ là abel. Vậy phép chuyển là một đồng cấu $V : G \to P$. Ta chứng minh rằng nó là song ánh trên $P$. Khi đó hạt nhân của nó là phần bù cần tìm.

Cho $x \in P$. Theo @lem:tnsf-evaluation, $V(x)$ là tích của các phần tử $s_j^{-1}x^{r_j}s_j \in P$. Các phần tử $x^{r_j}$ và $s_j^{-1}x^{r_j}s_j$ đều nằm trong $P = Z(P)$, và chúng liên hợp trong $G$. Theo @lem:tnsf-burnside-fusion, chúng liên hợp bởi một phần tử của $N_G(P)$. Nhưng một phần tử như thế giao hoán với mọi phần tử của $P$, nên $s_j^{-1}x^{r_j}s_j = x^{r_j}$. Do đó
$$
V(x) = \prod_j x^{r_j} = x^{|G : P|} .
$$ {#eq:tnsf-burnside-power}
Số $|G : P|$ nguyên tố cùng nhau với $p$, nên ánh xạ lũy thừa là song ánh trên $P$.

Gọi $K$ là hạt nhân của $V$. Khi đó $V(G) = P$ và $|G : K| = |P|$. Vậy $|K| = |G : P|$ nguyên tố cùng nhau với $p$, và $K$ là một $p$-phần bù chuẩn tắc.
:::

Giả thiết về $P$ chính là $N_G(P) = C_G(P)$. Nó bao hàm việc $P$ là abel, vì $P \le N_G(P)$. Chỉ giả thiết rằng $P$ là chuẩn hóa tử của chính nó thì không đủ, như một 2-nhóm con Sylow của $S_4$ cho thấy. Chỉ giả thiết rằng $P$ là abel cũng không đủ, như $A_5$ cho thấy với $p = 2$, trong đó $N_G(P) \cong A_4$. Cả hai nhóm này đều không có 2-phần bù chuẩn tắc.

## Số nguyên tố nhỏ nhất

Làm sao kiểm tra được $N_G(P) = C_G(P)$ mà không biết $G$? Thương $N_G(P)/C_G(P)$ đẳng cấu với một nhóm con của $\operatorname{Aut}(P)$. Nếu $P$ là abel, thì $P \le C_G(P)$, và cấp của thương nguyên tố cùng nhau với $p$. Vậy chỉ cần $|G|$ và $|\operatorname{Aut}(P)|$ không có ước nguyên tố chung nào khác $p$.

::: corollary cor:tnsf-smallest-prime (Nhóm con Sylow cyclic cho số nguyên tố nhỏ nhất) {lean="none: Mathlib có IsCyclic.isComplement' cho ước nguyên tố nhỏ nhất"}
Cho $p$ là ước nguyên tố nhỏ nhất của $|G|$, và giả sử các $p$-nhóm con Sylow của $G$ là cyclic. Khi đó $G$ có một $p$-phần bù chuẩn tắc.
:::

::: proof
Cho $P$ là một $p$-nhóm con Sylow cấp $p^e$. Theo @prop:hom-aut-cyclic, nhóm $\operatorname{Aut}(P)$ có cấp $p^{e-1}(p-1)$. Chỉ số $|N_G(P) : C_G(P)|$ là ước của số này và nguyên tố cùng nhau với $p$, nên nó là ước của $p - 1$. Nó cũng là ước của $|G|$, và mọi ước nguyên tố của $|G|$ đều ít nhất là $p$. Vậy chỉ số bằng 1, và ta áp dụng được @thm:tnsf-burnside.
:::

Với $p = 2$, kết quả này cho lại nhóm con chuẩn tắc chỉ số 2 của @prop:tnsf-regular-sign, và hơn thế nữa: có một nhóm con chuẩn tắc có cấp lẻ $|G : P|$. Hệ quả tiếp theo dùng các nhóm con Sylow không cyclic.

::: corollary cor:tnsf-eight-or-twelve (Tám hoặc mười hai) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm đơn hữu hạn không abel, và cho $p$ là ước nguyên tố nhỏ nhất của $|G|$. Khi đó $p^3$ là ước của $|G|$, hoặc $p = 2$ và 12 là ước của $|G|$. Nói riêng, nếu $|G|$ chẵn, thì nó chia hết cho 8 hoặc cho 12.
:::

::: proof
Cho $P$ là một $p$-nhóm con Sylow. Nhóm $G$ không có $p$-phần bù chuẩn tắc $K$ nào. Thật vậy, $K$ sẽ phải là 1 hoặc $G$. Trường hợp $K = G$ không thể xảy ra vì $p$ là ước của $|G|$. Nếu $K = 1$, thì $G$ là một $p$-nhóm có tâm khác 1, và như thế $G$ sẽ là abel.

Theo @cor:tnsf-smallest-prime, $P$ không cyclic, nên $|P| \ge p^2$. Giả sử $|P| = p^2$. Khi đó $P \cong \mathbb{Z}/p \times \mathbb{Z}/p$, vì $P$ là abel theo @cor:act-order-p-squared. Nhóm $\operatorname{Aut}(P)$ là $\mathrm{GL}_2(\mathbb{F}_p)$, có cấp $p(p-1)^2(p+1)$ theo @prop:syl-gl-order.

Theo @thm:tnsf-burnside, $N_G(P) \ne C_G(P)$. Vậy có một số nguyên tố $q$ là ước của $|N_G(P) : C_G(P)|$. Nó khác $p$, nên $q > p$, và $q$ là ước của $(p-1)^2(p+1)$. Khi đó $q$ là ước của $p + 1$, và $q = p + 1$. Hai số liên tiếp cùng là số nguyên tố chỉ khi $p = 2$ và $q = 3$. Vậy 4 và 3 là ước của $|G|$.
:::

Cấp của $A_5$ là $60 = 4 \cdot 15$, không chia hết cho 8. Cấp của $\mathrm{GL}_3(2)$ là $168 = 8 \cdot 21$. Theo định lý cấp lẻ, cấp của một nhóm đơn không abel luôn là số chẵn [@feitthompson1963], nhưng ta không dùng điều này ở đây.

::: example ex:tnsf-order-495 (Cấp 495)
Cho $|G| = 495 = 9 \cdot 5 \cdot 11$. Số các 11-nhóm con Sylow là ước của 45 và đồng dư với 1 modulo 11, nên nó là 1 hoặc 45. Trong trường hợp thứ hai, một 11-nhóm con Sylow $P$ có $|N_G(P)| = 11$, nên $N_G(P) = P$ là abel. Theo @thm:tnsf-burnside, có một nhóm con chuẩn tắc cấp 45. Trong cả hai trường hợp, $G$ không phải là nhóm đơn. Nếu không có định lý Burnside, ta phải đếm: 45 nhóm con cấp 11 chứa 450 phần tử cấp 11, và chỉ còn lại 45 phần tử. Phép đếm không chứng tỏ rằng chúng tạo thành một nhóm con. Định lý chứng tỏ điều đó.
:::

::: check chk:tnsf-burnside
1. Những nhóm nào trong các nhóm $S_3 \times S_3$, $A_4 \times \mathbb{Z}/2$ và $D_5$ có 2-phần bù chuẩn tắc?
2. Cho $G$ có cấp $p^am$ với một $p$-nhóm con Sylow cyclic $P$, và cho $m$ nguyên tố cùng nhau với $p(p-1)$. $G$ có một $p$-phần bù chuẩn tắc không?
3. Chứng minh của @thm:tnsf-burnside hỏng ở đâu với $G = A_5$ và $p = 2$?
:::
