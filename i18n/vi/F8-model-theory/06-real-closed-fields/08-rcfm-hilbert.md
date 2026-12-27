---
title: "Bài toán thứ mười bảy của Hilbert"
source: content/F8-model-theory/06-real-closed-fields/08-rcfm-hilbert.md
source_hash: "9cadbc40"
translator: agent
reviewed_by: ""
---

Một đa thức là tổng các bình phương của những đa thức thì không bao giờ âm. Mệnh đề đảo là sai với hai biến, và trong bài toán thứ mười bảy của mình, Hilbert hỏi liệu các bình phương của những hàm hữu tỉ có đủ hay không. Năm 1927, Artin trả lời là “Có”. Với định lý Tarski, câu trả lời chỉ cần vài dòng.

## Câu trả lời của Artin

::: theorem thm:rcfm-hilbert (Artin)
Cho $R$ là một trường đóng thực, và giả sử $f \in R[x_1, \dots, x_n]$ thỏa mãn $f(a) \geq 0$ với mọi $a \in R^n$. Khi đó $f$ là một tổng các bình phương trong trường $R(x_1, \dots, x_n)$ các hàm hữu tỉ. Nếu $R = \mathbb{R}$ và $f$ có các hệ số hữu tỉ thì $f$ là một tổng các bình phương trong $\mathbb{Q}(x_1, \dots, x_n)$.
:::

::: proof
Đặt $K = R(x_1, \dots, x_n)$. Trường này có đặc số $0$. Theo @cor:rcfm-positive, chỉ cần chỉ ra $f \geq 0$ trong mỗi thứ tự của $K$. Giả sử có một thứ tự $<$ của $K$ với $f < 0$. Trên $R$, đó là thứ tự duy nhất của $R$ (@cor:rcfm-intermediate). Gọi $S$ là một bao đóng thực của $(K, <)$ (@thm:rcfm-real-closure). Khi đó $R \subseteq S$ xét như các trường sắp thứ tự, và các phần tử $x_1, \dots, x_n$ của $S$ thỏa mãn $f(x_1, \dots, x_n) < 0$. Vậy công thức $\exists y_1 \dots \exists y_n \, f(y_1, \dots, y_n) < 0$, với các hệ số của $f$ làm tham số, đúng trong $S$. Theo phần 2 của @cor:rcfm-decidable, ta có $R \preccurlyeq S$, nên công thức này đúng trong $R$. Điều này mâu thuẫn với giả thiết.

Với khẳng định thứ hai, lấy $K = \mathbb{Q}(x_1, \dots, x_n)$ và một thứ tự với $f < 0$. Trên $\mathbb{Q}$, đó là thứ tự thông thường, vì $\mathbb{Q}$ chỉ có một thứ tự. Nhân $f$ với một số nguyên dương để các hệ số trở thành số nguyên. Khi đó $\exists y \, f(y) < 0$ là một câu của $\mathcal{L}_{\mathrm{or}}$ đúng trong một bao đóng thực của $(K, <)$. Theo phần 1 của @cor:rcfm-decidable, câu này đúng trong $\mathbb{R}$, và ta lại có mâu thuẫn.
:::

Câu hỏi mà định lý trả lời là **bài toán thứ mười bảy của Hilbert**: có phải mỗi đa thức thực không âm trên $\mathbb{R}^n$ là một tổng các bình phương của những hàm hữu tỉ không? Chứng minh không đưa ra công thức nào cho các bình phương. Chứng minh dùng bổ đề Zorn hai lần, một lần cho thứ tự và một lần cho bao đóng thực. Định lý không còn đúng với một trường sắp thứ tự có nhiều hơn một thứ tự. Trong $\mathbb{Q}(\sqrt{2})$ với thứ tự thông thường, hằng số $\sqrt{2}$ là dương, nhưng không phải là một tổng các bình phương, vì $\sqrt{2}$ là âm trong thứ tự kia.

## Một đa thức không phải là tổng các bình phương

::: proposition prop:rcfm-motzkin (Đa thức Motzkin)
Đặt $M = x^4 y^2 + x^2 y^4 - 3 x^2 y^2 + 1$. Khi đó $M(a, b) \geq 0$ với mọi $a, b$ trong một trường đóng thực, nhưng $M$ không phải là một tổng các bình phương trong $\mathbb{R}[x, y]$.
:::

::: proof
Ta có đồng nhất thức
$$ M \cdot (x^2 + y^2)^2 = x^2 y^2 (x^2 + y^2 + 1)(x^2 + y^2 - 2)^2 + (x^2 - y^2)^2 , $$
mà ta đã kiểm tra bằng cách khai triển hai vế với một chương trình. Vế phải là $\geq 0$ tại mọi điểm. Vậy $M(a, b) \geq 0$ nếu $(a, b) \neq (0, 0)$, và $M(0, 0) = 1$.

