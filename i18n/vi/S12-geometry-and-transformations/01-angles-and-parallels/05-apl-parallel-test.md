---
title: "Dấu hiệu nhận biết hai đường thẳng song song"
source: content/S12-geometry-and-transformations/01-angles-and-parallels/05-apl-parallel-test.md
source_hash: "9c4bd77a"
translator: agent
reviewed_by: ""
---

Mục trước đi từ hai đường thẳng song song đến các góc bằng nhau. Bây giờ ta đi theo chiều ngược lại. Một người thợ mộc không thể đi theo hai đường thẳng mãi mãi để xem chúng có gặp nhau không, nhưng có thể đo hai góc. Nếu các góc so le trong bằng nhau thì hai đường thẳng có song song không?

## Dấu hiệu

::: theorem thm:apl-parallel-test (Dấu hiệu nhận biết hai đường thẳng song song)
Một cát tuyến cắt hai đường thẳng khác nhau. Nếu hai góc so le trong bằng nhau thì hai đường thẳng đó song song.
:::

Chứng minh dùng phép quay nửa vòng, tức là phép quay một góc $180^\circ$. Đó là một trong các phép biến đổi của mặt phẳng (@fig:s12-front-moves), và Chương 4 nghiên cứu nó. Ở đây ta cần ba sự kiện về phép quay nửa vòng quanh một điểm $M$. Nó biến mọi đường thẳng thành một đường thẳng, và nó giữ nguyên số đo của mọi góc. Nó biến mỗi điểm $X$ thành điểm $X'$ sao cho $M$ là điểm chính giữa của $XX'$. Vì vậy một điểm của một đường thẳng đi qua $M$ vẫn nằm trên đường thẳng đó, và một điểm ở một phía của đường thẳng đi sang phía bên kia.

::: proof
Cho cát tuyến $t$ cắt đường thẳng $l$ tại $A$ và đường thẳng $m$ tại $B$, với các góc so le trong bằng nhau. Cặp góc so le trong còn lại là các góc bù của hai góc này, nên chúng cũng bằng nhau.

Giả sử $l$ và $m$ gặp nhau tại một điểm $P$, như trong @fig:apl-half-turn. Điểm $P$ không nằm trên $t$, vì $l$ chỉ gặp $t$ tại $A$, $m$ chỉ gặp $t$ tại $B$, và $A$ và $B$ khác nhau. Lấy cặp góc so le trong có góc tại $A$ nằm về phía của $P$. Cho $M$ là điểm chính giữa của $AB$, và cho cả hình thực hiện một phép quay nửa vòng quanh $M$.

Phép quay biến $A$ thành $B$ và $B$ thành $A$, nên nó biến $t$ thành chính nó. Nó biến tia từ $A$ đi qua $P$ thành một tia từ $B$ ở phía bên kia của $t$, và tia này tạo với $BA$ cùng một góc. Góc so le trong tại $B$ có cùng số đo và ở cùng phía, nên theo sự kiện về thước đo góc của @sec:apl-crossing, tia mới là một tia của $m$. Vậy phép quay biến $l$ thành $m$. Theo cùng cách đó, nó biến $m$ thành $l$.

Điểm $P$ nằm trên $l$ và trên $m$. Vì vậy phép quay biến nó thành một điểm $P'$ nằm trên $m$ và trên $l$. Điểm $P'$ ở phía bên kia của $t$, nên nó không phải là $P$. Khi đó hai đường thẳng khác nhau $l$ và $m$ có hai điểm chung $P$ và $P'$. Điều này không thể xảy ra, vì chỉ có một đường thẳng đi qua hai điểm khác nhau. Vậy $l$ và $m$ không có điểm chung nào, và chúng song song.
:::

::: figure fig:apl-half-turn {fig=s12-apl-half-turn width=0.9}
Nếu $l$ và $m$ gặp nhau tại $P$, phép quay nửa vòng quanh $M$ sẽ đổi chỗ $l$ và $m$ và biến $P$ thành một điểm chung thứ hai $P'$. Hình cho thấy một trường hợp không thể xảy ra.
:::

Đây là một chứng minh bằng phản chứng. Ta đã giả sử rằng hai đường thẳng gặp nhau và tìm ra một điều không thể xảy ra, nên giả sử đó là sai.

::: corollary cor:apl-test-forms (Hai dấu hiệu nữa)
Một cát tuyến cắt hai đường thẳng khác nhau. Nếu hai góc đồng vị bằng nhau, hoặc nếu hai góc trong cùng phía có tổng bằng $180^\circ$, thì hai đường thẳng đó song song.
:::

::: proof
Cho hai góc đồng vị bằng nhau, cùng bằng $x$. Một trong hai góc nằm ngoài hai đường thẳng. Góc đối đỉnh với nó cũng bằng $x$. Góc này nằm giữa hai đường thẳng, ở phía bên kia của cát tuyến, nên nó so le trong với góc còn lại của cặp. Vậy hai góc so le trong bằng nhau, và dấu hiệu cho ta hai đường thẳng song song.

