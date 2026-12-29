---
title: "Bài tập"
source: content/G24-olympiad-geometry/05-triangle-circles/exercises.md
source_hash: "c01037c5"
translator: agent
reviewed_by: ""
---

Trong mỗi chứng minh, hãy nói rõ những điểm nào có thể trùng nhau, và xét cả các tam giác vuông và các tam giác cân.

::: exercise exr:tcc-four-triangles {level=1}
Cho tam giác $ABC$ không có góc vuông, và gọi $H$ là trực tâm của nó. Chứng minh rằng các tam giác $ABC$, $HBC$, $HCA$, $HAB$ có chung một đường tròn chín điểm.
:::

::: exercise exr:tcc-numbers {level=1}
Cho $a = 14$, $b = 15$, $c = 13$. Tìm $s$, diện tích $K$, $r$, $R$, $r_a$, $r_b$, $r_c$ và $\lvert OI \rvert$. Kiểm tra rằng $r_a + r_b + r_c = 4R + r$ và $1/r = 1/r_a + 1/r_b + 1/r_c$.
:::

::: exercise exr:tcc-antipode {level=1}
Cho tam giác $ABC$ không vuông tại $B$ và cũng không vuông tại $C$. Gọi $P$ là điểm xuyên tâm đối của $A$ trên $\Gamma$. Tìm chân $P_b$, $P_c$ của các đường vuông góc kẻ từ $P$ và đường thẳng Simson của $P$. Kiểm tra @prop:tcc-simson-midpoint với điểm này.
:::

::: exercise exr:tcc-right-radii {level=1}
Cho tam giác $ABC$ vuông tại $C$. Chứng minh rằng $r = s - c$, $r_a = s - b$, $r_b = s - a$ và $r_c = s$. Thử lại kết quả với $a = 3$, $b = 4$, $c = 5$.
:::

::: exercise exr:tcc-exradii-area {level=2}
Chứng minh rằng $\dfrac1r = \dfrac1{r_a} + \dfrac1{r_b} + \dfrac1{r_c}$.
:::

::: exercise exr:tcc-heron {level=2}
Đặt $B$ tại gốc tọa độ và $C$ tại $(a, 0)$, với $A$ nằm phía trên trục $x$. Chỉ ra rằng $I = (s - b, r)$ và $I_a = (s - c, -r_a)$. Dùng $BI \perp BI_a$ để chứng minh $r r_a = (s - b)(s - c)$. Từ đó suy ra công thức Heron $K^2 = s(s - a)(s - b)(s - c)$ và $K^2 = r r_a r_b r_c$.
:::

::: exercise exr:tcc-sum-exradii {level=2}
Chứng minh rằng $r_a + r_b + r_c = 4R + r$. Hãy dùng $(s - b)(s - c) + s(s - a) = bc$ và $K = abc/(4R)$.
:::

::: exercise exr:tcc-from-oha {level=2}
Cho biết các điểm $O$, $H$ và $A$ của một tam giác. Chứng minh rằng $M_a = O + \tfrac12 (H - A)$. Nếu $H \ne A$, chứng minh rằng ba điểm này xác định tam giác, không kể việc đổi tên $B$ và $C$ cho nhau. Nếu $H = A$, chứng minh rằng chúng không xác định tam giác.
:::

::: exercise exr:tcc-orthic-sides {level=2}
Cho $ABC$ là một tam giác nhọn có tam giác trực tâm $DEF$. Chứng minh $\lvert EF \rvert = R \sin 2A$ bằng hai cách: (a) dùng @prop:tcc-pedal-sides cho điểm $H$; (b) dùng đường tròn đường kính $BC$.
:::

::: exercise exr:tcc-ai-aia {level=3}
Chứng minh rằng $\lvert AI \rvert \cdot \lvert AI_a \rvert = bc$. Hãy dùng phương tích của $A$ đối với đường tròn có tâm $L$ trong @cor:tcc-incentre-excentre.
:::

