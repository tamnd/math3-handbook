---
title: Các góc so le trong bằng nhau cho hai đường thẳng song song
source: content/S16-euclidean-geometry/03-parallels-and-angle-sum/02-pll-alternate.md
source_hash: "9d611e32"
translator: agent
reviewed_by: ""
---

Hai đường thẳng của mặt phẳng song song khi chúng không có điểm chung nào. Đây là nghĩa của [[parallel|song song]] từ S7, và đó là định nghĩa của chúng ta. Theo @thm:prf-lines-meet-once, hai đường thẳng khác nhau cắt nhau tại một điểm hoặc không có điểm chung nào, nên hai đường thẳng khác nhau mà không song song thì cắt nhau tại đúng một điểm.

Làm sao ta biết hai đường thẳng không bao giờ gặp nhau? Ta không thể đi theo chúng đến tận cùng. Ta cần một dấu hiệu mà ta kiểm tra được tại một chỗ, và dấu hiệu đó dùng một đường thẳng thứ ba.

::: definition def:pll-transversal-angles (Các góc tạo bởi một cát tuyến)
Cho $\ell$ và $m$ là hai đường thẳng, và cho một đường thẳng thứ ba $t$ cắt $\ell$ tại $P$ và cắt $m$ tại $Q$, với $P \ne Q$. Đường thẳng $t$ là một cát tuyến của $\ell$ và $m$. Nó tạo ra bốn góc tại $P$ và bốn góc tại $Q$.

- Hai góc, một tại $P$ và một tại $Q$, là hai góc so le trong khi cả hai nằm giữa $\ell$ và $m$, ở hai phía khác nhau của $t$.
- Hai góc, một tại $P$ và một tại $Q$, là hai góc đồng vị khi chúng nằm cùng phía đối với $t$. Ngoài ra, góc tại $P$ nằm về phía của $\ell$ giống như góc tại $Q$ nằm về phía của $m$.
- Hai góc, một tại $P$ và một tại $Q$, là hai góc trong cùng phía khi cả hai nằm giữa $\ell$ và $m$, ở cùng một phía của $t$.
:::

Đây là các tên gọi của S12, Chương 1, ở đó các hình chữ Z và chữ F giúp mắt nhận ra chúng. @fig:pll-angle-names cho thấy một cặp góc so le trong và một cặp góc đồng vị. Định nghĩa không cần $\ell$ và $m$ song song: trong hình, chúng không song song.

::: figure fig:pll-angle-names {fig=s16-pll-angle-names width=0.91}
Một cát tuyến $t$ của hai đường thẳng $\ell$ và $m$, ở đây không song song. (a) Một cặp góc so le trong, nằm giữa $\ell$ và $m$ và ở hai phía khác nhau của $t$. (b) Một cặp góc đồng vị, ở cùng một vị trí tại $P$ và tại $Q$.
:::

Tám góc này đi thành từng cặp góc đối đỉnh và từng cặp góc kề bù. Vì vậy nếu một cặp góc so le trong bằng nhau thì mọi cặp khác đều gắn với nó.

::: lemma lem:pll-angle-pairs (Một cặp bằng nhau cho các cặp còn lại)
Cho $t$ là một cát tuyến của $\ell$ và $m$. Các khẳng định sau là tương đương: mỗi khẳng định kéo theo các khẳng định còn lại.

(a) Một cặp góc so le trong bằng nhau.

(b) Cặp góc so le trong còn lại bằng nhau.

(c) Mỗi cặp góc đồng vị bằng nhau.

(d) Mỗi cặp góc trong cùng phía có tổng bằng $180^\circ$.
:::

::: proof
Gọi hai góc so le trong của (a) là $\alpha$ tại $P$ và $\alpha'$ tại $Q$. Góc so le trong còn lại tại $P$ kề bù với $\alpha$, nên theo @def:prf-axiom-protractor nó bằng $180^\circ - \alpha$, và góc còn lại tại $Q$ bằng $180^\circ - \alpha'$. Chúng bằng nhau đúng khi $\alpha = \alpha'$. Vậy (a) và (b) tương đương. Góc tại $Q$ đồng vị với $\alpha$ thì đối đỉnh với $\alpha'$, nên theo @thm:prf-vertical-angles nó bằng $\alpha'$. Vậy cặp góc đồng vị này bằng nhau đúng khi $\alpha = \alpha'$, và các cặp góc đồng vị khác được xử lý theo cùng cách, với các cặp góc kề bù và các cặp góc đối đỉnh. Cuối cùng, góc trong cùng phía tại $P$ ở phía của $\alpha'$ bằng $180^\circ - \alpha$, và góc đi cùng nó tại $Q$ là $\alpha'$. Tổng của chúng bằng $180^\circ$ đúng khi $\alpha = \alpha'$.
:::

