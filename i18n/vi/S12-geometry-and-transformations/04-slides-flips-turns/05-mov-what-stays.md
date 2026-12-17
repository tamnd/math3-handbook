---
title: Những gì một phép biến đổi giữ lại
source: content/S12-geometry-and-transformations/04-slides-flips-turns/05-mov-what-stays.md
source_hash: "b7009539"
translator: agent
reviewed_by: ""
---

Phép trượt, phép lật và phép quay giữ nguyên độ dài và góc. Đó là sự kiện cơ bản của @sec:mov-moves. Trong mục này, ta chứng minh thêm từ sự kiện đó: một đường thẳng đi tới một đường thẳng, và các đường thẳng song song đi tới các đường thẳng song song. Sau đó ta xem một phép lật thay đổi điều gì, và hai phép lật cùng nhau tạo thành gì.

## Một đường thẳng đi tới một đường thẳng

Lấy ba điểm $A$, $B$, $C$ trên một đường thẳng, với $B$ nằm giữa $A$ và $C$. Khi đó đường đi từ $A$ đến $B$ rồi tiếp đến $C$ chính là đường đi từ $A$ đến $C$, nên $AB + BC = AC$. Một phép dời hình giữ nguyên ba độ dài này, nên $A'B' + B'C' = A'C'$. @fig:mov-line-to-line (a) cho thấy một phép quay của ba điểm như vậy.

::: figure fig:mov-line-to-line {fig=s12-mov-line-to-line width=0.8}
Trong (a), các điểm $A$, $B$, $C$ nằm trên một đường thẳng, và ảnh của chúng qua một phép quay tâm $O$ cũng nằm trên một đường thẳng. Hình (b) không thể xảy ra: một đường gấp khúc từ $A'$ qua $B'$ đến $C'$ dài hơn đoạn thẳng $A'C'$.
:::

Liệu $B'$ có thể nằm ngoài đoạn thẳng $A'C'$, như trong @fig:mov-line-to-line (b), không? Khi đó đường đi từ $A'$ qua $B'$ đến $C'$ bị gấp khúc, và theo bất đẳng thức tam giác, @thm:ruc-triangle-inequality, nó dài hơn đoạn thẳng: $A'B' + B'C' > A'C'$. Điều đó mâu thuẫn với $A'B' + B'C' = A'C'$. Vậy $B'$ nằm trên đoạn thẳng $A'C'$.

::: theorem thm:mov-line (Một phép biến đổi biến một đường thẳng thành một đường thẳng)
Cho một phép biến đổi là một phép trượt, một phép lật hoặc một phép quay.

1. Nếu $B$ nằm trên đoạn thẳng $AC$, thì $B'$ nằm trên đoạn thẳng $A'C'$. Vậy phép biến đổi biến đoạn thẳng $AC$ thành đoạn thẳng $A'C'$, có cùng độ dài.
2. Phép biến đổi biến đường thẳng đi qua $A$ và $C$ thành đường thẳng đi qua $A'$ và $C'$.
:::

::: proof
Phần 1 là lập luận ở trên. Ảnh của các điểm của đoạn thẳng $AC$ nằm trên đoạn thẳng $A'C'$. Mọi điểm $X$ của $A'C'$ cũng là một ảnh: phép biến đổi hoàn tác phép biến đổi của ta lại là một phép trượt, một phép lật hoặc một phép quay. Theo lập luận ở trên, nó biến $A'C'$ vào trong $AC$, và nó biến $X$ thành một điểm $Y$ của $AC$ với $Y' = X$.

Với phần 2, lấy một điểm $D$ trên đường thẳng $AC$ nằm ngoài đoạn thẳng $AC$. Một trong ba điểm $A$, $C$, $D$ nằm giữa hai điểm kia, và phần 1 cho ba điểm này cho thấy $D'$ nằm trên đường thẳng $A'C'$. Mọi điểm của đường thẳng $A'C'$ là ảnh của một điểm của đường thẳng $AC$, nhờ phép biến đổi hoàn tác, như trong phần 1.
:::

Các phép biến đổi hoàn tác như sau. Phép trượt theo $(-a, -b)$ hoàn tác phép trượt theo $(a, b)$. Một phép lật qua $m$ tự hoàn tác chính nó. Phép quay tâm $O$ góc $360^\circ - \theta$ hoàn tác phép quay tâm $O$ góc $\theta$.

::: corollary cor:mov-parallel (Các đường thẳng song song đi tới các đường thẳng song song)
Một phép trượt, một phép lật hoặc một phép quay biến hai đường thẳng song song thành hai đường thẳng song song, và biến hai đường thẳng vuông góc thành hai đường thẳng vuông góc.
:::

