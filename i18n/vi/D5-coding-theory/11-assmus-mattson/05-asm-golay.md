---
title: "Thiết kế từ các mã Golay"
source: content/D5-coding-theory/11-assmus-mattson/05-asm-golay.md
source_hash: "ea502b38"
translator: agent
reviewed_by: ""
---

Các mã Golay có ít trọng số và khoảng cách tối thiểu lớn, đúng như định lý cần.

::: theorem thm:asm-s5824 (Hệ Steiner S(5, 8, 24))
Giá của 759 từ trọng số 8 của $\mathcal{G}_{24}$ tạo thành một hệ Steiner $S(5, 8, 24)$. Giá của 759 từ trọng số 16 tạo thành một thiết kế $5$-$(24, 16, 78)$.
:::

::: proof
Theo @thm:hgol-golay24, mã này tự đối ngẫu với $d = 8$, và các trọng số khác không của nó là $8, 12, 16$ và 24. Lấy $t = 5$. Các trọng số không vượt quá $24 - 5 = 19$ là $8, 12, 16$. Vậy $s = 3 = d - t$ (@fig:asm-golay), và @thm:asm-assmus-mattson cho các 5-thiết kế. Có 759 từ với mỗi trọng số 8 và 16 (@prop:macw-golay-weights). Theo @eq:asm-lambda-s với $s = 0$, ta có $\lambda = b \binom{w}{5} / \binom{24}{5}$. Số này bằng $759 \cdot 56/42504 = 1$ khi $w = 8$, và bằng $759 \cdot 4368/42504 = 78$ khi $w = 16$.
:::

::: lean thm:asm-s5824
:::

::: figure fig:asm-golay {fig=d5-asm-golay width=0.95}
Các trọng số của mã tự đối ngẫu $\mathcal{G}_{24}$ cùng số từ có mỗi trọng số, và phép kiểm tra với $t = 5$. Có ba trọng số khác không không vượt quá $n - t = 19$, và $d - t = 3$.
:::

Giá của các từ trọng số 8 được gọi là các bộ tám, và giá của các từ trọng số 12 là các bộ mười hai. Với các bộ tám, phép đếm @eq:hgol-octads trong Mục 3.7 là một chứng minh ngắn hơn, vì hai bộ tám không thể có chung năm vị trí. Với các bộ mười hai thì không có lập luận như vậy: hai bộ mười hai có thể có chung tới 8 vị trí.

::: proposition prop:asm-dodecads (Các bộ mười hai) {lean="none: dựa trên thm:asm-assmus-mattson"}
Giá của 2576 từ trọng số 12 của $\mathcal{G}_{24}$ tạo thành một thiết kế $5$-$(24, 12, 48)$. Thiết kế này có $(\lambda_0, \dots, \lambda_5) = (2576, 1288, 616, 280, 120, 48)$.
:::

::: proof
Định lý áp dụng được với $t = 5$ như trước. Ta được $\lambda = 2576 \cdot 792/42504 = 48$. Các số còn lại suy ra từ @eq:asm-lambda-s.
:::

