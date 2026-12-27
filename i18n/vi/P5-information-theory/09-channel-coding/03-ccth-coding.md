---
title: "Định lý mã hóa kênh"
source: content/P5-information-theory/09-channel-coding/03-ccth-coding.md
source_hash: "95cb7fc6"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh rằng mỗi tốc độ nhỏ hơn dung lượng đều đạt được. Các mã được tạo ra bằng cách tung đồng xu, và bộ giải mã tìm một cặp điển hình đồng thời.

Phương pháp này có tên gọi. Trong **mã hóa ngẫu nhiên** (random coding), ta lấy ngẫu nhiên mọi chữ cái của mọi từ mã, tính trung bình của sai số trên mọi mã, và kết luận rằng ít nhất một mã không tệ hơn trung bình này. Mã được lấy ngẫu nhiên một lần, trước thông điệp đầu tiên. Bên gửi và bên nhận đều có bảng đã hoàn chỉnh. Mã mà cuối cùng ta dùng không còn gì là ngẫu nhiên.

@fig:ccth-codebook cho thấy một bảng các từ ngẫu nhiên và một từ nhận được.

::: figure fig:ccth-codebook {fig=p5-ccth-codebook width=1.0}
Một mã ngẫu nhiên cho nhiễu 0.1, với 8 thông điệp và các từ gồm 20 bit cân đối. Từ của thông điệp 5 đã được gửi. Các bit và nhiễu do bộ sinh PCG64 của NumPy tạo ra với hạt giống 5. Các số bên phải cho biết mỗi từ khác từ nhận được ở bao nhiêu vị trí. Từ được gửi là từ gần nhất.
:::

::: proposition prop:ccth-random-code (Một mã ngẫu nhiên với bộ giải mã điển hình) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ và $p$ là một phân phối trên $\mathcal{X}$. Cho $(X, Y)$ có phân phối đồng thời $p(x) W(y \mid x)$, và gọi $V_X, V_Y, V_{XY}$ là các phương sai thông tin của $X$, $Y$ và $(X, Y)$. Với mọi $n, M \ge 1$ và $\varepsilon > 0$, tồn tại một mã $(n, M)$ có sai số trung bình không vượt quá
$$ \frac{V_X + V_Y + V_{XY}}{n \varepsilon^2} + (M - 1) \, 2^{-n (I(p, W) - 3 \varepsilon)} . $$ {#eq:ccth-random-code}
:::

::: proof
*Các mã.* Lấy ngẫu nhiên $M$ từ $X^n(1), \ldots, X^n(M)$, mỗi từ có $n$ chữ cái. Tất cả $nM$ chữ cái là độc lập với phân phối $p$. Có $|\mathcal{X}|^{nM}$ bảng có thể, và mỗi bảng có xác suất của mình, nên một trung bình trên mọi bảng là một tổng hữu hạn. Các từ trong một bảng có thể lặp lại.

*Bộ giải mã.* Bộ giải mã biết bảng. Bộ giải mã trả lời $m$ nếu $m$ là thông điệp duy nhất mà $x^n(m)$ và $y^n$ là điển hình đồng thời. Nếu không có thông điệp nào khớp, hoặc có nhiều hơn một thông điệp khớp, bộ giải mã trả lời 0.

*Sai số trung bình trên các bảng.* Giả sử thông điệp $m$ được gửi, và gọi $Y^n$ là đầu ra. Khi đó $(X^n(m), Y^n)$ gồm $n$ cặp độc lập với phân phối $p(x) W(y \mid x)$. Để có sai số, phải xảy ra một trong hai biến cố.

- Cặp $(X^n(m), Y^n)$ không điển hình đồng thời. Theo phần 1 của @thm:ccth-joint-aep, xác suất của biến cố này không vượt quá số hạng thứ nhất của @eq:ccth-random-code.
- Với một $m' \ne m$ nào đó, cặp $(X^n(m'), Y^n)$ là điển hình đồng thời. Từ $X^n(m')$ độc lập với $X^n(m)$, và $Y^n$ chỉ phụ thuộc vào $X^n(m)$ và nhiễu. Vậy $X^n(m')$ và $Y^n$ độc lập, với các phân phối $p(x^n)$ và $q(y^n)$. Theo phần 3 của @thm:ccth-joint-aep, xác suất đối với một $m'$ không vượt quá $2^{-n (I(p, W) - 3 \varepsilon)}$. Có $M - 1$ thông điệp như vậy.

