---
title: Lời giải
source: content/S12-geometry-and-transformations/04-slides-flips-turns/solutions.md
source_hash: "c91adbfe"
translator: agent
reviewed_by: ""
---

::: answer chk:mov-moves
1. Dấu này cho bạn biết rằng $A'$ là ảnh của $A$: điểm mà phép biến đổi đưa $A$ tới.
2. $(3, 3) \mapsto (3 - 2, \; 3 + 1) = (1, 4)$. Điểm đi tới $(0, 0)$ có $x - 2 = 0$ và $y + 1 = 0$, nên đó là $(2, -1)$.
3. Không. Các điểm $(0, 0)$ và $(0, 1)$ cách nhau 1, còn ảnh $(0, 0)$ và $(0, 3)$ của chúng cách nhau 3.
4. Một điểm bất động có $-x = x$, nên $x = 0$. Các điểm bất động là các điểm $(0, y)$ của trục $y$.
:::

::: answer chk:mov-slides
1. $(-3 + 5, \; 4 - 6) = (2, -2)$.
2. Phép trượt là $(-2 - 1, \; 5 - 1) = (-3, 4)$. Nó biến $(0, 0)$ thành $(-3, 4)$.
3. Phép trượt theo $(-7, 2)$.
4. Theo @prop:mov-two-slides, đó là phép trượt theo $(2 - 5, \; 1 + 3) = (-3, 4)$.
:::

::: answer chk:mov-flips
1. Qua trục $x$ là $(3, 5)$, qua trục $y$ là $(-3, -5)$, và qua đường thẳng $y = x$ là $(-5, 3)$.
2. Đoạn thẳng từ $(2, 6)$ đến $(2, -6)$ thẳng đứng, và trung điểm của nó là $(2, 0)$. Trục đối xứng là đường thẳng nằm ngang đi qua $(2, 0)$: trục $x$.
3. Ảnh là điểm có hai tọa độ đổi chỗ cho nhau, nên phép lật là phép lật qua đường thẳng $y = x$. Điểm $(1, 1)$ nằm trên đường thẳng này. Trung điểm của đoạn thẳng, $(1.5, 1.5)$, cũng nằm trên đó.
4. Các điểm của trục $y$, tức là các điểm $(0, y)$.
:::

::: answer chk:mov-turns
1. Phép quay nửa vòng cho $(-5, 2)$, và phép quay một phần tư vòng cho $(2, 5)$.
2. Điểm $(x, y)$ đi tới $(-y, x) = (-3, 7)$. Vậy $y = 3$ và $x = 7$: điểm đó là $(7, 3)$.
3. Phép quay nửa vòng: $(x, y) \mapsto (-y, x) \mapsto (-x, -y)$.
4. Ở đây $p = 3$, $q = 3$, $u = 3$ và $v = -2$. Vậy ảnh là $(3 + 2, \; 3 + 3) = (5, 6)$.
:::

::: answer chk:mov-what-stays
1. Không. Theo @cor:mov-parallel, ảnh của các đường thẳng song song là các đường thẳng song song, nên $k'$ và $l'$ không gặp nhau.
2. Phép lật đổi chiều kim đồng hồ thành ngược chiều kim đồng hồ, và phép quay giữ nguyên chiều đó. Vậy các ảnh đi vòng ngược chiều kim đồng hồ.
3. Hai đường thẳng cách nhau 3, nên đó là phép trượt theo $(6, 0)$. Kiểm tra: $(0, 0) \mapsto (2, 0) \mapsto (8 - 2, 0) = (6, 0)$.
4. Một góc $2 \times 60^\circ = 120^\circ$.
:::

::: solution exr:mov-slide-points
1. $(-1, 3)$
2. $(-3, 4)$
3. $(-8, 0)$
4. $(0, 0)$
:::

::: solution exr:mov-find-slide
1. $(4 - 1, \; -3 - 2) = (3, -5)$
2. $(0, -5)$
3. $(-5, 3)$
:::

