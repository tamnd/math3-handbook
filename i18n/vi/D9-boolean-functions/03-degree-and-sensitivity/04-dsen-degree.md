---
title: "Bậc"
source: content/D9-boolean-functions/03-degree-and-sensitivity/04-dsen-degree.md
source_hash: "ce43edbf"
translator: agent
reviewed_by: ""
---

Cho $f$ bằng $-1$ khi cả ba bit bằng nhau và bằng $1$ trong trường hợp ngược lại. Có đúng 2 trong 8 điểm có ba tọa độ bằng nhau, và tại đó các tích $x_1 x_2$, $x_1 x_3$ và $x_2 x_3$ đều bằng $1$. Tại các điểm khác, một trong ba tích bằng $1$ và hai tích bằng $-1$. Vậy

$$ f(x) = \frac{1}{2} - \frac{1}{2} \big( x_1 x_2 + x_1 x_3 + x_2 x_3 \big) , $$

và công thức này cho $\frac{1}{2} - \frac{3}{2} = -1$ và $\frac{1}{2} + \frac{1}{2} = 1$. Đa thức có bậc 2, nhưng một cây quyết định phải đọc cả ba bit: sau hai câu trả lời bằng nhau, bit thứ ba quyết định. Vậy bậc có thể nhỏ hơn độ sâu. Các hệ số là bội của $\frac{1}{2}$. Mục này chỉ ra rằng tính nguyên như vậy là quy luật chung, và rút ra từ đó một hệ quả mạnh.

::: definition def:dsen-degree (Bậc Fourier) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
**Bậc Fourier** $\deg f$ của một hàm khác không $f \colon \{-1, 1\}^n \to \mathbb{R}$ là kích thước $|S|$ lớn nhất có $\hat{f}(S) \ne 0$. Với hàm không, ta đặt $\deg 0 = 0$.
:::

Đây là bậc của @sec:wcub-expansion, tức là bậc của đa thức đa tuyến tính của $f$. Một hằng số khác không có bậc 0. Một hàm Boole có bậc từ $0$ đến $n$, và nó có bậc 0 chỉ khi nó là hàm hằng. Một tọa độ $i$ là *thiết yếu* đối với $f$, hay $f$ *phụ thuộc* vào $i$, nếu $f(x^{\oplus i}) \ne f(x)$ với một $x$ nào đó. Số tọa độ thiết yếu của một hàm bậc $d$ có thể lớn hơn $d$ rất nhiều: hàm chọn có bậc 2 và ba tọa độ thiết yếu.

## Tính rời rạc của các hệ số

::: proposition prop:dsen-granularity (Các hệ số có mẫu là lũy thừa của 2) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $f$ là một hàm Boole có $\deg f = d \ge 1$. Khi đó mỗi hệ số $\hat{f}(S)$ là một bội nguyên của $2^{1-d}$. Hơn nữa $\mathbf{I}[f] \le d$.
:::

::: proof
Kế hoạch: viết $f$ theo các bit $0$ và $1$, khi đó đa thức có các hệ số nguyên. Sau đó đổi lại sang các dấu, và khi đó mỗi biến của một đơn thức làm xuất hiện một thừa số $\frac{1}{2}$.

Đặt $w_i = \frac{1}{2}(1 - x_i)$, nên $w_i = 1$ khi $x_i = -1$ và $w_i = 0$ khi $x_i = 1$, và đặt $F = \frac{1}{2}(1 - f)$, với các giá trị $0$ và $1$. Với một điểm $a \in \{0, 1\}^n$, hàm chỉ thị của $a$ là tích của các thừa số $w_i$ với $a_i = 1$ và $1 - w_i$ với $a_i = 0$. Vậy

$$ F = \sum_{a} F(a) \prod_{i \colon a_i = 1} w_i \prod_{i \colon a_i = 0} (1 - w_i) = \sum_{T \subseteq [n]} c_T \prod_{i \in T} w_i , $$

sau khi ta nhân ra. Các tích có hệ số nguyên, nên mỗi $c_T$ là một số nguyên.

Tiếp theo ta chỉ ra $c_T = 0$ với $|T| > d$. Khai triển của $F = \frac{1}{2} - \frac{1}{2} f$ theo các $x_i$ có bậc không quá $d$. Thay $x_i = 1 - 2 w_i$ vào đó và nhân ra. Ta được một đa thức đa tuyến tính thứ hai theo các $w_i$, bậc không quá $d$, có cùng các giá trị với $F$ trên $\{0, 1\}^n$. Hai đa thức đa tuyến tính theo các $w_i$ có cùng các giá trị trên $\{0, 1\}^n$ thì bằng nhau. Thật vậy, thay $w_i = \frac{1}{2}(1 - x_i)$ vào hiệu của chúng; ta được một đa thức đa tuyến tính theo các $x_i$ bằng $0$ trên hình lập phương, và theo @thm:wcub-expansion nó là đa thức không. Phép thế có phép thế ngược $x_i = 1 - 2 w_i$, nên nó biến một đa thức khác không thành một đa thức khác không, và hiệu bằng $0$. Vậy $c_T = 0$ với $|T| > d$.

