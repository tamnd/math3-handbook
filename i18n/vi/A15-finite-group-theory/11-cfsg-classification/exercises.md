---
title: "Bài tập"
source: content/A15-finite-group-theory/11-cfsg-classification/exercises.md
source_hash: "e28e985d"
translator: agent
reviewed_by: ""
---

::: exercise exr:cfsg-below-1000 {level=1}
Hãy liệt kê các nhóm đơn không abel có cấp nhỏ hơn 1000 bằng các bảng của Mục 11.1 và Mục 11.2. So sánh kết quả với 21 số của @eq:tnsf-survivors. Định lý phân loại thêm được điều gì cho cái sàng của Chương 4?
:::

::: exercise exr:cfsg-alternating-names {level=1}
Những nhóm thay phiên $A_n$ nào với $n \ge 5$ cũng là nhóm kiểu Lie? Dùng cấp để chứng minh rằng $A_7$ không phải là nhóm kiểu Lie.
:::

::: exercise exr:cfsg-m24-order {level=1}
Trong $M_{24}$, nhóm con giữ cố định năm điểm cho trước có 48 phần tử. Có bao nhiêu phần tử của $M_{24}$ biến các điểm $1, 2, 3, 4, 5$ thành năm điểm khác nhau cho trước theo thứ tự này? Từ đó hãy tính $|M_{24}|$.
:::

::: exercise exr:cfsg-an-involution {level=1}
Cho $n \ge 5$ và $z = (1\ 2)(3\ 4) \in A_n$. Tìm số các liên hợp của $z$ trong $A_n$ và cấp của $C_{A_n}(z)$. Những $n$ nào cho cấp nhỏ nhất?
:::

::: exercise exr:cfsg-psl2-centralizer {level=2}
Cho $G = \mathrm{PSL}_2(q)$ với $q \ge 4$, và cho $u \in G$ là một phép đối hợp. Chứng minh rằng $C_G(u)$ là

1. nhóm abel sơ cấp có cấp $q$, nếu $q$ chẵn;
2. nhóm nhị diện có cấp $q - 1$, nếu $q \equiv 1 \pmod 4$;
3. nhóm nhị diện có cấp $q + 1$, nếu $q \equiv 3 \pmod 4$.

Ở đây nhóm nhị diện cấp 4 là $V_4$.
:::

::: exercise exr:cfsg-dihedral {level=2}
Cho $u \ne v$ là các phép đối hợp trong một nhóm hữu hạn, và cho $n$ là cấp của $uv$. Chứng minh rằng $\langle u, v \rangle$ có $2n$ phần tử và là nhóm nhị diện. Với $n = 2$, nó là $V_4$. Khi nào thì $u$ và $v$ liên hợp với nhau trong $\langle u, v \rangle$?
:::

::: exercise exr:cfsg-centralizer-two {level=2}
Chứng minh rằng không nhóm đơn hữu hạn không abel nào có một phép đối hợp $u$ với $|C_G(u)| = 2$. Hãy cho một chứng minh thứ hai bằng một 2-nhóm con Sylow chứa $u$.
:::

::: exercise exr:cfsg-m11-involutions {level=2}
Chỉ dùng việc $M_{11}$ là nhóm đơn và 4-bắc cầu chính xác trên 11 điểm.

1. Chứng minh rằng với bốn điểm khác nhau $a, b, c, d$, có đúng một phần tử của $M_{11}$ có các chu trình $(a\ b)$ và $(c\ d)$, và phần tử đó là một phép đối hợp.
2. Chứng minh rằng mỗi phép đối hợp có đúng bốn chu trình độ dài 2.
3. Suy ra rằng có 165 phép đối hợp, rằng chúng liên hợp với nhau, và rằng $|C(u)| = 48$ với mỗi phép đối hợp $u$.
:::

