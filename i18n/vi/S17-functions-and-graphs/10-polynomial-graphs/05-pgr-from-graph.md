---
title: "Từ đồ thị đến công thức"
source: content/S17-functions-and-graphs/10-polynomial-graphs/05-pgr-from-graph.md
source_hash: "99735b2f"
translator: agent
reviewed_by: ""
---

Đến giờ ta đã đi từ một công thức đến một đồ thị. Bây giờ ta đi theo chiều ngược lại. Khi tổng các bội của các nghiệm thực bằng bậc của đa thức, các nghiệm và bội của chúng xác định đa thức chỉ sai khác một số. Thêm một điểm nữa xác định số đó. Ở cuối mục ta quay lại với cái hộp ở đầu chương.

## Các nghiệm xác định đa thức chỉ sai khác một nhân tử

::: proposition prop:pgr-from-roots (Một đa thức từ các nghiệm của nó)
Cho $p$ có bậc $n$ và hệ số cao nhất $c$. Giả sử các nghiệm thực khác nhau $r_1, \dots, r_m$ của $p$ có các bội $k_1, \dots, k_m$ với $k_1 + \dots + k_m = n$. Khi đó
$$ p(x) = c\,(x - r_1)^{k_1} \cdots (x - r_m)^{k_m}. $$
:::

::: proof
Theo @thm:pgr-count, $p(x) = (x - r_1)^{k_1} \cdots (x - r_m)^{k_m} \, s(x)$. Tích các lũy thừa có bậc $n$, bằng bậc của $p$. Vậy $s$ có bậc 0: nó là một hằng số khác 0. Theo @prop:pgr-leading-product, hệ số cao nhất của $p$ là hằng số này, nên $s = c$.
:::

Khi đọc một đồ thị, ta thấy các nghiệm và thấy đồ thị cắt hay tiếp xúc với trục. Nếu biết bậc và tổng các bội bằng bậc đó, thì đa thức bằng $c$ nhân với một tích đã biết. Thêm một điểm của đồ thị cho ta $c$.

::: example ex:pgr-read-cubic (Một đa thức bậc ba từ đồ thị của nó)
Một đa thức bậc ba cắt trục $x$ tại $-2$, 1 và 3, và đồ thị của nó đi qua $(0, 6)$. Hãy tìm đa thức đó.

Ba nghiệm đơn dùng hết bậc 3. Vậy $p(x) = c(x + 2)(x - 1)(x - 3)$. Khi đó $p(0) = c \cdot 2 \cdot (-1) \cdot (-3) = 6c$. Từ $6c = 6$ ta được $c = 1$, và $p(x) = (x + 2)(x - 1)(x - 3) = x^3 - 2x^2 - 5x + 6$.
:::

::: example ex:pgr-read-quartic (Một đa thức bậc bốn có một điểm tiếp xúc)
Đồ thị của một đa thức bậc 4 tiếp xúc với trục $x$ tại $-1$, cắt trục tại 2 và tại 4, và đi qua $(0, 4)$. Hãy tìm đa thức đó.

Tiếp xúc có nghĩa là bội chẵn, ít nhất là 2. Các điểm cắt cần bội lẻ, mỗi bội ít nhất là 1. Vì $2 + 1 + 1 = 4$ là bậc, đây chính là các bội. Vậy $p(x) = c(x + 1)^2 (x - 2)(x - 4)$, và $p(0) = c \cdot 1 \cdot (-2) \cdot (-4) = 8c = 4$. Vậy $c = \frac12$ và
$$ p(x) = \tfrac12 (x + 1)^2 (x - 2)(x - 4). $$
@fig:pgr-read cho thấy cả hai đồ thị.
:::

::: figure fig:pgr-read {fig=s17-pgr-read width=1}
(a) Đồ thị bậc ba $y = (x + 2)(x - 1)(x - 3)$ đi qua $(0, 6)$. (b) Đồ thị bậc bốn $y = \frac12 (x + 1)^2 (x - 2)(x - 4)$ đi qua $(0, 4)$, tiếp xúc với trục tại $-1$.
:::