Bây giờ quay lại các dấu. Với mỗi $T$,

$$ \prod_{i \in T} w_i = 2^{-|T|} \prod_{i \in T} (1 - x_i) = 2^{-|T|} \sum_{U \subseteq T} (-1)^{|U|} \chi_U . $$

Gom các số hạng tại $\chi_S$: $\hat{F}(S) = (-1)^{|S|} \sum_{T \supseteq S, |T| \le d} c_T 2^{-|T|}$, một bội nguyên của $2^{-d}$. Cuối cùng $f = 1 - 2F$. Với $S \ne \emptyset$ ta được $\hat{f}(S) = -2 \hat{F}(S)$, một bội của $2^{1-d}$. Với $S = \emptyset$ ta được $\hat{f}(\emptyset) = 1 - 2 \hat{F}(\emptyset)$, và $1$ là một bội của $2^{1-d}$ vì $d \ge 1$.

Với khẳng định thứ hai, @prop:infl-fourier và đẳng thức Parseval @thm:wcub-parseval cho $\mathbf{I}[f] = \sum_S |S| \hat{f}(S)^2 \le d \sum_S \hat{f}(S)^2 = d$.
:::

Chứng minh còn cho thấy nhiều hơn thế: theo các bit $0$ và $1$, $F$ có cùng bậc $d$ như $f$ có theo các dấu. Với $|S| = d$, công thức cho $\hat{F}(S) = (-1)^d 2^{-d} c_S$, nên có một $c_S$ với $|S| = d$ khác $0$. Vậy ta đo bậc trong cách mã hóa nào cũng không quan trọng.

Điều kiện $d \ge 1$ là cần thiết: hằng số $1$ có bậc 0 và hệ số $1$, số này không phải là bội của $2^{1-0} = 2$. Điều kiện $f$ là hàm Boole cũng cần thiết: hàm $\frac{1}{3} x_1$ có bậc 1 và một hệ số không phải là bội của $1$. Với các ví dụ, $\mathrm{Maj}_3$ có bậc 3 và các hệ số $\pm \frac{1}{2}$, là các bội của $\frac{1}{4}$. Hàm địa chỉ trên $2 + 4$ bit có bậc 3 và các hệ số $\pm \frac{1}{4}$ (@exr:wcub-address), là các bội của $\frac{1}{4}$.

## Ít tọa độ thiết yếu

Công cụ thứ hai là một bổ đề về các đa thức khác không: một đa thức bậc thấp không thể triệt tiêu trên gần hết hình lập phương.

::: lemma lem:dsen-nonzero (Một đa thức khác không nhận giá trị khác không tại nhiều điểm) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $p \colon \{-1, 1\}^n \to \mathbb{R}$ là một hàm khác không có bậc không quá $d$. Khi đó $\Pr_x[p(x) \ne 0] \ge 2^{-d}$.
:::

::: proof
Ta quy nạp theo $n$, cho mọi $d$ cùng một lúc. Với $n = 0$, hàm $p$ là một hằng số khác không, và xác suất là $1 \ge 2^{-d}$.

Cho $n \ge 1$. Gom các số hạng của khai triển của $p$ có chứa và không chứa $x_n$: $p = x_n q + r$, trong đó $q$ và $r$ là các đa thức theo $x_1, \dots, x_{n-1}$, với $\deg r \le d$, và $\deg q \le d - 1$ nếu $d \ge 1$. Nếu $d = 0$ thì $q = 0$. Cố định $x_n = 1$ cho $r + q$, và cố định $x_n = -1$ cho $r - q$. Mỗi giá trị của $x_n$ có xác suất $\frac{1}{2}$, nên

$$ \Pr[p \ne 0] = \frac{1}{2} \Pr[r + q \ne 0] + \frac{1}{2} \Pr[r - q \ne 0] . $$

Cả $r + q$ và $r - q$ đều có bậc không quá $d$, và chúng không cùng bằng $0$, vì khi đó $q = r = 0$ và $p = 0$. Nếu cả hai đều khác không thì theo giả thiết quy nạp mỗi xác suất ít nhất bằng $2^{-d}$, và trung bình của chúng cũng vậy. Nếu $r - q = 0$ thì $d \ge 1$, vì với $d = 0$ hai hàm này bằng nhau. Khi đó $r + q = 2q$ khác không và có bậc không quá $d - 1$. Theo giả thiết quy nạp, xác suất để nó khác không ít nhất bằng $2^{1-d}$, và một nửa của số đó là $2^{-d}$. Trường hợp $r + q = 0$ cũng vậy, với $r - q = -2q$.
:::

