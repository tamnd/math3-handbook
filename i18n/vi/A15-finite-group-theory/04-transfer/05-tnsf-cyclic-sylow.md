---
title: "Các nhóm có nhóm con Sylow cyclic"
source: content/A15-finite-group-theory/04-transfer/05-tnsf-cyclic-sylow.md
source_hash: "e5069635"
translator: agent
reviewed_by: ""
---

Một nhóm hữu hạn trông như thế nào nếu mọi nhóm con Sylow của nó đều cyclic? Mọi nhóm có cấp không có ước chính phương đều như vậy, vì khi đó mỗi nhóm con Sylow có cấp nguyên tố. Các nhóm nhị diện $D_n$ với $n$ lẻ là các ví dụ, và nhóm cấp 21 trong @fig:tnsf-metacyclic cũng vậy. Câu trả lời rất ngắn: một nhóm như thế là tích của hai nhóm cyclic.

::: definition def:tnsf-metacyclic (Nhóm metacyclic) {lean="none: không có trong Mathlib dưới dạng một định nghĩa"}
Một nhóm $G$ là một **nhóm metacyclic** nếu nó có một nhóm con chuẩn tắc cyclic $N$ sao cho $G/N$ là cyclic.
:::

Các nhóm $D_n$ và $Q_8$ là metacyclic. Nhóm $A_4$ thì không, vì các nhóm con chuẩn tắc của nó chỉ là 1, $V_4$ và $A_4$.

::: figure fig:tnsf-metacyclic {fig=a15-tnsf-metacyclic width=0.6}
Nhóm cấp 21 trên bảy điểm của $\mathbb{Z}/7$. Các mũi tên xám cho thấy $a : x \mapsto x + 1$, và các mũi tên màu cho thấy $b : x \mapsto 2x$. Phần tử $b$ giữ cố định 0 và có hai chu trình độ dài 3. Hệ thức là $bab^{-1} = a^2$.
:::

## Cấu trúc