Theo cận hợp, trung bình trên mọi bảng của sai số $\lambda_m$ không vượt quá tổng @eq:ccth-random-code. Điều này đúng với mỗi $m$, nên cũng đúng với trung bình theo $m$.

*Một mã tốt.* Trung bình trên mọi bảng của sai số trung bình không vượt quá tổng đó. Vậy ít nhất một bảng có sai số trung bình không vượt quá tổng đó.
:::

Bước cuối cùng dễ bị hiểu sai. Bước này không nói rằng một bảng từ các lần tung đồng xu chắc chắn là tốt. Nhưng theo @thm:markov-inequality, nhiều nhất một phần mười của tất cả các bảng, tính theo xác suất của chúng, có sai số lớn hơn mười lần trung bình. Vậy một lần lấy tồi là hiếm.

## Từ trung bình đến lớn nhất

Một mã với sai số trung bình nhỏ vẫn có thể có một vài thông điệp xấu. Ta bỏ chúng đi. Bước này được gọi là **phép loại bỏ từ mã xấu** (expurgation).

Gọi $a$ là sai số trung bình của một mã $(n, M)$. Số thông điệp có $\lambda_m > 2a$ nhỏ hơn $\frac M2$. Thật vậy, nếu có $\frac M2$ thông điệp như vậy hoặc nhiều hơn thì trung bình sẽ lớn hơn $a$. Vậy hơn $\frac M2$ thông điệp có $\lambda_m \le 2a$. Giữ lại $\lceil \frac M2 \rceil$ thông điệp trong số đó cùng với các từ mã của chúng. Bộ giải mã làm việc như trước, và trả lời 0 nếu câu trả lời cũ là một thông điệp đã bị bỏ. Sai số của các thông điệp được giữ lại không thay đổi. Vậy tồn tại một mã $(n, \lceil \frac M2 \rceil)$ có sai số lớn nhất không vượt quá $2a$. Phần bị mất là một bit của $\log M$, và phần này không đáng kể đối với tốc độ khi $n$ lớn.

::: theorem thm:ccth-coding (Định lý mã hóa kênh) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với dung lượng $C$. Mỗi tốc độ $R$ với $0 \le R < C$ đều đạt được: với mỗi $n \ge 1$, tồn tại một mã $(n, M_n)$ với $M_n \ge 2^{nR}$ sao cho các sai số lớn nhất của các mã này dần tới 0 khi $n \to \infty$.
:::