::: example ex:asm-octads (Các bộ tám giao nhau thế nào)
Cố định một bộ tám $O$. Với $j < 8$, gọi $n_j$ là số bộ tám có chung đúng $j$ vị trí với $O$. Mã tự đối ngẫu, nên $j$ chẵn. Năm vị trí chỉ nằm trong một bộ tám, nên $j \le 4$. Ta đếm các bộ tám khác đi qua mỗi vị trí và qua mỗi cặp vị trí của $O$, với $\lambda_1 = 253$ và $\lambda_2 = 77$:
$$ 2n_2 + 4n_4 = 8 \cdot 252 , \qquad n_2 + 6n_4 = 28 \cdot 76 . $$ {#eq:asm-octad-meet}
Vậy $n_4 = 280$, $n_2 = 448$ và $n_0 = 758 - 280 - 448 = 30$.

Bây giờ lấy bốn vị trí $F$. Chúng nằm trong $\lambda_4 = 5$ bộ tám, và hai bộ tám trong số đó không có vị trí chung nào ngoài $F$. Vậy 24 vị trí chia thành sáu tập bốn phần tử: $F$ và năm tập $O \setminus F$. Tổng của các từ có giá $F \cup A$ và $F \cup B$ có giá $A \cup B$. Vậy hai tập bất kỳ trong sáu tập này tạo thành một bộ tám (@fig:asm-octads).
:::

::: figure fig:asm-octads {fig=d5-asm-octads width=1}
Bên trái: số thứ tự của 24 vị trí trên một lưới gồm $4 \times 6$ ô. Bên phải: mười bộ tám của $\mathcal{G}_{24}$. Các cột là sáu tập như trong @ex:asm-octads, với $F = \{1, 2, 3, 4\}$. Một bộ tám giao các cột theo $4, 4$ ô, theo $2, 2, 2, 2$ ô hoặc theo $3, 1, 1, 1, 1, 1$ ô.
:::

Năm 1976, R. T. Curtis dùng một lưới như vậy, với một thứ tự cố định của các ô trong mỗi cột. Trong hình vẽ của ông, Miracle Octad Generator, ta có thể tìm bằng tay bộ tám đi qua năm ô cho trước [@curtis1976].

::: proposition prop:asm-s4723 (Các thiết kế trong mã Golay độ dài 23)
Giá của các từ trọng số 7 của $\mathcal{G}_{23}$ tạo thành một hệ Steiner $S(4, 7, 23)$ với 253 khối. Giá của các từ trọng số 8 tạo thành một thiết kế $4$-$(23, 8, 4)$ với 506 khối.
:::

::: proof
Mã có $d = 7$. Cho $x \in \mathcal{G}_{23}^{\perp}$. Khi đó $(x, 0)$ trực giao với $\mathcal{G}_{24}$, nên $(x, 0) \in \mathcal{G}_{24}$, và các trọng số khác không của $\mathcal{G}_{23}^{\perp}$ nằm trong số $8, 12, 16$. Với $t = 4$ ta được $s \le 3 = d - t$, nên định lý áp dụng được. Các từ trọng số 7 đến từ các bộ tám chứa vị trí 24, và có $\lambda_1 = 253$ bộ tám như vậy. Các bộ tám còn lại, gồm $759 - 253 = 506$ bộ, cho các từ trọng số 8. Vậy $\lambda = 253 \cdot 35/8855 = 1$ và $\lambda = 506 \cdot 70/8855 = 4$.
:::

::: lean prop:asm-s4723
:::

Tổng quát hơn, lấy các khối của một $S(t, k, v)$ với $t \ge 1$ chứa một điểm $p$, và bỏ $p$ khỏi chúng. Kết quả là một $S(t - 1, k - 1, v - 1)$. Vậy ta cũng được một $S(3, 6, 22)$, với $\lambda_2 = 77$ khối.

::: proposition prop:asm-s5612 (Hệ Steiner S(5, 6, 12))
Giá của các từ trọng số 6 của mã tam phân $\mathcal{G}_{12}$ tạo thành một hệ Steiner $S(5, 6, 12)$ với 132 khối.
:::

::: proof
Mã tự đối ngẫu với $d = 6$ và các trọng số khác không $6, 9, 12$ (@prop:macw-golay-weights). Với $t = 5$, chỉ có trọng số 6 không vượt quá $12 - 5 = 7$. Vậy $s = 1 = d - t$. Trong @eq:asm-v0 với $q = 3$, vế trái là $w - \lfloor (w + 1)/2 \rfloor = \lfloor w/2 \rfloor$, và số này nhỏ hơn 6 khi $w \le 11$. Vậy $v_0 = 11$, và @prop:asm-qary cho một 5-thiết kế từ trọng số 6. Mỗi giá thuộc về hai từ, nên $b = 264/2 = 132$ và $\lambda = 132 \cdot 6 / \binom{12}{5} = 1$.
:::

::: lean prop:asm-s5612
:::

Trọng số 9 cho $440/2 = 220 = \binom{12}{9}$ khối, tức là mọi tập chín vị trí. Trọng số 12 lớn hơn $v_0$, và cả 24 từ của nó có cùng một giá. Nếu bỏ điểm cuối khỏi $S(5, 6, 12)$, ta được một $S(4, 5, 11)$ với 66 khối. Đó là giá của các từ trọng số 5 của $\mathcal{G}_{11}$, vì $\mathcal{G}_{12}$ không có từ trọng số 5, nên chữ được thêm vào của một từ như vậy khác 0.

::: example ex:asm-hamming-family (Hai họ vô hạn)
Cho $r \ge 2$ và $n = 2^r - 1$. Mọi từ khác không của mã đối ngẫu của $\operatorname{Ham}(r, 2)$ đều có trọng số $2^{r-1}$ (@thm:hgol-simplex-weights). Vậy $s \le 1 = d - t$ với $t = 2$, và các từ có mỗi trọng số khác không tạo thành một 2-thiết kế. Hai từ trọng số 3 có chung nhiều nhất một vị trí, nên trọng số 3 cho một $S(2, 3, 2^r - 1)$.

Mã mở rộng là $\operatorname{RM}(r - 2, r)$ với $d = 4$, và mã đối ngẫu $\operatorname{RM}(1, r)$ của nó có các trọng số khác không $2^{r-1}$ và $2^r$ (@prop:rmc-extended-hamming, @thm:rmc-dual). Với $t = 3$, ta được các 3-thiết kế theo cùng cách, và một $S(3, 4, 2^r)$ từ trọng số 4.
:::

::: check chk:asm-golay
1. Có bao nhiêu bộ tám chứa các vị trí 1 và 2 nhưng không chứa 3?
2. Vì sao @thm:asm-assmus-mattson không cho một 6-thiết kế từ $\mathcal{G}_{24}$?
3. Từ $11 \dots 1$ thuộc $\mathcal{G}_{23}$. Các từ trọng số 16 của mã này tạo thành 4-thiết kế nào? Hãy dùng phần bù.
:::