::: pitfall pit:pgr-degree-unknown (Đồ thị không cho thấy bậc)
Nếu không biết bậc, các nghiệm không xác định được đa thức. Các đồ thị của $(x + 2)(x - 1)(x - 3)$ và $(x + 2)(x - 1)(x - 3)(x^2 + 1)$ có cùng các nghiệm, cùng các dấu và cùng hai đầu, vì $x^2 + 1 > 0$. Một nhân tử không có nghiệm thực không để lại dấu vết nào trên trục $x$. Một hình vẽ chỉ cho thấy một khung nhìn của đồ thị không thể phân biệt chắc chắn hai đa thức này. Theo @thm:rft-interpolation, $n + 1$ điểm xác định một đa thức có bậc không quá $n$, nhưng chỉ khi ta biết cận $n$.
:::

## Lại bài toán cái hộp

Ta quay lại với tấm bìa 30 cm nhân 20 cm. Thể tích là
$$ V(x) = x(30 - 2x)(20 - 2x) = 4x(15 - x)(10 - x), \qquad 0 < x < 10. $$
Xem như một đa thức trên toàn bộ $\mathbb{R}$, $V$ có các nghiệm đơn 0, 10 và 15, và hạng tử cao nhất $4x^3$. Trên $(0, 10)$ các nhân tử $x$, $15 - x$ và $10 - x$ đều dương, nên $V(x) > 0$, đúng như một thể tích phải thế. Các giá trị của $V$ ngoài $(0, 10)$ không có ý nghĩa đối với cái hộp, nhưng chúng giúp ta vẽ đồ thị: đồ thị cắt trục tại 0, 10 và 15.

::: example ex:pgr-box (Một cái hộp một lít)
Với những vết cắt $x$ nào thì hộp chứa được 1000 cm³, tức là một lít?

Ta giải $4x(15 - x)(10 - x) = 1000$, tức là $x(15 - x)(10 - x) = 250$. Nhân ra: $x^3 - 25x^2 + 150x - 250 = 0$. Các nghiệm hữu tỉ khả dĩ là ước của 250. Thử $x = 5$: $125 - 625 + 750 - 250 = 0$. Sơ đồ Horner cho
$$ x^3 - 25x^2 + 150x - 250 = (x - 5)(x^2 - 20x + 50). $$
Tam thức bậc hai có các nghiệm $10 \pm \sqrt{50} = 10 \pm 5\sqrt2$. Chỉ có $10 - 5\sqrt2 \approx 2.93$ nằm trong $(0, 10)$. Vậy có hai vết cắt: $x = 5$ cm, với hộp $20 \times 10 \times 5$, và $x = 10 - 5\sqrt2 \approx 2.93$ cm. @fig:pgr-box cho thấy đồ thị của $V$ và đường thẳng $V = 1000$.
:::

::: figure fig:pgr-box {fig=s17-pgr-box width=0.7}
Đồ thị của $V(x) = 4x(15 - x)(10 - x)$ với $0 \le x \le 10$ và đường chấm chấm $V = 1000$. Chúng gặp nhau tại $x = 10 - 5\sqrt2 \approx 2.93$ và tại $x = 5$. Giữa hai vết cắt này hộp chứa được hơn một lít.
:::

Bảng xét dấu của $V(x) - 1000 = 4(x - 5)(x^2 - 20x + 50)$ cho ta biết thêm. Các nghiệm là $10 - 5\sqrt2$, 5 và $10 + 5\sqrt2$, đều là nghiệm đơn, và hệ số cao nhất dương. Từ phải sang, các dấu là $+$, $-$, $+$, $-$. Vậy trên $(0, 10)$ hộp chứa được hơn một lít khi và chỉ khi $10 - 5\sqrt2 < x < 5$. Thể tích lớn nhất nằm đâu đó trong khoảng này. Đồ thị cho thấy một đỉnh gần $x = 3.9$ với $V \approx 1056$. N1 tìm vị trí chính xác của nó bằng đạo hàm.

::: check chk:pgr-from-graph
1. Một đa thức bậc ba tiếp xúc với trục $x$ tại 3, cắt trục tại $-1$, và đi qua $(0, -9)$. Hãy tìm nó.
2. Đồ thị của một đa thức bậc 4 đối xứng qua trục $y$, tiếp xúc với trục $x$ tại 2, và đi qua $(0, 8)$. Hãy tìm đa thức đó.
3. Từ một tấm bìa 16 cm nhân 10 cm ta cắt ở các góc những hình vuông cạnh $x$ cm. Với $x$ nào thì thể tích là 144 cm³?
:::