::: theorem thm:tnsf-metacyclic (Các nhóm có nhóm con Sylow cyclic) {lean="none: Mathlib có sự tương đương này là isZGroup_iff_exists_mulEquiv, với một tích nửa trực tiếp thay cho các hệ thức"}
Cho $G$ là một nhóm hữu hạn sao cho mọi nhóm con Sylow của nó đều cyclic. Khi đó $G$ được sinh bởi hai phần tử $a$, $b$ với
$$
a^m = 1, \qquad b^n = 1, \qquad bab^{-1} = a^r ,
$$ {#eq:tnsf-metacyclic}
trong đó $|G| = mn$, $G' = \langle a \rangle$ có cấp $m$, $r^n$ đồng dư với 1 modulo $m$, và $m$ nguyên tố cùng nhau với $n(r - 1)$.

Ngược lại, cho $m, n \ge 1$ và $r$ là các số nguyên sao cho $r^n$ đồng dư với 1 modulo $m$ và $m$ nguyên tố cùng nhau với $n(r-1)$. Khi đó @eq:tnsf-metacyclic xác định một nhóm cấp $mn$, và mọi nhóm con Sylow của nó đều cyclic.
:::

::: proof
Kế hoạch: định lý Burnside làm cho $G$ giải được. Khi đó $G'$ là cyclic, vì một nhóm cyclic có nhóm tự đẳng cấu là abel. Cuối cùng ta chọn $a$ và $b$ rồi tính. Ta dùng sự kiện rằng các nhóm con và các thương của $G$ cũng có các nhóm con Sylow cyclic. Một nhóm abel có các nhóm con Sylow cyclic thì là cyclic, vì nó là tích trực tiếp của chúng.

*$G$ giải được.* Ta dùng quy nạp theo $|G|$, và trường hợp $G = 1$ là hiển nhiên. Cho $p$ là ước nguyên tố nhỏ nhất của $|G|$. Theo @cor:tnsf-smallest-prime, có một $p$-phần bù chuẩn tắc $K$. Nó nhỏ hơn $G$, nên nó giải được theo giả thiết quy nạp. Thương $G/K$ là một $p$-nhóm. Theo @thm:solv-closure, $G$ giải được.

*$G'$ là cyclic.* Ký hiệu $G''$ và $G'''$ là các nhóm con hoán tử tiếp theo. Các nhóm $G/G'$, $G'/G''$ và $G''/G'''$ là abel, nên chúng là cyclic. Nhóm $G$ tác động lên $G''/G'''$ bằng phép liên hợp. Theo @prop:hom-aut-cyclic, các tự đẳng cấu của một nhóm cyclic tạo thành một nhóm abel, nên mọi phần tử của $G'$ tác động như ánh xạ đồng nhất. Do đó $G''/G'''$ nằm trong tâm của $G'/G'''$, và thương $G'/G''$ là cyclic. Một nhóm có thương cyclic theo một nhóm con nằm trong tâm thì là abel. Vậy $G'/G'''$ là abel, và $G'' \le G'''$. Trong một nhóm giải được, $G'' = G'''$ chỉ có thể xảy ra khi $G'' = 1$. Vậy $G'$ là abel, và nó là cyclic.

*Các hệ thức.* Cho $G' = \langle a \rangle$ có cấp $m$, và cho $bG'$ sinh ra $G/G'$, có cấp $n$. Khi đó $|G| = mn$, và $bab^{-1} = a^r$ với một $r$ nào đó. Nhóm $\langle a^{r-1} \rangle$ là đặc trưng trong $\langle a \rangle$, nên nó chuẩn tắc trong $G$. Modulo nhóm này, $a$ và $b$ giao hoán. Vậy thương là abel, và $G' \le \langle a^{r-1} \rangle$. Do đó $a^{r-1}$ sinh ra $\langle a \rangle$, và $m$ nguyên tố cùng nhau với $r - 1$.

Phần tử $b^n$ nằm trong $\langle a \rangle$, nên $b^n = a^j$ với một $j$ nào đó. Nó giao hoán với $b$, nên $a^j = ba^jb^{-1} = a^{rj}$. Vậy $m$ là ước của $j(r-1)$, và do đó là ước của $j$. Điều này cho $b^n = 1$. Khi đó $a = b^nab^{-n} = a^{r^n}$, và $r^n$ đồng dư với 1 modulo $m$.

*$m$ nguyên tố cùng nhau với $n$.* Giả sử một số nguyên tố $p$ là ước của cả hai số. Một lũy thừa $a_1$ của $a$ và một lũy thừa $b_1$ của $b$ có cấp $p$. Nhóm $\langle a_1 \rangle$ chuẩn tắc trong $G$, và $\langle b \rangle \cap \langle a \rangle = 1$ vì $b$ có cấp $n$ modulo $\langle a \rangle$. Vậy $\langle a_1, b_1 \rangle$ là một nhóm cấp $p^2$ với hai nhóm con khác nhau cấp $p$. Nó nằm trong một $p$-nhóm con Sylow, và nhóm con này là cyclic. Nhưng một nhóm cyclic chỉ có một nhóm con cấp $p$ (@thm:cos-cyclic-subgroups), mâu thuẫn.

*Ngược lại*, cho $m$, $n$ và $r$ như trong phần thứ hai. Vì $r^n$ đồng dư với 1 modulo $m$, ánh xạ $a \mapsto a^r$ là một tự đẳng cấu của $\langle a \rangle \cong \mathbb{Z}/m$ có lũy thừa bậc $n$ là ánh xạ đồng nhất. Vậy có một tích nửa trực tiếp $\langle a \rangle \rtimes \langle b \rangle$ cấp $mn$ với các hệ thức này. Theo các hệ thức, mỗi phần tử của một nhóm thỏa mãn @eq:tnsf-metacyclic có dạng $a^ib^k$, nên có nhiều nhất $mn$ phần tử. Do đó các hệ thức xác định đúng tích nửa trực tiếp này. Vì $m$ nguyên tố cùng nhau với $n$, mỗi nhóm con Sylow liên hợp với một nhóm con của $\langle a \rangle$ hoặc của $\langle b \rangle$, và nó là cyclic.
:::

Nếu mọi nhóm con Sylow đều cyclic, thì $G$ là metacyclic theo định lý. Điều ngược lại là sai, như $Q_8$ cho thấy.

## Các nhóm có cấp không có ước chính phương

Với một số $n$ không có ước chính phương, có bao nhiêu nhóm cấp $n$? Theo định lý, ta phải đếm các bộ ba số, sai khác một đẳng cấu của các nhóm. Dùng một nhóm con lớn hơn $G'$ một chút thì dễ hơn.

::: theorem thm:tnsf-holder (Hölder) {lean="none: không có trong Mathlib"}
Cho $n$ không có ước chính phương. Với một ước $d$ của $n$ và một ước nguyên tố $p$ của $n/d$, gọi $c_d(p)$ là số các ước nguyên tố $q$ của $d$ sao cho $p$ là ước của $q - 1$. Số các nhóm cấp $n$, sai khác một đẳng cấu, là
$$
f(n) = \sum_{d \mid n}\ \prod_{p \mid n/d} \frac{p^{c_d(p)} - 1}{p - 1} .
$$ {#eq:tnsf-holder}
:::

::: proof
Kế hoạch là tìm trong $G$ một nhóm con chuẩn tắc cyclic $F$ bằng tâm hóa tử của chính nó. Khi đó $G$ được xác định bởi ảnh của $G$ trong $\operatorname{Aut}(F)$, và ta đếm các ảnh này.

*Nhóm con $F$.* Cho $|G| = n$, và cho $F = C_G(G')$. Theo @thm:tnsf-metacyclic, $G'$ là cyclic, nên $G' \le F$. Thương $F/G'$ là cyclic, và $G'$ nằm trong tâm của $F$. Vậy $F$ là abel, và vì cấp của nó không có ước chính phương, $F$ là cyclic. Ta có $C_G(F) \le C_G(G') = F$, nên $C_G(F) = F$. Cho $d = |F|$.

*Phần bù.* Lấy $b$ như trong @thm:tnsf-metacyclic. Khi đó $G = F\langle b \rangle$, nên $G/F$ là cyclic cấp $n/d$, và số này là ước của cấp của $b$. Cho $C$ là nhóm con cấp $n/d$ của $\langle b \rangle$. Vì $n$ không có ước chính phương, $n/d$ nguyên tố cùng nhau với $d$, và do đó $F \cap C = 1$. Vậy $G = F \rtimes C$. Vì $C_G(F) = F$, tác động $\varphi : C \to \operatorname{Aut}(F)$ là đơn ánh.

*Mọi tích như thế đều xuất hiện.* Ngược lại, cho $d$ là ước của $n$, cho $F$ và $C$ là các nhóm cyclic có cấp lần lượt là $d$ và $n/d$, và cho $\varphi : C \to \operatorname{Aut}(F)$ là đơn ánh. Cho $G = F \rtimes_\varphi C$. Khi đó $C_G(F) = F$. Ta khẳng định rằng $F = C_G(G')$. Vì $G/F$ là abel, $G' \le F$ và $F \le C_G(G')$. Theo bước thứ nhất, $C_G(G')$ là abel, nên nó nằm trong $C_G(F) = F$.

*Khi nào hai tích đẳng cấu với nhau?* Cho $\varphi$ và $\psi$ là các đồng cấu đơn ánh $C \to \operatorname{Aut}(F)$. Ta khẳng định rằng hai tích đẳng cấu với nhau khi và chỉ khi $\varphi(C) = \psi(C)$. Nếu hai ảnh bằng nhau, thì $\varphi = \psi \circ \alpha$ với $\alpha = \psi^{-1}\varphi \in \operatorname{Aut}(C)$, và @prop:sdp-isomorphic-twists cho một đẳng cấu. Ngược lại, một đẳng cấu giữa hai tích đưa $C_G(G')$ đến nhóm con tương ứng của nhóm kia. Vậy nó cảm sinh một tự đẳng cấu $\beta$ của $F$. Ảnh của $G$ trong $\operatorname{Aut}(F)$ dưới phép liên hợp là $\varphi(C)$. Vậy $\psi(C) = \beta\varphi(C)\beta^{-1}$, và nhóm này là $\varphi(C)$, vì $\operatorname{Aut}(F)$ là abel.

*Đếm.* Các nhóm có $d$ khác nhau thì không đẳng cấu, vì $d = |C_G(G')|$. Vậy $f(n)$ là tổng theo $d$ của số các nhóm con cyclic cấp $n/d$ trong $\operatorname{Aut}(\mathbb{Z}/d)$. Nhóm $A = \operatorname{Aut}(\mathbb{Z}/d)$ này là abel. Một nhóm con của $A$ có cấp không có ước chính phương là cyclic, và nó là tích trực tiếp của các nhóm con cấp $p$, mỗi ước nguyên tố $p$ của $n/d$ cho một nhóm con. Vậy với mỗi $p$ ta đếm các nhóm con cấp $p$, rồi nhân lại. Theo @cor:sdp-units-crt và @prop:fab-field-cyclic, nhóm $A$ là tích của các nhóm cyclic cấp $q - 1$, với $q$ là các ước nguyên tố của $d$. Vậy $x^p = 1$ có $p^{c_d(p)}$ nghiệm trong $A$. Các nghiệm khác 1 chia thành các tập gồm $p - 1$ nghiệm, mỗi tập ứng với một nhóm con cấp $p$.
:::

Một tích rỗng bằng 1, nên $d = n$ cho nhóm cyclic. Một số hạng bằng 0 khi có một $c_d(p) = 0$.

::: example ex:tnsf-holder (Các cấp 30 và 210)
Cho $n = 30$. Một số nguyên tố $p$ chỉ có thể tác động lên một số nguyên tố $q$ thỏa mãn $p \mid q - 1$. Trong 2, 3 và 5, chỉ có $p = 2$ là được, với $q = 3$ và $q = 5$. Vậy các số hạng khác 0 ứng với $d = 30$ và $d = 15$, và
$$
f(30) = 1 + \frac{2^2 - 1}{2 - 1} = 1 + 3 = 4 .
$$
Các nhóm là $\mathbb{Z}/30$, $D_{15}$, $S_3 \times \mathbb{Z}/5$ và $D_5 \times \mathbb{Z}/3$.

Cho $n = 210 = 2 \cdot 3 \cdot 5 \cdot 7$. Bây giờ 2 có thể tác động lên 3, 5 và 7, còn 3 có thể tác động lên 7. Bảng dưới đây ghi tất cả các số hạng khác 0.

| $d$ | $n/d$ | $c_d(2)$ | $c_d(3)$ | số hạng |
| --- | --- | --- | --- | --- |
| 210 | 1 | | | 1 |
| 105 | 2 | 3 | | 7 |
| 70 | 3 | | 1 | 1 |
| 35 | 6 | 2 | 1 | $3 \cdot 1 = 3$ |

Vậy có $1 + 7 + 1 + 3 = 12$ nhóm cấp 210.
:::

::: check chk:tnsf-cyclic-sylow
1. Tìm $m$, $n$ và $r$ trong @thm:tnsf-metacyclic cho $D_{15}$, cho nhóm cyclic cấp 12 và cho nhóm không abel cấp 12 có 2-nhóm con Sylow cyclic.
2. Theo @thm:tnsf-holder, có bao nhiêu nhóm cấp 42?
3. Với những $n$ nào không có ước chính phương và $1 < n < 40$ thì $f(n) = 1$, mặc dù $n$ không phải là số nguyên tố?
:::
