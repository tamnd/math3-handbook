---
title: "Hệ trục tọa độ từ các tiên đề"
source: content/S16-euclidean-geometry/12-coordinate-proofs/01-cop-axes.md
source_hash: "a7094434"
translator: agent
reviewed_by: ""
---

Ở S8 và S10, bạn đã gặp tọa độ trên giấy kẻ ô vuông, nơi lưới ô có sẵn. Ở Chương 7, ta dùng tọa độ cho công thức khoảng cách. Ở đó ta lấy hai điều từ các tập trước: trên một đường thẳng nằm ngang, khoảng cách bằng hiệu các hoành độ, và các đường thẳng nằm ngang vuông góc với các đường thẳng thẳng đứng. Mục này xây dựng hệ trục tọa độ từ các tiên đề của ta và chứng minh các điều đó. Sau đó, mọi chứng minh bằng tọa độ đều dựa trên các tiên đề của Chương 1 đến Chương 3.

## Tọa độ của một điểm

::: definition def:cop-axes (Hệ trục và tọa độ)
Chọn một đường thẳng và gọi nó là trục hoành, hay trục $x$. Chọn một điểm $O$ trên đó, và gọi trục tung, hay trục $y$, là đường thẳng đi qua $O$ và vuông góc với trục hoành (@thm:prf-perpendicular-unique). Trên mỗi trục, chọn một cách ghép các điểm với các số thực như trong tiên đề thước thẳng (@def:prf-axiom-ruler), với số 0 tại $O$.

Cho $P$ là một điểm. Gọi $X$ là chân đường vuông góc kẻ từ $P$ đến trục hoành (@thm:pll-perpendicular-exists), với $X = P$ nếu $P$ nằm trên trục hoành. Gọi $Y$ là chân đường vuông góc kẻ từ $P$ đến trục tung theo cách tương tự. Số ứng với $X$ trên trục hoành là hoành độ của $P$, và số ứng với $Y$ trên trục tung là tung độ của nó. Ta viết $P = (x, y)$ (@fig:cop-axes).

Một đường thẳng vuông góc với trục hoành là đường thẳng đứng, và một đường thẳng vuông góc với trục tung là đường nằm ngang.
:::

::: figure fig:cop-axes {fig=s16-cop-axes width=0.45}
Tọa độ của $P$. Chân các đường vuông góc kẻ từ $P$ đến hai trục là $X$ và $Y$. Số ứng với $X$ trên trục hoành là $x$, và số ứng với $Y$ trên trục tung là $y$.
:::

@fig:cop-axes minh họa định nghĩa. Bản thân trục tung là đường thẳng đứng và trục hoành là đường nằm ngang. Mỗi điểm có đúng một chân trên mỗi trục, nên mỗi điểm có đúng một cặp tọa độ. Hai kết quả tiếp theo cho thấy mỗi cặp số ứng với đúng một điểm.

::: lemma lem:cop-vertical (Đường thẳng đứng và đường nằm ngang)
Cho $a$ là một số, và gọi $X_a$ là điểm của trục hoành ứng với số $a$. Các điểm có hoành độ $a$ chính là các điểm của đường thẳng đứng $v_a$ đi qua $X_a$. Tương tự, các điểm có tung độ $b$ chính là các điểm của đường nằm ngang $h_b$ đi qua điểm $Y_b$ của trục tung ứng với số $b$.
:::

::: proof
Cho $P$ là một điểm của $v_a$. Nếu $P = X_a$ thì chân của nó trên trục hoành là $X_a$. Nếu $P \ne X_a$ thì đường thẳng $P X_a$ là $v_a$, vuông góc với trục hoành, nên chân của $P$ cũng là $X_a$. Trong cả hai trường hợp, $P$ có hoành độ $a$.

Ngược lại, cho $P$ có hoành độ $a$, tức là chân của nó là $X_a$. Hoặc $P = X_a$, điểm này nằm trên $v_a$, hoặc đường thẳng $P X_a$ vuông góc với trục hoành tại $X_a$. Chỉ có một đường thẳng như vậy (@thm:prf-perpendicular-unique), nên nó là $v_a$, và $P$ nằm trên $v_a$. Chứng minh cho $h_b$ cũng tương tự.
:::