Bây giờ cho hai góc trong cùng phía là $y$ và $180^\circ - y$. Tại giao điểm của $y$, góc còn lại nằm giữa hai đường thẳng bằng $180^\circ - y$, vì hai góc này nằm trên một đường thẳng. Nó so le trong với góc $180^\circ - y$ tại giao điểm kia. Một lần nữa dấu hiệu cho ta hai đường thẳng song song.
:::

Sự kiện cơ bản và dấu hiệu nói hai điều ngược nhau. Sự kiện cơ bản đi từ hai đường thẳng song song đến các góc bằng nhau, còn dấu hiệu đi từ các góc bằng nhau đến hai đường thẳng song song. Một mệnh đề có phần “nếu” và phần “thì” đổi chỗ cho nhau là mệnh đề đảo của mệnh đề ban đầu. Mệnh đề đảo của một mệnh đề đúng có thể sai, nên dấu hiệu cần chứng minh riêng.

## Đúng một đường thẳng song song đi qua một điểm

::: theorem thm:apl-one-parallel (Một đường thẳng song song đi qua một điểm)
Cho $l$ là một đường thẳng, và cho $P$ là một điểm không nằm trên $l$. Khi đó có đúng một đường thẳng đi qua $P$ song song với $l$.
:::

::: proof
Chọn một điểm $A$ của $l$, và cho $t$ là đường thẳng đi qua $P$ và $A$, như trong @fig:apl-one-parallel. Cho $x$ là một góc mà $t$ tạo với $l$ tại $A$.

Có một đường thẳng song song. Theo sự kiện về thước đo góc, có một tia từ $P$ tạo với $t$ góc $x$ ở vị trí đồng vị. Cho $m$ là đường thẳng chứa tia này. Đường thẳng $m$ không phải là $l$, vì $P$ nằm trên $m$ và không nằm trên $l$. Các góc đồng vị của $m$ và $l$ bằng nhau, nên $m$ song song với $l$ theo @cor:apl-test-forms.

Chỉ có một đường thẳng song song. Cho $n$ là một đường thẳng đi qua $P$ song song với $l$. Khi đó $n$ không phải là $t$, vì $t$ gặp $l$ tại $A$. Vậy $t$ là một cát tuyến của $l$ và $n$. Theo sự kiện cơ bản, góc của $n$ tại $P$ ở vị trí đồng vị bằng $x$. Theo sự kiện về thước đo góc, chỉ có một tia từ $P$ ở phía này của $t$ tạo với $t$ góc $x$. Vậy $n$ và $m$ có chung tia này, và $n = m$.
:::

::: figure fig:apl-one-parallel {fig=s12-apl-one-parallel width=0.85}
Đường thẳng $m$ đi qua $P$ tạo với $t$ cùng góc đồng vị $x$ như $l$, nên $m \parallel l$. Mọi đường thẳng $n$ khác đi qua $P$ tạo một góc khác và gặp $l$.
:::

Ê ke của @fig:apl-slide vẽ được đường thẳng $m$ của chứng minh: đặt thước dọc theo $t$, trượt ê ke từ $A$ đến $P$, rồi vẽ. Ở Chương 3, bạn vẽ cùng đường thẳng song song đó bằng thước thẳng và compa.

## Đường vuông góc và đường song song

::: corollary cor:apl-two-perpendiculars (Hai đường thẳng cùng vuông góc với một đường thẳng)
Hai đường thẳng khác nhau cùng vuông góc với một đường thẳng thì song song với nhau.
:::

::: proof
Cho $m$ và $n$ là hai đường thẳng khác nhau cùng vuông góc với $l$, như trong @fig:apl-perps (a). Chúng không cắt $l$ tại cùng một điểm, vì tại một điểm của $l$ chỉ có một đường thẳng vuông góc với $l$ (@prop:apl-one-perpendicular). Vậy $l$ là một cát tuyến của $m$ và $n$. Các góc đồng vị của nó tại hai giao điểm đều bằng $90^\circ$, nên $m \parallel n$ theo @cor:apl-test-forms.
:::

::: figure fig:apl-perps {fig=s12-apl-perps width=0.95}
(a) Hai đường thẳng vuông góc với $l$ thì song song. (b) Đường thẳng vuông góc từ $P$ đến $l$ là đường thẳng đi qua $P$ song song với một đường vuông góc $k$ tại một điểm $A$ của $l$. (c) Nếu $a$ và $b$ gặp nhau tại $P$, sẽ có hai đường thẳng song song với $c$ đi qua $P$.
:::

Ta viết $m \perp l$ khi đường thẳng $m$ vuông góc với đường thẳng $l$.

::: proposition prop:apl-one-perpendicular-through (Một đường vuông góc đi qua một điểm)
Cho $l$ là một đường thẳng và $P$ là một điểm. Có đúng một đường thẳng đi qua $P$ vuông góc với $l$.
:::

::: proof
Nếu $P$ nằm trên $l$, đây là @prop:apl-one-perpendicular. Cho $P$ là một điểm không nằm trên $l$.