::: exercise exr:cfsg-m11-twice {level=2}
Xét các hoán vị
$$
a = (1\ 2\ \dots\ 11), \quad b = (3\ 7\ 11\ 8)(4\ 10\ 5\ 6), \quad b' = (1\ 12)(2\ 9)(3\ 10\ 11\ 6)(4\ 7\ 5\ 8)
$$ {#eq:cfsg-two-eleven}
của 12 điểm. Một chương trình cho biết $\langle a, b, b' \rangle$ có 95040 phần tử. Hai nhóm $\langle a, b \rangle$ và $\langle a, b' \rangle$ mỗi nhóm có 7920 phần tử. Sau khi đổi tên các điểm, ba hoán vị này nằm trong nhóm $M_{12}$ của ta. Cho $D$ là nhóm hoán vị của 24 điểm được sinh bởi các cặp $(a, a^{-1})$ và $(b, b')$. Trong một cặp, thành phần thứ nhất tác động lên 12 điểm đầu, và thành phần thứ hai tác động lên các điểm còn lại. Nhóm này cũng có 7920 phần tử.

1. Chứng minh rằng $\langle a, b \rangle$ là nhóm con ổn định của một điểm trong $M_{12}$, nên nó là $M_{11}$.
2. Chứng minh rằng $\langle a, b' \rangle$ đẳng cấu với $M_{11}$ và không liên hợp với $\langle a, b \rangle$ trong $M_{12}$.
:::

::: exercise exr:cfsg-m22-pairs {level=2}
Cho $H$ là nhóm con của $M_{24}$ biến một tập gồm hai điểm thành chính nó. Chứng minh rằng $H$ có một nhóm con $M_{22}$ có chỉ số 2. Tìm $|H|$ và chỉ số của $H$ trong $M_{24}$.
:::

::: exercise exr:cfsg-four-three {level=2}
Thừa nhận định lý cấp lẻ của Mục 6.8. Chứng minh rằng cấp của một nhóm đơn hữu hạn không abel chia hết cho 4 và cho ít nhất ba số nguyên tố khác nhau. Bạn dùng những kết quả nào của A8 và của Chương 4?
:::

::: exercise exr:cfsg-solvable-maximal {level=2}
Cho $M$ là một nhóm con tối đại giải được của một nhóm hữu hạn $G$. $G$ có nhất thiết giải được không? Hãy so sánh với @thm:cfsg-two-generated.
:::

::: exercise exr:cfsg-agl-no-extension {level=3}
Nhóm $\mathrm{AGL}_3(2)$ tác động 3-bắc cầu trên 8 vectơ của $\mathbb{F}_2^3$, và nhóm con ổn định của ba vectơ có cấp 4. Giả sử $G$ là một mở rộng bắc cầu của nó, trên 9 điểm.

1. Xét nhóm con của $\mathrm{AGL}_3(2)$ giữ cố định ba vectơ cho trước. Chứng minh rằng nó giữ cố định đúng bốn vectơ.
2. Xét nhóm con của $G$ giữ cố định bốn điểm cho trước. Chứng minh rằng nó giữ cố định đúng năm điểm. Suy ra rằng mỗi tập bốn điểm nằm trong đúng một trong các tập năm điểm này.
3. Đếm các tập năm điểm và tìm ra một mâu thuẫn.
:::

::: exercise exr:cfsg-m11-twelve {level=3}
Cho $H = \langle a, b' \rangle$ là nhóm thứ hai của @exr:cfsg-m11-twice. Một chuỗi ổn định hóa có các quỹ đạo với độ dài $12, 11, 10$ và $6$. Nhóm con ổn định $S$ của điểm 12 được sinh bởi $a$ và $v = (2\ 4)(3\ 9)(5\ 10)(7\ 11)$.

1. Chứng minh rằng $H$ là 3-bắc cầu và $|S| = 660$.
2. Không dùng định lý phân loại, chứng minh rằng $S$ là nhóm đơn. Hãy đếm các 11-nhóm con Sylow của nó.
3. Cho $a'$ và $v'$ là các ánh xạ $y \mapsto y + 1$ và $y \mapsto -3/y$ của đường thẳng xạ ảnh trên $\mathbb{F}_{11}$. Theo một chương trình, các cặp $(a, a')$ và $(v, v')$ sinh ra một nhóm cấp 660. Suy ra $S \cong \mathrm{PSL}_2(11)$.
4. Từ @prop:prim-simple-stabilizer, suy ra rằng $H$ là nhóm đơn.
:::

::: exercise exr:cfsg-blocks {level=3}
Cho $B = \{0, 1, -1, \infty_1, \infty_2, \infty_3\}$ theo ký hiệu của Mục 11.3. Các ảnh của $B$ dưới $M_{12}$ được gọi là các *khối*.

1. Chứng minh rằng các phần tử của $M_{12}$ biến $B$ thành chính nó cảm sinh tất cả $6!$ hoán vị của $B$. Các phần tử $h_1, h_2, h_3$, $y \mapsto -y$ và $y \mapsto y + 1$ là đủ.
2. Chứng minh rằng có 132 khối.
3. Chứng minh rằng mỗi tập năm điểm nằm trong đúng một khối.
:::

::: exercise exr:cfsg-small-index {level=3}
Cho $G$ là một nhóm đơn hữu hạn không abel với một phép đối hợp $u$, và cho $m = |C_G(u)|$. Theo @thm:cfsg-brauer-fowler, có một nhóm con thực sự có chỉ số nhỏ hơn $m^2$. Hãy cải thiện điều này: chứng minh rằng $G$ có một nhóm con thực sự có chỉ số nhỏ hơn $m(m + 1)/2$. Với $x \in G$, hãy dùng nhóm con gồm các phần tử $g$ với $gxg^{-1} \in \{x, x^{-1}\}$. Hai cận này nói gì với $A_5$?
:::

::: exercise exr:cfsg-orders-computed {level=4 compute=true}
Viết một chương trình liệt kê mọi nhóm đơn không abel có cấp nhỏ hơn $10^8$. Hãy dùng @thm:cfsg-classification. Có bao nhiêu nhóm, và có bao nhiêu cấp? Những cấp nào thuộc về hai nhóm? Có bao nhiêu nhóm trong số đó không có dạng $\mathrm{PSL}_2(q)$?
:::

::: exercise exr:cfsg-lean-dihedral {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng hai phần tử cấp 2 sinh ra một nhóm nhị diện. Hãy phát biểu điều đó cho mọi nhóm. Trong Mathlib, `DihedralGroup 0` là nhóm nhị diện vô hạn, và `orderOf` bằng 0 với một phần tử có cấp vô hạn.
:::

## Cùng trao đổi

- Một chứng minh dài 15000 trang có phải là một chứng minh không? Điều gì sẽ thuyết phục bạn hơn: một chứng minh thứ hai trong một bộ sách, hay một sự kiểm tra bằng máy tính?
- Một bài báo dùng định lý phân loại cho một bổ đề. Phần mở đầu của nó nên nói gì?
- Bạn có thể kiểm tra phần nào trong bảng các nhóm sporadic bằng một chương trình, và phần nào thì không?