::: proof
*Các số.* Chọn $R'$ với $R < R' < C$ và $\varepsilon > 0$ sao cho $3 \varepsilon < C - R'$. Cho $p$ là một phân phối đầu vào tốt nhất, phân phối này tồn tại theo @thm:cpty-exists, nên $I(p, W) = C$. Đặt $M = \lceil 2^{nR'} \rceil$. Khi đó $M - 1 \le 2^{nR'}$.

*Sai số trung bình.* @prop:ccth-random-code cho một mã $(n, M)$ có sai số trung bình không vượt quá
$$ a_n = \frac{V_X + V_Y + V_{XY}}{n \varepsilon^2} + 2^{-n (C - 3 \varepsilon - R')} . $$ {#eq:ccth-average}
Cả hai số hạng dần tới 0 khi $n \to \infty$, vì $C - 3 \varepsilon - R' > 0$ và các phương sai thông tin không phụ thuộc vào $n$.

*Nửa tốt hơn.* Phép loại bỏ từ mã xấu cho một mã với $\lceil \frac M2 \rceil$ thông điệp và sai số lớn nhất không vượt quá $2 a_n$. Mã này có ít nhất $\frac12 2^{nR'} = 2^{nR' - 1}$ thông điệp. Số này ít nhất là $2^{nR}$ ngay khi $n (R' - R) \ge 1$.

*Trường hợp $n$ nhỏ.* Với hữu hạn số $n < \frac1{R' - R}$, lấy một mã bất kỳ có $\lceil 2^{nR} \rceil$ thông điệp. Sai số của mã này không ảnh hưởng đến giới hạn.
:::

::: corollary cor:ccth-capacity (Dung lượng là giới hạn của các tốc độ đạt được) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với dung lượng $C$. Mỗi tốc độ $R < C$ đều đạt được, và không có tốc độ $R > C$ nào đạt được. Vậy $C$ là cận trên đúng của các tốc độ đạt được.
:::

::: proof
Nửa thứ nhất là @thm:ccth-coding, và nửa thứ hai là @thm:cnvs-weak-converse. Nếu $C = 0$ thì nửa thứ nhất không nói gì, nhưng tốc độ $R = 0$ đạt được: một mã chỉ có một thông điệp thì không có sai số.
:::

Đây là kết quả chính của cuốn sách. Số $C$ được định nghĩa trong Chương 7 là một giá trị lớn nhất của thông tin tương hỗ, mà không nhắc đến mã nào. Bây giờ số này có ý nghĩa đối với các kỹ sư. Khi tốc độ nhỏ hơn $C$, ta có thể làm cho sai số nhỏ tùy ý. Khi tốc độ lớn hơn $C$, sai số dần tới 1, theo @thm:cnvs-strong-converse. Hai nửa dùng các công cụ khác nhau, và gặp nhau tại cùng một số.

Bản thân tốc độ $R = C$ là một trường hợp ranh giới. Một kênh không có nhiễu, gửi một bit trên mỗi lần dùng kênh, có $C = 1$, và tất cả $2^n$ từ đến nơi không có sai số. Vậy ở kênh đó, tốc độ $C$ đạt được. Với nhiễu 0.1 thì tốc độ $C$ không đạt được, như @sec:ccth-one-shot giải thích.

::: pitfall pit:ccth-order (Cái gì có trước, tốc độ hay độ dài)
Định lý cố định một tốc độ $R < C$ và cho $n$ tăng. Định lý không nói rằng một $n$ cho trước là đủ. Định lý cũng không nói rằng tự thân các từ dài là tốt: một mã gồm 1000 bản sao của một bit thì dài và có tốc độ 0.001. Các từ dài cho phép có một mã tốt. Chúng không bảo đảm điều đó.
:::

## Chứng minh cách thực tế bao xa?

Ta hãy thay số vào @eq:ccth-random-code với nhiễu 0.1, tốc độ 0.5 và sai số 0.01. Ở đây $V_X = V_Y = 0$, $V_{XY} = 0.904$ và $C - R = 0.031$. Ta cần $3 \varepsilon < 0.031$, nên số hạng thứ nhất buộc $n$ phải lớn hơn $\frac{0.904}{0.01 \cdot 0.0103^2}$. Cách chọn $\varepsilon$ tốt nhất cần $n$ khoảng 850000. Đây là một điểm yếu của bất đẳng thức Chebyshev và của bộ giải mã điển hình thô sơ. Trong @sec:ccth-one-shot, một cận sắc hơn chỉ ra rằng $n = 5300$ là đủ.

Vấn đề thứ hai là cái bảng.

::: example ex:ccth-table (Kích thước của bảng)
Với $n = 1000$ và $R = 0.5$, bảng có $2^{500}$ hàng, mỗi hàng 1000 bit, tức là khoảng $3.3 \cdot 10^{153}$ bit. Không có bộ nhớ nào chứa được bảng này, và không có bộ giải mã nào so sánh được đầu ra với mọi hàng. Với $n = 100$, bảng vẫn có $100 \cdot 2^{50}$ bit, tức là khoảng 14 triệu gigabyte.
:::

Vậy định lý là một lời hứa chứ không phải là một cách xây dựng. Định lý nói cần tìm ở đâu và khi nào thì ngừng tìm. Việc tìm các mã giữ được lời hứa mà chỉ cần ít công việc đã kéo dài hàng thập kỷ, và @sec:ccth-polar trình bày một trong các câu trả lời.

::: check chk:ccth-coding
1. Chứng minh dùng ở đâu sự kiện là các từ $X^n(m)$ và $X^n(m')$ độc lập? Chứng minh có cần ba từ độc lập không?
2. Một mã có $M = 7$ thông điệp và sai số trung bình 0.05. Phép loại bỏ từ mã xấu giữ lại bao nhiêu thông điệp, và bảo đảm điều gì?
3. Trong chứng minh, thay phân phối tốt nhất bằng phân phối $p$ có $I(p, W) = 0.3$, trong khi $C = 0.5$. Chứng minh đạt tới những tốc độ nào?
4. Bộ giải mã trong chứng minh trả lời 0 khi có hai thông điệp khớp. Chọn một trong hai thông điệp đó có tốt hơn không?
:::