::: solution exr:mov-flip-triangle
Qua trục $x$, ảnh là $P'(2, -1)$, $Q'(5, -1)$, $R'(5, -3)$. Qua trục $y$, ảnh là $P'(-2, 1)$, $Q'(-5, 1)$, $R'(-5, 3)$.
:::

::: solution exr:mov-flip-diagonal-points
1. $(2, 6)$
2. $(1, -3)$
3. $(4, 4)$. Điểm này nằm trên đường thẳng, nên nó không di chuyển.
4. $(-5, 0)$
:::

::: solution exr:mov-half-points
$(-3, -7)$, $(2, -5)$, $(0, 4)$ và $(6, 1)$.
:::

::: solution exr:mov-quarter-points
$(0, 3)$, $(-3, 0)$, $(-5, 2)$, $(-1, -4)$ và $(3, -2)$.
:::

::: solution exr:mov-name-the-move
1. Phép lật qua trục $y$.
2. Phép quay nửa vòng quanh gốc tọa độ.
3. Phép lật qua đường thẳng $y = x$.
4. Phép quay một phần tư vòng quanh gốc tọa độ: $(1, 0) \mapsto (0, 1)$, $(3, 0) \mapsto (0, 3)$ và $(1, 2) \mapsto (-2, 1)$.
5. Phép trượt theo $(3, -1)$.
:::

::: solution exr:mov-fixed
1. Không có điểm nào: $x + 2 = x$ vô nghiệm.
2. Các điểm $(t, t)$ của đường thẳng $y = x$.
3. Chỉ có gốc tọa độ: $-x = x$ và $-y = y$ cho $x = y = 0$.
4. Chỉ có gốc tọa độ: $-y = x$ và $x = y$ cho $y = -y$, nên $y = 0$ và $x = 0$.
:::

::: solution exr:mov-border
1. Một phép trượt sang phải, một phép lật qua một đường thẳng đứng, và một phép quay nửa vòng.
2. Theo @prop:mov-sense, một phép trượt và một phép lật gộp lại đổi chiều quay. Vậy các đỉnh của bản in 3 đi vòng theo chiều ngược với các đỉnh của bản in 1. Một phép trượt hoặc một phép quay giữ nguyên chiều quay, nên không phép trượt nào và không phép quay nào làm được điều đó.
3. Trục đối xứng là đường trung trực của đoạn thẳng nối một điểm của bản in 1 với ảnh của nó trong bản in 3. Đó là đường thẳng đứng nằm chính giữa hai cán cờ.
:::

::: solution exr:mov-flip-then-flip
$(x, y) \mapsto (x, -y) \mapsto (-y, x)$. Đây là phép quay một phần tư vòng quanh gốc tọa độ. Trong @thm:mov-two-flips, góc từ trục $x$ đến đường thẳng $y = x$ là $45^\circ$, và $2 \times 45^\circ = 90^\circ$.
:::

::: solution exr:mov-quarter-repeat
Hai phép quay một phần tư vòng: $(x, y) \mapsto (-x, -y)$. Ba phép: $(x, y) \mapsto (y, -x)$. Bốn phép: $(x, y) \mapsto (x, y)$, nên bốn phép quay một phần tư vòng không dời điểm nào. Điểm $(2, 1)$ đi tới $(-1, 2)$, rồi $(-2, -1)$, rồi $(1, -2)$, rồi trở về $(2, 1)$.
:::

::: solution exr:mov-turn-square
Dùng quy tắc $(p + u, q + v) \mapsto (p - v, q + u)$ với $p = 1$ và $q = 2$. Đỉnh $A$ ở nguyên chỗ. $B$ có $u = 2$ và $v = 0$, nên $B' = (1, 4)$. $C$ có $u = 2$ và $v = 2$, nên $C' = (-1, 4)$. $D$ có $u = 0$ và $v = 2$, nên $D' = (-1, 2)$.
:::

::: solution exr:mov-mirror-line
Trục đối xứng là đường trung trực của đoạn thẳng.