Bây giờ là dấu hiệu. Nó dùng bất đẳng thức góc ngoài, nên nó chỉ cần Tiên đề 1 đến 5.

::: theorem thm:pll-alternate-parallel (Các góc so le trong bằng nhau cho hai đường thẳng song song)
Nếu một cát tuyến của hai đường thẳng tạo ra một cặp góc so le trong bằng nhau thì hai đường thẳng đó song song.
:::

::: proof
Ta dùng phép chứng minh bằng phản chứng. Cho $t$ cắt $\ell$ tại $P$ và cắt $m$ tại $Q$, và cho các góc so le trong bằng nhau. Giả sử ngược lại rằng $\ell$ và $m$ không song song. Khi đó chúng cắt nhau tại một điểm $R$, nằm ở một phía của $t$. @fig:pll-alternate-proof cho thấy tam giác $PQR$. Cho $S$ là một điểm của $m$ ở phía bên kia của $t$, sao cho $Q$ nằm giữa $R$ và $S$.

Góc $\angle SQP$ là một góc ngoài của tam giác $PQR$ tại $Q$, và $\angle QPR$ là một góc trong không kề của nó. Hai góc này là một cặp góc so le trong của $t$, nên chúng bằng nhau theo giả thiết, hoặc cặp còn lại bằng nhau, và khi đó chúng bằng nhau theo @lem:pll-angle-pairs. Nhưng theo @thm:pll-exterior-inequality, $\angle SQP > \angle QPR$. Đây là một mâu thuẫn. Vậy $\ell$ và $m$ song song.
:::

::: figure fig:pll-alternate-proof {fig=s16-pll-alternate-proof width=0.57}
Nếu hai đường thẳng $\ell$ và $m$ cắt nhau tại $R$ thì góc so le trong tại $Q$ sẽ là một góc ngoài của tam giác $PQR$, và góc so le trong tại $P$ sẽ là một góc trong không kề. Chúng không thể bằng nhau.
:::

Với @lem:pll-angle-pairs, dấu hiệu có ba dạng.

::: corollary cor:pll-corresponding-parallel (Ba dấu hiệu nhận biết hai đường thẳng song song)
Hai đường thẳng song song nếu một cát tuyến tạo ra một cặp góc đồng vị bằng nhau, hoặc một cặp góc so le trong bằng nhau, hoặc một cặp góc trong cùng phía có tổng $180^\circ$. Đặc biệt, hai đường thẳng khác nhau cùng vuông góc với một đường thẳng thì song song.
:::

Với câu cuối, hãy lấy đường thẳng mà cả hai cùng vuông góc làm cát tuyến: các góc đồng vị đều bằng $90^\circ$.

## Đường vuông góc kẻ từ một điểm

@ex:pll-no-two-perpendiculars đã chỉ ra rằng từ một điểm $P$ không nằm trên đường thẳng $\ell$ có nhiều nhất một đường vuông góc với $\ell$. Bây giờ ta chỉ ra rằng có một đường như vậy.

::: theorem thm:pll-perpendicular-exists (Đường vuông góc kẻ từ một điểm đến một đường thẳng)
Cho $\ell$ là một đường thẳng và $P$ là một điểm không nằm trên $\ell$. Có đúng một đường thẳng đi qua $P$ và vuông góc với $\ell$.
:::

::: proof
Tính duy nhất là @ex:pll-no-two-perpendiculars. Với sự tồn tại, lấy hai điểm $A$ và $B$ của $\ell$ (@def:prf-axiom-incidence). @fig:pll-perpendicular cho thấy cách dựng. Theo @def:prf-axiom-protractor, có một tia gốc $A$ ở phía của $\ell$ không chứa $P$, tạo với tia $AB$ một góc bằng $\angle PAB$. Theo @def:prf-axiom-ruler, có một điểm $Q$ trên tia này với $AQ = AP$.

