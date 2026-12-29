---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/03-radical-axis/06-rax-olympiad.md
source_hash: "df37ea61"
translator: agent
reviewed_by: ""
---

Phương tích biến độ dài và điểm chung thành các đẳng thức. Hãy đặt hai câu hỏi: điểm nào có phương tích bằng nhau đối với hai đường tròn, và những đường tròn nào nhận các đường thẳng đã cho làm trục đẳng phương?

::: example ex:rax-imo2009 (IMO 2009, Bài 2)
Bài toán lấy từ kỳ thi Olympic tổ chức tại Bremen [@imo2009]. Cho $ABC$ là một tam giác với tâm đường tròn ngoại tiếp $O$. Cho $P$ là một điểm của cạnh $CA$ và $Q$ là một điểm của cạnh $AB$, cả hai khác các đầu mút. Gọi $K$, $L$, $M$ là trung điểm của $BP$, $CQ$, $PQ$, và gọi $\Gamma$ là đường tròn đi qua $K$, $L$, $M$. Chứng minh rằng nếu đường thẳng $PQ$ tiếp xúc với $\Gamma$ thì $\lvert OP \rvert = \lvert OQ \rvert$.
:::

*Từ hình vẽ đến ý tưởng.* Hai điểm $P$ và $Q$ nằm bên trong đường tròn ngoại tiếp $\Omega$, và $\lvert OP \rvert = \lvert OQ \rvert$ nói rằng chúng có cùng phương tích đối với $\Omega$. Theo @prop:rax-power, điều này có nghĩa là $\lvert AP \rvert \lvert PC \rvert = \lvert AQ \rvert \lvert QB \rvert$. Trong một hình phác, $MK \parallel AB$ và $ML \parallel AC$, nên hai tam giác $MKL$ và $APQ$ có các góc bằng nhau.

::: proof
*Các đường trung bình.* Trong tam giác $PQB$, @thm:pgm-midpoint cho $MK \parallel QB$ và $\lvert MK \rvert = \tfrac{1}{2}\lvert QB \rvert$. Trong tam giác $QPC$, định lý đó cho $ML \parallel PC$ và $\lvert ML \rvert = \tfrac{1}{2}\lvert PC \rvert$. Vậy $MK \parallel AB$ và $ML \parallel AC$.

*Tiếp tuyến.* Vì $PQ$ là tiếp tuyến của $\Gamma$ tại $M$, @prop:dan-tangent cho $\measuredangle MLK \equiv \measuredangle(PQ, MK) \equiv \measuredangle(PQ, AB) \equiv \measuredangle PQA$. Theo cùng cách đó, $\measuredangle MKL \equiv \measuredangle(PQ, ML) \equiv \measuredangle(PQ, AC) \equiv \measuredangle QPA$.

*Các sin.* Theo @prop:dan-signed, hai góc của các tam giác có cùng góc định hướng thì bằng nhau hoặc có tổng bằng $180^\circ$, nên sin của chúng bằng nhau. Định lý sin (@thm:law-sines-circle) trong các tam giác $MKL$ và $APQ$ cho
$$ \frac{\lvert MK \rvert}{\lvert ML \rvert} = \frac{\sin \angle MLK}{\sin \angle MKL} = \frac{\sin \angle PQA}{\sin \angle QPA} = \frac{\lvert AP \rvert}{\lvert AQ \rvert} . $$
Cùng với các đường trung bình, ta được $\lvert QB \rvert \lvert AQ \rvert = \lvert PC \rvert \lvert AP \rvert$.

*Phương tích.* Điểm $P$ nằm giữa $A$ và $C$ trên một dây cung của $\Omega$, nên @prop:rax-power cho $\operatorname{pow}(P, \Omega) = \overline{PA} \cdot \overline{PC} = -\lvert AP \rvert \lvert PC \rvert$. Theo cùng cách đó, $\operatorname{pow}(Q, \Omega) = -\lvert AQ \rvert \lvert QB \rvert$. Hai phương tích bằng nhau, nên $\lvert OP \rvert^2 = \lvert OQ \rvert^2$.
:::

::: example ex:rax-imo1995 (IMO 1995, Bài 1)
Bài toán lấy từ kỳ thi Olympic tổ chức tại Toronto [@imo1995]. Cho $A$, $B$, $C$, $D$ là bốn điểm của một đường thẳng theo thứ tự này. Các đường tròn $\omega_1$ và $\omega_2$ đường kính $AC$ và $BD$ cắt nhau tại $X$ và $Y$, và đường thẳng $XY$ cắt $BC$ tại $Z$. Cho $P \ne Z$ là một điểm của đường thẳng $XY$. Đường thẳng $CP$ cắt lại $\omega_1$ tại $M$, và $BP$ cắt lại $\omega_2$ tại $N$. Chứng minh rằng các đường thẳng $AM$, $DN$ và $XY$ có một điểm chung.
:::

