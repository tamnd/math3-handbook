---
title: "Tiếp tuyến và tính chất phản xạ"
source: content/S24-precalculus/05-focus-directrix/02-fdx-reflection.md
source_hash: "8d2182f0"
translator: agent
reviewed_by: ""
---

Một tia sáng chiếu vào một gương phẳng rời gương với cùng góc mà nó đi tới. Trong S16, @exr:iso-heron-reflection đã tìm ra quy tắc này như đường đi ngắn nhất từ một điểm đến một điểm khác qua gương. Một gương cong hành xử tại mỗi điểm như một gương phẳng đặt dọc theo tiếp tuyến tại điểm đó. Vậy để theo dõi một tia đi vào một chiếc chảo, ta cần tiếp tuyến của parabol, và đường chuẩn cho ta tiếp tuyến đó mà gần như không cần đại số.

## Tiếp tuyến là một đường trung trực

Lấy parabol $x^2 = 4fy$ với $f > 0$, tiêu điểm $F = (0, f)$ và đường chuẩn $\ell$ của nó là đường thẳng $y = -f$. Với một điểm $P = (x_0, y_0)$ của parabol, gọi $D = (x_0, -f)$ là chân đường vuông góc hạ từ nó xuống $\ell$. Khi đó $PF = PD$, nên $P$ nằm trên [[perpendicular-bisector|đường trung trực]] của đoạn thẳng $FD$, như trong @fig:fdx-tangent.

::: lemma lem:fdx-bisector-tangent (Tiếp tuyến là trung trực của $FD$)
Gọi $m$ là đường trung trực của $FD$. Khi đó $m$ đi qua $P$, nó không thẳng đứng, và nó chỉ gặp parabol tại $P$. Vậy $m$ là [[tangent-to-parabola|tiếp tuyến]] tại $P$, theo nghĩa của @def:sys-tangent. Nó đi qua trung điểm $M = \left(\frac{x_0}{2}, 0\right)$ của $FD$.
:::

::: proof
Đường trung trực của $FD$ là tập hợp các điểm cách đều $F$ và $D$, và $PF = PD$, nên $P$ nằm trên $m$. Các điểm $F$ và $D$ có các độ cao khác nhau $f$ và $-f$, nên $FD$ không nằm ngang, và $m$, vuông góc với nó, không thẳng đứng.

Cho $Q$ là một điểm của $m$ khác $P$, và gọi $E$ là chân đường vuông góc hạ từ nó xuống $\ell$. Nếu $E = D$, thì $Q$ nằm trên đường thẳng đứng qua $D$, đường này chỉ gặp $m$ tại $P$; vậy $E \neq D$. Khi đó $QD$ là cạnh huyền của tam giác vuông $QED$, và
$$ QF = QD > QE = d(Q, \ell). $$
Vậy $Q$ không nằm trên parabol. Trung điểm của $F = (0, f)$ và $D = (x_0, -f)$ là $\left(\frac{x_0}{2}, 0\right)$.
:::

::: figure fig:fdx-tangent {fig=s24-fdx-tangent width=0.6}
Parabol $x^2 = 4y$ và điểm $P = (3, 2.25)$ của nó. Tiếp tuyến tại $P$ là đường trung trực của $F$ và $D$, và nó đi qua trung điểm $M$ của chúng. Một tia đi thẳng xuống $P$ rời đi theo $PF$: ba góc được đánh dấu bằng nhau.
:::

Bổ đề cũng cho hệ số góc của tiếp tuyến. Đường thẳng $m$ đi qua $M = \left(\frac{x_0}{2}, 0\right)$ và $P = (x_0, y_0)$, nên với $x_0 \neq 0$, hệ số góc của nó là
$$ \frac{y_0 - 0}{x_0 - \frac{x_0}{2}} = \frac{2y_0}{x_0} = \frac{x_0}{2f}, $$
nhờ $y_0 = \frac{x_0^2}{4f}$. Với $y = x^2$, có $f = \frac{1}{4}$, hệ số góc là $2x_0$, như trong @prop:sys-tangent-slope của S15. Tại đỉnh, $x_0 = 0$, hai điểm $P$ và $M$ trùng nhau, và tiếp tuyến là trục $x$.

## Các góc bằng nhau

::: theorem thm:fdx-reflection (Tính chất phản xạ của parabol)
Tại mỗi điểm $P$ của một parabol, tiếp tuyến tạo các góc bằng nhau với đoạn thẳng $PF$ nối đến tiêu điểm và với đường thẳng qua $P$ song song với trục. Vậy một tia đi song song với trục và chạm vào mặt trong của parabol tại $P$ sẽ rời đi theo $PF$, qua tiêu điểm. Một tia đi ra từ tiêu điểm sẽ rời đi song song với trục.
:::