Hai điểm $P$ và $Q$ nằm khác phía đối với $\ell$, nên theo @def:prf-axiom-plane, đoạn thẳng $PQ$ cắt $\ell$ tại một điểm $F$. Nếu $F = A$ thì $\angle PAB$ và $\angle QAB$ bằng nhau và kề bù, nên mỗi góc bằng $90^\circ$, và đường thẳng $PA$ vuông góc với $\ell$. Nếu $F \ne A$ thì hai tam giác $PAF$ và $QAF$ có $AP = AQ$, cạnh chung $AF$, và $\angle PAF = \angle QAF$. (Nếu $F$ nằm trên tia $AB$ thì đây là hai góc bằng nhau của cách dựng. Nếu $F$ nằm trên tia đối thì chúng là các góc bù của hai góc đó, và cũng bằng nhau.) Theo c.g.c, @def:cgr-axiom-sas, $\triangle PAF \cong \triangle QAF$, nên $\angle PFA = \angle QFA$. Hai góc này kề bù, nên mỗi góc bằng $90^\circ$. Đường thẳng $PF$ vuông góc với $\ell$.
:::

::: figure fig:pll-perpendicular {fig=s16-pll-perpendicular width=0.49}
Đường vuông góc kẻ từ $P$ đến $\ell$. Điểm $Q$ nằm ở phía bên kia của $\ell$, với $AQ = AP$ và $\angle QAB = \angle PAB$. Đoạn thẳng $PQ$ cắt $\ell$ tại $F$ theo một góc vuông.
:::

Điểm $F$ là chân đường vuông góc kẻ từ $P$ đến $\ell$. Chương 4 chứng minh rằng $PF$ là đoạn thẳng ngắn nhất nối $P$ với một điểm của $\ell$.

Hai định lý cho ta một đường thẳng song song đi qua mỗi điểm.

::: corollary cor:pll-parallel-exists (Có một đường thẳng song song)
Cho $\ell$ là một đường thẳng và $P$ là một điểm không nằm trên $\ell$. Có ít nhất một đường thẳng đi qua $P$ và song song với $\ell$.
:::

::: proof
Cho $PF$ là đường vuông góc kẻ từ $P$ đến $\ell$, theo @thm:pll-perpendicular-exists. Cho $m$ là đường thẳng đi qua $P$ và vuông góc với đường thẳng $PF$, theo @thm:prf-perpendicular-unique. Hai đường thẳng $\ell$ và $m$ cùng vuông góc với $PF$, và chúng khác nhau vì $P$ nằm trên $m$ mà không nằm trên $\ell$. Theo @cor:pll-corresponding-parallel, chúng song song.
:::

::: example ex:pll-test-parallel
Một cát tuyến cắt hai đường thẳng $\ell$ và $m$. Tại giao điểm với $\ell$ có một góc bằng $64^\circ$, và tại giao điểm với $m$, góc trong cùng phía với nó bằng $116^\circ$. Vì $64^\circ + 116^\circ = 180^\circ$ nên theo @cor:pll-corresponding-parallel hai đường thẳng song song. Nếu góc thứ hai bằng $115^\circ$ thì dấu hiệu không cho biết gì, và thực ra hai đường thẳng sẽ cắt nhau. @sec:pll-postulate chứng minh điều này.
:::

::: pitfall pit:pll-converse-direction (Dấu hiệu chỉ đi một chiều)
@thm:pll-alternate-parallel nói: các góc so le trong bằng nhau, do đó hai đường thẳng song song. Mệnh đề đảo của nó nói: hai đường thẳng song song, do đó các góc so le trong bằng nhau. Mệnh đề đảo cũng đúng, nhưng nó là một khẳng định khác, và Tiên đề 1 đến 5 không chứng minh được nó. Khi một chứng minh dùng “song song nên các góc so le trong bằng nhau”, nó phải dẫn @thm:pll-parallel-alternate của mục sau, định lý này dùng Tiên đề 6.
:::

::: check chk:pll-alternate
1. Hai đường thẳng và một cát tuyến tạo ra hai góc đồng vị $81^\circ$ và $81^\circ$. Hai đường thẳng có song song không? Bạn dùng kết quả nào?
2. Vì sao chứng minh của @thm:pll-alternate-parallel cần một điểm $S$ ở phía bên kia của $t$?
3. Trong chứng minh của @thm:pll-perpendicular-exists, vì sao đoạn thẳng $PQ$ và đường thẳng $\ell$ cắt nhau?
:::
