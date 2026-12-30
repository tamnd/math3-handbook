---
title: "Vẽ phác đồ thị hàm phân thức"
source: content/S17-functions-and-graphs/11-rational-functions/05-rfn-sketch.md
source_hash: "4c60f415"
translator: agent
reviewed_by: ""
---

Giờ ta đã có đủ các mảnh ghép: tập xác định và các điểm bị khuyết, các tiệm cận đứng cùng hướng đi ở hai bên, đường tiệm cận ở xa, và các nghiệm. Thêm một sự kiện nữa nối chúng lại với nhau: một hàm phân thức, giống như một đa thức, giữ nguyên dấu giữa hai số đặc biệt liền nhau.

## Bảng xét dấu của một hàm phân thức

::: theorem thm:rfn-sign (Dấu của một hàm phân thức)
Cho $f = \frac pq$ ở dạng tối giản, trong đó $p$ và $q$ là tích của một số, các nhân tử bậc nhất và các tam thức bậc hai $x^2 + bx + d$ với $b^2 - 4d < 0$, và $p \ne 0$. Liệt kê các nghiệm thực của $p$ và của $q$ chung trong một danh sách theo thứ tự tăng dần. Khi đó $f$ giữ nguyên dấu trên mỗi khoảng giữa hai số liền nhau của danh sách, ở bên trái số đầu tiên và ở bên phải số cuối cùng. Tại mỗi số của danh sách, dấu thay đổi khi bội của nó, với tư cách là nghiệm của $p$ hoặc của $q$, là số lẻ, và dấu giữ nguyên khi bội này là số chẵn.
:::

::: proof
Với $x$ thuộc tập xác định, $q(x) \ne 0$, nên $q(x)^2 > 0$ và
$$ f(x) = \frac{p(x)}{q(x)} = \frac{p(x)\,q(x)}{q(x)^2}. $$
Vậy $f(x)$ cùng dấu với đa thức $p(x)\,q(x)$. Vì $p$ và $q$ không có nghiệm chung, các nghiệm thực của $pq$ là các số của danh sách, và mỗi số có bội bằng bội của nó trong $p$ hoặc trong $q$. Đa thức $pq$ là một tích có dạng như trong @thm:pgr-sign-between, nên nó giữ nguyên dấu trên mỗi khoảng. Theo @thm:pgr-cross-touch, dấu của nó thay đổi tại một nghiệm bội lẻ và giữ nguyên tại một nghiệm bội chẵn.
:::

Vậy bảng xét dấu của một hàm phân thức được lập như ở Chương 10, với các nghiệm của tử số và các nghiệm của mẫu số làm các mốc. Ở bên phải mốc cuối cùng, dấu là dấu của thương các hệ số cao nhất. Tại các nghiệm của tử số, giá trị bằng 0; tại các nghiệm của mẫu số, hàm số không có giá trị.

## Một phương pháp vẽ phác

Để vẽ phác đồ thị của một hàm phân thức $f = \frac pq$:

1. Phân tích $p$ và $q$ thành nhân tử. Viết ra tập xác định. Giản ước các nhân tử chung, và đánh dấu các điểm bị khuyết (@thm:rfn-hole-or-asymptote).
2. Tìm tung độ giao điểm với trục $y$, tức $f(0)$, nếu 0 thuộc tập xác định, và các hoành độ giao điểm với trục $x$, tức các nghiệm của tử số mới thuộc tập xác định.
3. Vẽ các tiệm cận đứng, tại các nghiệm của mẫu số mới. Tìm hướng đi ở mỗi bên (@thm:rfn-vertical).
4. Tìm tiệm cận ngang hoặc tiệm cận xiên (@thm:rfn-horizontal, @thm:rfn-slant), phía mà đồ thị nằm, và các điểm mà đồ thị gặp đường tiệm cận.
5. Lập bảng xét dấu (@thm:rfn-sign).
6. Tìm tính đối xứng, và tính một vài giá trị. Sau đó vẽ từng nhánh theo các thông tin đã có, không vượt qua tiệm cận đứng nào.

::: example ex:rfn-sketch-one (Hai đường tiệm cận và một giao điểm)
Vẽ phác đồ thị của $f(x) = \frac{x - 1}{x^2 - 4}$.

