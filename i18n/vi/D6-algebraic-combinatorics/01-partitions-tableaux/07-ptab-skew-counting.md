---
title: "Hình dạng lệch"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/07-ptab-skew-counting.md
source_hash: "0308f8aa"
translator: agent
reviewed_by: ""
---

Một công thức có một thừa số cho mỗi ô có còn đúng cho các hình dạng lệch không? Mục này chỉ ra rằng không. Mục này đưa ra một họ các hình dạng lệch mà số bảng Young chuẩn của chúng là các số đã gặp trong D2. Một trong các số này có một ước nguyên tố quá lớn. Sau đó ta phát biểu điều thay thế cho tích.

## Hoán vị luân phiên dưới dạng bảng Young

Với $m \geq 1$, xét hình dạng lệch

$$ \sigma_m = (m, m - 1, \dots, 2, 1) / (m - 2, m - 3, \dots, 1) , $$

với $\mu = \emptyset$ khi $m = 1$ và $m = 2$. Hàng $m$ có một ô, và mỗi hàng khác có hai ô. Vậy $\sigma_m$ có $2m - 1$ ô. Các ô này lập thành một hình bậc thang: bắt đầu tại ô thấp nhất $(m, 1)$, đi lên đến $(m - 1, 1)$, đi sang phải đến $(m - 1, 2)$, lại đi lên, và cứ thế đến ô $(1, m)$. Ta gọi thứ tự này của các ô là hành trình dọc theo $\sigma_m$.

::: proposition prop:ptab-zigzag (Hình bậc thang và zigzag) {lean="none: Mathlib không có bảng Young lệch"}
Với $m \geq 1$, số các bảng Young chuẩn có hình dạng $\sigma_m$ là [[euler-zigzag-number|số zigzag Euler]] $E_{2m-1}$, tức là số các [[alternating-permutation|hoán vị luân phiên]] của $2m - 1$ chữ. Với $m = 1, 2, 3, 4$, các số này là $1, 2, 16, 272$.
:::

::: proof
Gọi $w_1, w_2, \dots, w_{2m-1}$ là các số của một cách điền $\sigma_m$, theo thứ tự của hành trình. Mỗi cột có nhiều nhất hai ô, và mỗi hàng cũng vậy. Hai ô kề nhau trong một hàng hoặc trong một cột là kề nhau trong hành trình. Vậy mọi điều kiện của một bảng Young chuẩn là các điều kiện trên các số kề nhau $w_k$ và $w_{k+1}$. Các bước lẻ đi lên, đến một số nhỏ hơn. Các bước chẵn đi sang phải, đến một số lớn hơn. Vậy cách điền là chuẩn khi và chỉ khi $w$ là một hoán vị của $1, \dots, 2m - 1$ với

$$ w_1 > w_2 < w_3 > \cdots < w_{2m-1} . $$

Các hoán vị luân phiên của @def:lbl-alternating bắt đầu bằng một bước tăng. Ánh xạ $w_k \mapsto 2m - w_k$ đổi chỗ hai loại này. Vậy số các bảng Young chuẩn là $E_{2m-1}$, và D2 có các giá trị $E_1 = 1$, $E_3 = 2$, $E_5 = 16$ và $E_7 = 272$.
:::

Số 16 là số của @sec:ptab-opening. Đây không phải là ngẫu nhiên. Trong mọi bảng Young chuẩn có hình dạng $(3, 2, 1)$, số 1 đứng ở ô $(1, 1)$. Bỏ nó đi và giảm các số khác đi 1. Kết quả là một bảng Young chuẩn có hình dạng $\sigma_3 = (3, 2, 1)/(1)$.

Với $m = 4$, số này là $272 = 2^4 \cdot 17$. Giả sử có một công thức $f^{\sigma_4} = \frac{7!}{h_1 h_2 \cdots h_k}$ với các số nguyên $h_i$. Khi đó 272 chia hết $7!$. Nhưng số nguyên tố 17 không chia hết $7! = 1 \cdot 2 \cdots 7$. Vậy không có độ dài móc nào, dù ta định nghĩa chúng thế nào, có thể cho một công thức tích cho mọi hình dạng lệch.

## Một tổng các tích

Năm 2014, Naruse công bố điều thay thế cho tích: một tổng các tích của các độ dài móc thông thường của $\lambda$. Các số hạng ứng với một số tập ô nhất định, các tập ô này bắt đầu là $\mu$ và dịch chuyển dần trong $\lambda$.

