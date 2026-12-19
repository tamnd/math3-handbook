---
title: Các đường thẳng qua điểm hữu tỉ
source: content/T4-elliptic-curves/01-plane-cubics/01-cubc-examples.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

T1 đã tìm mọi điểm hữu tỉ của một conic từ một điểm của nó bằng các đường thẳng. Trên một đường bậc ba, mỗi đường thẳng cho một điểm mới.

## Conic

Đường tròn $x^2 + y^2 = 1$ có điểm hữu tỉ $(-1, 0)$. Đường thẳng qua điểm đó với hệ số góc $t$ là $y = t(x + 1)$. Thay vào ta được
$$ x^2 + t^2(x + 1)^2 - 1 = (x + 1)\bigl( (1 + t^2)x - (1 - t^2) \bigr) = 0 . $$
Nghiệm còn lại $x = (1 - t^2)/(1 + t^2)$ hữu tỉ khi $t$ hữu tỉ, và đường thẳng từ $(-1, 0)$ tới một điểm hữu tỉ có hệ số góc hữu tỉ (@fig:cubc-conic-line). T1 đã chứng minh điều này cho mọi conic có một điểm hữu tỉ và không phải là một cặp đường thẳng (@prop:dio-conic-line).

::: figure fig:cubc-conic-line {fig=t4-cubc-conic-line width=0.6}
Các đường thẳng qua $(-1, 0)$ với hệ số góc $t = 1/3$, $1/2$, $2$ và $-1/2$ cắt đường tròn $x^2 + y^2 = 1$ thêm một lần nữa tại $(4/5, 3/5)$, $(3/5, 4/5)$, $(-3/5, 4/5)$ và $(3/5, -4/5)$. Mỗi hệ số góc hữu tỉ cho một điểm hữu tỉ, và mọi điểm hữu tỉ khác $(-1, 0)$ đến từ một hệ số góc.
:::

## Đường bậc ba

Bây giờ hãy lấy một đường bậc ba $y^2 = x^3 + ax^2 + bx + c$ với $a$, $b$, $c$ hữu tỉ. Một đường thẳng $y = mx + k$ cắt nó tại các điểm có
$$ x^3 + ax^2 + bx + c - (mx + k)^2 = x^3 + (a - m^2)x^2 + (b - 2mk)x + (c - k^2) = 0 . $$
Tổng các nghiệm bằng $m^2 - a$, nên nếu $m$, $k$ và hai nghiệm hữu tỉ thì nghiệm thứ ba cũng hữu tỉ. Một điểm hữu tỉ không còn đủ nữa; ta cần một điểm thứ hai và dây cung, hoặc tiếp tuyến tại một điểm, cho một nghiệm kép.

::: example ex:cubc-chord-e4 (Các dây cung trên đường cong thứ tư)
Đường cong $y^2 + y = x^3 - x$ chứa $(0, 0)$ và $(1, 0)$. Trên đường thẳng $y = 0$, phương trình trở thành $x(x - 1)(x + 1) = 0$, nên $(-1, 0)$ nằm trên đường cong. Đường thẳng $y = x - 1$ qua $(1, 0)$ và $(0, -1)$ cho $x^2(x - 1) = 0$, nên nó tiếp xúc với đường cong tại $(0, -1)$.
:::

::: proposition prop:cubc-fermat-tangent (Tiếp tuyến của Bachet)
Tiếp tuyến của $y^2 = x^3 - 2$ tại $(3, 5)$ là đường thẳng $y = (27x - 31)/10$. Nó cắt đường cong thêm đúng một điểm nữa, $(129/100, 383/1000)$.
:::

::: proof
Từ $2y\,y' = 3x^2$, hệ số góc tại $(3, 5)$ là $27/10$, cho ta đường thẳng trên. Thay nó vào ta được
$$ x^3 - 2 - \left( \frac{27x - 31}{10} \right)^2 = x^3 - \frac{729}{100} x^2 + \frac{837}{50} x - \frac{1161}{100} = 0 . $$
Nghiệm $x = 3$ là nghiệm kép, vì đạo hàm $3x^2 - 27(27x - 31)/50$ bằng không tại đó. Vậy nghiệm thứ ba là $729/100 - 6 = 129/100$. Khi đó $y = (27 \cdot 129/100 - 31)/10 = 383/1000$.
:::

Lặp lại phép dựng này cho $x = 2\,340\,922\,881/58\,675\,600$, và các mẫu số tiếp tục tăng (@exr:cubc-fermat-tangent). T1 đã chứng minh rằng $(3, \pm 5)$ là các điểm nguyên duy nhất (@prop:dio-mordell-minus-two).

## Những gì có thể sai

Việc đếm ba điểm trên một đường thẳng có ba lỗ hổng.

1. Các điểm ở vô cực. Đường thẳng đứng $x = 3$ cắt $y^2 = x^3 - 2$ chỉ tại $(3, \pm 5)$ (@sec:cubc-projective).
2. Bội. Tiếp tuyến tại $(3, 5)$ cắt đường cong tại đó hai lần. @sec:cubc-intersection đếm điều này.
3. Các nghiệm bị thiếu. Đường thẳng $y = 0$ cắt $y^2 = x^3 - 2$ tại một điểm thực; hai điểm kia là phức. Số điểm bằng ba chỉ trên một trường đóng đại số.

Vấn đề thứ tư nghiêm trọng hơn. Trên $y^2 = x^3$, mọi đường thẳng $y = tx$ cắt đường cong hai lần tại $(0, 0)$, nên tiếp tuyến tại đó không xác định. Các điểm kỳ dị như vậy là chủ đề của @sec:cubc-singular.

::: check chk:cubc-examples
1. Đường thẳng qua $(-1, 0)$ với hệ số góc $t = 3$ cắt đường tròn $x^2 + y^2 = 1$ thêm một lần nữa. Tìm điểm đó.
2. Đường cong $y^2 = x^3 + 1$ chứa $(0, 1)$ và $(2, 3)$. Tìm điểm thứ ba của đường thẳng qua hai điểm này.
3. Trên $y^2 = x^3 + ax^2 + bx + c$, đường thẳng $y = mx + k$ cắt đường cong tại hai điểm có $x = x_1$ và $x = x_2$. Viết $x$ của điểm thứ ba theo $m$, $a$, $x_1$ và $x_2$.
:::
