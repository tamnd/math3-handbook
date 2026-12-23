---
title: "Khoảng cách đơn vị"
source: content/D7-extremal-combinatorics/03-bipartite-turan/08-zara-unit-distances.md
source_hash: "f364bf98"
translator: agent
reviewed_by: ""
---

Năm 1946, P. Erdős đặt câu hỏi khoảng cách 1 có thể xuất hiện bao nhiêu lần giữa $n$ điểm của mặt phẳng [@erdos1946]. Đây là một câu hỏi về một đồ thị.

::: definition def:zara-unit-graph (Đồ thị khoảng cách đơn vị)
Cho $P$ là một tập hữu hạn điểm trong mặt phẳng. **Đồ thị khoảng cách đơn vị** của $P$ có tập đỉnh $P$, và hai điểm kề nhau nếu khoảng cách giữa chúng đúng bằng 1. Ta viết $u(P)$ cho số cạnh của nó, và $u(n)$ cho giá trị lớn nhất của $u(P)$ khi $P$ là một tập $n$ điểm.
:::

Số 1 không có vai trò đặc biệt: ta có thể co giãn mặt phẳng, nên mỗi khoảng cách cố định đều cho cùng một hàm $u(n)$.

::: example ex:zara-unit-grid (Một lưới và một hình lục giác)
Trong 25 điểm $(x, y)$ với $x, y \in \{0, 1, 2, 3, 4\}$, có $2 \cdot 5 \cdot 4 = 40$ cặp ở khoảng cách 1. Khoảng cách $\sqrt 5$ tốt hơn. Nó ứng với các vectơ $(1, 2)$, $(2, 1)$, $(1, -2)$, $(2, -1)$ và các vectơ đối của chúng. Mỗi phương trong bốn phương này cho $4 \cdot 3 = 12$ cặp, tổng cộng $48$ cặp. Sau khi co mặt phẳng theo tỉ lệ $1/\sqrt 5$, ta được $u(25) \ge 48$.

Các đỉnh của một hình lục giác đều cạnh 1 và tâm của nó là 7 điểm. Sáu cạnh và sáu đoạn thẳng nối với tâm có độ dài 1, nên $u(7) \ge 12$.
:::

Hai đường tròn khác nhau bán kính 1 có nhiều nhất hai điểm chung. Sự kiện này về các đường tròn trở thành một đồ thị con bị cấm.

::: proposition prop:zara-unit (Một cận đầu tiên)
Một đồ thị khoảng cách đơn vị không chứa $K_{2,3}$, và $u(n) \le n^{3/2}$ với mọi $n \ge 1$.
:::

::: proof
Giả sử hai điểm $a \ne b$ đều có khoảng cách 1 đến ba điểm $x$, $y$, $z$. Khi đó $x, y, z$ nằm trên cả hai đường tròn bán kính 1 có tâm $a$ và $b$. Hai đường tròn khác nhau có nhiều nhất hai điểm chung, nên điều này không thể xảy ra. Theo @thm:tur-kst với $s = 2$ và $t = 3$, ta có
$$ u(n) \le \operatorname{ex}(n, K_{2,3}) \le \frac{\sqrt 2}{2} \, n^{3/2} + \frac{n}{2} . $$
Với $n \ge 3$, ta có $\frac{1}{2} \le \left(1 - \frac{\sqrt 2}{2}\right) \sqrt n$, vì $0.29 \cdot 1.73 > 0.5$. Vậy vế phải không quá $n^{3/2}$. Với $n = 1$ và $n = 2$, khẳng định là $0 \le 1$ và $1 \le 2^{3/2}$.
:::

