---
title: Dịch chuyển và mũi tên
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/01-moves-and-arrows.md
source_hash: "f68e5255"
translator: agent
reviewed_by: ""
---

Hãy can một tam giác $ABC$ lên một tờ giấy can, rồi trượt tờ giấy trên mặt bàn mà không xoay nó. Mỗi điểm của tam giác đều dịch chuyển, và @fig:same-move cho thấy $A$, $B$ và $C$ đi đến đâu. Ba mũi tên từ $A$ đến $A'$, từ $B$ đến $B'$ và từ $C$ đến $C'$ song song với nhau, có cùng độ dài và cùng hướng. Điều đó cũng đúng với mọi điểm khác của tờ giấy. Vậy chỉ một mũi tên đã cho biết toàn bộ dịch chuyển: nếu bạn biết $A$ đi đến đâu thì bạn biết mọi điểm đi đến đâu.

::: figure fig:same-move {fig=s23-same-move width=0.7}
Một phép trượt mặt phẳng dời mỗi điểm theo cùng một mũi tên. Các mũi tên từ $A$, $B$ và $C$ đến ảnh của chúng song song, dài bằng nhau và cùng hướng.
:::

Bạn đã biết dịch chuyển này từ hình học: đó là một [phép tịnh tiến]{.idx}. Một phép tịnh tiến dời mọi điểm của mặt phẳng đi cùng một khoảng theo cùng một hướng. Ta chỉ dùng ba tính chất của phép tịnh tiến từ các tập hình học:

1. Với hai điểm bất kỳ $A$ và $B$, có đúng một phép tịnh tiến biến $A$ thành $B$.
2. Một phép tịnh tiến biến mỗi đoạn thẳng thành một đoạn thẳng song song và có cùng độ dài.
3. Thực hiện liên tiếp hai phép tịnh tiến thì lại được một phép tịnh tiến.

## Đoạn thẳng có hướng và vectơ

Một mũi tên là một đoạn thẳng có điểm đầu và điểm cuối. Ta đặt cho nó một cái tên.

::: definition def:directed-segment (Đoạn thẳng có hướng)
Cho $A$ và $B$ là hai điểm của mặt phẳng. **Đoạn thẳng có hướng** từ $A$ đến $B$ là đoạn thẳng $AB$ có kèm theo một hướng: $A$ là điểm đầu và $B$ là điểm cuối của nó. Ta vẽ nó thành một mũi tên từ $A$ đến $B$. Khi $A = B$, đoạn thẳng có hướng chỉ là một điểm $A$.
:::

::: lean def:directed-segment
:::

Một đoạn thẳng có hướng có vị trí: nó bắt đầu tại một điểm. Dịch chuyển mà nó mô tả thì không có vị trí: dịch chuyển ấy tác động lên toàn bộ mặt phẳng. Ta gọi dịch chuyển này là một vectơ.

::: definition def:vector-of-segment (Vectơ của một đoạn thẳng có hướng)
Cho $A$ và $B$ là hai điểm. Vectơ $\overrightarrow{AB}$ là phép tịnh tiến của mặt phẳng biến $A$ thành $B$. Hai đoạn thẳng có hướng, từ $A$ đến $B$ và từ $C$ đến $D$, cho cùng một vectơ khi phép tịnh tiến này biến $C$ thành $D$; khi đó ta viết $\overrightarrow{AB} = \overrightarrow{CD}$.
:::

::: lean def:vector-of-segment
:::

Vậy một [[vector>|vectơ]] là một dịch chuyển của mặt phẳng, và mỗi đoạn thẳng có hướng từ một điểm đến ảnh của nó là một hình vẽ của vectơ đó, gọi là một [mũi tên]{.idx} của vectơ. Một vectơ có vô số mũi tên, mỗi điểm của mặt phẳng là điểm đầu của một mũi tên. Ta đặt tên vectơ bằng chữ in đậm: $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$. Khi viết tay, bạn đặt một mũi tên nhỏ trên chữ cái, $\vec{v}$, hoặc gạch một nét dưới nó.

Phép tịnh tiến biến $A$ thành $A$ không dời điểm nào cả. Đó là [[zero-vector>|vectơ không]], ký hiệu $\mathbf{0}$, và $\overrightarrow{AA} = \overrightarrow{BB} = \mathbf{0}$ với mọi điểm $A$ và $B$.