1. $f(x) = \frac{x - 1}{(x - 2)(x + 2)}$. Tập xác định gồm mọi $x$ trừ $\pm 2$. Không có nhân tử chung, nên không có điểm bị khuyết.
2. $f(0) = \frac{-1}{-4} = \frac14$. Hoành độ giao điểm duy nhất với trục $x$ là 1.
3. Tại 2: $\frac{p(2)}{s(2)} = \frac14 > 0$ với $k = 1$, nên đồ thị đi lên ở bên phải $x = 2$ và đi xuống ở bên trái. Tại $-2$: $\frac{p(-2)}{s(-2)} = \frac{-3}{-4} > 0$, nên một lần nữa đồ thị đi lên ở bên phải và đi xuống ở bên trái.
4. Các bậc là 1 và 2, nên $y = 0$ là tiệm cận ngang. Đồ thị gặp nó tại $x = 1$.
5. Các mốc là $-2$, 1 và 2, đều là nghiệm đơn. Ở bên phải, dấu là $+$. Đi sang trái: $-$ trên $(1, 2)$, $+$ trên $(-2, 1)$, $-$ trên $(-\infty, -2)$.
6. Trên $(-\infty, -2)$, đồ thị đi từ trục $x$, ở phía dưới trục, rồi đi xuống dọc theo $x = -2$. Trên $(-2, 2)$, nó đi từ trên cao xuống dọc theo $x = -2$, đi qua $\left(0, \frac14\right)$ và $(1, 0)$, rồi đi xuống dọc theo $x = 2$. Trên $(2, \infty)$, nó đi từ trên cao xuống và hạ dần về phía trục $x$ (@fig:rfn-sketch).
:::

::: figure fig:rfn-sketch {fig=s17-rfn-sketch width=1}
(a) Đồ thị của $y = \frac{x - 1}{x^2 - 4}$ với các tiệm cận đứng $x = \pm 2$, vẽ nét chấm. Nhánh giữa đi từ trên cao xuống dưới thấp và cắt trục $x$ tại 1. (b) Đồ thị của $y = \frac{x^2}{x^2 - 1}$ với các đường tiệm cận $x = \pm 1$ và $y = 1$, vẽ nét chấm. Nhánh giữa tiếp xúc với trục $x$ tại điểm cao nhất của nó, đó là gốc tọa độ.
:::

::: example ex:rfn-sketch-two (Một hàm số chẵn)
Vẽ phác đồ thị của $f(x) = \frac{x^2}{x^2 - 1}$.

Hàm số là hàm số chẵn, nên đồ thị đối xứng qua trục $y$. Tập xác định gồm mọi $x \ne \pm 1$, và không có điểm bị khuyết. Nghiệm duy nhất là 0, một nghiệm kép, nên đồ thị tiếp xúc với trục $x$ tại gốc tọa độ. Tại 1, $\frac{p(1)}{s(1)} = \frac12 > 0$ với $k = 1$: đi lên ở bên phải, đi xuống ở bên trái. Theo tính đối xứng, đồ thị đi lên ở bên trái $x = -1$ và đi xuống ở bên phải. Các bậc bằng nhau, nên $y = 1$ là tiệm cận ngang, và
$$ f(x) - 1 = \frac{1}{x^2 - 1}. $$
Biểu thức này dương với $|x| > 1$ và âm với $|x| < 1$. Vậy hai nhánh ngoài nằm phía trên đường thẳng $y = 1$, còn nhánh giữa nằm phía dưới nó. Bảng xét dấu là $+$, $-$, $-$, $+$ với các mốc $-1$, 0 và 1, và dấu không thay đổi tại nghiệm kép 0.

Nhánh giữa đi lên từ dưới thấp dọc theo $x = -1$, tiếp xúc với trục tại gốc tọa độ, rồi lại đi xuống dọc theo $x = 1$. Với $|x| < 1$, $f(x) \le 0$, và dấu bằng chỉ xảy ra tại 0, nên gốc tọa độ là điểm cao nhất của nhánh giữa.
:::