Trong không gian, ý tưởng này vẫn dùng được khi thêm một điểm. Ba điểm $a, b, c$ và ba điểm $x, y, z$ không thể có cả chín khoảng cách bằng 1. Nếu $a, b, c$ nằm trên một đường thẳng, thì mặt cầu bán kính 1 có tâm $x$ gặp đường thẳng đó tại ba điểm, và điều này không thể xảy ra. Trong trường hợp còn lại, $x$, $y$, $z$ nằm trên đường thẳng đi qua tâm của đường tròn $abc$ và vuông góc với mặt phẳng của nó. Mặt cầu có tâm $a$ gặp đường thẳng này tại nhiều nhất hai điểm. Vậy một đồ thị khoảng cách đơn vị trong không gian không có $K_{3,3}$, và số cạnh của nó không quá một hằng số nhân với $n^{5/3}$. Trong không gian 4 chiều, phương pháp này không còn dùng được, và có các tập điểm với khoảng $n^2/4$ cặp ở khoảng cách 1 (@exr:zara-unit-four-thirds).

## Một số mũ tốt hơn

Đồ thị $K_{2,3}$ không phải là trở ngại duy nhất. Các điểm và các đường tròn nằm trong mặt phẳng, và ta không thể vẽ các cung tròn mà không có nhiều giao điểm. J. Spencer, E. Szemerédi và W. T. Trotter đã chứng minh rằng $u(n) \le c \, n^{4/3}$ [@spencerszemeredi1984]. L. A. Székely tìm ra một chứng minh ngắn từ [[crossing-number|số giao cắt]] [@szekely1997]. @exr:altr-unit-circles có bước chính, và @exr:zara-unit-four-thirds yêu cầu một chứng minh với hằng số 5.

Một chứng minh chỉ dùng đồ thị bị cấm $K_{2,3}$ không thể cho một số mũ nhỏ hơn $\frac{3}{2}$. Đồ thị cực không có $C_4$, nên nó không có $K_{2,3}$, và nó có khoảng $\frac{1}{2} n^{3/2}$ cạnh. Vậy với $n$ lớn, nó không phải là một đồ thị khoảng cách đơn vị.

## Giả thuyết Erdős và các tuyên bố của năm 2026

Về phía cận dưới, Erdős dùng một lưới vuông và một khoảng cách xuất hiện với nhiều vectơ, như trong @ex:zara-unit-grid. Ông thu được $u(n) \ge n^{1 + c/\log\log n}$ với một hằng số $c > 0$ và mọi $n$ đủ lớn. Số mũ này tiến tới 1, và ông phỏng đoán rằng $u(n) \le n^{1 + o(1)}$. Trong tám mươi năm, người ta không biết cận dưới nào tốt hơn.

Năm 2026, một số bản thảo tuyên bố các cận mới. Chưa bản thảo nào trong số đó được bình duyệt khi chương này được viết. Vì vậy ta ghi lại chúng như các tuyên bố, và không chứng minh nào ở đây dùng chúng.

- Ngày 20 tháng 5 năm 2026, OpenAI công bố một cách dựng với ít nhất $n^{1 + \delta}$ cặp ở khoảng cách 1, với một $\delta > 0$ cố định và với vô hạn giá trị $n$ [@openai2026d]. Nếu đúng, điều này sẽ cho thấy giả thuyết là sai. Một bản thảo cùng ngày của chín nhà toán học giải thích và đơn giản hóa cách dựng đó [@alonbloom2026].
- W. Sawin tuyên bố có nhiều hơn $n^{1.014}$ cặp với $n$ lớn tùy ý, cũng trong một bản thảo ngày 20 tháng 5 năm 2026 [@sawin2026].
- Ngày 23 tháng 9 năm 2026, OpenAI công bố một bản thảo tuyên bố cận trên $u(n) \le c \, n^{4/3 - \varepsilon}$ với một $\varepsilon > 0$ cố định nào đó mà bản thảo không tính ra [@openai2026c].

Vậy các cận đã được chứng minh là $n^{1 + c/\log\log n}$ và một hằng số nhân với $n^{4/3}$, và các tuyên bố nằm bên trong khoảng này.

::: check chk:zara-unit-distances
1. Tính số cặp ở khoảng cách 5 trong lưới 25 điểm của @ex:zara-unit-grid.
2. Tìm một đồ thị khoảng cách đơn vị chứa $K_{2,2}$.
3. Vì sao đồ thị $K_4$ không phải là một đồ thị khoảng cách đơn vị? @prop:zara-unit có cho thấy điều đó không?
:::
