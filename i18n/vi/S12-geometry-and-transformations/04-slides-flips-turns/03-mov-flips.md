---
title: Phép lật
source: content/S12-geometry-and-transformations/04-slides-flips-turns/03-mov-flips.md
source_hash: "e6a57a3e"
translator: agent
reviewed_by: ""
---

Một phép lật lật úp bản can lại, mặt xuống dưới, theo một đường thẳng. Đó là phép gấp của S7, Chương 4, được biến thành một phép biến đổi của cả trang giấy: một điểm ở một bên nếp gấp rơi vào một điểm ở bên kia. Trong S7, bạn đã tìm ra ba sự kiện. Một điểm $A$ và ảnh $A'$ của nó cách đường gấp cùng một khoảng, và đoạn thẳng $AA'$ cắt đường gấp theo một góc vuông. Các điểm của đường gấp không di chuyển. Ta lấy ba sự kiện này làm định nghĩa.

::: definition def:mov-flip (Phép lật, hay phép đối xứng trục)
Cho $m$ là một đường thẳng. Phép lật qua $m$ là phép biến đổi để mỗi điểm của $m$ ở nguyên chỗ, và biến mỗi điểm $P$ không nằm trên $m$ thành điểm $P'$ có hai tính chất sau:

1. đoạn thẳng $PP'$ vuông góc với $m$;
2. đường thẳng $m$ cắt $PP'$ tại trung điểm của nó.

Đường thẳng $m$ là trục đối xứng của phép lật. Một phép lật cũng được gọi là một **phép đối xứng trục**.
:::

@fig:mov-flip-def minh họa định nghĩa. Đoạn thẳng $PP'$ cắt $m$ tại điểm $M$, với một góc vuông tại $M$ và $PM = MP'$. Điểm $Q$ nằm trên $m$, nên $Q' = Q$.

::: figure fig:mov-flip-def {fig=s12-mov-flip-def width=0.6}
Phép lật qua đường thẳng $m$. Đoạn thẳng $PP'$ vuông góc với $m$, và $m$ cắt nó tại trung điểm $M$ của nó. Điểm $Q$ nằm trên $m$ không di chuyển.
:::

Hai tính chất này nói rằng $m$ là đường trung trực của $PP'$, đường thẳng của @def:ruc-perpendicular-bisector. Vì vậy nếu bạn biết một điểm $P$ và ảnh $P'$ của nó, bạn có thể tìm ra trục đối xứng: đó là đường trung trực của $PP'$. @sec:ruc-bisectors chỉ cách vẽ nó bằng thước và compa.

Nếu bạn lật hai lần qua cùng một đường thẳng $m$, mỗi điểm đi sang bên kia rồi quay trở lại. Vậy phép lật qua $m$ tự hoàn tác chính nó.

## Phép lật qua các trục tọa độ

Trong S10, Chương 11, bạn đã tìm các ảnh đối xứng của một điểm qua các trục. Bây giờ ta có thể chứng minh chúng từ định nghĩa.

::: proposition prop:mov-flip-axes (Phép lật qua các trục tọa độ)
Phép lật qua trục $x$ là phép biến đổi $(x, y) \mapsto (x, -y)$. Phép lật qua trục $y$ là phép biến đổi $(x, y) \mapsto (-x, y)$.
:::

::: proof
Lấy một điểm $P(x, y)$ với $y \ne 0$, nên $P$ không nằm trên trục $x$, và đặt $Q = (x, -y)$. Các điểm $P$ và $Q$ có cùng tọa độ thứ nhất, nên đoạn thẳng $PQ$ thẳng đứng. Trục $x$ nằm ngang, nên $PQ$ vuông góc với nó. Trung điểm của $PQ$ là điểm $(x, 0)$, vì $y$ và $-y$ cách 0 cùng một khoảng. Điểm này nằm trên trục $x$. Vậy $Q$ có hai tính chất của ảnh của $P$, và $Q = P'$. Nếu $y = 0$, thì $P$ nằm trên trục và $(x, -0) = (x, 0) = P$, đúng như định nghĩa yêu cầu. Chứng minh cho trục $y$ cũng như vậy, với vai trò của $x$ và $y$ đổi cho nhau.
:::

@fig:mov-flip-axes cho thấy tam giác $A(1, 1)$, $B(4, 2)$, $C(2, 4)$ và các ảnh của nó. Qua phép lật qua trục $x$, ảnh là $A'(1, -1)$, $B'(4, -2)$, $C'(2, -4)$, lộn ngược ở bên dưới trục. Qua phép lật qua trục $y$, ảnh là $A'(-1, 1)$, $B'(-4, 2)$, $C'(-2, 4)$.

