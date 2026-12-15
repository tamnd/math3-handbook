---
title: "Thứ tự của các cỗ máy"
source: content/S17-functions-and-graphs/05-composite-functions/02-fcomp-order.md
source_hash: "5e03cafc"
translator: agent
reviewed_by: ""
---

Hãy đi tất, rồi đi giày. Thứ tự ngược lại cho một kết quả khác. Các cỗ máy nối tiếp nhau cũng như vậy: nói chung, $g \circ f$ và $f \circ g$ là những hàm số khác nhau. Trong mục này ta xem thứ tự quan trọng đến mức nào, và ở đâu nó không quan trọng.

## Thứ tự là quan trọng

Trong @ex:fcomp-formulas, các hàm số $f(x) = x + 3$ và $g(x) = x^2$ cho $(g \circ f)(x) = (x + 3)^2$ và $(f \circ g)(x) = x^2 + 3$. Đây là những hàm số khác nhau. @fig:fcomp-order cho thấy đồ thị của chúng. Đồ thị thứ nhất là parabol $y = x^2$ dịch sang trái 3 đơn vị. Đồ thị thứ hai là cùng parabol đó dịch lên trên 3 đơn vị.

::: figure fig:fcomp-order {fig=s17-fcomp-order width=0.7}
Đồ thị của $y = (x + 3)^2$ (nét liền) và $y = x^2 + 3$ (nét đứt). Chúng cắt nhau tại một điểm, $(-1, 4)$.
:::

Hai hàm số này bằng nhau tại một đầu vào. Phương trình $(x + 3)^2 = x^2 + 3$ cho $x^2 + 6x + 9 = x^2 + 3$, nên $6x = -6$ và $x = -1$. Cả hai giá trị tại đó đều là 4. Hai hàm số chỉ bằng nhau khi chúng có cùng tập xác định và cùng giá trị tại mọi đầu vào. Một giá trị chung là không đủ.

Đôi khi thứ tự không quan trọng. Hai cỗ máy cộng thêm các số thì giao hoán với nhau: cộng 2 rồi cộng 5 cho cùng kết quả như cộng 5 rồi cộng 2. Với các hàm số bậc nhất, ta có thể tìm chính xác khi nào thứ tự không quan trọng.

::: proposition prop:fcomp-linear-commute (Khi nào các hàm số bậc nhất giao hoán)
Cho $f(x) = ax + b$ và $g(x) = cx + d$. Khi đó $f \circ g = g \circ f$ khi và chỉ khi $b(c - 1) = d(a - 1)$.
:::

::: proof
Với mọi $x$,
$$ (f \circ g)(x) = a(cx + d) + b = acx + ad + b, \qquad (g \circ f)(x) = c(ax + b) + d = acx + bc + d. $$
Cả hai hàm số có tập xác định $\mathbb{R}$, và các hệ số của $x$ bằng nhau. Vậy hai hàm số bằng nhau khi và chỉ khi $ad + b = bc + d$. Phương trình này giống với $b - bc = d - ad$, tức là $b(1 - c) = d(1 - a)$. Nhân cả hai vế với $-1$ ta được $b(c - 1) = d(a - 1)$.
:::

Từ đây có ba trường hợp. Hai cỗ máy $x + b$ và $x + d$ giao hoán với nhau, vì $a = c = 1$ làm cho cả hai vế bằng 0. Hai cỗ máy $ax$ và $cx$ giao hoán với nhau, vì $b = d = 0$. Các cỗ máy $x + 1$ và $2x$ không giao hoán: ở đây $a = 1$, $b = 1$, $c = 2$ và $d = 0$, nên vế trái là 1 và vế phải là 0. Thật vậy, $2x + 1 \ne 2(x + 1)$.

::: example ex:fcomp-commute (Tìm một bạn đồng hành)
Tìm mọi số $d$ sao cho $f(x) = 3x - 4$ và $g(x) = 5x + d$ giao hoán với nhau.

Theo @prop:fcomp-linear-commute với $a = 3$, $b = -4$ và $c = 5$, điều kiện là $-4 \cdot 4 = d \cdot 2$, nên $d = -8$. Kiểm tra: $f(g(x)) = 3(5x - 8) - 4 = 15x - 28$ và $g(f(x)) = 5(3x - 4) - 8 = 15x - 28$.
:::

## Ba cỗ máy nối tiếp nhau