::: proof
Nếu $P$ là đỉnh, tia chạy dọc theo trục, chạm vào tiếp tuyến theo phương vuông góc, và đi thẳng ngược lại qua $F$. Nếu không, tam giác $FPD$ có $PF = PD$, nên nó là một [[isosceles-triangle|tam giác cân]] có đỉnh $P$. Các tam giác $PMF$ và $PMD$ có $PF = PD$, $MF = MD$ và cạnh chung $PM$, nên chúng bằng nhau theo trường hợp ba cạnh. Vậy tiếp tuyến $PM$ tạo các góc bằng nhau với $PF$ và với $PD$.

Đường thẳng $PD$ là đường thẳng đứng qua $P$, song song với trục. Một tia đi xuống theo đường thẳng này đến $P$ thì đến theo phần kéo dài của $DP$ phía trên $P$. Góc giữa phần kéo dài này và tiếp tuyến, ở phía bên kia của $P$, đối đỉnh với góc giữa $PD$ và tiếp tuyến. Vậy tia tới và tia đi ra $PF$ tạo các góc bằng nhau với tiếp tuyến, và đó là định luật phản xạ của gương. Một tia từ $F$ đi ngược lại đúng con đường này.
:::

Đây là **tính chất phản xạ** của parabol: mọi tia song song với trục đều được gửi đến tiêu điểm, như trong @fig:fdx-opening. Góc của mỗi tia phụ thuộc vào chỗ nó chạm vào, nhưng tất cả đều gặp nhau tại $F$. Từ *focus* trong tiếng Latinh nghĩa là “lò sưởi”: ánh nắng được một gương parabol thu lại sẽ tụ ở tiêu điểm với đủ nhiệt để nhóm lửa. Một chứng minh thứ hai, với một tam giác cân trên trục, nằm ở @exr:fdx-isosceles.

## Gấp ra một parabol

Bổ đề cho một cách làm ra một parabol từ một tờ giấy. Đánh dấu một điểm $F$ gần mép dưới của tờ giấy, và lấy mép đó làm đường thẳng $\ell$. Chọn một điểm $D$ trên mép và gấp tờ giấy sao cho $D$ rơi đúng vào $F$. Nếp gấp là tập hợp các điểm cách đều $D$ và $F$, tức là đường trung trực của $FD$. Vậy theo @lem:fdx-bisector-tangent, nó là một tiếp tuyến của parabol có tiêu điểm $F$ và đường chuẩn $\ell$. Lặp lại với nhiều điểm $D$, và các nếp gấp phác ra parabol, như trong @fig:fdx-fold.

::: figure fig:fdx-fold {fig=s24-fdx-fold width=0.75}
Mười bảy nếp gấp, mỗi nếp tạo ra bằng cách gấp một điểm $D$ của đường thẳng $\ell$ (đường đậm ở dưới cùng) lên điểm $F$. Mọi nếp gấp đều tiếp xúc với parabol có tiêu điểm $F$ và đường chuẩn $\ell$, và cùng nhau chúng phác ra parabol đó.
:::

## Thiết kế một chiếc chảo

::: example ex:fdx-dish (Đầu thu đặt ở đâu)
Một chiếc chảo có đường kính 60 cm, với độ sâu 9 cm. Đặt đỉnh của nó tại gốc tọa độ với trục hướng lên trên, như trong @fig:fdx-dish. Vành của nó đi qua $(30, 9)$, và mặt cắt là $x^2 = 4fy$, nên $900 = 4f \cdot 9$ và $f = 25$. Đầu thu đặt trên trục, cách đáy chảo 25 cm. Tức là cao hơn vành 16 cm, và đó là lý do cần của một chiếc chảo chìa ra xa như vậy.
:::

::: figure fig:fdx-dish {fig=s24-fdx-dish width=0.7}
Một chiếc chảo đường kính 60 cm, với độ sâu 9 cm, vẽ đúng tỉ lệ. Tiêu điểm $F$, nơi đặt đầu thu, cách đáy 25 cm, nằm khá xa phía ngoài vành.
:::

