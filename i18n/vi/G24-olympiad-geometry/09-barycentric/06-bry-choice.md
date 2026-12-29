---
title: "Khi nào nên dùng tọa độ trọng tâm"
source: content/G24-olympiad-geometry/09-barycentric/06-bry-choice.md
source_hash: "c71f242d"
translator: agent
reviewed_by: ""
---

Tọa độ biến một bài toán thành đại số, nhưng các phép tính đại số có thể dài ra rất nhanh. Trước khi bắt đầu, ta hỏi có bao nhiêu điểm có tọa độ ngắn gọn. Trong hai bài toán dưới đây, bài thứ nhất rất hợp với tọa độ, còn ở bài thứ hai, tọa độ có cả ưu điểm lẫn nhược điểm.

## Một điểm trên đường tròn ngoại tiếp

::: example ex:bry-imo2014 (IMO 2014, Bài 4)
Các điểm $P$ và $Q$ nằm trên cạnh $BC$ của một tam giác nhọn $ABC$, với $\angle PAB = \angle BCA$ và $\angle CAQ = \angle ABC$. Các điểm $M$ và $N$ lần lượt nằm trên các đường thẳng $AP$ và $AQ$, sao cho $P$ là trung điểm của $AM$ và $Q$ là trung điểm của $AN$. Chứng minh rằng hai đường thẳng $BM$ và $CN$ cắt nhau tại một điểm nằm trên đường tròn ngoại tiếp của tam giác $ABC$. ([@imo2014])
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:bry-imo2014, mọi điểm đều được xác định từ $A$, $B$, $C$ bằng các tỉ số trên các đường thẳng. $P$ và $Q$ nằm trên $BC$, còn $M$ và $N$ là các ảnh đối xứng của $A$ qua hai điểm này. Vậy mỗi điểm có một bộ ba ngắn gọn, và ta chỉ cần kiểm tra một phương trình, đó là phương trình trong @cor:bry-circles-named (a).

::: figure fig:bry-imo2014 {fig=g24-bry-imo2014 width=0.55}
Các điểm $P$ và $Q$ trên $BC$, và các ảnh đối xứng $M$ và $N$ của $A$ qua hai điểm này. Hai đường thẳng $BM$ và $CN$ cắt nhau tại $S$, nằm trên đường tròn ngoại tiếp và trên đường đối trung kẻ từ $A$.
:::

::: proof
Hai tam giác $BAP$ và $BCA$ có chung góc tại $B$ và có $\angle BAP = \angle BCA$, nên chúng đồng dạng (@thm:smr-aa). Vậy $\lvert BP \rvert / \lvert BA \rvert = \lvert BA \rvert / \lvert BC \rvert$, và $\lvert BP \rvert = c^2/a$. Tương tự, $\lvert CQ \rvert = b^2/a$. Vì $P$ và $Q$ nằm trên cạnh $BC$, ta có
$$ P = (0 : a^2 - c^2 : c^2) , \qquad Q = (0 : b^2 : a^2 - b^2) . $$
Khi đó từ $M = 2P - A$ và $N = 2Q - A$, viết với các bộ ba chuẩn hóa, ta được
$$ M = \bigl( -a^2 : 2(a^2 - c^2) : 2c^2 \bigr) , \qquad N = \bigl( -a^2 : 2b^2 : 2(a^2 - b^2) \bigr) . $$
Theo @prop:bry-line (c), đường thẳng $BM$ có phương trình $2c^2 x + a^2 z = 0$, và đường thẳng $CN$ có phương trình $2b^2 x + a^2 y = 0$. Theo @prop:bry-parallel (a), chúng cắt nhau tại
$$ S = (-a^2 : 2b^2 : 2c^2) , $$
vì tổng $2b^2 + 2c^2 - a^2$ dương: từ $a < b + c$ suy ra $a^2 < (b + c)^2 \le 2(b^2 + c^2)$. Cuối cùng, $a^2 \cdot 4b^2 c^2 + b^2 \cdot 2c^2 \cdot (-a^2) + c^2 \cdot (-a^2) \cdot 2b^2 = 0$, nên $S$ nằm trên đường tròn ngoại tiếp.
:::

