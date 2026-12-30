---
title: "Đường cong mật độ"
source: content/S22-statistics/04-normal-curve/01-nor-density.md
source_hash: "aa874dc1"
translator: agent
reviewed_by: ""
---

Ở Chương 2, ta đã vẽ biểu đồ tần số ghép nhóm theo thang mật độ. Chiều cao của một cột là tỉ lệ dữ liệu thuộc khoảng của nó, chia cho độ rộng của khoảng. Khi đó diện tích của mỗi cột là tỉ lệ dữ liệu thuộc cột đó, và diện tích của mọi cột có tổng bằng 1. Với nhiều dữ liệu hơn và các cột hẹp hơn, đường viền của một biểu đồ như vậy thường trông giống một đường cong trơn. Trong mục này, ta dùng đường cong thay cho các cột.

## Diện tích là tỉ lệ

::: definition def:nor-density (Đường cong mật độ)
Một **đường cong mật độ** là đồ thị của một hàm số $f$ với $f(x) \ge 0$ với mọi $x$, sao cho tổng diện tích giữa đồ thị và trục $x$ bằng 1. Với các số $a < b$, diện tích dưới đường cong trên khoảng từ $a$ đến $b$ là tỉ lệ của đường cong trong khoảng này.
:::

Một đường cong mật độ mô tả một dãy dữ liệu, hoặc các giá trị của một đại lượng ngẫu nhiên, khi diện tích trên mỗi khoảng gần bằng tỉ lệ các giá trị thuộc khoảng đó. Đường cong là một mô hình. Nó không mô tả một giá trị riêng lẻ nào, và nó làm trơn những chỗ gồ ghề nhỏ của một biểu đồ tần số ghép nhóm.

::: example ex:nor-bus (Chờ xe buýt)
Cứ 10 phút có một chuyến xe buýt, và bạn đến vào một thời điểm ngẫu nhiên. Thời gian chờ của bạn là một số từ 0 đến 10 phút, và không phần nào của khoảng này có khả năng hơn một phần khác có cùng độ dài. Đường cong mật độ là đoạn thẳng ở độ cao $0.1$ trên khoảng $[0, 10]$ (@fig:nor-density (a)). Vùng dưới nó là một hình chữ nhật có diện tích $10 \times 0.1 = 1$. Tỉ lệ các lần chờ từ 2 đến 5 phút là diện tích $3 \times 0.1 = 0.3$. Vậy bạn chờ từ 2 đến 5 phút khoảng 30% số lần.
:::

::: figure fig:nor-density {fig=s22-nor-density width=0.95}
(a) Đường cong mật độ của một thời gian chờ từ 0 đến 10 phút. Diện tích trên $[2, 5]$ là 0.3. (b) Đường cong mật độ $y = \frac{x}{2}$ trên $[0, 2]$. Diện tích bên trái $\sqrt{2}$ là $\frac12$, nên $\sqrt{2}$ là trung vị của nó.
:::

::: example ex:nor-triangle (Một đường cong dốc)
Cho $f(x) = \frac{x}{2}$ với $0 \le x \le 2$, và $f(x) = 0$ với mọi $x$ khác. Vùng dưới đồ thị là một tam giác có đáy 2 và chiều cao 1, nên diện tích của nó là $\frac12 \times 2 \times 1 = 1$. Đây là một đường cong mật độ (@fig:nor-density (b)). Với $0 \le t \le 2$, diện tích bên trái $t$ là một tam giác có đáy $t$ và chiều cao $\frac{t}{2}$, nên nó bằng $\frac{t^2}{4}$. Tỉ lệ từ 0 đến 1 là $\frac14$, và tỉ lệ từ 1 đến 2 là $1 - \frac14 = \frac34$. Ở đây các giá trị lớn phổ biến hơn các giá trị nhỏ, vì đường cong cao hơn ở bên phải.
:::

::: pitfall pit:nor-height (Chiều cao không phải là tỉ lệ)
Chiều cao của một đường cong mật độ không phải là một tỉ lệ và có thể lớn hơn 1. Trong @ex:nor-triangle, chiều cao tại $x = 2$ bằng 1, và đường cong $y = x$ trên $[0, \sqrt{2}]$ là một đường cong mật độ có chiều cao $\sqrt{2} > 1$ ở đầu bên phải. Chỉ diện tích mới là tỉ lệ. Một đường cong cao trên một khoảng ngắn vẫn có thể có diện tích nhỏ.
:::

## Các giá trị riêng lẻ

Bao nhiêu phần của một đường cong mật độ nằm trên một số $c$ riêng lẻ? Câu trả lời là không có phần nào.