::: exercise exr:tcc-pedal-centres {level=3}
Dùng @prop:tcc-pedal-sides, tìm các cạnh của tam giác thùy túc của $O$ và của $I$. Chứng minh rằng tam giác thùy túc của $I$ có các góc $90^\circ - \tfrac12 A$, $90^\circ - \tfrac12 B$, $90^\circ - \tfrac12 C$.
:::

::: exercise exr:tcc-poncelet {level=3}
Cho tam giác $ABC$ có đường tròn ngoại tiếp $\Gamma$ và đường tròn nội tiếp $\omega$. Cho $P$ là một điểm bất kỳ của $\Gamma$. Chứng minh rằng có hai điểm $Q$, $Q'$ của $\Gamma$ sao cho $\omega$ là đường tròn nội tiếp của tam giác $PQQ'$.
:::

::: exercise exr:tcc-simson-angle {level=3}
Cho $P$ và $Q$ là hai điểm của $\Gamma$, không điểm nào là đỉnh, với các đường thẳng Simson $s_P$ và $s_Q$. Chứng minh rằng $\measuredangle(s_P, BC) \equiv \measuredangle ACP + 90^\circ$ và $\measuredangle(s_P, s_Q) \equiv \measuredangle QCP$. Từ đó suy ra rằng các đường thẳng Simson của hai đầu một đường kính vuông góc với nhau.
:::

::: exercise exr:tcc-fagnano {level=3}
Cho $ABC$ là một tam giác nhọn, và cho các điểm $X$, $Y$, $Z$ lần lượt nằm trên các cạnh $BC$, $CA$, $AB$. Chứng minh rằng chu vi của $XYZ$ lớn hơn hoặc bằng chu vi của tam giác trực tâm.
:::

::: exercise exr:tcc-imo2002 {level=4 source=imo2002}
(IMO 2002, Bài 2.) Cho đoạn thẳng $BC$ là một đường kính của một đường tròn có tâm $O$. Cho $A$ là một điểm của đường tròn, khác $B$, với $\angle AOC > 60^\circ$. Dây cung $EF$ nằm trên đường trung trực của $AO$. Gọi $D$ là điểm chính giữa của cung nhỏ $AB$. Đường thẳng đi qua $O$ và song song với $AD$ cắt $AC$ tại $J$. Chứng minh rằng $J$ là tâm đường tròn nội tiếp của tam giác $CEF$.
:::

::: exercise exr:tcc-imo1994 {level=4 source=imo1994}
(IMO 1994, Bài 2.) Cho tam giác $ABC$ có $\lvert AB \rvert = \lvert AC \rvert$, và gọi $M$ là trung điểm của $BC$. Gọi $O$ là điểm của đường thẳng $AM$ với $OB \perp AB$. Cho $Q$ là một điểm của đoạn thẳng $BC$, khác $B$ và $C$. Cho điểm $E$ của đường thẳng $AB$ và điểm $F$ của đường thẳng $AC$ sao cho $E$, $Q$, $F$ khác nhau và thẳng hàng. Chứng minh rằng $OQ \perp EF$ khi và chỉ khi $\lvert QE \rvert = \lvert QF \rvert$.
:::

## Cùng trao đổi

- Đường tròn chín điểm có chín điểm, nhưng ở một tam giác vuông thì số điểm ít hơn. Hãy giải thích cho một bạn những điểm nào trùng nhau, và vì sao định lý vẫn đúng.
- Đường tròn bàng tiếp góc $A$ tiếp xúc với cạnh $BC$ nhưng nằm ngoài tam giác. Nếu không có hình vẽ, bạn dễ đoán sai độ dài nào trong chương này, và vì sao?
- @thm:tcc-simson cần ba trường hợp. Một chuỗi góc định hướng duy nhất có thể bao gồm cả ba không? Hãy thử cùng một bạn.