1. Đoạn thẳng nằm ngang với trung điểm $(3, 3)$, nên trục là đường thẳng $x = 3$.
2. Hai tọa độ đổi chỗ cho nhau, nên trục là đường thẳng $y = x$. Trung điểm $(2, 2)$ của đoạn thẳng nằm trên đường thẳng này.
3. Đoạn thẳng thẳng đứng với trung điểm $(2, 2)$, nên trục là đường thẳng $y = 2$.
:::

::: solution exr:mov-rigid-or-not
1. Là phép dời hình: đó là phép trượt theo $(5, -1)$.
2. Không phải phép dời hình: $(0, 0)$ và $(1, 0)$ cách nhau 1, còn ảnh $(0, 0)$ và $(3, 0)$ của chúng cách nhau 3.
3. Là phép dời hình: đó là phép lật qua đường thẳng $y = x$.
4. Không phải phép dời hình: $(0, 0)$ và $(0, 2)$ cách nhau 2, còn ảnh $(0, 0)$ và $(0, 4)$ của chúng cách nhau 4.
:::

::: solution exr:mov-sense-test
1. $A'(0, 0)$, $B'(0, 4)$, $C'(-2, 0)$. Chúng đi vòng ngược chiều kim đồng hồ.
2. $A'(0, 0)$, $B'(0, 4)$, $C'(2, 0)$. Chúng đi vòng theo chiều kim đồng hồ.
3. $A'(1, 0)$, $B'(5, 0)$, $C'(1, -2)$. Chúng đi vòng theo chiều kim đồng hồ.

Theo @prop:mov-sense, chỉ phép biến đổi 1 có thể là một phép trượt hoặc một phép quay. Đó là phép quay một phần tư vòng quanh gốc tọa độ. Phép biến đổi 2 là phép lật qua đường thẳng $y = x$. Phép biến đổi 3 là phép lật qua trục $x$ rồi phép trượt theo $(1, 0)$.
:::

::: solution exr:mov-find-centre-grid
Trung điểm của $AA'$ là $(1, 1)$, và đường trung trực của nó là đường thẳng $y = x$. Trung điểm của $BB'$ là $(1, 3)$, và đường trung trực của nó đi qua $(0, 0)$ và $(1, 3)$. Hai đường trung trực gặp nhau tại gốc tọa độ. Tia từ gốc tọa độ đến $A$ chỉ dọc theo trục $x$, còn tia đến $A'$ chỉ lên trên, nên phép quay là phép quay một phần tư vòng quanh gốc tọa độ. Kiểm tra: $(2, 0) \mapsto (0, 2)$ và $(4, 2) \mapsto (-2, 4)$.
:::

::: solution exr:mov-slide-as-flips
1. Phép lật qua trục $y$ rồi phép lật qua đường thẳng $x = 3$.
2. Phép lật qua trục $x$ rồi phép lật qua trục $y$, vì góc giữa chúng là $90^\circ$.
3. Phép lật qua trục $x$ rồi phép lật qua đường thẳng $y = x$, vì góc giữa chúng là $45^\circ$.
:::

::: hint exr:mov-order-matters
Hãy viết quy tắc của mỗi phép lật, và theo dõi một điểm $(x, y)$ qua hai phép lật.
:::

::: solution exr:mov-order-matters
1. $(x, y) \mapsto (x, -y) \mapsto (-x, -y)$, và theo thứ tự ngược lại $(x, y) \mapsto (-x, y) \mapsto (-x, -y)$. Thứ tự không quan trọng: cả hai đều cho phép quay nửa vòng.
2. $(x, y) \mapsto (x, -y) \mapsto (-y, x)$, phép quay một phần tư vòng. Theo thứ tự ngược lại $(x, y) \mapsto (y, x) \mapsto (y, -x)$, phép quay $270^\circ$. Thứ tự có quan trọng.
3. Trong phần 1, góc từ $m$ đến $n$ là $90^\circ$ theo cả hai thứ tự, nên cả hai thứ tự đều cho phép quay $180^\circ$. Trong phần 2, góc từ trục $x$ đến đường thẳng $y = x$ là $45^\circ$, cho $90^\circ$. Góc từ đường thẳng $y = x$ đến trục $x$, ngược chiều kim đồng hồ, là $135^\circ$, cho $270^\circ$.
:::