::: proof
Cho $k$ và $l$ song song, và cho $k'$ và $l'$ là ảnh của chúng, là các đường thẳng theo @thm:mov-line. Giả sử $k'$ và $l'$ gặp nhau tại một điểm $X$. Phép biến đổi hoàn tác biến $X$ thành một điểm $Y$ với $Y' = X$. Vì $X$ nằm trên $k'$, điểm $Y$ nằm trên $k$, và tương tự $Y$ nằm trên $l$. Nhưng $k$ và $l$ không gặp nhau. Vậy $k'$ và $l'$ không gặp nhau, và chúng là hai đường thẳng khác nhau, vì $k$ và $l$ khác nhau. Chúng song song. Các đường thẳng vuông góc gặp nhau theo một góc vuông, và theo sự kiện cơ bản, phép biến đổi giữ nguyên góc đó.
:::

S14 dùng định lý này cho một phép quay một phần tư vòng. Một phép quay một phần tư vòng biến một đường thẳng thành một đường thẳng, và theo hệ quả, nó biến mỗi đường thẳng thành một đường thẳng vuông góc với nó.

## Một phép lật đổi chiều quay

Hãy đặt tên các đỉnh của một tam giác là $A$, $B$, $C$ sao cho đường đi từ $A$ đến $B$ đến $C$ đi vòng ngược chiều kim đồng hồ. Hãy nhìn các ảnh $A'$, $B'$, $C'$ trong @fig:mov-sense. Sau một phép quay, đường đi từ $A'$ đến $B'$ đến $C'$ vẫn đi vòng ngược chiều kim đồng hồ. Sau một phép lật, nó đi vòng theo chiều kim đồng hồ.

::: figure fig:mov-sense {fig=s12-mov-sense width=0.85}
Chiều quay. Trong (a), một phép quay giữ nguyên thứ tự ngược chiều kim đồng hồ của các đỉnh. Trong (b), một phép lật qua đường nét đứt đổi nó thành theo chiều kim đồng hồ.
:::

::: proposition prop:mov-sense (Phép lật đổi chiều quay)
Một phép trượt và một phép quay giữ nguyên chiều quay của mọi tam giác: ngược chiều kim đồng hồ vẫn là ngược chiều kim đồng hồ. Một phép lật đổi chiều quay: ngược chiều kim đồng hồ trở thành theo chiều kim đồng hồ, và theo chiều kim đồng hồ trở thành ngược chiều kim đồng hồ.
:::

Ta lấy điều này từ bản can, giống như ta đã lấy sự kiện cơ bản. Một phép trượt và một phép quay giữ bản can ngửa mặt lên. Một phép lật lật úp nó xuống, và ở mặt sau của bản can, mọi đường đi ngược chiều kim đồng hồ trông như đi theo chiều kim đồng hồ. Mệnh đề này giải thích bản in 3 của đường viền trong @fig:mov-opening. Bản in 3 chỉ về phía ngược lại, nên các đỉnh của nó đi vòng theo chiều ngược lại. Không phép trượt nào và không phép quay nào có thể tạo ra nó từ bản in 2.

## Hai phép lật

Bạn được gì nếu lật qua một đường thẳng rồi lật qua một đường thẳng thứ hai? @fig:mov-two-flips cho thấy hai trường hợp.

::: figure fig:mov-two-flips {fig=s12-mov-two-flips width=0.85}
Hai phép lật tạo thành một phép biến đổi. Trong (a), các trục đối xứng $m$ và $n$ song song và cách nhau 2, và hai phép lật tạo thành một phép trượt một đoạn 4. Trong (b), các đường thẳng gặp nhau tại $O$ theo một góc $40^\circ$, và hai phép lật tạo thành một phép quay tâm $O$ góc $80^\circ$.
:::

::: theorem thm:mov-two-flips (Hai phép lật tạo thành một phép trượt hoặc một phép quay)
Cho $m$ và $n$ là hai đường thẳng. Thực hiện phép lật qua $m$ rồi phép lật qua $n$.

1. Nếu $m$ và $n$ song song, cách nhau một khoảng $d$, thì hai phép lật tạo thành một phép trượt một đoạn $2d$, vuông góc với các đường thẳng, theo hướng từ $m$ đến $n$.
2. Nếu $m$ và $n$ gặp nhau tại một điểm $O$, và góc từ $m$ đến $n$ ngược chiều kim đồng hồ là $\alpha$, thì hai phép lật tạo thành phép quay tâm $O$ góc $2\alpha$.
:::

::: proof
Phần 1. Đặt các trục tọa độ sao cho $m$ là đường thẳng $x = h$ và $n$ là đường thẳng $x = h + d$. Giống như với trục $y$, phép lật qua đường thẳng đứng $x = h$ là phép biến đổi $(x, y) \mapsto (2h - x, \; y)$: đoạn thẳng từ $(x, y)$ đến $(2h - x, y)$ nằm ngang, và trung điểm $(h, y)$ của nó nằm trên đường thẳng. Vậy hai phép lật cho
$$
(x, y) \mapsto (2h - x, \; y) \mapsto \bigl(2(h + d) - (2h - x), \; y\bigr) = (x + 2d, \; y).
$$
Đó là phép trượt theo $(2d, 0)$.

