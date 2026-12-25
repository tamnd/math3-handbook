---
title: "Phần lớn các đơn thức nằm ở giữa"
source: content/T8-diophantine-approximation/08-roth/03-drot-counting.md
source_hash: "9bc70d7e"
translator: agent
reviewed_by: ""
---

Với đa thức phụ trợ, mỗi hệ số Taylor có trọng số nhỏ mà ta buộc phải bằng không là một điều kiện tuyến tính. Vì vậy, ta cần biết có bao nhiêu điểm $I$ của hộp $B = \{I \in \mathbb{Z}^m : 0 \leq i_h \leq d_h \text{ với mọi } h\}$ có trọng số $i_1/d_1 + \dots + i_m/d_m$ nhỏ. Hộp có $N = (d_1 + 1)\cdots(d_m + 1)$ điểm. Trọng số đi từ $0$ đến $m$, và ánh xạ $I \mapsto (d_1 - i_1, \dots, d_m - i_m)$ biến trọng số $w$ thành $m - w$. Vậy trọng số trung bình là $\frac m2$.

## Bổ đề

::: lemma lem:drot-counting (Bổ đề đếm) {lean="none: Mathlib has Hoeffding's inequality for sums of independent variables, but not this count"}
Cho $d_1, \dots, d_m$ là các số nguyên dương, và cho $\varepsilon \geq 0$. Số điểm $I \in B$ với
$$ \frac{i_1}{d_1} + \dots + \frac{i_m}{d_m} \leq \frac m2 - \varepsilon m $$ {#eq:drot-small-weight}
không quá $e^{-2\varepsilon^2m}N$.
:::

::: proof
Cho $t \geq 0$, và viết $w(I)$ cho trọng số của $I$. Mỗi điểm thỏa mãn @eq:drot-small-weight có $t(\frac m2 - \varepsilon m - w(I)) \geq 0$, nên nó đóng góp ít nhất $1$ vào tổng
$$ S = \sum_{I\in B}e^{t(m/2 - \varepsilon m - w(I))} = e^{-t\varepsilon m}\prod_{h=1}^m\,\sum_{i=0}^{d_h}e^{t(1/2 - i/d_h)} , $$ {#eq:drot-moment}
và mỗi điểm khác đóng góp một số dương. Do đó số các điểm này không quá $S$. Tổng trên hộp tách thành một tích, vì $B$ là tích của các tập $\{0, \dots, d_h\}$ và hàm mũ của một tổng là một tích.

Cố định $h$ và đặt $d = d_h$. Các số $y_i = \frac12 - \frac id$ với $i = 0, \dots, d$ nằm trong $[-\frac12, \frac12]$, và $y_{d-i} = -y_i$. Vậy tổng các hàm mũ của chúng là
$$ \sum_{i=0}^de^{ty_i} = \sum_{i=0}^d\cosh(ty_i) \leq (d + 1)\cosh\frac t2 \leq (d + 1)\,e^{t^2/8} . $$
Bất đẳng thức thứ nhất đúng vì $\cosh$ là hàm chẵn và tăng trên $[0, \infty)$. Bất đẳng thức thứ hai so sánh hai chuỗi lũy thừa theo từng số hạng: $\cosh u = \sum_k u^{2k}/(2k)!$ và $e^{u^2/2} = \sum_k u^{2k}/(2^kk!)$, và $(2k)! \geq 2^kk!$.

Vậy $S \leq e^{-t\varepsilon m + mt^2/8}N$. Số mũ $-t\varepsilon m + mt^2/8$ nhỏ nhất tại $t = 4\varepsilon$, và ở đó nó bằng $-2\varepsilon^2m$.
:::

Chứng minh này là *phương pháp mômen mũ*. Cận cho một tọa độ là bổ đề Hoeffding cho một biến bị chặn và đối xứng quanh kỳ vọng của nó [@hoeffding1963]. Theo ngôn ngữ xác suất, ta chọn ngẫu nhiên một điểm $I$ của $B$, với cả $N$ điểm có cùng khả năng. Khi đó các tọa độ $i_1, \dots, i_m$ là độc lập, vì độ đo đều trên một tích các tập hữu hạn là tích của các độ đo đều trên các thừa số. Đây là phép tách thành tích trong @eq:drot-moment, và bổ đề là một trường hợp của bất đẳng thức Hoeffding.

Cận này không phụ thuộc vào các $d_h$. Chứng minh ở Mục 8.7 cần điều đó, vì nó cố định $m$ trước và các bậc sau cùng.

## Phép đếm với các bậc bằng mười

::: example ex:drot-count-ten (Mười theo mỗi tọa độ)
Cho mọi $d_h = 10$ và $\varepsilon = \frac1{10}$. Khi đó @eq:drot-small-weight nói rằng $i_1 + \dots + i_m \leq 4m$. Với $m = 2$, đó là $1 + 2 + \dots + 9 = 45$ điểm. Một chương trình đếm các trường hợp khác.

| $m$ | số điểm với $\sum i_h \leq 4m$ | $N = 11^m$ | tỉ lệ | $e^{-2\varepsilon^2m}$ |
| --- | --- | --- | --- | --- |
| $2$ | $45$ | $121$ | $0.3719$ | $0.9608$ |
| $4$ | $4341$ | $14641$ | $0.2965$ | $0.9231$ |
| $8$ | $43792749$ | $214358881$ | $0.2043$ | $0.8521$ |
:::

Cận này còn xa số đếm: với $m = 40$ và $\varepsilon = \frac1{10}$, tỉ lệ là $0.024$, còn cận là $0.449$. @fig:drot-counting cho thấy cả hai.

::: figure fig:drot-counting {fig=t8-drot-counting width=0.9}
Tỉ lệ các điểm của hộp $\{0, \dots, 10\}^m$ có $i_1 + \dots + i_m \leq 4m$, với $m = 1, \dots, 40$, trên thang lôgarit. Đường cong nét liền là cận $e^{-m/50}$ của @lem:drot-counting với $\varepsilon = \frac1{10}$, và đường cong nét đứt là cận $10/m$ từ bất đẳng thức Chebyshev.
:::

Biến $i_h/d_h$ có phương sai $\frac{d_h + 2}{12d_h}$, bằng $\frac1{10}$ khi $d_h = 10$, và bất đẳng thức Chebyshev cho tỉ lệ một cận trên $\frac{m/10}{(m/10)^2} = \frac{10}m$. Cận này tốt hơn cận Hoeffding với $13 \leq m \leq 127$, nhưng nó chỉ giảm như $\frac1m$ (@exr:drot-chebyshev).

## Vì sao một biến và hai biến là không đủ

Mỗi điểm có trọng số nhỏ cho một điều kiện với các hệ số trong $\mathbb{Q}(\alpha)$, tức là $n$ điều kiện với các hệ số hữu tỉ. Để có không quá $\frac N2$ điều kiện trên $N$ ẩn, ta cần một tỉ lệ không quá $\frac1{2n}$. Với $m = 1$, tỉ lệ vào khoảng $\frac12 - \varepsilon$, và với $m = 2$, nó vào khoảng $\frac{(1 - 2\varepsilon)^2}2$. Với $n \geq 2$ và $\varepsilon$ nhỏ, cả hai đều lớn hơn $\frac1{2n}$. Với hai biến, ta phải từ bỏ chỉ số $(\frac12 - \varepsilon)m$ và lấy một chỉ số nhỏ hơn, và điều này cho số mũ $\sqrt{2n}$ của Dyson (@eq:dsie-dyson-count). Với nhiều biến, tỉ lệ tiến đến $0$ với mỗi $\varepsilon > 0$ cố định.

::: check chk:drot-counting
1. Đếm các điểm của $\{0, \dots, 4\}^2$ có $i_1 + i_2 \leq 3$, và so sánh với cận của @lem:drot-counting với $d_h = 4$, $m = 2$ và $\varepsilon$ thích hợp.
2. Những $m$ nào cho $e^{-2\varepsilon^2m} \leq \frac16$ với $\varepsilon = \frac1{10}$?
3. Chứng minh dùng $y_{d-i} = -y_i$ ở đâu?
:::