::: hint exr:mov-turn-fixed
Với phép quay, hãy lấy một điểm $P$ khác $O$. So sánh các tia $OP$ và $OP'$.
:::

::: solution exr:mov-turn-fixed
Phép quay để $O$ ở nguyên chỗ. Lấy một điểm $P$ khác $O$. Góc từ tia $OP$ đến tia $OP'$ là $\theta$, không bằng $0^\circ$ và không bằng $360^\circ$. Vậy $OP'$ là một tia xuất phát từ $O$ khác $OP$. Hai tia khác nhau xuất phát từ $O$ chỉ có điểm $O$ là điểm chung. Điểm $P'$ không phải là $O$, vì $OP' = OP$ khác 0. Vậy $P'$ không nằm trên tia $OP$, và $P' \ne P$. Vậy $O$ là điểm bất động duy nhất.

Với phép trượt, một điểm bất động có $x + a = x$ và $y + b = y$. Khi đó $a = 0$ và $b = 0$, nhưng phép trượt không phải theo $(0, 0)$. Vậy không có điểm bất động nào.
:::

::: hint exr:mov-flip-antidiagonal
Hãy làm theo chứng minh của @prop:mov-flip-diagonal. Tìm trung điểm của đoạn thẳng từ $P(x, y)$ đến $Q(-y, -x)$, và các bước đi ngang và đi lên từ $P$ đến $Q$.
:::

::: solution exr:mov-flip-antidiagonal
Lấy một điểm $P(x, y)$ với $y \ne -x$, nên $P$ không nằm trên đường thẳng, và đặt $Q = (-y, -x)$. Trung điểm của $PQ$ là $M = \bigl(\tfrac{x - y}{2}, \tfrac{y - x}{2}\bigr)$. Tọa độ thứ hai của nó là số đối của tọa độ thứ nhất, nên $M$ nằm trên đường thẳng $y = -x$.

Để đi từ $P$ đến $Q$, bạn đi sang phải $-y - x$ và lên trên $-x - y$. Hai số này bằng nhau, nên trên giấy kẻ ô vuông, $PQ$ chạy dọc theo các đường chéo của các ô vuông đi lên về bên phải. Đường thẳng $y = -x$ chạy dọc theo các đường chéo kia, đi xuống về bên phải. Hai đường chéo của một hình vuông vuông góc với nhau, nên $PQ$ vuông góc với đường thẳng, và $Q = P'$. Một điểm có $y = -x$ nằm trên đường thẳng, và $(-y, -x) = (x, y)$ để nó ở nguyên chỗ.
:::

::: hint exr:mov-triangle-symmetries
Hãy làm theo @ex:mov-square. Đếm các đỉnh mà $A$ có thể đi tới, rồi các đỉnh mà $B$ có thể đi tới.
:::

::: solution exr:mov-triangle-symmetries
Cho tam giác là $ABC$ có tâm $O$. Như trong @ex:mov-square, một phép đối xứng biến đỉnh thành đỉnh và cạnh thành cạnh. Đỉnh $A$ có thể đi tới bất kỳ đỉnh nào trong 3 đỉnh. Khi đó $B$ có thể đi tới một trong 2 đỉnh còn lại, và $C$ phải đi tới đỉnh cuối cùng. Vậy có nhiều nhất $3 \times 2 = 6$ phép đối xứng.

Các phép quay tâm $O$ góc $0^\circ$, $120^\circ$ và $240^\circ$ là ba phép đối xứng, và chúng giữ nguyên chiều quay. Các phép lật qua ba đường thẳng đi từ một đỉnh đến trung điểm của cạnh đối diện là ba phép đối xứng nữa, và chúng đổi chiều quay. Vậy một tam giác đều có đúng 6 phép đối xứng.
:::