Một chiếc chảo sâu có tiêu điểm nằm trong lòng chảo, còn một chiếc chảo nông có tiêu điểm ở xa bên ngoài. Với một chiếc chảo có độ rộng $w$ và độ sâu $h$, vành nằm tại $\left(\frac{w}{2}, h\right)$, nên $\frac{w^2}{4} = 4fh$ và $f = \frac{w^2}{16h}$. Một chiếc đèn pha ô tô dùng tính chất phản xạ theo chiều ngược lại. Bóng đèn nằm tại tiêu điểm của một gương parabol, và ánh sáng rời bóng đèn đi về phía gương sẽ đi ra thành một chùm song song.

## Đường elip phản xạ từ tiêu điểm này sang tiêu điểm kia

Đường elip cũng có một tính chất phản xạ, với tiêu điểm thứ hai thay cho nguồn sáng ở rất xa. Như với đường tròn trong S16, một tiếp tuyến của một đường elip là một đường thẳng gặp nó tại đúng một điểm.

::: proposition prop:fdx-ellipse-reflection (Tính chất phản xạ của đường elip)
Cho $P$ là một điểm của một đường elip có các tiêu điểm $F_1$ và $F_2$. Đường thẳng $m$ qua $P$ tạo các góc bằng nhau với $PF_1$ và với $PF_2$, ở hai phía của nó, là tiếp tuyến tại $P$. Vậy một tia từ $F_1$ chạm vào mặt trong của đường elip tại $P$ sẽ được phản xạ qua $F_2$.
:::

::: proof
Nếu $P$ nằm trên đường thẳng $F_1F_2$, nó là một đỉnh, $m$ là đường thẳng đứng tại đó, và khẳng định đúng do tính đối xứng. Nếu không, gọi $F_2'$ là [[reflection-in-a-line|ảnh đối xứng]] của $F_2$ qua $m$, như trong @fig:fdx-ellipse-reflect. Phép đối xứng giữ nguyên $P$ và biến tia $PF_2$ thành tia ở phía bên kia của $m$ tạo cùng một góc với $m$. Đó là phần kéo dài của $F_1P$ vượt quá $P$. Vậy $F_2'$ nằm trên đường thẳng $F_1P$, ở phía bên kia của $P$, với $PF_2' = PF_2$, và
$$ F_1F_2' = PF_1 + PF_2 = 2a. $$
Cho $Q$ là một điểm bất kỳ khác của $m$. Khi đó $QF_2 = QF_2'$, vì $m$ là gương. Các điểm $F_1$, $Q$ và $F_2'$ không thẳng hàng, vì đường thẳng $F_1F_2'$ chỉ gặp $m$ tại $P$. Theo bất đẳng thức tam giác,
$$ QF_1 + QF_2 = QF_1 + QF_2' > F_1F_2' = 2a, $$
nên $Q$ nằm ngoài đường elip. Vậy $m$ chỉ gặp đường elip tại $P$, và nó là tiếp tuyến. Các góc bằng nhau chính là định luật phản xạ của gương.
:::

::: figure fig:fdx-ellipse-reflect {fig=s24-fdx-ellipse-reflect width=0.65}
Đường elip $\frac{x^2}{25} + \frac{y^2}{9} = 1$ với tiếp tuyến tại $P$. Một tia từ $F_1$ được phản xạ đến $F_2$, với các góc bằng nhau ở hai phía. Ảnh đối xứng $F_2'$ của $F_2$ qua tiếp tuyến nằm trên đường thẳng $F_1P$, cách $F_1$ một khoảng $2a = 10$.
:::

Đây là chứng minh của S16 cho đường đi ngắn nhất dội lại từ một đường thẳng. Trong mọi đường đi từ $F_1$ đến $F_2$ qua đường thẳng $m$, đường đi qua $P$ là ngắn nhất, và mọi đường đi khác đều dài hơn $2a$. Đường hypebol có một tính chất tương tự, với tiếp tuyến nằm giữa hai đường thẳng nối đến hai tiêu điểm thay vì nằm ngoài chúng; đó là @exr:fdx-hyperbola-reflect.

::: check chk:fdx-reflection
1. Một chiếc chảo có đường kính 1.2 m, với độ sâu 0.2 m. Tiêu điểm cách đáy chảo bao xa?
2. Dùng @lem:fdx-bisector-tangent để tìm tiếp tuyến của $x^2 = 4y$ tại $(2, 1)$, và kiểm tra rằng nó chỉ gặp parabol một lần.
3. Một âm thanh phát ra tại tiêu điểm $(-4, 0)$ của căn phòng hình elip $\frac{x^2}{25} + \frac{y^2}{9} = 1$. Mọi tiếng vọng của nó từ bức tường đi qua đâu?
4. Một tia đi dọc theo trục của một gương parabol. Sau khi chạm vào gương, nó đi đâu?
:::