Chứng minh này chỉ dùng $c \le a$ và $b \le a$, để $P$ và $Q$ nằm trên cạnh $BC$. Vì vậy chứng minh cũng đúng khi $\angle A \ge 90^\circ$; với $\angle A = 90^\circ$ ta có $P = Q$. Ta còn biết nhiều hơn điều phải chứng minh: $S$ nằm trên đường thẳng đi qua $A$ và $(0 : b^2 : c^2)$, tức là đường đối trung kẻ từ $A$.

Hãy so sánh với lời giải của @exr:cyq-imo2014 trong Chương 2. Ở đó, ta tìm được các góc tại $B$ và $C$ nhờ hai cặp tam giác đồng dạng, và ta dùng góc định hướng để xét vị trí của $S$. Chứng minh đó giải thích vì sao $\angle BSC = 180^\circ - \angle A$. Lời giải bằng tọa độ chỉ cần đến hình vẽ một lần, khi xét hai tam giác đồng dạng.

## Hai đường tròn đi qua các đỉnh

::: example ex:bry-imo2013 (IMO 2013, Bài 4)
Cho $ABC$ là một tam giác nhọn có trực tâm $H$, và cho $W$ là một điểm của cạnh $BC$, nằm giữa $B$ và $C$ và khác hai điểm này. Gọi $M$ và $N$ lần lượt là chân các đường cao kẻ từ $B$ và $C$. Gọi $\omega_1$ là đường tròn ngoại tiếp của tam giác $BWN$, và gọi $X$ là điểm của $\omega_1$ sao cho $WX$ là một đường kính. Tương tự, gọi $\omega_2$ là đường tròn ngoại tiếp của tam giác $CWM$, và gọi $Y$ là điểm của $\omega_2$ sao cho $WY$ là một đường kính của $\omega_2$. Chứng minh rằng $X$, $Y$, $H$ thẳng hàng. ([@imo2013])
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:bry-imo2013, mỗi đường tròn đi qua một đỉnh và hai điểm đã biết tọa độ, nằm trên các đường thẳng chứa cạnh. Vậy khi dùng @thm:bry-circle, ta chỉ còn phải tính một phương tích. Đường kính $WX$ tạo ra một góc vuông tại $B$, nên $X$ nằm trên đường thẳng đi qua $B$ và vuông góc với $BC$.

::: figure fig:bry-imo2013 {fig=g24-bry-imo2013 width=0.6}
Đường tròn $\omega_1$ đi qua $B$, $W$, $N$ và đường tròn $\omega_2$ đi qua $C$, $W$, $M$, các đường kính $WX$ và $WY$, và đường thẳng $XY$ đi qua trực tâm $H$.
:::

::: proof
Đặt $W = (0, 1 - t, t)$ với $0 < t < 1$, và $\sigma = S_A S_B + S_B S_C + S_C S_A$. Theo @ex:bry-feet-circle, $N = (S_B : S_A : 0)$ và $M = (S_C : 0 : S_A)$. Đối với $\omega_1$, phương tích của $B$ bằng $0$. Phương tích của $A$ là $S_A$, vì $\omega_1$ và đường tròn đường kính $BC$ cùng cắt đường thẳng $AB$ tại $B$ và $N$ (@prop:rax-power). Gọi $w$ là phương tích của $C$. Thay $W$ vào phương trình của $\omega_1$, ta được $w t = a^2 (1 - t) t$, nên $w = (1 - t) a^2$. Vậy $\omega_1$ ứng với bộ ba phương tích $(S_A, 0, (1 - t) a^2)$, và tương tự, $\omega_2$ ứng với $(S_A, t a^2, 0)$.

