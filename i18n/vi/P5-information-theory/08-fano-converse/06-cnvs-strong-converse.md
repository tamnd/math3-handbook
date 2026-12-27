---
title: "Phần đảo mạnh"
source: content/P5-information-theory/08-fano-converse/06-cnvs-strong-converse.md
source_hash: "7b1d4099"
translator: agent
reviewed_by: ""
---

Phần đảo yếu vẫn để ngỏ một khả năng. Với tốc độ 0.6, phần đảo yếu cho phép một mã đúng trong 88 phần trăm số khối. Với độ dài khối lớn thì không có mã nào như vậy, và một phép đếm các tập chỉ ra vì sao.

Lấy kênh nhị phân đối xứng với nhiễu 0.1 và $n = 1000$. Với một từ mã cố định, khoảng 100 bit bị thay đổi, và một từ đầu ra với đúng 100 bit bị thay đổi có xác suất $0.1^{100} \cdot 0.9^{900} = 2^{-469}$. Vậy một bộ giải mã đúng trong một phần đáng kể các trường hợp cần khoảng $2^{469}$ từ trong mỗi tập $D_m$. Các tập này rời nhau và chỉ có $2^{1000}$ từ. Số từ đó đủ cho khoảng $2^{531}$ thông điệp. Một mã với tốc độ 0.6 có $2^{600}$ thông điệp, nên tính trung bình mỗi tập có không quá $2^{400}$ từ. Đó là một phần rất nhỏ của số từ mà mỗi tập cần.

@fig:cnvs-decoder vẽ hai trường hợp này. Chứng minh làm cho phép đếm trở nên chính xác, và thay số từ bằng một trọng số. Với một kênh tổng quát, trọng số thích hợp là phân phối tích của $q^*$, phân phối đầu ra chung của mọi phân phối đầu vào tốt nhất (@cor:cpty-minimax).

::: figure fig:cnvs-decoder {fig=p5-cnvs-decoder width=1.0 panels=2}
Không gian của mọi từ đầu ra, được cắt thành các tập rời nhau $D_m$. Các hình tròn là những đầu ra dễ xảy ra của các từ mã. Bên trái: ít thông điệp, và mỗi hình tròn nằm vừa trong tập của nó. Bên phải: quá nhiều thông điệp, và mỗi tập chỉ phủ một phần nhỏ của hình tròn tương ứng. Trong hình bên phải, một hình tròn và tập của hình tròn đó được đánh dấu.
:::

