---
title: Hình học trung tính
source: content/G2-classical-geometry/01-hilbert-axioms/05-hax-neutral.md
source_hash: "3be26b26"
translator: agent
reviewed_by: ""
---

**Hình học trung tính** là việc nghiên cứu các định lý đúng trong mọi mặt phẳng Hilbert. Nó không dùng tiên đề nào về đường song song, nên các định lý của nó đúng trong mặt phẳng của Euclid và cũng đúng trong mặt phẳng hyperbolic của các Chương 10 và 11. Mọi thứ trong @sec:hax-incidence đến @sec:hax-congruence đều là hình học trung tính. Trong mục này, ta hỏi hình học trung tính đi được bao xa về phía tổng các góc $180^\circ$ của Euclid.

## Số đo

Để cộng các góc của một tam giác, ta cần các con số. Đây là tính chất của một mặt phẳng Hilbert cho phép ta đo các đoạn thẳng bằng số.

::: definition def:hax-archimedes (Tiên đề Archimedes)
**Tiên đề Archimedes** phát biểu: với mỗi hai đoạn thẳng $AB$ và $CD$, có một số tự nhiên $n$ có tính chất sau. Đặt liên tiếp $n$ đoạn thẳng bằng $CD$ nối tiếp nhau trên tia từ $A$ qua $B$; khi đó đầu mút cuối cùng nằm xa hơn $B$.
:::

::: lean def:hax-archimedes
:::

Với các góc, ta cố định một số đo bằng độ. Một số đo độ trên một mặt phẳng Hilbert cho mỗi góc một số thực trong $(0, 180)$ sao cho:

- các góc bằng nhau có cùng số đo;
- nếu $D$ nằm trong miền trong của $\angle BAC$, thì số đo của $\angle BAC$ là tổng các số đo của $\angle BAD$ và $\angle DAC$;
- hai góc bù nhau có các số đo với tổng $180$, nên một góc vuông có số đo $90$;
- với mỗi số $x$ trong $(0, 180)$, mỗi tia và mỗi phía của đường thẳng chứa nó, có một góc tại tia đó ở phía đó có số đo $x$.

Ta viết số đo của một góc bằng cùng tên với góc. Mặt phẳng $\mathbb{R}^2$ có một số đo độ (@sec:hax-cartesian). @exr:hax-non-archimedean đưa ra một mặt phẳng Hilbert trong đó tiên đề Archimedes không đúng và không có số đo độ nào. Trong phần còn lại của mục này, ta làm việc trong một mặt phẳng Hilbert có một số đo độ. Tổng các góc của một tam giác là tổng các số đo của ba góc của nó. Theo @prop:hax-two-angles, hai góc bất kỳ của một tam giác có tổng nhỏ hơn $180$.

## Định lý Saccheri-Legendre

::: lemma lem:hax-legendre-halving (Chia đôi một góc của tam giác) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mỗi tam giác $ABC$, có một tam giác có cùng tổng các góc, và có một góc nhiều nhất bằng một nửa góc tại $A$.
:::

::: proof
Cho $M$ là trung điểm của $BC$, và cho $E$ là điểm với $M$ nằm giữa $A$ và $E$ và $ME \cong AM$. Các góc $\angle AMB$ và $\angle EMC$ là hai góc đối đỉnh, nên c.g.c cho $AMB \cong EMC$. Do đó $\angle BAM \cong \angle CEM$ và $\angle ABM \cong \angle ECM$.

Bây giờ so sánh các góc của tam giác $AEC$ với các góc của $ABC$. Góc tại $A$ của nó là $\angle CAM$, và góc tại $E$ của nó bằng $\angle BAM$; hai góc này có tổng bằng góc $A$ của $ABC$. Góc tại $C$ của nó là $\angle ACM + \angle MCE$, vì $M$ nằm trong miền trong của $\angle ACE$, và góc này bằng $C + B$. Vậy $AEC$ có cùng tổng các góc với $ABC$. Trong hai phần $\angle CAM$ và $\angle BAM$ của góc $A$, có một phần nhiều nhất bằng một nửa góc đó.
:::

::: theorem thm:hax-saccheri-legendre (Định lý Saccheri-Legendre) {lean="none: phát biểu dùng một số đo độ, mà thư viện này chưa định nghĩa"}
Trong một mặt phẳng Hilbert có một số đo độ, tổng các góc của mỗi tam giác nhiều nhất là $180$.
:::