Cận này là chặt: $\prod_{i=1}^d \frac{1}{2}(1 - x_i)$ có bậc $d$ và chỉ khác không tại $2^{n-d}$ điểm có $x_1 = \dots = x_d = -1$.

Cho định lý tiếp theo, ta dùng đạo hàm của @def:infl-derivative, $D_i f(x) = \frac{1}{2} \big( f(x^{i \to 1}) - f(x^{i \to -1}) \big)$. Trong khai triển, các số hạng $\hat{f}(S) \chi_S$ với $i \notin S$ triệt tiêu nhau trong hiệu này, và các số hạng với $i \in S$ cho

$$ D_i f = \sum_{S \ni i} \hat{f}(S) \, \chi_{S \setminus \{i\}} . $$ {#eq:dsen-derivative}

::: theorem thm:dsen-nisan-szegedy (Nisan và Szegedy) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Cho $f$ là một hàm Boole bậc $d \ge 1$. Khi đó mỗi độ ảnh hưởng $\operatorname{Inf}_i[f]$ hoặc bằng $0$ hoặc ít nhất bằng $2^{1-d}$, và $f$ có không quá $d \, 2^{d-1}$ tọa độ thiết yếu.
:::

::: proof
Với $f$ là hàm Boole, đạo hàm $D_i f$ nhận các giá trị $0$ và $\pm 1$, và $D_i f(x) \ne 0$ khi và chỉ khi $i$ nhạy tại $x$. Vậy $\operatorname{Inf}_i[f] = \Pr_x[D_i f(x) \ne 0]$ theo @def:infl-influence. Theo @eq:dsen-derivative, $D_i f$ có bậc không quá $d - 1$. Nếu $i$ là tọa độ thiết yếu thì $D_i f$ khác không, và @lem:dsen-nonzero cho $\operatorname{Inf}_i[f] \ge 2^{1-d}$. Nếu $f$ có $r$ tọa độ thiết yếu thì

$$ r \, 2^{1-d} \le \sum_i \operatorname{Inf}_i[f] = \mathbf{I}[f] \le d $$

theo @prop:dsen-granularity. Vậy $r \le d \, 2^{d-1}$.
:::

Với $d = 1$, cận bằng 1: một hàm Boole bậc 1 phụ thuộc vào một tọa độ. Với $d = 2$, cận bằng 4, và hàm $\frac{1}{2}(x_1 x_2 + x_1 x_3 + x_2 x_4 - x_3 x_4)$ bậc 2 phụ thuộc vào cả bốn tọa độ. Hàm địa chỉ trên $2 + 4$ bit có bậc 3 và 6 tọa độ thiết yếu, còn cận là $3 \cdot 4 = 12$.

Cận này tốt đến mức nào? Hàm địa chỉ trên $k + 2^k$ bit là $\sum_a 1_{\{a\}}(x) \, y_a$, lấy tổng theo $2^k$ địa chỉ $a$. Mỗi số hạng có bậc $k + 1$, với một hệ số bậc cao nhất $\pm 2^{-k}$ tại tập tọa độ riêng của nó, nên hàm có bậc $d = k + 1$ và $k + 2^{k}$ tọa độ thiết yếu. Số này lớn hơn $2^{d-1}$. Vậy cỡ $2^d$ là đúng, và chỉ còn thừa số $d$ là chưa rõ. J. Chiarelli, P. Hatami và M. Saks đã bỏ được thừa số đó: mọi hàm Boole bậc $d$ có không quá $6.614 \cdot 2^d$ tọa độ thiết yếu [@chiarellihatamisaks2020]. Cuốn sách này không chứng minh kết quả đó.

Chương trình của chúng ta kiểm tra định lý và cận $\operatorname{Inf}_i[f] \ge 2^{1-d}$ với mọi hàm Boole trên không quá 4 bit và với các hàm ngẫu nhiên trên 5 và 6 bit.

::: check chk:dsen-degree

1. Tìm bậc của $\mathrm{AND}_3$ và kiểm tra rằng các hệ số của nó là bội của $2^{1-3}$.
2. Một hàm Boole trên 10 bit có thể có bậc 2 và phụ thuộc vào 5 tọa độ không?
3. Kiểm tra @lem:dsen-nonzero với $p = x_1 + x_2$, bậc 1.
:::
