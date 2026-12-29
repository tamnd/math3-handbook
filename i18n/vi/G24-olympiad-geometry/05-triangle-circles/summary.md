---
title: "Tóm tắt"
source: content/G24-olympiad-geometry/05-triangle-circles/summary.md
source_hash: "fa37b69c"
translator: agent
reviewed_by: ""
---

1. Khi lấy $O$ làm gốc tọa độ, $\mathbf{h} = \mathbf{a} + \mathbf{b} + \mathbf{c}$. Trung điểm các cạnh, chân các đường cao và trung điểm của $AH$, $BH$, $CH$ cùng nằm trên đường tròn chín điểm. Tâm $N$ của đường tròn này là trung điểm của $OH$, và bán kính của nó là $\tfrac12 R$.
2. Mỗi đường tròn bàng tiếp tiếp xúc với một cạnh và với phần kéo dài của hai cạnh kia. Độ dài các đoạn tiếp tuyến là $s$, $s - a$, $s - b$, $s - c$, và $K = rs = r_a (s - a)$.
3. Các tâm đường tròn bàng tiếp tạo thành một tam giác nhọn nhận $I$ làm trực tâm và $ABC$ làm tam giác trực tâm. Đường tròn ngoại tiếp của $ABC$ là đường tròn chín điểm của tam giác tâm bàng tiếp, và đi qua trung điểm $L$ của $II_a$.
4. Phương tích của $I$ đối với đường tròn ngoại tiếp cho $\lvert OI \rvert^2 = R^2 - 2Rr$. Vì vậy $R \ge 2r$, và đẳng thức chỉ xảy ra với tam giác đều.
5. Tam giác thùy túc của $P$ có các cạnh $\lvert PA \rvert \sin A$, $\lvert PB \rvert \sin B$, $\lvert PC \rvert \sin C$. Nó suy biến khi và chỉ khi $P$ nằm trên đường tròn ngoại tiếp, và khi đó ba chân đường vuông góc kẻ từ $P$ nằm trên đường thẳng Simson, đường thẳng này chia đôi $PH$.

## Các định lý của chương

| Kết quả | Nội dung | Nhãn |
| --- | --- | --- |
| trực tâm | $\mathbf{h} = \mathbf{a} + \mathbf{b} + \mathbf{c}$ khi lấy $O$ làm gốc tọa độ, và $\lvert AH \rvert = 2 \lvert OM_a \rvert$ | @prop:tcc-ah-om |
| đường tròn chín điểm | chín điểm nằm trên đường tròn có tâm $N$ và bán kính $\tfrac12 R$ | @thm:tcc-nine-point |
| tâm đường tròn bàng tiếp | đường tròn bàng tiếp tồn tại và tiếp xúc với $BC$ tại một điểm nằm giữa $B$ và $C$ | @prop:tcc-excentres |
| độ dài các đoạn tiếp tuyến | $s - a$, $s - b$, $s - c$ với đường tròn nội tiếp, và $s$ từ $A$ đến đường tròn bàng tiếp góc $A$ | @prop:tcc-tangent-lengths |
| các bán kính và diện tích | $K = rs = r_a (s - a)$ | @prop:tcc-exradius |
| tam giác tâm bàng tiếp | $I$ là trực tâm của nó, và các góc của nó là $90^\circ - \tfrac12 A$, và cứ thế với $B$ và $C$ | @thm:tcc-excentral |
| điểm Nagel | $AD'$, $BE'$, $CF'$ cắt nhau tại một điểm | @prop:tcc-nagel-concurrent |
| hệ thức Euler | $\lvert OI \rvert^2 = R^2 - 2Rr$ và $\lvert OI_a \rvert^2 = R^2 + 2Rr_a$ | @thm:tcc-euler-relation |
| các cạnh của tam giác thùy túc | $\lvert P_b P_c \rvert = \lvert PA \rvert \sin A$ | @prop:tcc-pedal-sides |
| đường thẳng Simson | ba chân đường vuông góc kẻ từ $P$ thẳng hàng khi và chỉ khi $P$ nằm trên $\Gamma$ | @thm:tcc-simson |
| đường thẳng Simson và $H$ | đường thẳng Simson đi qua trung điểm của $PH$ | @prop:tcc-simson-midpoint |

## Các ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_a$ | bán kính đường tròn bàng tiếp góc $A$; $r_b$ và $r_c$ cũng vậy | @sec:tcc-excircles |
| $I_a$ | tâm đường tròn bàng tiếp góc $A$; $I_b$ và $I_c$ được định nghĩa tương tự | @sec:tcc-excircles |
