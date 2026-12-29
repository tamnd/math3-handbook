---
title: "Đường tròn chín điểm"
source: content/G24-olympiad-geometry/05-triangle-circles/01-tcc-nine-point.md
source_hash: "aa5b51bf"
translator: agent
reviewed_by: ""
---

Trong S16, chứng minh của kết quả ở phần mở đầu dùng định lý đường trung bình và bỏ qua một số tam giác đặc biệt. Trong một tam giác tù, trực tâm nằm ngoài tam giác, và chân của hai đường cao nằm ngoài các cạnh. Một chứng minh bằng vectơ không cần hình vẽ. Ta lấy tâm đường tròn ngoại tiếp $O$ làm gốc tọa độ. Khi đó vectơ vị trí của ba đỉnh có cùng độ dài $R$, và trực tâm có một công thức ngắn gọn.

Trong mục này, $ABC$ là một tam giác với đường tròn ngoại tiếp $\Gamma$, tâm đường tròn ngoại tiếp $O$, bán kính đường tròn ngoại tiếp $R$ và trực tâm $H$. Trung điểm của $BC$, $CA$, $AB$ lần lượt là $M_a$, $M_b$, $M_c$. Chân các đường cao kẻ từ $A$, $B$, $C$ lần lượt là $D$, $E$, $F$, như trong Chương 2.

## Tam giác trung bình

::: definition def:tcc-medial (Tam giác trung bình) {lean="none: G24 không viết Lean; tam giác trung bình là tam giác tạo bởi ba trung điểm"}
Tam giác $M_a M_b M_c$ tạo bởi trung điểm các cạnh được gọi là **tam giác trung bình** của $ABC$.
:::

Theo @thm:pgm-midpoint, mỗi cạnh của tam giác trung bình song song với một cạnh của $ABC$ và dài bằng một nửa cạnh đó. Vì vậy đường vuông góc kẻ từ $M_a$ đến $M_b M_c$ là đường trung trực của $BC$. Các đường cao của tam giác trung bình là các đường trung trực của $ABC$, và $O$ là trực tâm của tam giác trung bình.

## Trực tâm là một tổng

::: proposition prop:tcc-ah-om (Trực tâm khi gốc tọa độ là $O$) {lean="none: G24 không viết Lean; chứng minh là một phép tính với tích vô hướng"}
Lấy $O$ làm gốc tọa độ, và gọi $\mathbf{a}$, $\mathbf{b}$, $\mathbf{c}$ là vectơ vị trí của các đỉnh. Khi đó trực tâm có vectơ vị trí
$$ \mathbf{h} = \mathbf{a} + \mathbf{b} + \mathbf{c} . $$
Nói riêng, $\overrightarrow{AH} = 2\,\overrightarrow{OM_a}$ và $\lvert AH \rvert = 2 \lvert OM_a \rvert$.
:::

::: proof
Gọi $H'$ là điểm có vectơ vị trí $\mathbf{a} + \mathbf{b} + \mathbf{c}$. Khi đó $\overrightarrow{AH'} = \mathbf{b} + \mathbf{c}$ và $\overrightarrow{CB} = \mathbf{b} - \mathbf{c}$. Theo @prop:dot-self, ta có
$$ (\mathbf{b} + \mathbf{c}) \cdot (\mathbf{b} - \mathbf{c}) = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{c} \rVert^2 = R^2 - R^2 = 0 . $$
Nếu $H' \ne A$ thì $AH' \perp BC$ theo @cor:dot-perpendicular, nên $H'$ nằm trên đường cao kẻ từ $A$. Nếu $H' = A$ thì điểm này cũng nằm trên đường cao đó. Theo cùng cách đó, $H'$ nằm trên các đường cao kẻ từ $B$ và $C$. Hai đường cao vuông góc với hai cạnh không song song, nên chúng chỉ cắt nhau tại một điểm. Vậy $H' = H$. Theo @prop:midpoint-vector, $\overrightarrow{OM_a} = \tfrac12 (\mathbf{b} + \mathbf{c})$, nên $\overrightarrow{AH} = \mathbf{b} + \mathbf{c} = 2\,\overrightarrow{OM_a}$.
:::