Với một chữ cái $x$ và một đầu ra $y$ có $W(y \mid x) > 0$, đặt
$$ i(x; y) = \log \frac{W(y \mid x)}{q^*(y)} . $$ {#eq:cnvs-density}
Ở đây $q^*(y) > 0$, vì một phân phối tốt nhất đạt đến mỗi đầu ra có thể xảy ra (@sec:cpty-kkt). Nếu $Y$ có phân phối $W_x$, thì trung bình của $i(x; Y)$ là $D(W_x \,\Vert\, q^*)$, và theo @cor:cpty-minimax, trung bình này không vượt quá $C$. Gọi $V$ là phương sai lớn nhất của $i(x; Y)$ theo $W_x$, xét trên mọi chữ cái $x$. Với nhiễu 0.1, phân phối $q^*$ là phân phối đều. Giá trị của $i$ là $\log 1.8 = 0.848$ cho một bit đúng và $\log 0.2 = -2.322$ cho một bit sai. Vậy trung bình là 0.531 và $V = 0.09 \cdot (\log 9)^2 = 0.904$ với cả hai chữ cái.

::: theorem thm:cnvs-strong-converse (Phần đảo mạnh) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với dung lượng $C$, và cho $V$ như trên. Với mỗi $\delta > 0$, mỗi mã $(n, M)$ có tốc độ $R$, không có phản hồi, có xác suất thành công trung bình không vượt quá
$$ 2^{-n (R - C - \delta)} + \frac V{n \delta^2} . $$ {#eq:cnvs-strong}
Vậy với một tốc độ cố định $R > C$, sai số trung bình của mọi mã dần tới 1 khi $n \to \infty$.
:::

::: proof
Đặt $Q(y^n) = \prod_i q^*(y_i)$. Với thông điệp $m$, gọi $B_m$ là tập mọi từ đầu ra thỏa mãn
$$ W^n(y^n \mid x^n(m)) > 2^{n (C + \delta)} Q(y^n) . $$ {#eq:cnvs-bad-set}

*Tập $B_m$ hiếm khi xảy ra.* Gửi $m$, và gọi $x_i$ là các chữ cái của $x^n(m)$. Các đầu ra $Y_1, \ldots, Y_n$ độc lập với nhau, và $Y_i$ có phân phối $W_{x_i}$. Chỉ những từ có xác suất dương mới xảy ra, và đối với các từ này @eq:cnvs-bad-set nói rằng $\sum_i i(x_i; Y_i) > n (C + \delta)$. Tổng này có trung bình không vượt quá $nC$ và phương sai không vượt quá $nV$. Vậy tổng này lớn hơn trung bình của nó một lượng hơn $n \delta$, và theo @thm:chebyshev-inequality
$$ W^n(B_m \mid x^n(m)) \le \frac{nV}{(n \delta)^2} = \frac V{n \delta^2} . $$

*Ngoài $B_m$.* Ở ngoài tập này, $W^n(y^n \mid x^n(m)) \le 2^{n (C + \delta)} Q(y^n)$. Ta lấy tổng theo các từ của $D_m$ không thuộc $B_m$:
$$ W^n(D_m \mid x^n(m)) \le \frac V{n \delta^2} + 2^{n (C + \delta)} Q(D_m) . $$
Các tập $D_m$ rời nhau, nên các số $Q(D_m)$ có tổng không vượt quá 1. Trung bình trên $M = 2^{nR}$ thông điệp không vượt quá @eq:cnvs-strong.

*Giới hạn.* Cho $R > C$ và đặt $\delta = \frac12 (R - C)$. Cận là $2^{-n (R - C)/2} + \frac{4V}{n (R - C)^2}$, và cận này dần tới 0.
:::

Theo @prop:cnvs-ml, một bộ giải mã dùng thêm sự ngẫu nhiên không tốt hơn, nên cận cũng đúng với bộ giải mã như vậy. Một định lý thuộc loại này, “khi tốc độ lớn hơn dung lượng, sai số dần tới 1”, được gọi là một **phần đảo mạnh**. Vậy đối với các kênh này, dung lượng là một ranh giới rõ nét. Khi tốc độ nhỏ hơn dung lượng, như Chương 9 chỉ ra, sai số tốt nhất dần tới 0, và khi tốc độ lớn hơn dung lượng, sai số tốt nhất dần tới 1.

::: example ex:cnvs-strong-numbers (Dài là dài bao nhiêu?)
Lấy nhiễu 0.1. Với mỗi $n$, ta chọn $\delta$ tốt nhất bằng một chương trình. Các số được làm tròn lên.

| $n$ | $R = 0.6$ | $R = 0.75$ |
| --- | --- | --- |
| 100 | không có cận | 0.343 |
| 1000 | 0.243 | 0.0214 |
| 10000 | 0.0199 | 0.0020 |
| 100000 | 0.0020 | 0.0002 |

Với $R = 0.6$ và $n = 100$, công thức lớn hơn 1 với mỗi $\delta$, nên công thức không cho biết gì. Với $n = 1000$, giá trị tốt nhất của $\delta$ là 0.0625, gần với khe hở $R - C = 0.069$. Khi đó số hạng thứ nhất là 0.011, và phần lớn của cận đến từ bất đẳng thức Chebyshev.
:::

@fig:cnvs-strong cho thấy cận này với ba độ dài. Với các mã dài hơn, chỗ đường cong đi xuống tiến lại gần dung lượng hơn.

::: figure fig:cnvs-strong {fig=p5-cnvs-strong width=1.0}
Cận trên @eq:cnvs-strong cho xác suất thành công trung bình trên kênh nhị phân đối xứng với nhiễu 0.1, với $\delta$ tốt nhất cho mỗi tốc độ. Đường mảnh ứng với $n = 1000$, đường vừa ứng với $n = 10000$ và đường đậm ứng với $n = 100000$. Đường nét đứt là dung lượng. Ở những chỗ công thức lớn hơn 1, công thức không cho biết gì, và trong hình ta vẽ giá trị 1.
:::

Nếu mọi phương sai đều bằng 0, thì số hạng thứ hai biến mất, và ta có thể cho $\delta$ dần tới 0. Đối với máy chữ có 26 phím, $q^*$ là phân phối đều và luôn có $i(x; Y) = \log 13$. Vậy xác suất thành công không vượt quá $\frac{13^n}M$ đối với mỗi mã có $M$ thông điệp.

## Khi phần đảo mạnh không đúng

Phần đảo mạnh cần một kênh có hành vi như nhau về lâu dài. Giả sử tự nhiên quyết định một lần, với xác suất 0.1, rằng đường truyền hỏng hoàn toàn trong cả khối, và khi đó mỗi đầu ra là ký hiệu “?”. Trong trường hợp ngược lại, mọi bit đều đến nơi. Một bên gửi không dùng mã nào truyền $n$ bit trong $n$ lần dùng và có tốc độ 1. Thông tin về thông điệp là $0.9 \, n$ bit, nên tốc độ này lớn hơn thông tin trên mỗi lần dùng. Nhưng sai số là khoảng 0.1 với mỗi $n$ lớn. Sai số này không dần tới 0 cũng không dần tới 1. Theo nghĩa của @def:cnvs-achievable, ở đây không có tốc độ dương nào đạt được, vì mỗi mã với $M \ge 2$ thông điệp có sai số ít nhất là $0.1 \cdot \frac12$. Vậy số 0.9 không phải là một dung lượng. Một kênh như vậy có nhớ, và trường hợp thứ nhất của danh sách trong @sec:cnvs-opening thật sự xảy ra đối với kênh này.

::: remark rem:cnvs-lists (Danh sách câu trả lời) {lean="none: chưa có trong Mathlib"}
Giả sử bộ giải mã trả lời bằng một danh sách gồm nhiều nhất $L$ thông điệp, và ta gọi đó là một thành công nếu thông điệp đã gửi có trong danh sách. Bây giờ $D_m$ là tập các từ có danh sách chứa $m$, và mỗi từ thuộc nhiều nhất $L$ tập trong các tập này. Vậy các số $Q(D_m)$ có tổng không vượt quá $L$, và phần còn lại của chứng minh vẫn như cũ. Cận @eq:cnvs-strong đúng khi thay $R$ bằng $R - \frac1n \log L$. Một danh sách có độ dài không tăng theo hàm mũ của $n$ không làm tăng tốc độ lớn nhất. D5 (Lý thuyết mã) tìm thấy một ranh giới có cùng dạng, $1 - h(\varrho)$, cho giải mã danh sách khi phải chống lại mọi mẫu lỗi gồm nhiều nhất $\varrho n$ lỗi.
:::

::: remark rem:cnvs-exponent (Nhanh đến đâu?) {lean="none: chưa có trong Mathlib"}
Bất đẳng thức Chebyshev cho một cận có cấp $\frac1n$. Sự thật là xác suất thành công giảm theo hàm mũ, như @exr:cnvs-exponent chỉ ra bằng bất đẳng thức Hoeffding. Năm 1973 Suguru Arimoto đưa ra một cận có dạng $2^{-nE}$ với một công thức cho số mũ $E > 0$ [@arimoto1973]. Phần đảo mạnh cũng đúng khi có phản hồi, và @exr:cnvs-strong-feedback yêu cầu bạn chứng minh điều đó.
:::

::: check chk:cnvs-strong-converse
1. Một mã cho máy chữ có 26 phím có $n = 10$ và tốc độ $\log 13 + 0.5$. Xác suất thành công của mã này có thể lớn đến đâu?
2. Bước nào của chứng minh sẽ hỏng nếu các tập $D_m$ chồng lên nhau?
3. Một kênh có $C = 0.4$ và $V = 1$. Nêu một cận cho xác suất thành công của các mã với $R = 0.6$ và $n = 10000$. Dùng $\delta = 0.1$.
4. Định lý có nói rằng khi tốc độ lớn hơn dung lượng, từng thông điệp riêng lẻ có xác suất thành công nhỏ không?
:::