Giả sử $M = \sum_i g_i^2$ với $g_i \in \mathbb{R}[x, y]$. Gọi $d$ là bậc lớn nhất của các $g_i$. Phần bậc $2d$ của $\sum_i g_i^2$ là tổng các bình phương của các phần bậc $d$ của các $g_i$. Một tổng các bình phương của những đa thức thực chỉ bằng $0$ khi mỗi đa thức ấy bằng $0$, nên phần này khác $0$, và $2d \leq 6$. Vậy mỗi $g_i$ có bậc không quá $3$. Đặt $y = 0$. Khi đó $\sum_i g_i(x, 0)^2 = M(x, 0) = 1$, và cùng lập luận ấy cho thấy mỗi $g_i(x, 0)$ là một hằng số. Vậy không có $g_i$ nào chứa một đơn thức $x^k$ với $k \geq 1$, và tương tự, không có $g_i$ nào chứa $y^k$ với $k \geq 1$. Các đơn thức còn lại có bậc không quá $3$ là $1$, $xy$, $x^2 y$ và $x y^2$. Vậy
$$ g_i = a_i + xy \, h_i , \qquad h_i = b_i + c_i x + d_i y . $$
Trong $g_i^2 = a_i^2 + 2 a_i \, xy \, h_i + x^2 y^2 h_i^2$, đơn thức $x^2 y^2$ chỉ xuất hiện trong hạng tử cuối cùng, với hệ số $b_i^2$. Vậy hệ số của $x^2 y^2$ trong $\sum_i g_i^2$ là $\sum_i b_i^2 \geq 0$. Trong $M$, hệ số này là $-3$.
:::

Đồng nhất thức trên cũng viết $M$ thành một tổng của bốn bình phương của những hàm hữu tỉ:
$$ M = \left( \frac{x^2 y \, (x^2 + y^2 - 2)}{x^2 + y^2} \right)^2 + \left( \frac{x y^2 \, (x^2 + y^2 - 2)}{x^2 + y^2} \right)^2 + \left( \frac{x y \, (x^2 + y^2 - 2)}{x^2 + y^2} \right)^2 + \left( \frac{x^2 - y^2}{x^2 + y^2} \right)^2 . $$
Điều này phù hợp với @thm:rcfm-hilbert, và mẫu số chỉ bằng không tại gốc tọa độ.

@fig:rcfm-motzkin cho thấy đồ thị của $M$.

::: figure fig:rcfm-motzkin {fig=f8-rcfm-motzkin width=0.7}
Đồ thị của đa thức Motzkin $M(x, y)$ trên hình vuông $-1.5 \leq x, y \leq 1.5$, được tính trên một lưới. Đồ thị chạm mặt phẳng $z = 0$ tại bốn điểm $(\pm 1, \pm 1)$, và $M(0, 0) = 1$. Các chấm đánh dấu điểm $(0, 0, 1)$ và ba trong bốn không điểm. Không điểm $(1, -1)$ bị che khuất sau góc phía trước. Mặt này được cắt ở độ cao $z = 2.5$, nên hình vẽ bỏ qua các phần dốc gần các góc của hình vuông.
:::

## Số bình phương

Cần bao nhiêu bình phương? Pfister tìm ra một cận chỉ phụ thuộc vào số biến.

::: theorem thm:rcfm-pfister (Pfister)
Giả sử $f \in \mathbb{R}[x_1, \dots, x_n]$ thỏa mãn $f(a) \geq 0$ với mọi $a \in \mathbb{R}^n$. Khi đó $f$ là tổng của không quá $2^n$ bình phương trong $\mathbb{R}(x_1, \dots, x_n)$.
:::

Ta phát biểu định lý này mà không chứng minh [@pfister1967]. Chứng minh dùng lý thuyết các dạng toàn phương. Với đa thức Motzkin, $n = 2$ và cận là $4$, bằng số bình phương ở trên.

Tập C32, đang được lên kế hoạch, tìm các tổng bình phương của những đa thức bằng quy hoạch nửa xác định. Phương pháp ấy không thể viết chính $M$ thành một tổng các bình phương của những đa thức. Nhưng phương pháp ấy làm được việc này với $(x^2 + y^2)^2 M$, như đồng nhất thức trên cho thấy. Tập F18, cũng đang được lên kế hoạch, nghiên cứu các cấu trúc lớn hơn trên $\mathbb{R}$, chẳng hạn trường với hàm mũ. Chương 13 trình bày hình học của các tập định nghĩa được của chương này trong một khung cảnh tổng quát hơn, đó là các cấu trúc o-cực tiểu.

::: check chk:rcfm-hilbert

1. Viết $x^2 - 2xy + 2y^2$ và $x^4 + 1$ thành các tổng bình phương của những đa thức trên $\mathbb{R}$.
2. Chỉ ra rằng $M(1, 1) = 0$, và rằng $(1, 1)$ là một điểm tại đó $M$ đạt giá trị nhỏ nhất.
3. Chứng minh của @thm:rcfm-hilbert dùng ở đâu giả thiết $R$ là đóng thực, chứ không chỉ là một trường sắp thứ tự?
:::