Ta gọi [độ dài]{.idx sub=“của vectơ”} của một vectơ $\mathbf{v}$ là độ dài của một mũi tên bất kỳ của nó; theo tính chất 2, mọi mũi tên của nó có cùng độ dài. Ta ký hiệu độ dài đó là $\lVert \mathbf{v} \rVert$. Vectơ không có độ dài $0$, còn mọi vectơ khác có độ dài dương.

::: example ex:arrows-on-a-grid
@fig:arrows-grid vẽ bốn đoạn thẳng có hướng trên một lưới điểm. Để đi từ $A$ đến $B$, bạn đi 3 bước sang phải và 2 bước lên trên, và từ $C$ đến $D$ cũng vậy. Phép tịnh tiến biến $A$ thành $B$ dời mọi điểm 3 bước sang phải và 2 bước lên trên, nên nó biến $C$ thành $D$, và $\overrightarrow{AB} = \overrightarrow{CD}$. Cả hai mũi tên đều dài $\sqrt{3^2 + 2^2} = \sqrt{13}$ bước.

Từ $E$ đến $F$, bạn đi 2 bước sang phải và 3 bước lên trên. Mũi tên này cũng dài $\sqrt{13}$, nhưng nó chỉ theo một hướng khác, nên $\overrightarrow{EF} \ne \overrightarrow{AB}$: cùng độ dài thôi thì chưa đủ. Từ $G$ đến $H$, bạn đi 3 bước sang trái và 2 bước xuống dưới. Mũi tên này song song với $AB$ và dài bằng nó, nhưng chỉ theo hướng ngược lại, nên $\overrightarrow{GH} \ne \overrightarrow{AB}$.
:::

::: figure fig:arrows-grid {fig=s23-arrows-grid width=0.75}
$\overrightarrow{AB} = \overrightarrow{CD}$: cùng một dịch chuyển, vẽ ở hai chỗ. $EF$ có cùng độ dài nhưng khác hướng, còn $GH$ chỉ theo hướng ngược lại.
:::

## Khi nào hai mũi tên cho cùng một vectơ

Trên hình vẽ, $\overrightarrow{AB} = \overrightarrow{CD}$ nghĩa là $ABDC$ là một hình bình hành. Hãy chú ý thứ tự các chữ cái: bạn đi từ $A$ đến $B$, rồi đến $D$, rồi quay về qua $C$. Hai đường chéo của hình bình hành này là $AD$ và $BC$, và hai đường chéo của một hình bình hành cắt nhau tại trung điểm của mỗi đường. Từ đó ta có một phép thử dùng được trong mọi trường hợp, kể cả khi bốn điểm cùng nằm trên một đường thẳng (@fig:equal-arrows).

::: figure fig:equal-arrows {fig=s23-equal-arrows width=0.85}
Phép thử hai mũi tên bằng nhau. (a) Khi $\overrightarrow{AB} = \overrightarrow{CD}$, hai đường chéo $AD$ và $BC$ của hình bình hành $ABDC$ cắt nhau tại trung điểm chung $M$ của chúng. (b) Trên một đường thẳng điều này vẫn đúng: $AD$ và $BC$ có cùng trung điểm $M$.
:::

::: proposition prop:equal-arrows-midpoint (Hai mũi tên bằng nhau và trung điểm)
Cho $A$, $B$, $C$ và $D$ là bốn điểm. Khi đó $\overrightarrow{AB} = \overrightarrow{CD}$ khi và chỉ khi hai đoạn thẳng $AD$ và $BC$ có cùng trung điểm.
:::

::: proof
Gọi $t$ là phép tịnh tiến biến $A$ thành $B$. Ta xét hai trường hợp.

Trường hợp thứ nhất: bốn điểm không cùng nằm trên một đường thẳng. Nếu $t$ biến $C$ thành $D$ thì $AB$ và $CD$ là hai mũi tên của cùng một phép tịnh tiến, nên chúng song song, dài bằng nhau và cùng hướng. Nếu $C$ nằm trên đường thẳng $AB$ thì $D$ cũng nằm trên đó, vì $t$ trượt đường thẳng $AB$ dọc theo chính nó. Điều này không xảy ra, nên $ABDC$ là một tứ giác, và hai cạnh đối $AB$ và $DC$ của nó song song và bằng nhau. Một tứ giác như vậy là hình bình hành, và hai đường chéo $AD$ và $BC$ của hình bình hành cắt nhau tại trung điểm của mỗi đường. Vậy chúng có cùng trung điểm. Ngược lại, giả sử $AD$ và $BC$ có cùng trung điểm $M$. Khi đó $A \ne D$, $B \ne C$, và hai đường thẳng $AD$ và $BC$ khác nhau: nếu không thì cả bốn điểm sẽ nằm trên một đường thẳng qua $M$. Một tứ giác có hai đường chéo cắt nhau tại trung điểm của mỗi đường là hình bình hành, nên $ABDC$ là hình bình hành, và $CD$ song song với $AB$, dài bằng nó và cùng hướng. Phép tịnh tiến $t$ biến $C$ thành điểm nằm ở khoảng cách ấy theo hướng ấy, tức là $D$.