*Từ hình vẽ đến ý tưởng.* Đường thẳng $XY$ là trục đẳng phương của $\omega_1$ và $\omega_2$. Nếu $A$, $M$, $N$, $D$ nằm trên một đường tròn thứ ba thì $AM$ và $DN$ là hai trục đẳng phương còn lại, và tâm đẳng phương là điểm chung cần tìm (@fig:rax-imo1995).

::: figure fig:rax-imo1995 {fig=g24-rax-imo1995 width=0.55}
IMO 1995, Bài 1. Nhờ đường tròn nét đứt đi qua $A$, $M$, $N$, $D$, các đường thẳng $AM$, $DN$ và $XY$ là ba trục đẳng phương, và chúng cắt nhau tại tâm đẳng phương $S$.
:::

::: proof
*Một trường hợp đặc biệt.* Nếu $P = X$ thì $M = N = X$, và ba đường thẳng cùng đi qua $X$. Với $P = Y$ cũng vậy. Từ đây trở đi $P \ne X, Y$, nên $P$ không nằm trên đường tròn nào trong hai đường tròn.

*Trục đẳng phương.* Theo @thm:rax-radical-axis (b), $XY$ là trục đẳng phương, vuông góc với $AD$ tại $Z$, nên $P$ không nằm trên $AD$. Vì $B$ nằm bên trong $\omega_1$ và nằm trên $\omega_2$, hai phương tích của nó khác nhau, và $Z \ne B$. Theo cùng cách đó, $Z \ne C$. Vậy $CP$ không vuông góc với $AC$, nó không phải là tiếp tuyến, và $M \ne C$. Ta cũng có $M \ne A$, vì $P$ không nằm trên $CA$. Vậy $M$ không nằm trên $AD$, và theo cùng cách đó, $N \ne B$ và $N$ không nằm trên $AD$. Nếu $M = N$ thì điểm này nằm trên cả hai đường tròn, nên nó là $X$ hoặc $Y$. Nó nằm trên $CP$ và trên $XY$, và hai đường thẳng này khác nhau vì $Z \ne C$. Vậy nó là $P$, điều này sai. Do đó $M \ne N$.

*Hai đường tròn đi qua bốn điểm.* Hai đường thẳng $CM$ và $BN$ cắt nhau tại $P$, và $\overline{PC} \cdot \overline{PM} = \operatorname{pow}(P, \omega_1) = \operatorname{pow}(P, \omega_2) = \overline{PB} \cdot \overline{PN}$. Theo @thm:rax-power-converse, $B$, $C$, $M$, $N$ cùng nằm trên một đường tròn. Theo @cor:cir-semicircle, $MA \perp MC$ và $NB \perp ND$. Dùng @thm:dan-concyclic cho đường tròn này, ta được
$$ \begin{aligned} \measuredangle AMN &\equiv \measuredangle(MA, MC) + \measuredangle CMN \equiv 90^\circ + \measuredangle CBN , \\ \measuredangle ADN &\equiv \measuredangle(DB, BN) + \measuredangle(BN, DN) \equiv \measuredangle CBN + 90^\circ . \end{aligned} $$
Nếu $M$ nằm trên $AN$ thì $\measuredangle ADN \equiv \measuredangle AMN \equiv 0^\circ$, và $N$ sẽ nằm trên $AD$. Điểm $D$ cũng không nằm trên $AN$, vì $N$ không nằm trên $AD$. Vậy @thm:dan-concyclic cho một đường tròn $\omega_3$ đi qua $A$, $M$, $N$, $D$.

*Tâm đẳng phương.* Các tâm của $\omega_1$ và $\omega_2$ nằm trên $AD$. Nếu tâm của $\omega_3$ cũng nằm trên $AD$ thì nó là trung điểm của $AD$, và $MD \perp MA$ theo @cor:cir-semicircle. Khi đó $MD$ và $MC$ là cùng một đường thẳng, và $C = D$. Vậy ba tâm không thẳng hàng. Các trục đẳng phương của ba cặp đường tròn là $XY$, $AM$ và $DN$, theo @thm:rax-radical-axis (b), và chúng cắt nhau tại một điểm theo @thm:rax-radical-centre (a).
:::

::: check chk:rax-olympiad
1. Trong @ex:rax-imo2009, vì sao $\lvert OP \rvert = \lvert OQ \rvert$ tương đương với $\lvert AP \rvert \lvert PC \rvert = \lvert AQ \rvert \lvert QB \rvert$?
2. Trong @ex:rax-imo1995, điểm nào đóng vai trò của $S$ khi $P = X$?
3. Trong @ex:rax-imo1995, vì sao các điểm $B$, $C$, $M$, $N$ cùng nằm trên một đường tròn?
:::
