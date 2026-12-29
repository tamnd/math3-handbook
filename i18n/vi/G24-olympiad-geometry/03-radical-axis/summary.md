---
title: "Tóm tắt"
source: content/G24-olympiad-geometry/03-radical-axis/summary.md
source_hash: "62e0a393"
translator: agent
reviewed_by: ""
---

1. Một cái thước trên một đường thẳng cho độ dài đại số $\overline{AB}$. Tích và tỉ số của các độ dài đại số trên một đường thẳng không phụ thuộc vào cái thước.
2. Phương tích $\operatorname{pow}(P, \Gamma) = \lvert OP \rvert^2 - \rho^2$ là tích $\overline{PA} \cdot \overline{PB}$ dọc theo mọi đường thẳng đi qua $P$ và có điểm chung với $\Gamma$, với $A = B$ khi đường thẳng là tiếp tuyến. Dấu của phương tích cho biết $P$ nằm bên ngoài, nằm trên hay nằm bên trong $\Gamma$.
3. Hai tích bằng nhau trên hai đường thẳng đi qua $P$ cho bốn điểm cùng nằm trên một đường tròn, và $\overline{PA} \cdot \overline{PB} = \lvert PT \rvert^2$ cho thấy $PT$ là một tiếp tuyến.
4. Các điểm có phương tích bằng nhau đối với hai đường tròn có tâm khác nhau tạo thành một đường thẳng vuông góc với đường nối tâm. Đường thẳng này tồn tại cả khi hai đường tròn không có điểm chung.
5. Ba trục đẳng phương cắt nhau tại tâm đẳng phương, hoặc song song với nhau, hoặc trùng nhau. Một đường tròn trực giao với ba đường tròn tồn tại khi và chỉ khi tâm đẳng phương có phương tích dương đối với chúng.
6. Các đường tròn của một họ đường tròn đồng trục cùng đi qua hai điểm, hoặc cùng tiếp xúc với một đường thẳng tại một điểm, hoặc có hai điểm giới hạn. Các đường tròn trực giao với họ này tạo thành một họ đường tròn đồng trục thứ hai. Khi một họ đi qua hai điểm, đó là các điểm giới hạn của họ kia.

## Các định lý của chương

| Kết quả | Nội dung | Nhãn |
| --- | --- | --- |
| tỉ số đại số | $\overline{AP}/\overline{PB}$ nhận mọi giá trị khác $-1$, mỗi giá trị đúng một lần | @prop:rax-signed-ratio |
| phương tích của một điểm | $\overline{PA} \cdot \overline{PB} = \operatorname{pow}(P, \Gamma)$ trên mọi đường thẳng đi qua $P$ và có điểm chung với $\Gamma$ | @prop:rax-power |
| định lý đảo | $\overline{PA} \cdot \overline{PB} = \overline{PC} \cdot \overline{PD}$ khi và chỉ khi $A$, $B$, $C$, $D$ cùng nằm trên một đường tròn | @thm:rax-power-converse |
| hiệu của hai phương tích | $\operatorname{pow}(P, \Gamma_1) - \operatorname{pow}(P, \Gamma_2) = 2d\,\delta(P)$ | @lem:rax-difference |
| trục đẳng phương | một đường thẳng vuông góc với $O_1 O_2$, ở mỗi vị trí của hai đường tròn | @thm:rax-radical-axis |
| tâm đẳng phương | ba trục cắt nhau tại một điểm, hoặc song song, hoặc trùng nhau | @thm:rax-radical-centre |
| hai đường tròn trực giao | trực giao khi và chỉ khi $\lvert O_1 O_2 \rvert^2 = \rho_1^2 + \rho_2^2$ | @prop:rax-orthogonal |
| các đường tròn đồng trục | ba loại, theo dấu của $c$; các điểm giới hạn | @prop:rax-limit-points |
| hai họ | các đường tròn trực giao tạo thành một họ đường tròn đồng trục với trục $m$ | @prop:rax-orthogonal-family |

## Các ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{AB}$ | độ dài đại số từ $A$ đến $B$ trên một đường thẳng với một cái thước | @sec:rax-directed-lengths |
| $\operatorname{pow}(P, \Gamma)$ | phương tích của điểm $P$ đối với đường tròn $\Gamma$, $\lvert OP \rvert^2 - \rho^2$ | @sec:rax-power |