Trường hợp thứ hai: bốn điểm cùng nằm trên một đường thẳng. Đặt một trục số lên đường thẳng đó, và gọi $a$, $b$, $c$ và $d$ là các số ứng với $A$, $B$, $C$ và $D$. Phép tịnh tiến $t$ biến mỗi điểm $x$ của đường thẳng thành $x + (b - a)$. Vậy $t$ biến $C$ thành $D$ đúng khi $d = c + b - a$, tức là khi $a + d = b + c$. Chia cho 2: điều này nói rằng $\tfrac{a + d}{2} = \tfrac{b + c}{2}$, nên trung điểm của $AD$ và trung điểm của $BC$ là một điểm.
:::

::: lean prop:equal-arrows-midpoint
:::

Bạn có thể xoay hình bình hành theo cách khác: $ABDC$ là hình bình hành đúng khi $ACDB$ là hình bình hành. Nói theo ngôn ngữ vectơ, $\overrightarrow{AB} = \overrightarrow{CD}$ đúng khi $\overrightarrow{AC} = \overrightarrow{BD}$. Mệnh đề trên cũng chứng minh điều này, vì cả hai khẳng định đều nói rằng $AD$ và $BC$ có cùng trung điểm.

Tính chất tiếp theo nói rằng bạn có thể vẽ một vectơ từ bất kỳ điểm nào bạn muốn, và khi đó điểm cuối được xác định.

::: proposition prop:arrow-from-any-point (Mỗi điểm có đúng một mũi tên)
Cho $\mathbf{v}$ là một vectơ và $P$ là một điểm. Khi đó có đúng một điểm $Q$ sao cho $\overrightarrow{PQ} = \mathbf{v}$.
:::

::: proof
Vectơ $\mathbf{v}$ là một phép tịnh tiến. Gọi $Q$ là ảnh của $P$ qua phép tịnh tiến đó. Vectơ $\overrightarrow{PQ}$ là phép tịnh tiến biến $P$ thành $Q$, và theo tính chất 1 chỉ có một phép như vậy, nên $\overrightarrow{PQ} = \mathbf{v}$. Nếu cũng có $\overrightarrow{PR} = \mathbf{v}$ thì $\mathbf{v}$ biến $P$ thành $R$; một phép tịnh tiến biến $P$ thành duy nhất một điểm, nên $R = Q$.
:::

::: lean prop:arrow-from-any-point
:::

Ta nói rằng $\mathbf{v}$ dời $P$ đến $Q$, hoặc rằng ta vẽ $\mathbf{v}$ từ $P$.

::: pitfall pit:vector-has-no-place (Vectơ không có vị trí)
Một điểm có vị trí nhưng không có hướng. Một vectơ có hướng và độ dài nhưng không có vị trí. Câu hỏi “vectơ $\mathbf{v}$ ở đâu?” không có câu trả lời; câu hỏi “$\mathbf{v}$ dời điểm $P$ đến đâu?” có đúng một câu trả lời. Trong @fig:arrows-grid, mũi tên từ $A$ đến $B$ và mũi tên từ $C$ đến $D$ là hai đoạn thẳng có hướng khác nhau, nhưng là một vectơ. Nếu bạn nghĩ $\overrightarrow{AB}$ là “mũi tên nằm ở $A$” thì bạn sẽ không thấy rằng nó cũng nằm ở $C$.
:::

::: check chk:moves-and-arrows
1. Trong @fig:arrows-grid, có phải $\overrightarrow{BA} = \overrightarrow{GH}$ không?
2. $ABCD$ là một hình bình hành, các đỉnh được kể theo thứ tự này quanh hình. Khẳng định nào sau đây đúng: $\overrightarrow{AB} = \overrightarrow{DC}$, $\overrightarrow{AB} = \overrightarrow{CD}$, $\overrightarrow{AD} = \overrightarrow{BC}$?
3. Hai đoạn thẳng $PS$ và $QR$ có cùng trung điểm. Vectơ nào bằng $\overrightarrow{PQ}$?
:::