Chứng minh này không dùng hình vẽ nào. Vì vậy công thức đúng với mọi dạng của tam giác. Trong một tam giác vuông tại $A$, công thức cho $\mathbf{h} = \mathbf{a}$, vì $BC$ là một đường kính và $\mathbf{b} + \mathbf{c} = \mathbf{0}$. Trong một tam giác đều, $O$ cũng là trọng tâm, nên $\mathbf{a} + \mathbf{b} + \mathbf{c} = \mathbf{0}$ và $H = O$.

## Chín điểm trên một đường tròn

Gọi $A_1$, $B_1$, $C_1$ lần lượt là trung điểm của $AH$, $BH$, $CH$.

::: theorem thm:tcc-nine-point (Đường tròn chín điểm) {lean="none: G24 không viết Lean; chứng minh là một phép tính với vectơ"}
Gọi $N$ là trung điểm của $OH$. Chín điểm $M_a$, $M_b$, $M_c$, $D$, $E$, $F$, $A_1$, $B_1$, $C_1$ cùng nằm trên đường tròn có tâm $N$ và bán kính $\tfrac12 R$. Các đoạn thẳng $M_a A_1$, $M_b B_1$, $M_c C_1$ là các đường kính của đường tròn này.
:::

@fig:tcc-nine-point cho thấy đường tròn này trong một tam giác tù.

::: figure fig:tcc-nine-point {fig=g24-tcc-nine-point width=0.6}
Một tam giác tù. Tâm $N$ của đường tròn chín điểm là trung điểm của $OH$, và $G$ nằm trên cùng đường thẳng đó. Đoạn thẳng nét đứt từ $M_a$ đến $A_1$ là một đường kính, và từ chân đường cao $D$ ta nhìn đường kính này dưới một góc vuông.
:::

::: proof
Lấy $O$ làm gốc tọa độ. Theo @prop:tcc-ah-om và @prop:midpoint-vector, $\mathbf{n} = \tfrac12 (\mathbf{a} + \mathbf{b} + \mathbf{c})$. Khi đó ta có
$$ \mathbf{m}_a - \mathbf{n} = \tfrac12 (\mathbf{b} + \mathbf{c}) - \mathbf{n} = -\tfrac12 \mathbf{a} , \qquad \mathbf{a}_1 - \mathbf{n} = \tfrac12 (\mathbf{a} + \mathbf{h}) - \mathbf{n} = \tfrac12 \mathbf{a} . $$
Cả hai vectơ có độ dài $\tfrac12 R$, và chúng là hai vectơ đối nhau. Vì vậy $M_a$ và $A_1$ nằm trên đường tròn có tâm $N$ và bán kính $\tfrac12 R$, và $N$ là trung điểm của $M_a A_1$. Phép tính này cũng đúng với $B$ và $C$.

Bây giờ xét chân đường cao $D$. Vì $\overrightarrow{M_a A_1} = \mathbf{a}$, hai điểm $M_a$ và $A_1$ khác nhau. Hai điểm $A$ và $H$ nằm trên đường cao kẻ từ $A$, nên $A_1$ cũng nằm trên đó. Đường cao này là đường thẳng $AD$. Nếu $D = M_a$ hoặc $D = A_1$ thì $D$ nằm trên đường tròn. Nếu không thì đường thẳng $DM_a$ là đường thẳng $BC$, còn $DA_1$ là đường cao, nên $\angle M_a D A_1 = 90^\circ$. Theo @cor:cir-semicircle (b), $D$ nằm trên đường tròn đường kính $M_a A_1$. Lập luận này cũng đúng với $E$ và $F$.
:::

