---
title: "Phản hồi không giúp ích"
source: content/P5-information-theory/08-fano-converse/05-cnvs-feedback.md
source_hash: "6fad4013"
translator: agent
reviewed_by: ""
---

Bây giờ bên gửi có thể quan sát bên nhận. Sau mỗi lần dùng kênh, bên gửi biết ngay chữ cái đầu ra mà không có sai số. Đây là phản hồi tốt nhất mà ta có thể nghĩ ra. Đầu vào tiếp theo có thể phụ thuộc vào thông điệp và vào mọi đầu ra trước đó.

::: definition def:cnvs-feedback (Mã có phản hồi) {lean="none: chưa có trong Mathlib"}
Một **mã có phản hồi** loại $(n, M)$ cho kênh $W$ gồm các hàm
$$ f_1 : \{1, \ldots, M\} \to \mathcal{X} , \qquad f_i : \{1, \ldots, M\} \times \mathcal{Y}^{i-1} \to \mathcal{X} \quad (2 \le i \le n) $$
và một bộ giải mã $g$ từ $\mathcal{Y}^n$ đến $\{0, 1, \ldots, M\}$. Với thông điệp $m$, kênh cho từ đầu ra $y^n$ với xác suất
$$ P(y^n \mid m) = \prod_{i=1}^n W\big( y_i \mid f_i(m, y^{i-1}) \big) . $$ {#eq:cnvs-feedback-law}
Sai số của thông điệp $m$ là xác suất của $g(Y^n) \ne m$, và tốc độ là $R = \frac1n \log M$.
:::

@fig:cnvs-feedback cho thấy vòng lặp này. Công thức trên là ý nghĩa của từ “không nhớ” đối với một kênh có phản hồi: khi biết mọi điều đã xảy ra trước đó, lần dùng thứ $i$ tuân theo hàng của đầu vào của lần đó. Các số $P(y^n \mid m)$ lập thành một phân phối. Để thấy điều này, trước hết hãy lấy tổng theo $y_n$, biến chỉ có mặt trong thừa số cuối cùng, sau đó theo $y_{n-1}$, và cứ thế tiếp tục. Một mã không có phản hồi là trường hợp đặc biệt trong đó $f_i$ bỏ qua các đầu ra.

::: figure fig:cnvs-feedback {fig=p5-cnvs-feedback width=1.0}
Một mã có phản hồi. Mỗi chữ cái đầu ra quay trở lại bộ mã hóa, và bộ mã hóa dùng mọi đầu ra trước đó để chọn chữ cái đầu vào tiếp theo.
:::

Trong Chương 7, cận $I(X^n; Y^n) \le nC$ cần một kênh không có phản hồi. Khi có phản hồi, cận này có thể sai.

::: example ex:cnvs-false-information (Nhiều thông tin hơn mức dung lượng cho phép)
Lấy kênh nhị phân đối xứng với nhiễu $\varepsilon = 0.25$ và hai lần dùng, nên $2C = 2 (1 - h(0.25)) = 0.377$. Cho $X_1$ là một bit cân đối và $X_2 = Y_1$. Khi đó $H(Y^2) = 1 + h(0.25)$. Khi biết $X^2$, ta biết chữ cái $Y_1 = X_2$, và $Y_2$ là một bản sao có nhiễu của $X_2$, nên $H(Y^2 \mid X^2) = h(0.25)$. Do đó $I(X^2; Y^2) = 1$.

Số này lớn hơn $2C$ rất nhiều, nhưng không có ích cho ai cả. Từ đầu vào chứa nhiễu của lần dùng thứ nhất, và “thông tin về đầu vào” tính cả nhiễu này. Về thông điệp $X_1$, đầu ra chỉ biết $I(X_1; Y^2) = I(X_1; Y_1) = 0.189$ bit.
:::

Vậy ta phải theo dõi thông điệp chứ không phải từ đầu vào.

::: theorem thm:cnvs-feedback (Phản hồi không làm tăng dung lượng) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với dung lượng $C$. Mỗi mã có phản hồi loại $(n, M)$ với $M \ge 2$ và tốc độ $R$ có sai số trung bình ít nhất là
$$ 1 - \frac CR - \frac1{nR} . $$
:::

::: proof
Giả sử thông điệp $m$ có phân phối đều, gọi $Y^n$ là từ đầu ra và đặt $X_i = f_i(m, Y^{i-1})$. Quy tắc dây chuyền (@thm:mutu-chain-rule) cùng với @eq:mutu-conditional-forms cho
$$ I(m; Y^n) = \sum_{i=1}^n I(m; Y_i \mid Y^{i-1}) = \sum_{i=1}^n \big( H(Y_i \mid Y^{i-1}) - H(Y_i \mid m, Y^{i-1}) \big) . $$ {#eq:cnvs-feedback-chain}
Cố định $i$. Nếu thông điệp là $m$ và các đầu ra trước đó là $y^{i-1}$, thì $Y_i$ có phân phối $W_x$ với $x = f_i(m, y^{i-1})$. Vậy entropy cuối cùng là một trung bình của các số $H(W_x)$. Trong trung bình này, chữ cái $x$ có trọng số $\mathbb{P}(X_i = x)$. Do đó
$$ H(Y_i \mid m, Y^{i-1}) = \sum_{x \in \mathcal{X}} \mathbb{P}(X_i = x) H(W_x) = H(Y_i \mid X_i) , $$
vì $\mathbb{P}(X_i = x, Y_i = y) = \mathbb{P}(X_i = x) W(y \mid x)$, theo cùng tổng đó. Ta cũng có $H(Y_i \mid Y^{i-1}) \le H(Y_i)$ theo @thm:entr-conditioning. Vậy
$$ I(m; Y^n) \le \sum_{i=1}^n \big( H(Y_i) - H(Y_i \mid X_i) \big) = \sum_{i=1}^n I(X_i; Y_i) \le n C . $$
Phép đoán được tạo ra từ $Y^n$, và @cor:cnvs-uniform-guess kết thúc chứng minh như trong @thm:cnvs-weak-converse.
:::

Những gì bên nhận nói ra không phải là tin mới đối với chính bên nhận. Chứng minh nói điều này bằng ký hiệu: những gì đã đến nơi thì không thể gửi lại lần nữa, và mỗi lần dùng mới mang đến không quá $C$ bit.

## Phản hồi có ích cho việc gì

Phản hồi có thể làm cho một mã đơn giản hơn nhiều. Đối với kênh xóa có xác suất mất $\alpha$, bên gửi thấy mỗi lần mất. Vậy có một kế hoạch hiển nhiên. Gửi một bit lặp đi lặp lại cho đến khi bit đó đến nơi, rồi lấy bit tiếp theo. Bên nhận biết các bit mà không có sai số nào.

Số $T$ lần dùng kênh cho một bit có phân phối $\mathbb{P}(T = t) = \alpha^{t-1} (1 - \alpha)$ với $t \ge 1$. Đây là [[geometric-distribution|phân phối hình học]] với tham số $1 - \alpha$, và trung bình của phân phối này là $\frac1{1 - \alpha}$. Với $\alpha = 0.4$, tính trung bình, một bit cần 1.667 lần dùng. Vậy 600 bit cần trung bình 1000 lần dùng, và đây chính xác là dung lượng $1 - \alpha = 0.6$. Kế hoạch này không cần bảng từ mã nào và không cần tìm kiếm. @exr:cnvs-erasure-feedback biến kế hoạch này thành một mã có độ dài cố định.

Khi không có phản hồi, bên gửi không biết những bit nào bị mất. Khi đó một mã tốt phải bảo vệ mọi bit cùng một lúc, và việc xây dựng mã đó thật sự tốn công sức.

Phản hồi cũng có thể làm thay đổi những con số khác ngoài dung lượng. Năm 1956 Shannon phát hiện rằng dung lượng không sai số có thể tăng khi có phản hồi, trong khi dung lượng của một kênh không nhớ vẫn giữ nguyên [@shannon1956]. Còn đối với các kênh có nhớ, chính dung lượng cũng có thể tăng. Từ các đầu ra đầu tiên, bên gửi có thể biết kênh đang ở trạng thái nào, và @exr:cnvs-state-feedback tính một trường hợp như vậy.

::: check chk:cnvs-feedback
1. Trong @ex:cnvs-false-information, cho $\varepsilon = 0$. So sánh $I(X^2; Y^2)$ với $2C$.
2. Một kênh biến mỗi chữ cái thành một chữ cái ngẫu nhiên không phụ thuộc vào đầu vào. Phản hồi có thể giúp ích không?
3. Với kênh xóa có $\alpha = 0.4$, tỉ lệ các bit cần hơn ba lần dùng là bao nhiêu?
4. Phản hồi đến muộn: trước lần dùng thứ $i$, bên gửi chỉ biết $Y^{i-5}$. Định lý có còn đúng không?
:::
