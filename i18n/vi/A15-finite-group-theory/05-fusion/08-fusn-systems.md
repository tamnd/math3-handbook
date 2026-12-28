---
title: "Hệ fusion"
source: content/A15-finite-group-theory/05-fusion/08-fusn-systems.md
source_hash: "4e856fa7"
translator: agent
reviewed_by: ""
---

Các nhóm $S_4$ và $S_5$ có cùng fusion trong $D_4$. Các nhóm $\mathrm{GL}_3(2)$ và $A_6$ cũng có cùng một fusion trong $D_4$. Trong mọi định lý của chương này, chỉ các nhóm con của $P$ và các ánh xạ giữa chúng là quan trọng. Bây giờ ta biến chúng thành một đối tượng riêng. Khi đó ta có thể hỏi những hệ ánh xạ nào đến từ một nhóm.

## Phạm trù

::: definition def:fusn-system (Hệ fusion) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm hữu hạn. Một **hệ fusion** $\mathcal{F}$ trên $P$ là một phạm trù. Các vật của nó là các nhóm con của $P$, và các cấu xạ $\operatorname{Hom}_{\mathcal{F}}(A, B)$ của nó là các đồng cấu đơn ánh $A \to B$, được hợp thành như các ánh xạ. Hai điều kiện sau đúng.

1. Nếu $u \in P$ và $uAu^{-1} \le B$, thì $c_u : A \to B$ nằm trong $\operatorname{Hom}_{\mathcal{F}}(A, B)$.
2. Nếu $\varphi \in \operatorname{Hom}_{\mathcal{F}}(A, B)$, thì song ánh $A \to \varphi(A)$ và ánh xạ ngược của nó là các cấu xạ của $\mathcal{F}$.

Hai nhóm con là *$\mathcal{F}$-liên hợp* nếu có một đẳng cấu giữa chúng trong $\mathcal{F}$.
:::

Theo điều kiện 1 với $u = 1$, mọi phép bao hàm là cấu xạ. Vậy ta có thể thu hẹp một cấu xạ trên một nhóm con nhỏ hơn.

Cho $G$ là một nhóm hữu hạn với $p$-nhóm con Sylow $P$. Hệ fusion $\mathcal{F}_P(G)$ có các cấu xạ $A \to B$ là tất cả các ánh xạ $c_g$ với $g \in G$ và $gAg^{-1} \le B$. Đây là tập hợp trong @eq:fusn-maps, bây giờ cùng với phép hợp thành. Ta viết $\operatorname{Aut}_{\mathcal{F}}(A)$ cho nhóm $\operatorname{Hom}_{\mathcal{F}}(A, A)$. Với $\mathcal{F} = \mathcal{F}_P(G)$, nó đẳng cấu với $N_G(A)/C_G(A)$. Cho $\operatorname{Aut}_P(A)$ là nhóm các ánh xạ $c_u$ trên $A$ với $u \in N_P(A)$. @fig:fusn-category cho thấy một ví dụ.

::: figure fig:fusn-category {fig=a15-fusn-category width=0.9}
Hệ fusion của $S_4$ trên $P = D_4$. Mỗi ô là một lớp các nhóm con $\mathcal{F}$-liên hợp $A$, với cấp của $\operatorname{Aut}_{\mathcal{F}}(A)$ ở bên phải. Các đoạn thẳng là các quan hệ bao hàm, sai khác phép liên hợp. Chỉ ở $V$, cấp mới chia hết cho 3.
:::

::: example ex:fusn-system-s4 (Hệ fusion của $S_4$)
Nhóm $D_4$ có mười nhóm con. Trong $\mathcal{F}_P(S_4)$, chúng tạo thành bảy lớp, xem @fig:fusn-category. Ba nhóm con $\langle r^2 \rangle, \langle rs \rangle, \langle r^3s \rangle$ cấp 2 là một lớp, và $\langle s \rangle, \langle r^2s \rangle$ là một lớp khác. Năm nhóm con còn lại là $1$, $V$, $U$, $\langle r \rangle$ và $P$. Các nhóm $\operatorname{Aut}_{\mathcal{F}}(A)$ có cấp 1 với $|A| \le 2$, cấp 6 với $V$, cấp 2 với $U$ và $\langle r \rangle$, và cấp 4 với $P$. Theo định lý Alperin, mọi cấu xạ là tích của những thu hẹp của các tự đẳng cấu của $V$ và $P$.
:::

## Tính bão hòa

Một hệ fusion không nhất thiết đến từ một nhóm. Trên $P = V_4$, ta có thể lấy tất cả các thu hẹp của sáu tự đẳng cấu của $P$. Không có nhóm hữu hạn $G$ nào với 2-nhóm con Sylow $P$ cho hệ này. Thật vậy, $P$ là abel và nằm trong $C_G(P)$, nên $N_G(P)/C_G(P)$ có cấp lẻ. Định nghĩa tiếp theo có hai điều kiện. Chúng là những phần của định lý Sylow có thể phát biểu mà không cần $G$.