::: theorem thm:cop-coordinates (Mỗi cặp số ứng với một điểm)
Với mọi số $a$ và $b$, có đúng một điểm có tọa độ $(a, b)$. Đó là giao điểm của đường thẳng đứng $v_a$ và đường nằm ngang $h_b$, và hai đường thẳng này vuông góc với nhau.
:::

::: proof
Các đường thẳng $v_a$ và trục tung đều vuông góc với trục hoành. Vậy hoặc $v_a$ là trục tung (khi $a = 0$), hoặc hai đường thẳng song song (@cor:pll-corresponding-parallel). Đường thẳng $h_b$ vuông góc với trục tung. Trong trường hợp thứ nhất, $h_b$ vuông góc với $v_a$ theo định nghĩa của nó. Trong trường hợp thứ hai, $h_b$ cắt $v_a$ và vuông góc với nó, theo @cor:pll-perp-to-parallel, hệ quả này dùng tiên đề song song. Hai đường thẳng khác nhau, nên chúng cắt nhau tại đúng một điểm $P$ (@thm:prf-lines-meet-once). Theo @lem:cop-vertical, $P$ có tọa độ $(a, b)$, và mỗi điểm có tọa độ này đều nằm trên cả hai đường thẳng, nên nó là $P$.
:::

Vậy tọa độ ghép các điểm của mặt phẳng với các cặp số thực, mỗi điểm với một cặp và mỗi cặp với một điểm. Định lý cũng cho điều thứ hai mà Chương 7 đã mượn: mỗi đường nằm ngang vuông góc với mỗi đường thẳng đứng.

## Khoảng cách

::: proposition prop:cop-level-distance (Khoảng cách dọc theo một đường nằm ngang)
Nếu $P = (x_1, b)$ và $Q = (x_2, b)$ nằm trên một đường nằm ngang thì $PQ = |x_2 - x_1|$. Nếu $P = (a, y_1)$ và $Q = (a, y_2)$ nằm trên một đường thẳng đứng thì $PQ = |y_2 - y_1|$.
:::

::: proof
Xét trường hợp nằm ngang với $x_1 \ne x_2$; nếu $x_1 = x_2$ thì $P = Q$ và cả hai vế bằng 0. Gọi $X_1$ và $X_2$ là chân của $P$ và $Q$ trên trục hoành. Nếu $b = 0$ thì $P = X_1$ và $Q = X_2$, và tiên đề thước thẳng cho $PQ = |x_2 - x_1|$.

Cho $b \ne 0$. Các đường thẳng $P X_1$ và $Q X_2$ là hai đường thẳng đứng khác nhau, nên chúng song song (@cor:pll-corresponding-parallel). Đường thẳng $PQ$ là $h_b$, và trục hoành là $h_0$. Cả hai đều vuông góc với trục tung và chúng khác nhau, nên chúng cũng song song. Vậy tứ giác $X_1 X_2 Q P$ có hai cặp cạnh đối song song, và nó là hình bình hành. Các cạnh đối của nó bằng nhau (@thm:pgm-properties), nên $PQ = X_1 X_2 = |x_2 - x_1|$ theo tiên đề thước thẳng. Trường hợp thẳng đứng cũng tương tự.
:::