::: example ex:rfn-sketch-slant (Một tiệm cận xiên với một đỉnh và một đáy)
Vẽ phác đồ thị của $f(x) = \frac{x^2}{x - 1}$.

Tập xác định gồm mọi $x \ne 1$. Nghiệm 0 là nghiệm kép, nên đồ thị tiếp xúc với trục $x$ tại gốc tọa độ. Tại 1, $p(1) = 1 > 0$ và $k = 1$: đi lên ở bên phải, đi xuống ở bên trái. Phép chia cho $x^2 = (x - 1)(x + 1) + 1$, nên
$$ f(x) = x + 1 + \frac{1}{x - 1}. $$
Đường thẳng $y = x + 1$ là tiệm cận xiên. Đồ thị nằm phía trên nó ở bên phải 1 và nằm phía dưới nó ở bên trái. Bảng xét dấu: $-$ trên $(-\infty, 0)$ và trên $(0, 1)$, $+$ trên $(1, \infty)$.

Để tìm một đáy trên nhánh phải, ta tìm một nghiệm kép, như trong @ex:rfn-x-plus:
$$ f(x) - 4 = \frac{x^2 - 4x + 4}{x - 1} = \frac{(x - 2)^2}{x - 1}. $$
Với $x > 1$, biểu thức này lớn hơn hoặc bằng 0, và dấu bằng chỉ xảy ra tại $x = 2$. Vậy $(2, 4)$ là điểm thấp nhất của nhánh phải. Với $x < 1$, $f(x) = \frac{x^2}{x - 1} \le 0$, và dấu bằng chỉ xảy ra tại 0, nên gốc tọa độ là điểm cao nhất của nhánh trái. Tập giá trị là $(-\infty, 0] \cup [4, \infty)$ (@fig:rfn-bottom).
:::

::: figure fig:rfn-bottom {fig=s17-rfn-bottom width=0.6}
Đồ thị của $y = \frac{x^2}{x - 1}$ với các đường tiệm cận $x = 1$ và $y = x + 1$, vẽ nét chấm. Nhánh trái có điểm cao nhất tại gốc tọa độ, nơi nó tiếp xúc với trục $x$. Nhánh phải có điểm thấp nhất tại $(2, 4)$, nơi đường thẳng nét chấm $y = 4$ tiếp xúc với nó.
:::

## Trở lại với cái bể

Với cái bể, $c(t) = 30 - \frac{600}{t + 20}$ đồng biến với $t \ge 0$ (@prop:rfn-reciprocal[part 2]). Nồng độ bằng 20 gam trên lít tại $t = 40$ phút và bằng 24 tại $t = 80$, nên $c(t) \ge 24$ khi và chỉ khi $t \ge 80$.

Nhánh ứng với $t < -20$ trong @fig:rfn-opening thuộc về công thức nhưng không thuộc về cái bể. Chương 12 biến những câu hỏi như “khi nào thì $c(t) \ge 24$?” thành một phương pháp tổng quát để giải bất phương trình.

::: pitfall pit:rfn-join (Đừng nối qua một đường tiệm cận)
Một hình vẽ phác của $\frac{x - 1}{x^2 - 4}$ nối nhánh phải với nhánh giữa qua $x = 2$ là sai: 2 không thuộc tập xác định, và các giá trị ở gần 2 rất lớn. Một hình vẽ phác của $\frac{x^2 - 1}{x^2 - x - 2}$ đi qua điểm $\left(-1, \frac23\right)$ cũng sai: điểm này là một điểm bị khuyết. Hãy vẽ các đường tiệm cận trước bằng nét chấm, và đánh dấu các điểm bị khuyết bằng một vòng tròn rỗng.
:::

::: check chk:rfn-sketch
1. Vẽ phác đồ thị của $\frac{x + 3}{x - 1}$. Cho biết tâm, các giao điểm với hai trục và tập giá trị của nó.
2. Lập bảng xét dấu của $\frac{x}{x^2 - 1}$, và vẽ phác đồ thị của nó. Đồ thị có tính đối xứng nào?
3. Tìm một hàm phân thức có đồ thị với các tiệm cận đứng $x = \pm 2$, tiệm cận ngang $y = 3$, và tiếp xúc với trục $x$ tại gốc tọa độ.
:::
