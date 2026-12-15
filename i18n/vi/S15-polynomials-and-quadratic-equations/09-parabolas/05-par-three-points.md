---
title: "Một parabol đi qua ba điểm"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/05-par-three-points.md
source_hash: "8de5e23b"
translator: agent
reviewed_by: ""
---

Hai điểm xác định một đường thẳng. Bao nhiêu điểm thì xác định một parabol? Một parabol $y = ax^2 + bx + c$ có ba số $a$, $b$, $c$, nên ta chờ đợi ba điểm. Trong mục này, ta chứng minh rằng ba điểm xác định nó, và ta tìm phương trình của vòi phun nước.

## Ba phương trình

::: example ex:par-three-points
Tìm parabol $y = ax^2 + bx + c$ đi qua $(0, 3)$, $(1, 0)$ và $(2, -1)$ (@fig:par-three-points).

Thay mỗi điểm vào phương trình:
$$ c = 3, \qquad a + b + c = 0, \qquad 4a + 2b + c = -1. $$
Với $c = 3$, hai phương trình kia là $a + b = -3$ và $4a + 2b = -4$, tức là $2a + b = -2$. Trừ: $a = 1$. Khi đó $b = -4$. Vậy parabol là $y = x^2 - 4x + 3$. Thử lại: tại $x = 2$, giá trị là $4 - 8 + 3 = -1$.
:::

::: figure fig:par-three-points {fig=s15-par-three-points width=1}
(a) Ba điểm $(0, 3)$, $(1, 0)$, $(2, -1)$ và parabol $y = x^2 - 4x + 3$ đi qua chúng. (b) Cùng parabol đó được viết thành đường thẳng đi qua hai điểm đầu cộng với một phần hiệu chỉnh $a(x - 0)(x - 1)$, bằng 0 tại cả hai điểm này.
:::

Điểm $(0, 3)$ cho ngay $c$. Khi một trong các điểm nằm trên trục $y$, hãy bắt đầu với điểm đó.

## Đúng một parabol

Có phải mọi bộ ba điểm đều có một parabol đi qua không? Không phải mọi bộ. Hai điểm có cùng $x$ nằm trên một đường thẳng đứng, và đồ thị của một hàm số chỉ có một điểm ở trên mỗi $x$. Ba điểm nằm trên một đường thẳng thì có đường thẳng đó đi qua chúng, và không có parabol nào. Mệnh đề tiếp theo nói rằng đây là những trở ngại duy nhất.

::: proposition prop:par-three-points (Ba điểm)
Cho $(x_1, y_1)$, $(x_2, y_2)$, $(x_3, y_3)$ là ba điểm có các hoành độ khác nhau.

1. Có đúng một hàm số $f(x) = ax^2 + bx + c$, trong đó $a$ có thể bằng 0, có đồ thị đi qua ba điểm đó.
2. Với hàm số này, $a \ne 0$ khi và chỉ khi ba điểm không nằm trên một đường thẳng.
:::

::: proof
*Sự tồn tại.* Cho $m = \frac{y_2 - y_1}{x_2 - x_1}$ là hệ số góc của đường thẳng đi qua hai điểm đầu. Với một số $A$, đặt
$$ f(x) = y_1 + m(x - x_1) + A(x - x_1)(x - x_2). $$
Khi đó $f(x_1) = y_1$, và $f(x_2) = y_1 + m(x_2 - x_1) = y_2$, với mọi $A$. Ta muốn $f(x_3) = y_3$, tức là
$$ A(x_3 - x_1)(x_3 - x_2) = y_3 - y_1 - m(x_3 - x_1). $$
Thừa số $(x_3 - x_1)(x_3 - x_2)$ khác 0, nên có đúng một số $A$ như vậy. Khi ta khai triển $f$, hệ số của $x^2$ là $A$.

*Tính duy nhất.* Giả sử rằng $f$ và $g$ đều có dạng $ax^2 + bx + c$ và cả hai đồ thị đều đi qua ba điểm. Đặt $d(x) = f(x) - g(x) = px^2 + qx + r$. Khi đó $d$ có ba nghiệm khác nhau $x_1$, $x_2$, $x_3$. Nếu $p \ne 0$, điều này không thể xảy ra theo @prop:zp-at-most-two. Vậy $p = 0$. Nếu $q \ne 0$, phương trình bậc nhất $qx + r = 0$ chỉ có một nghiệm, $-\frac{r}{q}$. Vậy $q = 0$. Khi đó $d(x) = r$, và $d(x_1) = 0$ cho $r = 0$. Vậy $d$ là đa thức không, và $f = g$.