::: definition def:ptab-excited (Biểu đồ kích thích) {lean="none: Mathlib không có biểu đồ lệch"}
Cho $\mu \subseteq \lambda$. Cho $D$ là một tập ô của $\lambda$, và cho $(i, j) \in D$ là một ô sao cho $(i + 1, j)$, $(i, j + 1)$ và $(i + 1, j + 1)$ nằm trong $\lambda$ và không nằm trong $D$. Một bước kích thích thay $(i, j)$ bằng $(i + 1, j + 1)$. Một **biểu đồ kích thích** (excited diagram) của $\mu$ trong $\lambda$ là một tập ô nhận được từ $\mu$ bằng hữu hạn bước kích thích, hoặc không bằng bước nào.
:::

@fig:ptab-excited cho thấy mọi biểu đồ kích thích trong một trường hợp.

::: figure fig:ptab-excited {fig=d6-ptab-excited width=1.0}
Năm biểu đồ kích thích của $\mu = (2, 1)$ trong $\lambda = (4, 3, 2, 1)$, được tô màu. Mỗi mũi tên là một bước kích thích. Các ô nằm ngoài mỗi biểu đồ ghi độ dài móc của chúng trong $\lambda$, và số bên dưới là tích của các độ dài móc này.
:::

::: theorem thm:ptab-naruse (Công thức Naruse, chỉ phát biểu) {lean="none: Mathlib không có bảng Young lệch; chỉ phát biểu, không chứng minh"}
Cho $\mu \subseteq \lambda$, và đặt $N = \lvert \lambda/\mu \rvert$. Khi đó

$$
f^{\lambda/\mu} = N! \sum_D \; \prod_{c \in \lambda \setminus D} \frac{1}{h(c)} ,
$$ {#eq:ptab-naruse}

trong đó $D$ chạy trên các biểu đồ kích thích của $\mu$ trong $\lambda$, và $h(c)$ là độ dài móc của $c$ trong $\lambda$.
:::

Ta không chứng minh định lý này ở đây, và không có chứng minh nào trong cuốn sách này dùng nó. Morales, Pak và Panova phát biểu nó thành Định lý 1.2 của [@moralespakpanova2018] và đưa ra một chứng minh đại số và một chứng minh tổ hợp. Với $\mu = \emptyset$, biểu đồ kích thích duy nhất là $\emptyset$, và công thức là công thức độ dài móc.

::: example ex:ptab-naruse (Hai tổng nhỏ) {lean="none: một ví dụ tính cụ thể"}
Cho $\lambda = (2, 2)$ và $\mu = (1)$. Các độ dài móc của $\lambda$ là $3, 2$ và $2, 1$. Các biểu đồ kích thích là $\{(1, 1)\}$ và $\{(2, 2)\}$. Vậy

$$ f^{(2, 2)/(1)} = 3! \left( \frac{1}{2 \cdot 2 \cdot 1} + \frac{1}{3 \cdot 2 \cdot 2} \right) = 6 \cdot \frac{1}{3} = 2 . $$

Với $\sigma_4 = (4, 3, 2, 1)/(2, 1)$, năm tích của @fig:ptab-excited là $27, 135, 135, 675$ và $1575$, và

$$ 7! \left( \frac{1}{27} + \frac{2}{135} + \frac{1}{675} + \frac{1}{1575} \right) = 5040 \cdot \frac{17}{315} = 272 . $$

Số nguyên tố 17 đến từ tổng, chứ không đến từ số hạng nào của tổng.
:::

@exr:ptab-naruse-strip chứng minh công thức cho các hình dạng lệch chạy dọc theo toàn bộ biên dưới bên phải của $\lambda$. Các hình dạng $\sigma_m$ thuộc loại này, với $\lambda = (m, m - 1, \dots, 1)$.

::: check chk:ptab-skew-counting
1. Tìm hoán vị $w$ của bảng Young chuẩn có hình dạng $\sigma_3$ với các hàng $\cdot\, 1\, 4$, $2\, 5$ và $3$.
2. Tìm mọi biểu đồ kích thích của $(1)$ trong $(3, 3)$, và tính $f^{(3, 3)/(1)}$ bằng công thức Naruse.
3. Vì sao $\mu = \lambda$ chỉ có một biểu đồ kích thích? Khi đó công thức nói gì?
:::