Phần 2. Điểm $O$ nằm trên cả hai đường thẳng, nên không phép lật nào dời nó. Lấy một điểm $P$ khác $O$, và đo hướng của các tia xuất phát từ $O$ ngược chiều kim đồng hồ tính từ đường thẳng $m$. Cho tia $OP$ có hướng $\beta$. Phép lật qua $m$ giữ nguyên khoảng cách đến $O$ và góc với $m$, và nó đặt $P_1$ ở phía bên kia của $m$. Vậy $OP_1 = OP$, và tia $OP_1$ có hướng $-\beta$. Đường thẳng $n$ có hướng $\alpha$. Tia $OP_1$ lệch khỏi $n$ một góc $\alpha + \beta$ theo chiều kim đồng hồ, nên ảnh $OP_2$ của nó lệch khỏi $n$ một góc $\alpha + \beta$ ngược chiều kim đồng hồ: nó có hướng $2\alpha + \beta$. Vậy $OP_2 = OP$, và góc từ $OP$ đến $OP_2$ là $2\alpha$. Theo định nghĩa của phép quay, $P_2$ là ảnh của $P$ qua phép quay tâm $O$ góc $2\alpha$.
:::

Với $\alpha = 90^\circ$, ta được một phép quay $180^\circ$, một phép quay nửa vòng. Đây là sự kiện của S7, Chương 4 rằng hai trục đối xứng vuông góc với nhau cho một phép quay nửa vòng. Mỗi phép lật đổi chiều quay, nên hai phép lật giữ nguyên nó, giống như một phép trượt và một phép quay. Định lý cũng dùng được theo chiều ngược lại: mọi phép trượt và mọi phép quay đều được tạo thành từ hai phép lật. Với một phép quay tâm $O$ góc $\theta$, hãy lấy một đường thẳng $m$ bất kỳ đi qua $O$ và đường thẳng $n$ đi qua $O$ tạo với $m$ một góc $\tfrac{\theta}{2}$.

## Đối xứng như một phép biến đổi

Trong S7, Chương 4, một hình có một trục đối xứng khi một phép gấp đặt nó lên chính nó, và có đối xứng quay khi một phép quay đặt nó lên chính nó. Bây giờ ta có thể nói cả hai điều trong một câu. Một phép đối xứng của một hình là một phép dời hình biến hình đó thành chính nó. Một trục đối xứng là trục của một phép lật là một phép đối xứng. Đối xứng quay là một phép quay, nhỏ hơn một vòng, là một phép đối xứng.

::: example ex:mov-square (Các phép đối xứng của một hình vuông)
Tìm tất cả các phép đối xứng của một hình vuông $ABCD$ có tâm $O$.

Bước 1. Một phép đối xứng biến đỉnh thành đỉnh, vì nó giữ nguyên khoảng cách đến $O$, và các đỉnh là những điểm của hình vuông xa $O$ nhất. Nó cũng giữ nguyên thứ tự của các đỉnh quanh hình vuông, vì nó biến cạnh thành cạnh.

Bước 2. Đỉnh $A$ có thể đi tới bất kỳ đỉnh nào trong bốn đỉnh. Khi đó đỉnh kề $B$ của nó phải đi tới một trong hai đỉnh kề của $A'$. Vậy có nhiều nhất $4 \times 2 = 8$ phép đối xứng.

Bước 3. Các phép quay tâm $O$ góc $0^\circ$, $90^\circ$, $180^\circ$ và $270^\circ$ là bốn phép đối xứng. Chúng giữ nguyên chiều quay. Các phép lật qua bốn trục đối xứng, hai đường chéo và hai đường thẳng đi qua trung điểm của các cặp cạnh đối, là bốn phép đối xứng nữa. Chúng đổi chiều quay, nên chúng khác các phép quay.

Vậy một hình vuông có đúng 8 phép đối xứng.
:::

::: check chk:mov-what-stays
1. Một phép quay biến các đường thẳng song song $k$ và $l$ thành $k'$ và $l'$. $k'$ và $l'$ có thể gặp nhau không? Vì sao?
2. Các đỉnh của một tam giác đi vòng theo chiều kim đồng hồ. Sau một phép lật rồi một phép quay, các ảnh đi vòng theo chiều nào?
3. Bạn lật qua đường thẳng $x = 1$ rồi qua đường thẳng $x = 4$. Đó là phép trượt nào? Hãy kiểm tra với điểm $(0, 0)$.
4. Hai trục đối xứng gặp nhau theo một góc $60^\circ$. Cặp phép lật quay mặt phẳng một góc bao nhiêu?
:::