::: proof
Giả sử một tam giác có tổng các góc $180 + \varepsilon$ với $\varepsilon > 0$, và một góc $\alpha$ tại $A$. Áp dụng @lem:hax-legendre-halving $n$ lần. Kết quả là một tam giác có tổng các góc $180 + \varepsilon$ và một góc nhiều nhất bằng $\alpha / 2^n$. Chọn $n$ đủ lớn để $\alpha / 2^n < \varepsilon$. Khi đó hai góc còn lại của tam giác này có tổng lớn hơn $180$, điều này mâu thuẫn với @prop:hax-two-angles.
:::

Định lý không nói gì về các tam giác có tổng các góc nhỏ hơn $180$. Trong đĩa của Chương 11, mỗi tam giác có tổng các góc như vậy, và trên mặt cầu của Chương 7, vốn không phải là một mặt phẳng Hilbert, mỗi tam giác có tổng các góc lớn hơn $180$.

## Tứ giác Saccheri

::: definition def:hax-saccheri (Tứ giác Saccheri)
Một **tứ giác Saccheri** $ABCD$ được tạo bởi bốn điểm sao cho $\angle DAB$ và $\angle ABC$ là các góc vuông, $AD \cong BC$, và $C$ và $D$ ở cùng phía đối với đường thẳng $AB$. Đoạn thẳng $AB$ là đáy của nó, $CD$ là cạnh trên của nó, và các góc tại $C$ và $D$ là các góc trên của nó.
:::

::: lean def:hax-saccheri
:::

Girolamo Saccheri nghiên cứu các hình này năm 1733 [@saccheri1733]. Các góc trên bằng nhau (@exr:hax-summit-angles). Saccheri đặt tên cho ba giả thuyết: các góc trên là vuông, tù hoặc nhọn. @fig:hax-saccheri cho thấy ba trường hợp. Trong hình học trung tính, trường hợp tù không thể xảy ra (@exr:hax-summit-obtuse), và hai trường hợp còn lại dẫn đến mặt phẳng của Euclid và mặt phẳng hyperbolic.

::: figure fig:hax-saccheri {fig=g2-hax-saccheri width=1}
Các tứ giác Saccheri. (a) Trong mặt phẳng, một hình chữ nhật: các góc trên là góc vuông. (b) Trong đĩa của Chương 11, các cạnh là các cung tròn, và các góc trên là góc nhọn. (c) Trên một mặt cầu, với đáy nằm trên xích đạo và các cạnh bên nằm trên các kinh tuyến, các góc trên là góc tù.
:::

## Các phát biểu tương đương với tiên đề song song

Hai tam giác đồng dạng khi ba cặp góc của chúng bằng nhau. Một hình chữ nhật là một tứ giác có bốn góc vuông. Định lý tiếp theo dùng một sự kiện của hình học trung tính mà ta không chứng minh: nếu một tam giác có tổng các góc $180$, thì mọi tam giác đều có tổng các góc $180$ [@hartshorne2000, Chapter 7].

::: theorem thm:hax-parallel-equivalents (Các phát biểu tương đương với tiên đề Playfair) {lean="none: phát biểu dùng một số đo độ, mà thư viện này chưa định nghĩa"}
Trong một mặt phẳng Hilbert có một số đo độ, các phát biểu sau là tương đương.

1. Tiên đề Playfair đúng.
2. Mỗi tam giác có tổng các góc $180$.
3. Có một hình chữ nhật.
4. Có hai tam giác đồng dạng mà không bằng nhau.
:::

::: proof
(1) kéo theo (2). Cho $ABC$ là một tam giác. Theo @prop:hax-alternate-angles, đường thẳng $m$ đi qua $C$ tạo với $AC$ một góc bằng $\angle CAB$, ở phía của $AC$ không chứa $B$, song song với đường thẳng $AB$. Đường thẳng đi qua $C$ tạo với $BC$ một góc bằng $\angle CBA$, ở phía của $BC$ không chứa $A$, cũng vậy. Theo tiên đề Playfair, các đường thẳng này là cùng một đường thẳng $m$. Ba góc tại $C$ giữa $m$, đoạn thẳng $CA$, đoạn thẳng $CB$ và lại $m$ lấp đầy một góc bẹt. Chúng bằng các góc $A$, $C$ và $B$ của tam giác, nên tổng các góc là $180$.