*Phần 2.* Trong chứng minh sự tồn tại, $a = A$. Ngoài ra $A = 0$ khi và chỉ khi $y_3 = y_1 + m(x_3 - x_1)$, tức là khi điểm thứ ba nằm trên đường thẳng đi qua hai điểm đầu.
:::

Công thức trong chứng minh là một cách làm. Nó bắt đầu với đường thẳng đi qua hai điểm, rồi cộng thêm một phần hiệu chỉnh không làm dịch chuyển hai điểm này. Hình (b) của @fig:par-three-points cho thấy điều này với @ex:par-three-points: đường thẳng là $y = 3 - 3x$, và phần hiệu chỉnh là $x(x - 1)$. Tổng là $3 - 3x + x^2 - x = x^2 - 4x + 3$.

::: pitfall pit:par-two-points
Hai điểm không xác định một parabol. Các parabol $y = x^2$ và $y = 2x^2 - x$ đều đi qua $(0, 0)$ và $(1, 1)$. Bạn cần một điểm thứ ba, hoặc một sự kiện khác như đỉnh.
:::

## Vòi phun nước

Bây giờ ta quay lại giọt nước ở đầu chương. Ta dùng ba điểm của bảng: $(0, 0.5)$, $(0.4, 1.3)$ và $(0.8, 0.5)$.

::: example ex:par-fountain
Các độ cao tại $t = 0$ và $t = 0.8$ bằng nhau. Theo @prop:par-equal-values, trục là $t = 0.4$, nên đỉnh là $(0.4, 1.3)$. Theo @prop:par-vertex-form,
$$ h = a(t - 0.4)^2 + 1.3. $$
Tại $t = 0$: $0.16a + 1.3 = 0.5$, nên $a = -5$. Do đó $h = -5(t - 0.4)^2 + 1.3$. Khai triển: $h = -5t^2 + 4t - 0.8 + 1.3 = 0.5 + 4t - 5t^2$. Đây là đường cong ở phần mở đầu của chương, và nó đi qua cả chín điểm của bảng.

Giọt nước chạm mặt bể khi $h = 0$:
$$ 5(t - 0.4)^2 = 1.3, \qquad (t - 0.4)^2 = 0.26, \qquad t = 0.4 \pm \sqrt{0.26}. $$
Thời gian phải dương, nên $t = 0.4 + \sqrt{0.26} = \frac{4 + \sqrt{26}}{10} \approx 0.91$ s.
:::

Số $-5$ không phải là ngẫu nhiên. Nó là một nửa của gia tốc $9.8\ \text{m}/\text{s}^2$ của một vật rơi, đã làm tròn. Một vật chuyển động lên hoặc xuống, không chịu lực nào ngoài trọng lượng của nó, có độ cao dạng $h = h_0 + vt - 4.9t^2$. Galileo đã tìm ra parabol là quỹ đạo của một vật bị ném [@galilei1914]. Phần ghi chú cho biết thêm.

::: pitfall pit:par-negative-time
Phương trình $h = 0$ cũng có nghiệm $t = 0.4 - \sqrt{0.26} \approx -0.11$. Nghiệm này không phải là một thời điểm của chuyển động: giọt nước rời đầu vòi tại $t = 0$. Một mô hình chỉ đúng với những thời điểm mà nó mô tả chuyển động.
:::

::: check chk:par-three-points
1. Tìm parabol $y = ax^2 + bx + c$ đi qua $(0, 1)$, $(1, 2)$ và $(-1, 6)$.
2. Có parabol nào đi qua $(0, 1)$, $(1, 3)$ và $(2, 5)$ không? Vì sao?
3. Một parabol có đỉnh tại $(2, 5)$ và đi qua $(0, 1)$. Tìm phương trình của nó.
4. Một quả bóng được ném lên. Độ cao của nó là $h = 1.5 + 10t - 5t^2$ mét. Tìm độ cao lớn nhất và thời điểm quả bóng chạm đất.
:::