::: figure fig:mov-flip-axes {fig=s12-mov-flip-axes width=0.85}
Phép lật qua các trục tọa độ. Trong (a), phép lật qua trục $x$ đổi dấu tọa độ thứ hai. Trong (b), phép lật qua trục $y$ đổi dấu tọa độ thứ nhất.
:::

## Phép lật qua đường thẳng $y = x$

Đường thẳng $y = x$ đi qua các điểm $(0, 0)$, $(1, 1)$, $(2, 2)$, và cứ thế. Trên giấy kẻ ô vuông, nó cắt chéo mỗi ô vuông từ góc này sang góc kia. Trong S7, Chương 4, bạn đã vẽ hoàn chỉnh các hình qua một đường thẳng như vậy bằng cách đếm ô vuông.

::: proposition prop:mov-flip-diagonal (Phép lật qua đường thẳng y = x)
Phép lật qua đường thẳng $y = x$ là phép biến đổi $(x, y) \mapsto (y, x)$: nó đổi chỗ hai tọa độ.
:::

::: proof
Lấy một điểm $P(x, y)$ với $x \ne y$, nên $P$ không nằm trên đường thẳng, và đặt $Q = (y, x)$. Trung điểm của $PQ$ là $M = \bigl(\tfrac{x + y}{2}, \tfrac{x + y}{2}\bigr)$. Hai tọa độ của nó bằng nhau, nên $M$ nằm trên đường thẳng $y = x$.

Để đi từ $P$ đến $Q$, bạn đi sang phải $y - x$ và lên trên $x - y$. Hai số này đối nhau, nên đoạn thẳng $PQ$ đi ngang bao nhiêu thì đi xuống bấy nhiêu, hoặc đi ngang bao nhiêu thì đi lên bấy nhiêu theo hướng ngược lại. Trên giấy kẻ ô vuông, nó chạy dọc theo các đường chéo của các ô vuông đi xuống về bên phải. Đường thẳng $y = x$ chạy dọc theo các đường chéo kia, đi lên về bên phải. Hai đường chéo của một hình vuông vuông góc với nhau: gấp hình vuông theo một đường chéo, thì đường chéo kia gấp chồng lên chính nó, nên nó gặp nếp gấp theo một góc vuông. Vậy $PQ$ vuông góc với đường thẳng $y = x$, và $Q = P'$. Một điểm có $x = y$ nằm trên đường thẳng, và $(y, x) = (x, y)$ để nó ở nguyên chỗ.
:::

::: example ex:mov-flip-diagonal (Hai điểm lật qua đường thẳng y = x)
Lật $P(4, 1)$ và $Q(5, 3)$ qua đường thẳng $y = x$.

Bước 1. Đổi chỗ các tọa độ: $P' = (1, 4)$ và $Q' = (3, 5)$.

Bước 2. Kiểm tra $P'$ bằng trung điểm của $PP'$. Đó là $\bigl(\tfrac{4 + 1}{2}, \tfrac{1 + 4}{2}\bigr) = (2.5, 2.5)$, một điểm nằm trên đường thẳng.

@fig:mov-flip-diagonal (a) cho thấy cả hai điểm. Điểm $R(2, 2)$ nằm trên đường thẳng, nên $R' = R$.
:::

::: figure fig:mov-flip-diagonal {fig=s12-mov-flip-diagonal width=0.85}
Phép lật qua đường thẳng $y = x$. Trong (a), $P(4, 1)$ đi tới $P'(1, 4)$ và $Q(5, 3)$ đi tới $Q'(3, 5)$. Đoạn thẳng $PP'$ vuông góc với đường thẳng. Trong (b), điểm $W(-2, 1)$, tìm được bằng cách đi thẳng ngang sang trái, không phải là ảnh của $P$.
:::

::: pitfall pit:mov-straight-across (Không đi thẳng ngang qua)
Với một trục đối xứng nghiêng, một bạn học sinh đi từ $P(4, 1)$ thẳng ngang sang trái, gặp đường thẳng $y = x$ tại $(1, 1)$, rồi đi tiếp một đoạn bằng thế đến $W(-2, 1)$. Đây là lỗi của @fig:mov-flip-diagonal (b). Đoạn thẳng $PW$ nằm ngang, nên nó không cắt trục đối xứng theo một góc vuông. Ảnh phải được tìm dọc theo đường vuông góc với trục đối xứng, và đó là $P'(1, 4)$.
:::

::: check chk:mov-flips
1. Lật điểm $(3, -5)$ qua trục $x$, qua trục $y$, và qua đường thẳng $y = x$.
2. Một phép lật biến $(2, 6)$ thành $(2, -6)$. Trục đối xứng của nó là gì?
3. Một phép lật biến $(-1, 4)$ thành $(4, -1)$. Điểm nào nằm trên trục đối xứng của nó: $(1, 1)$ hay $(1, -1)$?
4. Phép lật qua trục $y$ để những điểm nào ở nguyên chỗ?
:::
