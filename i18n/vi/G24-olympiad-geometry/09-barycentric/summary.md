---
title: "Tóm tắt"
source: content/G24-olympiad-geometry/09-barycentric/summary.md
source_hash: "95d0fdb8"
translator: agent
reviewed_by: ""
---

1. Các tọa độ chuẩn hóa của $P$ là các tỉ số diện tích $[PBC]/[ABC]$, $[APC]/[ABC]$, $[ABP]/[ABC]$. Dấu của chúng cho biết $P$ nằm ở phía nào của mỗi đường thẳng chứa cạnh. Một bộ ba $(x : y : z)$ có tổng khác $0$ vẫn là cùng một điểm khi ta chia nó cho tổng.
2. Các tâm của tam giác có bộ ba ngắn gọn, và nhờ các số Conway $S_A$, $S_B$, $S_C$, tọa độ của $H$ và $O$ cũng ngắn gọn.
3. Ba điểm thẳng hàng, hoặc ba đường thẳng đồng quy hoặc song song với nhau, khi và chỉ khi một định thức bằng $0$. Định lý Ceva và định lý Menelaus đều trở thành một định thức.
4. Tọa độ trọng tâm phù hợp nhất khi phần lớn các điểm là các đỉnh, các tâm hoặc các điểm của các đường thẳng chứa cạnh.

## Các định lý của chương

| Kết quả | Nội dung | Nhãn |
| --- | --- | --- |
| tọa độ tính từ diện tích | bộ ba chuẩn hóa của $P$ là bộ ba tỉ số của các diện tích đại số | @thm:bry-areas |
| các tâm | bộ ba của tám tâm | @prop:bry-centres |
| diện tích | $[P_1 P_2 P_3]$ bằng định thức của các hàng chuẩn hóa nhân với $[ABC]$ | @prop:bry-area-formula |
| đường thẳng | mỗi đường thẳng có phương trình $px + qy + rz = 0$, với $p$, $q$, $r$ không đồng thời bằng nhau | @prop:bry-line |
| hai đường thẳng | hai đường thẳng cắt nhau tại $\mathbf{w}$, hoặc song song khi tổng của $\mathbf{w}$ bằng $0$ | @prop:bry-parallel |
| khoảng cách | $\lvert \mathbf{d} \rvert^2 = -a^2 d_2 d_3 - b^2 d_3 d_1 - c^2 d_1 d_2$ với một vectơ dịch chuyển $\mathbf{d}$ | @thm:bry-distance |
| góc vuông | $-2\, \mathbf{d} \cdot \mathbf{e} = a^2 (d_2 e_3 + d_3 e_2) + b^2 (d_3 e_1 + d_1 e_3) + c^2 (d_1 e_2 + d_2 e_1)$ | @prop:bry-perpendicular |
| đường tròn | một đường tròn có phương trình @eq:bry-circle, với các phương tích của ba đỉnh | @thm:bry-circle |
| ba đường tròn đặc biệt | các phương tích đối với đường tròn ngoại tiếp, đường tròn nội tiếp và đường tròn chín điểm | @cor:bry-circles-named |
| trục đẳng phương | $(u - u')x + (v - v')y + (w - w')z = 0$ | @cor:bry-radical-axis |
| điểm liên hợp đẳng giác | $P^* = (a^2/p : b^2/q : c^2/r)$ khi $P$ nằm ngoài các đường thẳng chứa cạnh và ngoài $\Gamma$ | @prop:bry-isogonal |
| đường tròn nội tiếp và đường tròn chín điểm | trục đẳng phương có phương trình $\sum (a - b)(a - c)\, x = 0$ | @prop:bry-incircle-nine-point |

## Các ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(x : y : z)$ | điểm $(xA + yB + zC)/(x + y + z)$, với tổng bất kỳ khác $0$ | @sec:bry-areas |
| $(x, y, z)$ | cùng điểm đó với bộ ba chuẩn hóa, $x + y + z = 1$ | @sec:bry-areas |
| $S_A$, $S_B$, $S_C$ | các số Conway: $\tfrac12 (b^2 + c^2 - a^2) = (B - A) \cdot (C - A)$ và hai số tương tự | @sec:bry-areas |