::: proposition prop:nor-point (Một giá trị có tỉ lệ 0)
Cho $f$ là một đường cong mật độ với $f(x) \le M$ với mọi $x$. Khi đó diện tích dưới đường cong trên một số $c$ riêng lẻ bằng 0. Vậy với $a < b$, các tỉ lệ trên $a \le x \le b$, trên $a < x < b$ và trên $a \le x < b$ đều bằng nhau.
:::

::: proof
Vùng dưới đường cong trên số $c$ là một đoạn thẳng đứng từ $(c, 0)$ đến $(c, f(c))$. Cho $h > 0$. Đoạn thẳng nằm trong hình chữ nhật có các đỉnh $(c, 0)$ và $(c + h, M)$, có diện tích $Mh$. Vậy diện tích của đoạn thẳng là một số $A \ge 0$ với $A \le Mh$ với mọi $h > 0$. Nếu $A > 0$ và $M > 0$, cách chọn $h = \frac{A}{2M}$ cho $A \le \frac{A}{2}$, điều này sai. Nếu $M = 0$, thì $A \le 0$. Vậy $A = 0$. Các khoảng trong khẳng định thứ hai khác $[a, b]$ một hoặc hai số riêng lẻ, nên diện tích của chúng bằng nhau.
:::

Với dữ liệu, điều này có nghĩa là một đường cong mật độ không phân biệt ta viết “nhỏ hơn” hay “không quá”. Với các số đếm, chẳng hạn số lần ngửa, điều đó lại quan trọng, và ta sẽ trở lại vấn đề này ở @sec:nor-data.

## Trung vị của một đường cong mật độ

Với một dãy dữ liệu, trung vị có một nửa số giá trị ở mỗi phía. Với một đường cong mật độ, ta dùng diện tích.

::: definition def:nor-median (Trung vị của đường cong mật độ)
Một **trung vị của đường cong mật độ** là một số $m$ sao cho diện tích dưới đường cong bên trái $m$ bằng $\frac12$.
:::

Khi đó diện tích bên phải $m$ cũng bằng $1 - \frac12 = \frac12$. Trong @ex:nor-triangle, diện tích bên trái $m$ là $\frac{m^2}{4}$. Nó bằng $\frac12$ khi $m^2 = 2$, nên trung vị là $\sqrt{2} \approx 1.41$. Nó nằm bên phải 1, điểm giữa của khoảng, vì đường cong cao hơn ở bên phải.

::: proposition prop:nor-symmetric-median (Tâm của một đường cong đối xứng)
Cho $f$ là một đường cong mật độ đối xứng qua đường thẳng $x = c$, tức là $f(c - t) = f(c + t)$ với mọi $t$. Khi đó $c$ là một trung vị của đường cong.
:::

::: proof
Phép đối xứng qua đường thẳng $x = c$ biến điểm $(c - t, y)$ thành điểm $(c + t, y)$. Vì $f(c - t) = f(c + t)$, nó biến vùng dưới đường cong bên trái $c$ thành vùng dưới đường cong bên phải $c$. Phép đối xứng không làm thay đổi diện tích, nên hai vùng có cùng diện tích $A$. Đường thẳng $x = c$ có diện tích 0 theo @prop:nor-point, nên $A + A = 1$ và $A = \frac12$.
:::

::: remark rem:nor-mean
Mỗi đường cong mật độ trong cuốn sách này cũng có trung bình: đó là điểm trên trục $x$ mà tại đó vùng dưới đường cong sẽ cân bằng, nếu nó được cắt ra từ một tấm kim loại phẳng. Định nghĩa chính xác của nó cần giải tích, mà bạn sẽ gặp ở N1. Với một dãy dữ liệu có biểu đồ tần số ghép nhóm bám sát đường cong, trung bình của dãy gần với trung bình của đường cong. Với một đường cong đối xứng, điểm cân bằng là tâm, nên trung bình và trung vị bằng nhau. Trên một đường cong có đuôi dài về bên phải, trung bình nằm bên phải trung vị, như với dữ liệu ở Chương 2.
:::

::: check chk:nor-density
1. Hàm số $f(x) = 0.25$ trên $[0, 4]$, và bằng 0 ở những chỗ khác, cho một đường cong mật độ. Kiểm tra rằng tổng diện tích bằng 1, và tìm tỉ lệ từ 1 đến 2.5.
2. Đồ thị của $f(x) = 0.5$ trên $[0, 3]$, và bằng 0 ở những chỗ khác, có phải là một đường cong mật độ không? Nêu lý do.
3. Tìm trung vị của đường cong mật độ của thời gian chờ trong @ex:nor-bus.
:::