Chứng minh công thức khoảng cách ở Chương 7 (@cor:pyt-distance) chỉ dùng @prop:cop-level-distance, góc vuông giữa đường nằm ngang và đường thẳng đứng, và định lý Pythagore. Cả ba điều đó giờ đều dựa trên các tiên đề. Vậy với mọi điểm $P = (x_1, y_1)$ và $Q = (x_2, y_2)$,
$$ PQ^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2 . $$ {#eq:cop-distance}
Ta dùng công thức ở dạng bình phương này, vì nó không có căn bậc hai.

## Các điểm nằm giữa hai điểm

::: proposition prop:cop-section (Điểm ứng với một phân số cho trước của đoạn thẳng)
Cho $A = (x_1, y_1)$ và $B = (x_2, y_2)$ là hai điểm khác nhau, và cho $0 < t < 1$. Điểm
$$ P = \bigl( x_1 + t(x_2 - x_1),\ y_1 + t(y_2 - y_1) \bigr) $$
nằm trên đoạn thẳng $AB$, với $AP = t \cdot AB$ và $PB = (1 - t) \cdot AB$. Nó là điểm duy nhất của đoạn thẳng $AB$ có $AP = t \cdot AB$.
:::

::: proof
Viết $d^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2$, khi đó $AB = d$ theo @eq:cop-distance. Cùng công thức đó cho
$$ AP^2 = t^2 (x_2 - x_1)^2 + t^2 (y_2 - y_1)^2 = t^2 d^2 , \qquad PB^2 = (1 - t)^2 d^2 , $$
nên $AP = t d$ và $PB = (1 - t) d$, vì $t$ và $1 - t$ dương. Khi đó $AP + PB = d = AB$.

Nếu $A$, $P$ và $B$ không nằm trên một đường thẳng thì chúng tạo thành một tam giác, và bất đẳng thức tam giác (@thm:iso-triangle-inequality) cho $AP + PB > AB$. Vậy chúng thẳng hàng. Chúng cũng là ba điểm khác nhau, vì $AP > 0$ và $PB > 0$. Theo định nghĩa của quan hệ nằm giữa (@def:prf-between), $P$ nằm giữa $A$ và $B$. Trên tia $AB$ chỉ có một điểm cách $A$ một khoảng $t d$ (@def:prf-axiom-ruler), nên $P$ là điểm duy nhất như vậy của đoạn thẳng.
:::

Một điểm $P$ của đoạn thẳng $AB$ chia đoạn thẳng đó theo tỉ số $m : n$ nếu $AP : PB = m : n$, với $m, n > 0$. Khi đó $AP = \frac{m}{m + n} AB$, nên $t = \frac{m}{m + n}$, và $x_1 + t(x_2 - x_1) = \frac{n x_1 + m x_2}{m + n}$. Điều này cho **công thức chia đoạn thẳng**: điểm chia $AB$ theo tỉ số $m : n$ là
$$ P = \left( \frac{n x_1 + m x_2}{m + n},\ \frac{n y_1 + m y_2}{m + n} \right) . $$ {#eq:cop-section}
Hãy để ý thứ tự ở @fig:cop-section: số $m$, ứng với phần đoạn kề $A$, nhân với tọa độ của $B$. Điểm nằm gần $A$ hơn khi $m$ nhỏ hơn, nên $A$ phải nhận trọng số lớn hơn là $n$.

::: corollary cor:cop-midpoint (Công thức trung điểm)
Trung điểm của đoạn thẳng nối $(x_1, y_1)$ và $(x_2, y_2)$ là $\left( \frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2} \right)$.
:::

::: proof
Trung điểm chia đoạn thẳng theo tỉ số $1 : 1$. Lấy $m = n = 1$ trong @eq:cop-section.
:::

::: figure fig:cop-section {fig=s16-cop-section width=0.55}
Điểm $P$ chia đoạn thẳng $AB$ theo tỉ số $m : n = 1 : 2$. Hoành độ của nó chia đoạn từ $x_1$ đến $x_2$ trên trục hoành theo cùng tỉ số.
:::

::: example ex:cop-section-numbers (Điểm ở một phần ba quãng đường)
Cho $A = (1, 1)$ và $B = (7, 4)$, như ở @fig:cop-section. Điểm $P$ với $AP : PB = 1 : 2$ là
$$ P = \left( \frac{2 \cdot 1 + 1 \cdot 7}{3},\ \frac{2 \cdot 1 + 1 \cdot 4}{3} \right) = (3, 2) . $$
Kiểm tra bằng @eq:cop-distance: $AP^2 = 4 + 1 = 5$ và $PB^2 = 16 + 4 = 20$, nên $PB = 2 \sqrt5 = 2\,AP$. Trung điểm của $AB$ là $(4, 2.5)$.
:::

Với $t > 1$ hoặc $t < 0$, cùng công thức đó cho các điểm của đường thẳng $AB$ nằm ngoài đoạn thẳng (@exr:cop-outside). Chẳng hạn, $t = 2$ cho điểm $C$ sao cho $B$ là trung điểm của $AC$.

::: check chk:cop-axes
1. Tìm trung điểm của đoạn thẳng nối $(-3, 5)$ và $(7, -1)$.
2. Tìm điểm chia đoạn thẳng nối $(0, 0)$ và $(9, 6)$ theo tỉ số $2 : 1$.
3. Định lý nào cho các chân $X$ và $Y$ ở @def:cop-axes, và chứng minh của @thm:cop-coordinates dùng tiên đề song song ở đâu?
:::
