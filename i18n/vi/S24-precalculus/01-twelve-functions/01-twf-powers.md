---
title: "Lũy thừa, hàm nghịch đảo và căn bậc hai"
source: content/S24-precalculus/01-twelve-functions/01-twf-powers.md
source_hash: "2f253110"
translator: agent
reviewed_by: ""
---

Cuốn sách này gọi mười hai hàm số sau là các **hàm số cơ bản**: $x$, $x^2$, $x^3$, $\frac{1}{x}$, $\sqrt{x}$, $e^x$, $\ln x$, $\sin x$, $\cos x$, $|x|$, $\lfloor x \rfloor$ và hàm logistic của @sec:twf-exp-log. Một hàm số cơ bản là một trong mười hai hàm số này. Chương 2 dựng các hàm số mới từ chúng bằng tổng, tích, thương và hàm hợp. Mục này xét năm hàm số đầu tiên: ba lũy thừa, hàm nghịch đảo và căn bậc hai.

## Ba lũy thừa

Hàm số $x$ là hàm đồng nhất: nó trả lại mỗi số không đổi. Đồ thị của nó là đường thẳng đi qua gốc tọa độ với hệ số góc 1. Hàm số $x^2$ có đồ thị là parabol của S15, với đỉnh tại gốc tọa độ. Hàm số $x^3$ có đồ thị đi lên từ phía dưới bên trái đến phía trên bên phải, thoải dần khi đi qua gốc tọa độ, rồi lại đi lên. @fig:twf-powers vẽ ba đồ thị trên cùng một hệ trục.

Cả ba hàm số đều xác định với mọi số thực. Tập giá trị của $x$ và của $x^3$ là mọi số thực. Tập giá trị của $x^2$ là tập các số $y \ge 0$, vì một bình phương không bao giờ âm, và mỗi $y \ge 0$ là bình phương của $\sqrt{y}$. Mỗi hàm số trong ba hàm số có đúng một không điểm, tại $x = 0$.

Nhắc lại từ S17 rằng $f$ là hàm số chẵn khi $f(-x) = f(x)$ với mọi $x$ thuộc tập xác định của nó, và là hàm số lẻ khi $f(-x) = -f(x)$. Đồ thị của một hàm số chẵn đối xứng qua trục $y$. Đồ thị của một hàm số lẻ biến thành chính nó qua phép quay nửa vòng quanh gốc tọa độ.

::: example ex:twf-parity (Lũy thừa chẵn và lũy thừa lẻ)
Vì $(-x)^2 = x^2$ nên hàm số $x^2$ là hàm số chẵn. Vì $(-x)^3 = -x^3$ và $-x = -(x)$ nên các hàm số $x^3$ và $x$ là hàm số lẻ. Trong @fig:twf-powers, các điểm $(1, 1)$ và $(-1, 1)$ của parabol đối xứng với nhau qua trục $y$, và các điểm $(1, 1)$ và $(-1, -1)$ của đường bậc ba biến thành nhau qua phép quay nửa vòng.
:::

::: figure fig:twf-powers {fig=s24-twf-powers width=0.95}
Đồ thị của $x$, $x^2$ và $x^3$. Cả ba đều đi qua $(0, 0)$ và $(1, 1)$. Bên phải là hình phóng to: giữa 0 và 1, đường bậc ba thấp nhất và đường thẳng cao nhất, còn khi vượt quá 1 thì thứ tự đảo ngược.
:::

## Lũy thừa nào lớn hơn?

$x^3$ có lớn hơn $x^2$ không? Điều đó phụ thuộc vào $x$. Với $x = 2$ ta có $8 > 4$, nhưng với $x = \frac{1}{2}$ ta có $\frac{1}{8} < \frac{1}{4}$. Phần bên phải của @fig:twf-powers cho thấy quy tắc.

::: proposition prop:twf-order (Thứ tự của các lũy thừa)
Nếu $0 < x < 1$ thì $x^3 < x^2 < x$. Nếu $x > 1$ thì $x < x^2 < x^3$.
:::

::: proof
Cho $0 < x < 1$. Nhân bất đẳng thức $x < 1$ với số dương $x$, ta được $x^2 < x$. Nhân $x < 1$ với số dương $x^2$, ta được $x^3 < x^2$. Vậy $x^3 < x^2 < x$.

Cho $x > 1$. Nhân $x > 1$ với $x > 0$ và với $x^2 > 0$, ta được $x^2 > x$ và $x^3 > x^2$, nên $x < x^2 < x^3$.
:::

Cùng chứng minh đó cho thấy các lũy thừa cao hơn $x^4$, $x^5$, và cứ thế, tiếp tục quy luật này. Giữa 0 và 1, mỗi lũy thừa nhỏ hơn lũy thừa trước nó, và khi vượt quá 1 thì mỗi lũy thừa lớn hơn. Gần 0, đồ thị của một lũy thừa bậc cao gần như nằm ngang, và khi vượt quá 1 thì nó gần như thẳng đứng.

## Hàm nghịch đảo

Hàm số $\frac{1}{x}$ xác định với mọi $x \neq 0$. Đồ thị của nó, trong @fig:twf-reciprocal, có hai nhánh: một nhánh trong góc phần tư thứ nhất và một nhánh trong góc phần tư thứ ba. Với $x$ dương nhỏ, giá trị $\frac{1}{x}$ lớn, và với $x$ lớn thì nó nhỏ. Vì vậy đồ thị tiến gần trục $y$ khi ở gần $x = 0$ và tiến gần trục $x$ khi ra xa. Hai trục là các đường tiệm cận của đồ thị, như trong S17.