::: definition def:fusn-saturated (Hệ fusion bão hòa) {lean="none: không có trong Mathlib"}
Một hệ fusion $\mathcal{F}$ trên $P$ là *bão hòa* nếu mỗi nhóm con của $P$ là $\mathcal{F}$-liên hợp với một nhóm con $B$ có các tính chất sau.

1. $\operatorname{Aut}_P(B)$ là một $p$-nhóm con Sylow của $\operatorname{Aut}_{\mathcal{F}}(B)$.
2. Cho $\varphi : A \to B$ là một đẳng cấu trong $\mathcal{F}$, và cho
$$
N_\varphi = \{ u \in N_P(A) : \varphi c_u \varphi^{-1} \in \operatorname{Aut}_P(B) \} .
$$ {#eq:fusn-extension}
Khi đó $\varphi$ là thu hẹp của một cấu xạ $N_\varphi \to P$ của $\mathcal{F}$.
:::

Nhóm $N_\varphi$ chứa $A$. Nó là nhóm con lớn nhất của $N_P(A)$ mà $\varphi$ có thể mở rộng lên. Thật vậy, nếu $\psi : D \to P$ mở rộng $\varphi$ và $u \in D \cap N_P(A)$, thì $\varphi c_u\varphi^{-1}$ là phép liên hợp bởi $\psi(u)$. Vậy tính chất 2 nói rằng mỗi phép mở rộng không bị loại trừ vì lý do này đều tồn tại. Broto, Levi và Oliver dùng một định nghĩa dài hơn [@broto2003], và hai định nghĩa tương đương [@aschbacher2011, Part I].

::: theorem thm:fusn-saturated (Các nhóm cho các hệ bão hòa) {lean="none: không có trong Mathlib"}
Nếu $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$, thì $\mathcal{F}_P(G)$ là bão hòa.
:::

::: proof
Đặt $\mathcal{F} = \mathcal{F}_P(G)$. Theo @lem:fusn-fully-normalized, mỗi nhóm con của $P$ là $\mathcal{F}$-liên hợp với một nhóm con được chuẩn hóa đầy đủ $B$. Ta chứng minh rằng $B$ có cả hai tính chất. Đặt $N = N_G(B)$ và $C = C_G(B)$. Khi đó $N_P(B)$ là một $p$-nhóm con Sylow của $N$.

1. Nhóm $\operatorname{Aut}_{\mathcal{F}}(B)$ là ảnh của $N$ dưới $g \mapsto c_g$, và $\operatorname{Aut}_P(B)$ là ảnh của $N_P(B)$. Ảnh của một nhóm con Sylow dưới một đồng cấu toàn ánh là một nhóm con Sylow.

2. Cho $\varphi = c_g : A \to B$ với $gAg^{-1} = B$. Cho $u \in N_\varphi$. Khi đó $gug^{-1} \in N$, và trên $B$ nó tác động như $\varphi c_u\varphi^{-1}$. Theo định nghĩa của $N_\varphi$, có một $t \in N_P(B)$ với cùng tác động trên $B$, nên $gug^{-1} \in tC$. Do đó $gN_\varphi g^{-1}$ nằm trong nhóm con $M = N_P(B)C$ của $N$. Nhóm $N_P(B)$ là một $p$-nhóm con Sylow của $M$. Vậy có một $m \in M$ với $m(gN_\varphi g^{-1})m^{-1} \le N_P(B)$. Viết $m = tc$ với $t \in N_P(B)$ và $c \in C$. Phép liên hợp bởi $t^{-1}$ biến $N_P(B)$ thành chính nó, nên $c(gN_\varphi g^{-1})c^{-1} \le N_P(B)$. Ánh xạ $c_{cg} : N_\varphi \to P$ là một cấu xạ của $\mathcal{F}$. Trên $A$, nó bằng $c_g = \varphi$, vì $c$ giao hoán với mọi phần tử của $B$.
:::

Nhiều định lý đúng với các hệ bão hòa mà không cần một nhóm. Ta có thể định nghĩa nhóm con được chuẩn hóa đầy đủ và nhóm con cốt yếu với $\operatorname{Aut}_{\mathcal{F}}$ thay cho $N_G/C_G$, và định lý Alperin vẫn đúng [@aschbacher2011, Part I]. Với $P = D_4$, điều này cho ba hệ bão hòa, sai khác một đẳng cấu, và @cor:fusn-dihedral cho thấy một nhóm ứng với mỗi hệ. Vậy trên $D_4$, mỗi hệ bão hòa đến từ một nhóm hữu hạn.

## Các hệ không có nhóm

Một hệ fusion bão hòa được gọi là *lạ* nếu nó không phải là $\mathcal{F}_P(G)$ với bất kỳ nhóm hữu hạn $G$ nào có $P$ là $p$-nhóm con Sylow. Các hệ lạ tồn tại. Ta phát biểu một số kết quả và không chứng minh kết quả nào.

Năm 1974, Solomon nghiên cứu các nhóm có 2-nhóm con Sylow của nhóm Conway $\mathrm{Co}_3$. Có một kiểu fusion trông như có thể xảy ra, và ông chứng minh rằng không có nhóm hữu hạn nào có kiểu này [@solomon1974]. Năm 2002, Levi và Oliver xây dựng một hệ fusion bão hòa thuộc loại này cho mỗi lũy thừa $q$ của một số nguyên tố lẻ, trên một 2-nhóm con Sylow của $\mathrm{Spin}_7(q)$ [@levioliver2002]. Chúng được gọi là các hệ Benson-Solomon. Với $p = 7$, Ruiz và Viruel tìm ra ba hệ lạ trên nhóm không abel cấp $7^3$ có số mũ 7 [@ruizviruel2004].

Với $p$ lẻ, người ta biết nhiều họ. Với $p = 2$, các hệ Benson-Solomon là các hệ lạ đơn duy nhất đã biết. Solomon phỏng đoán rằng không còn hệ nào khác, và một bài báo của Henke và Lynd từ năm 2022 cho bằng chứng ủng hộ điều đó [@henkelynd2022]. Một bản thảo ngày 8 tháng 12 năm 2026 của Burrell, Gautam, Lynd và van Beek tuyên bố điều sau đây. Trên các 2-nhóm có cấp không quá $2^{10}$, chỉ có một hệ lạ, đó là hệ nhỏ nhất trong các hệ Benson-Solomon [@burrell2026].

Vì sao các nhà tôpô học nghiên cứu các đối tượng này? Một nhóm hữu hạn $G$ có một không gian phân loại, và $p$-phần của không gian này có thể được dựng từ hệ fusion và một cấu trúc nữa, gọi là *hệ liên kết tâm hóa* (centric linking system). Năm 2003, Broto, Levi và Oliver dùng điều này để gắn một không gian với một hệ trừu tượng [@broto2003]. Chermak chứng minh rằng mỗi hệ fusion bão hòa có đúng một hệ liên kết tâm hóa, sai khác một đẳng cấu [@chermak2013]. Vậy mỗi hệ bão hòa, lạ hay không, đều có một không gian phân loại.

## Hai định lý của Glauberman

Cả hai định lý được dùng trong sự phân loại các nhóm đơn hữu hạn. Ta phát biểu chúng mà không chứng minh, và các chương sau nói rõ khi nào chúng dùng các định lý này.

*Kiểm soát bằng một chuẩn hóa tử.* Định lý Thompson dùng $J(P)$ và $Z(P)$. Năm 1968, Glauberman chứng minh rằng với $p$ lẻ, một nhóm con đặc trưng, là tâm của $J(P)$, thường là đủ. Giả sử không có thương nào của một nhóm con của $G$ đẳng cấu với $\mathbb{F}_p^2 \rtimes \mathrm{SL}_2(p)$. Khi đó $N_G(Z(J(P)))$ kiểm soát fusion trong $P$ [@glauberman1968]. Bản thân nhóm bị loại trừ là một phản ví dụ. Với $p = 3$, cho $G = \mathbb{F}_3^2 \rtimes \mathrm{SL}_2(3)$, có cấp 216. Ở đây $P$ có cấp 27, $J(P) = P$, và $Z(P)$ có cấp 3. Nhóm con chuẩn tắc $\mathbb{F}_3^2$ là cốt yếu, và tám phần tử cấp 3 của nó fusion với nhau. Chỉ có hai phần tử trong số đó nằm trong $Z(P)$. Nhóm $N_G(Z(P))$ biến $Z(P)$ thành chính nó, nên nó không kiểm soát fusion.

*Một phép đối hợp nằm trong tâm.* Một phần tử cấp 2 được gọi là một phép đối hợp. Cho $z \in P$ là một phép đối hợp không fusion với phần tử nào khác của $P$, trong đó $p = 2$. Năm 1966, Glauberman chứng minh rằng khi đó $z$ nằm trong tâm modulo nhóm con chuẩn tắc lớn nhất có cấp lẻ $O(G)$: $zO(G) \in Z(G/O(G))$ [@glauberman1966]. Nói riêng, một nhóm đơn không abel không có phép đối hợp nào như thế. Chứng minh dùng các đặc trưng modular (Chương 11 của A8) và các khối của chúng, một chủ đề của A26. Với một $P$ cyclic, phát biểu này suy ra từ 2-phần bù chuẩn tắc (@cor:tnsf-smallest-prime).

::: check chk:fusn-systems
1. Cho $P$ là cyclic cấp 4. Có bao nhiêu hệ fusion bão hòa trên $P$?
2. Điều kiện nào của @def:fusn-saturated sai với $V_4$ cùng cả sáu tự đẳng cấu?
3. Cho $K$ là một nhóm con chuẩn tắc của $G$ có cấp nguyên tố cùng nhau với $p$. So sánh $\mathcal{F}_P(G)$ và hệ fusion của $G/K$.
:::