Có một đường vuông góc. Chọn một điểm $A$ của $l$ và đường thẳng $k$ vuông góc với $l$ tại $A$, như trong @fig:apl-perps (b). Nếu $P$ nằm trên $k$ thì $k$ là đường thẳng ta cần. Nếu không, cho $m$ là đường thẳng đi qua $P$ song song với $k$, theo @thm:apl-one-parallel. Điểm $A$ nằm trên $k$, nên nó không nằm trên $m$. Nếu $l$ không gặp $m$ thì $l$ và $k$ sẽ là hai đường thẳng khác nhau đi qua $A$ và cùng song song với $m$, và @thm:apl-one-parallel nói rằng điều này không thể xảy ra. Vậy $l$ cắt $m$, và $l$ là một cát tuyến của $k$ và $m$. Theo sự kiện cơ bản, góc của $m$ với $l$ là góc đồng vị $90^\circ$, nên $m \perp l$.

Chỉ có một đường vuông góc. Hai đường thẳng khác nhau đi qua $P$ cùng vuông góc với $l$ sẽ song song theo @cor:apl-two-perpendiculars. Nhưng chúng gặp nhau tại $P$, và hai đường thẳng song song không bao giờ gặp nhau.
:::

Chứng minh cho thấy một sự kiện chung: một đường thẳng cắt một trong hai đường thẳng song song thì cũng cắt đường thẳng kia. Nếu không, sẽ có hai đường thẳng đi qua một điểm cùng song song với đường thẳng kia.

::: corollary cor:apl-parallel-transitive (Hai đường thẳng cùng song song với một đường thẳng)
Nếu $a \parallel c$ và $b \parallel c$, và $a$ và $b$ là hai đường thẳng khác nhau, thì $a \parallel b$.
:::

::: proof
Giả sử $a$ và $b$ gặp nhau tại một điểm $P$, như trong @fig:apl-perps (c). Điểm $P$ không nằm trên $c$, vì $a$ không gặp $c$. Khi đó $a$ và $b$ là hai đường thẳng khác nhau đi qua $P$ cùng song song với $c$. Điều này không thể xảy ra theo @thm:apl-one-parallel. Vậy $a$ và $b$ không gặp nhau, và $a \parallel b$.
:::

## Một đường gấp khúc giữa hai đường thẳng song song

::: example ex:apl-zigzag (Góc tại chỗ gấp)
Trong @fig:apl-zigzag, $l \parallel m$, và điểm $P$ nằm giữa chúng. Đoạn thẳng $PC$ tạo với $l$ góc $40^\circ$ tại $C$, và đoạn thẳng $PE$ tạo với $m$ góc $30^\circ$ tại $E$. Hãy tìm góc $\angle CPE$.

Hình không có cát tuyến nào đi qua $P$, nên ta vẽ thêm một đường thẳng. Cho $k$ là đường thẳng đi qua $P$ song song với $l$, theo @thm:apl-one-parallel. Theo @cor:apl-parallel-transitive, $k$ cũng song song với $m$. Đường thẳng $PC$ là một cát tuyến của $l$ và $k$, và góc giữa $PC$ và $k$ tại $P$ so le trong với góc $40^\circ$ tại $C$. Vậy nó bằng $40^\circ$, theo @thm:apl-alternate. Theo cùng cách đó, góc giữa $k$ và $PE$ tại $P$ so le trong với góc $30^\circ$ tại $E$, nên nó bằng $30^\circ$. Hai góc này hợp lại thành $\angle CPE$, nên $\angle CPE = 40^\circ + 30^\circ = 70^\circ$.
:::

::: figure fig:apl-zigzag {fig=s12-apl-zigzag width=0.6}
Một đường gấp khúc giữa hai đường thẳng song song. Đường nét đứt $k$ đi qua $P$ song song với $l$ và $m$, và nó chia góc tại $P$ thành $40^\circ$ và $30^\circ$.
:::

Một đường thẳng mà câu hỏi không cho, và người giải vẽ thêm, như $k$, là một đường phụ. Chương 2 dùng một đường phụ cùng loại để chứng minh rằng các góc của mọi tam giác có tổng bằng $180^\circ$.

::: check chk:apl-parallel-test
1. Một cát tuyến tạo với hai đường thẳng các góc so le trong $57^\circ$ và $57^\circ$. Hai đường thẳng có song song không? Bạn dùng kết quả nào?
2. Một cát tuyến tạo với hai đường thẳng các góc trong cùng phía $88^\circ$ và $93^\circ$. Hai đường thẳng có song song không? Chúng gặp nhau ở phía nào của cát tuyến?
3. Hãy viết mệnh đề đảo của câu: “Nếu một hình là hình vuông thì nó có bốn góc vuông.” Mệnh đề đảo có đúng không?
4. Trong @fig:apl-zigzag, các góc tại $C$ và $E$ đổi thành $55^\circ$ và $25^\circ$. Hãy tìm $\angle CPE$.
:::