Vì $W$ khác $B$, ta có $\angle WBX = 90^\circ$ hoặc $X = B$ (@cor:cir-semicircle (a)). Nếu $X = B$ thì $\angle WNB = 90^\circ$, nên $W$ nằm trên đường cao $CN$ và $W = C$, trái giả thiết. Vậy $X \ne B$, và $X$ nằm trên đường thẳng đi qua $B$ và song song với đường cao kẻ từ $A$. Theo @sec:bry-distance, đường cao này có vectơ chỉ phương $(a^2, -S_C, -S_B)$, nên
$$ X = (a^2 k ,\; 1 - S_C k ,\; -S_B k) $$
với một số $k \ne 0$. Thay $X$ vào phương trình của $\omega_1$ và dùng @eq:bry-conway, ta được $a^2 k (\sigma k - (1 - t) S_B) = 0$. Vậy $\sigma k = (1 - t) S_B$. Lấy $H$ từ @prop:bry-centres và tính, ta được
$$ \sigma (X - H) = S_B\, \mathbf{v} , \qquad \mathbf{v} = \bigl( (1 - t) S_B - t S_C ,\; S_A + t S_C ,\; -S_A - (1 - t) S_B \bigr) . $$
Khi ta đổi chỗ $B$ và $C$, đồng thời đổi chỗ $t$ và $1 - t$, vectơ $\mathbf{v}$ trở thành $-\mathbf{v}$, nên $\sigma (Y - H) = -S_C\, \mathbf{v}$. Vậy $S_C (X - H) + S_B (Y - H) = \mathbf{0}$, và
$$ H = \frac{S_C X + S_B Y}{S_B + S_C} . $$
Vì $S_B$ và $S_C$ dương, $H$ nằm trên đoạn thẳng $XY$, với $\lvert XH \rvert : \lvert HY \rvert = S_B : S_C$.
:::

Nhờ tọa độ, ta còn tìm được tỉ số $S_B : S_C$, và tỉ số này không phụ thuộc vào $W$. Một chứng minh bằng hình học thuần túy (S16 gọi là chứng minh tổng hợp) dùng điểm chung thứ hai $Z$ của hai đường tròn. Theo @cor:bry-radical-axis, $Z$ nằm trên đường thẳng $(1 - t) z = t y$, tức là trên $AW$. Chứng minh đó phải chỉ ra rằng $Z \ne W$, tức là hai đường tròn không tiếp xúc với nhau tại $W$. Nếu $W$ không phải là chân $L$ của đường cao kẻ từ $A$ thì $ZX$, $ZY$ và $ZH$ đều vuông góc với $AW$. Nếu $W = L$ thì $Z = H$, và trường hợp này phải được xét riêng. Lời giải bằng tọa độ có một trường hợp đặc biệt, $X = B$.

## Những dấu hiệu để lựa chọn

Tọa độ trọng tâm là một lựa chọn tốt khi:

- phần lớn các điểm là các đỉnh, các tâm của tam giác, hoặc các điểm trên các đường thẳng chứa cạnh với tỉ số đã biết;
- các đường tròn đi qua các đỉnh, nên hai hoặc ba phương tích bằng $0$ hoặc đã biết;
- điều phải chứng minh nói rằng các điểm thẳng hàng, ba đường thẳng đồng quy, hoặc một điểm nằm trên một đường tròn.

Tọa độ trọng tâm là một lựa chọn không tốt khi các điểm được xác định bằng những góc không phải là góc của tam giác. Việc có nhiều đường tròn không đi qua đỉnh nào cũng là một dấu hiệu xấu, vì khi đó không có phương tích nào bằng $0$. Khi thử lại trên tam giác $13$, $14$, $15$ với các phân số chính xác, ta nhanh chóng phát hiện được chỗ sai, nếu có.

::: check chk:bry-choice
1. Trong @ex:bry-imo2014, tìm bộ ba chuẩn hóa của $S$ khi $a = 14$, $b = 15$, $c = 13$.
2. Trong @ex:bry-imo2014, đường thẳng $BM$ cắt đường thẳng $AC$ tại điểm nào? Khi nào hai đường thẳng này song song?
:::