Hàm số không bao giờ nhận giá trị 0, vì $\frac{1}{x} = 0$ vô nghiệm. Mỗi $y \neq 0$ là giá trị tại $x = \frac{1}{y}$. Vậy tập giá trị là mọi $y \neq 0$, và $\frac{1}{x}$ không có không điểm.

::: figure fig:twf-reciprocal {fig=s24-twf-reciprocal width=0.6}
Đồ thị của $y = \frac{1}{x}$. Các trục tọa độ là các đường tiệm cận của nó. Các điểm $(2, \frac{1}{2})$ và $(-2, -\frac{1}{2})$ cho thấy hàm số là hàm số lẻ. Các điểm $(2, \frac{1}{2})$ và $(\frac{1}{2}, 2)$ đối xứng với nhau qua đường nét đứt $y = x$.
:::

Vì $\frac{1}{-x} = -\frac{1}{x}$ nên hàm số là hàm số lẻ. Đồ thị của nó còn có một tính đối xứng thứ hai. Phương trình $y = \frac{1}{x}$ nói rằng $xy = 1$, và phương trình $x = \frac{1}{y}$ cũng vậy. Vì thế một điểm $(a, b)$ nằm trên đồ thị khi và chỉ khi $(b, a)$ nằm trên đồ thị. Ánh xạ $(a, b) \mapsto (b, a)$ là phép đối xứng qua đường thẳng $y = x$, nên đồ thị là ảnh đối xứng của chính nó qua đường thẳng này. Theo ngôn ngữ của S17, $\frac{1}{x}$ là hàm số ngược của chính nó.

::: pitfall pit:twf-decreasing-pieces (Chỉ nghịch biến trên từng nhánh)
Hàm nghịch đảo nghịch biến trên khoảng $x > 0$: nếu $0 < a < b$ thì $\frac{1}{a} > \frac{1}{b}$. Nó cũng nghịch biến trên khoảng $x < 0$. Nhưng nó không nghịch biến trên toàn bộ tập xác định. Chẳng hạn, $-1 < 1$ và $\frac{1}{-1} = -1 < 1 = \frac{1}{1}$. Bước nhảy tại $x = 0$ đưa đồ thị từ rất thấp lên rất cao. Hãy luôn nêu rõ khoảng khi bạn nói một hàm số đồng biến hay nghịch biến.
:::

## Căn bậc hai

Căn bậc hai $\sqrt{x}$ xác định với $x \ge 0$. Nó là số $y \ge 0$ sao cho $y^2 = x$. Vậy nó hoàn tác phép bình phương trên các số $x \ge 0$: nó là hàm số ngược của hàm số $x^2$ với tập xác định thu hẹp về $x \ge 0$. Theo S17, đồ thị của một hàm số ngược là ảnh đối xứng của đồ thị hàm số ban đầu qua đường thẳng $y = x$. @fig:twf-root-mirror cho thấy hai đồ thị.

::: figure fig:twf-root-mirror {fig=s24-twf-root-mirror width=0.5}
Nửa bên phải của $y = x^2$ và đồ thị của $y = \sqrt{x}$ đối xứng với nhau qua đường thẳng $y = x$. Đoạn thẳng từ $(1.5, 2.25)$ đến $(2.25, 1.5)$ bị đường đối xứng cắt vuông góc tại trung điểm.
:::

Căn bậc hai không chẵn và không lẻ. Cả hai tính chất đều so sánh giá trị tại $x$ và $-x$, mà với $x > 0$ thì số $-x$ không thuộc tập xác định. Tập xác định của một hàm số chẵn hay lẻ phải đối xứng qua 0.

::: example ex:twf-root-larger (Căn lớn hơn số khi số nhỏ hơn 1)
So sánh $\sqrt{x}$ và $x$. Với $x = 0.25$ ta có $\sqrt{0.25} = 0.5 > 0.25$. Với $x = 4$ ta có $\sqrt{4} = 2 < 4$. Tổng quát, đặt $y = \sqrt{x}$. Nếu $0 < x < 1$ thì $0 < y < 1$, và theo @prop:twf-order thì $y^2 < y$, tức là $x < \sqrt{x}$. Nếu $x > 1$ thì $y > 1$ và $y^2 > y$, tức là $x > \sqrt{x}$. Trong @fig:twf-root-mirror, đường căn nằm trên đường thẳng $y = x$ giữa 0 và 1, và nằm dưới nó khi vượt quá 1.
:::

Căn bậc hai lớn lên không bị chặn, nhưng chậm. Để đạt giá trị 10 nó cần $x = 100$, và để đạt 1000 nó cần $x = 1\,000\,000$.

::: check chk:twf-powers
1. Sắp xếp $x^4$, $x$ và $x^3$ theo thứ tự với $x = 0.3$ và với $x = 3$.
2. Tìm mọi $x$ sao cho $x^3 = x$. Dùng @fig:twf-powers để kiểm tra câu trả lời.
3. $\frac{1}{x^2}$ là hàm số chẵn, lẻ hay không chẵn không lẻ? Cho biết tập xác định và tập giá trị của nó.
4. Với những $x$ nào thì $\sqrt{x} > x$?
:::