Đường tròn này chính là [[nine-point-circle|đường tròn chín điểm]] của S16. Các vectơ cũng cho lại đường thẳng Euler của @thm:ctr-euler-line. Trọng tâm có vectơ vị trí $\mathbf{g} = \tfrac13 (\mathbf{a} + \mathbf{b} + \mathbf{c})$, nên $\mathbf{g} = \tfrac13 \mathbf{h}$ và $\mathbf{n} = \tfrac12 \mathbf{h}$. Vậy $O$, $G$, $N$, $H$ cùng nằm trên một đường thẳng, với $\overrightarrow{OG} = \tfrac13 \overrightarrow{OH}$ và $\overrightarrow{ON} = \tfrac12 \overrightarrow{OH}$.

Chín điểm này không nhất thiết khác nhau. Trong một tam giác cân với $\lvert AB \rvert = \lvert AC \rvert$, chân đường cao $D$ là trung điểm $M_a$. Trong một tam giác đều, $H = O = N$, chân của ba đường cao là ba trung điểm, và chỉ có sáu điểm. Trong một tam giác vuông tại $A$, ta có $H = A$. Khi đó $A_1 = A$, $B_1 = M_c$ và $C_1 = M_b$, còn chân các đường cao kẻ từ $B$ và $C$ đều là $A$. Chỉ còn lại nhiều nhất năm điểm: $A$, $D$, $M_a$, $M_b$, $M_c$. Nếu thêm $\lvert AB \rvert = \lvert AC \rvert$ thì $D = M_a$ và còn lại bốn điểm.

## Đường tròn chia đôi các đoạn thẳng kẻ từ $H$

::: example ex:tcc-half-way (Trung điểm của các đoạn thẳng nối $H$ với đường tròn ngoại tiếp)
Cho $P$ là một điểm của đường tròn ngoại tiếp $\Gamma$. Chứng minh rằng trung điểm của $HP$ nằm trên đường tròn chín điểm.
:::

*Từ hình vẽ đến ý tưởng.* Ta đã biết ba trường hợp: với $P = A$, $B$, $C$, các trung điểm là $A_1$, $B_1$, $C_1$. Trong @fig:tcc-nine-point, đường tròn chín điểm trông như $\Gamma$ được thu nhỏ về phía $H$ còn một nửa kích thước. Lấy $O$ làm gốc tọa độ, ta dùng vectơ kiểm tra được ngay điều này.

::: proof
Lấy $O$ làm gốc tọa độ, và gọi $Q$ là trung điểm của $HP$. Theo @prop:midpoint-vector, $\mathbf{q} = \tfrac12 (\mathbf{h} + \mathbf{p})$. Vì $\mathbf{n} = \tfrac12 \mathbf{h}$ theo chứng minh của @thm:tcc-nine-point, ta có $\mathbf{q} - \mathbf{n} = \tfrac12 \mathbf{p}$, và vectơ này có độ dài $\tfrac12 R$. Vậy $Q$ nằm trên đường tròn chín điểm.
:::

Xét phép biến hình biến mỗi điểm $P$ thành trung điểm của $HP$. Phép biến hình này biến $\Gamma$ thành đường tròn chín điểm. Chương 6 gọi một phép biến hình như vậy là một phép vị tự, có tâm $H$ và tỉ số $\tfrac12$. @sec:tcc-simson dùng phép vị tự này một lần nữa.

::: check chk:tcc-nine-point
1. Cho một tam giác có $\lvert OM_a \rvert = 3$. Tìm $\lvert AH \rvert$. Đáp số có phụ thuộc vào góc tại $A$ không?
2. Cho $O = (0, 0)$, $A = (0, 5)$, $B = (-3, -4)$ và $C = (4, -3)$. Tìm $H$, $N$ và bán kính của đường tròn chín điểm.
3. Trong một tam giác vuông tại $A$, những điểm nào trong chín điểm trùng nhau?
:::