Với ba hàm số $f$, $g$ và $h$, ta có thể lấy hàm hợp theo hai cách. Ta có thể tạo $g \circ f$ trước rồi đặt $h$ sau nó. Hoặc ta có thể tạo $h \circ g$ trước rồi đặt nó sau $f$. Cả hai cách cho cùng một hàm số.

::: theorem thm:fcomp-assoc (Tính chất kết hợp)
Cho $f$, $g$ và $h$ là các hàm số. Khi đó $h \circ (g \circ f) = (h \circ g) \circ f$.
:::

::: proof
Ta chứng minh rằng hai hàm số có cùng tập xác định và cùng các giá trị.

Một số $x$ thuộc tập xác định của $h \circ (g \circ f)$ khi và chỉ khi $x$ thuộc tập xác định của $g \circ f$ và $(g \circ f)(x)$ thuộc tập xác định của $h$. Theo @def:fcomp-composition, điều này có nghĩa là ba điều: $x$ thuộc tập xác định của $f$, $f(x)$ thuộc tập xác định của $g$, và $g(f(x))$ thuộc tập xác định của $h$.

Một số $x$ thuộc tập xác định của $(h \circ g) \circ f$ khi và chỉ khi $x$ thuộc tập xác định của $f$ và $f(x)$ thuộc tập xác định của $h \circ g$. Điều kiện thứ hai có nghĩa là $f(x)$ thuộc tập xác định của $g$ và $g(f(x))$ thuộc tập xác định của $h$. Đây cũng là ba điều đó, nên hai tập xác định bằng nhau.

Với mỗi $x$ thuộc tập xác định này,
$$ \big(h \circ (g \circ f)\big)(x) = h\Big(g\big(f(x)\big)\Big) = \big((h \circ g) \circ f\big)(x). $$
Vậy hai hàm số bằng nhau.
:::

Nhờ @thm:fcomp-assoc, ta viết $h \circ g \circ f$ mà không cần dấu ngoặc. Nó có nghĩa là: trước hết $f$, rồi $g$, rồi $h$. Tương tự, một dãy bốn cỗ máy hay nhiều hơn cũng không cần dấu ngoặc.

Hàm số $\mathrm{id}(x) = x$ với tập xác định $\mathbb{R}$ là hàm số đồng nhất. Nó trả lại mỗi đầu vào mà không thay đổi gì. Với mọi hàm số $f$, $f \circ \mathrm{id} = f$ và $\mathrm{id} \circ f = f$. Hàm số đồng nhất có vai trò đối với phép lấy hàm hợp giống như số 1 đối với phép nhân. Nó sẽ quan trọng trong Chương 6.

## Hàm hợp và tính đối xứng

Trong @exr:eo-compose của Chương 3, bạn chứng minh rằng $f \circ g$ là hàm số chẵn khi hàm số bên trong $g$ chẵn, dù hàm số bên ngoài $f$ là gì. Lý do rất ngắn: $(f \circ g)(-x) = f(g(-x)) = f(g(x))$. Bạn cũng chứng minh rằng hàm hợp của hai hàm số lẻ là hàm số lẻ. Chẳng hạn, $\sqrt{x^2 + 1}$ là hàm số chẵn, vì hàm số bên trong của nó $x^2 + 1$ là hàm số chẵn. Hàm số $(x^3 - x)^3$ là hàm số lẻ, vì nó là hàm hợp của các hàm số lẻ $u^3$ và $x^3 - x$.

::: pitfall pit:fcomp-order (Đọc từ phải sang trái)
Trong $g \circ f$, hàm số ở bên phải tác động trước. Một lỗi thường gặp là đọc $g \circ f$ từ trái sang phải, thành “trước hết $g$, rồi $f$”. Để tránh lỗi này, hãy viết ra giá trị: $(g \circ f)(x) = g(f(x))$. Dấu ngoặc trong cùng tác động trước.
:::

::: check chk:fcomp-order
1. Cho $f(x) = 2x$ và $g(x) = x - 3$. Tìm công thức cho $f \circ g$ và $g \circ f$. Chúng bằng nhau với những $x$ nào?
2. Các hàm số $f(x) = 4x + 3$ và $g(x) = -2x - 3$ có giao hoán với nhau không?
3. Cho $f(x) = x + 1$, $g(x) = x^2$ và $h(x) = \frac1x$. Tìm một công thức cho $h \circ g \circ f$ và cho $f \circ g \circ h$.
:::