(2) kéo theo (1). Cho $\ell$ là một đường thẳng, $P$ là một điểm không nằm trên nó, và $Q$ là chân đường vuông góc từ $P$ xuống $\ell$. Đường thẳng $m$ đi qua $P$ vuông góc với $PQ$ song song với $\ell$, theo @prop:hax-alternate-angles. Cho $n$ là một đường thẳng khác đi qua $P$. Nếu $n$ là đường thẳng $PQ$, nó gặp $\ell$. Nếu không, $n$ tạo một góc $\theta < 90$ với tia từ $P$ qua $Q$, ở một phía của đường thẳng $PQ$. Cho $R_1$ là điểm của $\ell$ ở phía đó với $Q R_1 \cong Q P$. Với $k \ge 1$, cho $R_{k+1}$ là điểm của $\ell$ với $R_k$ nằm giữa $Q$ và $R_{k+1}$ và $R_k R_{k+1} \cong R_k P$. Ta chứng tỏ rằng $\angle Q P R_k = 90 - 90/2^k$. Với $k = 1$, tam giác $P Q R_1$ cân và có một góc vuông tại $Q$, nên theo (2) các góc còn lại của nó là $45$. Nếu khẳng định đúng với $k$, thì tam giác $P Q R_k$ có góc $90/2^k$ tại $R_k$, theo (2). Vậy tam giác cân $P R_k R_{k+1}$ có góc $180 - 90/2^k$ tại $R_k$, và mỗi góc trong hai góc còn lại của nó là $90/2^{k+1}$, theo (2) và @thm:hax-isosceles. Do đó $\angle Q P R_{k+1} = 90 - 90/2^k + 90/2^{k+1} = 90 - 90/2^{k+1}$. Chọn $k$ với $90 - 90/2^k > \theta$. Khi đó tia của $n$ nằm trong miền trong của $\angle Q P R_k$, và theo @thm:hax-crossbar nó gặp đoạn thẳng $Q R_k$. Vậy mỗi đường thẳng đi qua $P$ khác $m$ đều gặp $\ell$.

(2) và (3) tương đương theo @exr:hax-rectangle.

(1) kéo theo (4). Cho $ABC$ là một tam giác, và $M$ là trung điểm của $AB$. Cho $k$ là đường thẳng đi qua $M$ song song với $BC$. Theo tiên đề Pasch cho tam giác $ABC$, $k$ gặp $AC$ tại một điểm $N$. Như trong bước thứ nhất, tiên đề Playfair làm cho các góc tại $M$ và $N$ của tam giác $AMN$ bằng các góc tại $B$ và $C$ của $ABC$. Vậy hai tam giác đồng dạng. Chúng không bằng nhau, vì $AM$ là một phần của $AB$ và C1 không cho phép $AM \cong AB$.

(4) kéo theo (2). Cho $ABC$ và $DEF$ đồng dạng mà không bằng nhau. Nếu $AB \cong DE$, thì g.c.g sẽ làm chúng bằng nhau; vậy không cặp cạnh tương ứng nào bằng nhau. Lấy $B'$ trên tia từ $A$ qua $B$ với $AB' \cong DE$, và $C'$ trên tia từ $A$ qua $C$ với $AC' \cong DF$. Theo c.g.c, $AB'C' \cong DEF$, nên tam giác $AB'C'$ có các góc của $ABC$. Giả sử $B'$ nằm giữa $A$ và $B$; trường hợp kia cũng vậy, với hai tam giác đổi vai cho nhau. Nếu $C$ nằm giữa $A$ và $C'$, thì các đoạn thẳng $B'C'$ và $BC$ sẽ gặp nhau tại một điểm $X$, và tam giác $B B' X$ sẽ có góc $180 - B$ tại $B'$ và góc $B$ tại $B$, trái với @prop:hax-two-angles. Vậy $C'$ nằm giữa $A$ và $C$. Tứ giác $B'BCC'$ có các góc $180 - B$, $B$, $C$ và $180 - C$, với tổng $360$. Một đường chéo cắt nó thành hai tam giác, mỗi tam giác có tổng các góc nhiều nhất là $180$ theo @thm:hax-saccheri-legendre. Vậy cả hai đều có tổng các góc $180$, và mọi tam giác cũng vậy.
:::

Vậy, trong hình học trung tính có một số đo độ, tiên đề song song là một phát biểu về một tam giác. Saccheri và Legendre [@legendre1794] đều hy vọng chứng minh nó từ các tiên đề khác, và trên đường đi cả hai đã chứng minh được những định lý đúng của hình học trung tính.

::: check chk:hax-neutral
1. Một tam giác có các góc $40$ và $75$ tại $A$ và $B$. Trong một mặt phẳng Hilbert có một số đo độ, bạn có thể nói gì về góc tại $C$?
2. Trong @lem:hax-legendre-halving, bắt đầu từ một tam giác có các góc $60$, $60$, $60$. Các góc của tam giác $AEC$ trong $\mathbb{R}^2$ là bao nhiêu?
3. Vì sao chứng minh của @thm:hax-saccheri-legendre cần số đo góc nhận giá trị thực?
:::
