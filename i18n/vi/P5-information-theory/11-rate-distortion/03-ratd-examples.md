---
title: "Hai công thức"
source: content/P5-information-theory/11-rate-distortion/03-ratd-examples.md
source_hash: "6816b913"
translator: agent
reviewed_by: ""
---

Với hai nguồn, ta có thể tìm $R(D)$ bằng giấy bút: một đồng xu, và một chữ cái có phân phối đều. Trong cả hai trường hợp, thiệt hại là tỉ lệ sai. Các chứng minh có hai nửa. Một bất đẳng thức chỉ ra rằng không có kênh thử nào có ít thông tin hơn. Sau đó ta đưa ra một kênh đạt tới cận này.

## Một đồng xu

Nửa thứ hai có một mẹo. Ta cần một kênh từ $X$ đến $\hat X$, nhưng ta xây dựng kênh *theo chiều ngược*. Ta bắt đầu với câu trả lời $\hat X$, cộng thêm nhiễu, và chọn phân phối của $\hat X$ sao cho tổng có phân phối của nguồn. @fig:ratd-backward cho thấy điều này với một đồng xu.

::: figure fig:ratd-backward {fig=p5-ratd-backward width=1.0 panels=2}
Kênh tốt nhất cho đồng xu $p = 0.2$ và $D = 0.1$. (a) Chiều ngược: câu trả lời $\hat X$ là số một với xác suất 0.125, và nhiễu 0.1 biến câu trả lời này thành $X$. (b) Chiều thuận: cùng cặp chữ cái đó, đọc từ $X$ đến $\hat X$. Một chữ cái 0 gần như luôn được giữ lại, còn một chữ cái 1 bị mất với xác suất 0.4375.
:::

::: theorem thm:ratd-binary (Một đồng xu) {lean="none: một liên kết mới, chưa có trong Mathlib"}
Cho $X$ là một bit với $\mathbb{P}(X = 1) = p$ và $0 \le p \le \frac12$, và cho $d$ là tỉ lệ sai. Khi đó
$$ R(D) = \begin{cases} h(p) - h(D) & \text{với } 0 \le D \le p , \\ 0 & \text{với } D \ge p . \end{cases} $$ {#eq:ratd-binary}
:::

::: proof
Với $D \ge p$, câu trả lời không đổi 0 được phép dùng, nên $R(D) = 0$. Với $D = p$, giá trị này khớp với $h(p) - h(p)$.

*Cận.* Cho $D \le p$, và cho $W$ là một kênh thử với $e = \mathbb{P}(\hat X \ne X) \le D$. Gọi $Z = X \oplus \hat X$ là tổng modulo 2, nên $\mathbb{P}(Z = 1) = e$. Nếu đã biết $\hat X$ thì $X$ và $Z$ xác định lẫn nhau. Vậy
$$ I(X; \hat X) = H(X) - H(X \mid \hat X) = h(p) - H(Z \mid \hat X) \ge h(p) - H(Z) = h(p) - h(e) \ge h(p) - h(D) . $$ {#eq:ratd-binary-bound}
Bất đẳng thức thứ nhất là @thm:entr-conditioning. Bất đẳng thức thứ hai đúng vì $h$ tăng trên $[0, \frac12]$ và $e \le D \le \frac12$.

*Kênh.* Cho $D < p$. Khi đó $1 - 2D > 0$, và
$$ r = \frac{p - D}{1 - 2D} $$ {#eq:ratd-backward}
thuộc $[0, 1]$, vì $p - D \le 1 - 2D$ tương đương với $p + D \le 1$. Cho $\hat X$ là số một với xác suất $r$. Cho $Z$ là một bit độc lập với $\hat X$, có $\mathbb{P}(Z = 1) = D$. Đặt $X = \hat X \oplus Z$. Khi đó
$$ \mathbb{P}(X = 1) = r (1 - D) + (1 - r) D = D + r (1 - 2D) = p . $$
Vậy $X$ có phân phối của nguồn, và cặp $(X, \hat X)$ thuộc về một kênh thử nào đó. Tỉ lệ sai của kênh thử này là $\mathbb{P}(Z = 1) = D$. Cả hai bất đẳng thức trong @eq:ratd-binary-bound đều là đẳng thức, vì $Z$ độc lập với $\hat X$ và $e = D$.
:::

Với $p > \frac12$, ta đổi chỗ mặt ngửa và mặt sấp, nên $1 - p$ thay cho $p$. Với đồng xu cân đối, công thức là $R(D) = 1 - h(D)$. Đây là phương trình @eq:ratd-half của mục mở đầu.

::: example ex:ratd-coin (Đồng xu với xác suất 0.2)
Để lưu 1000 lần tung mà không có lỗi, ta cần khoảng $1000 \cdot h(0.2) = 722$ bit. Ta chấp nhận tỉ lệ sai 0.1. Khi đó $R(0.1) = h(0.2) - h(0.1) = 0.7219 - 0.4690 = 0.2529$, nên khoảng 253 bit là đủ. Khi chấp nhận một nửa mức thiệt hại của phép đoán mò, ta đã tiết kiệm được hai phần ba số bit.

Ở đây $r = \frac{0.1}{0.8} = 0.125$. Đồng xu cho số một trong 20 phần trăm số trường hợp, nhưng các câu trả lời tốt nhất chỉ chứa 12.5 phần trăm số một. Chữ cái hiếm còn hiếm hơn nữa trong các câu trả lời. Kênh thuận biến chữ cái 0 thành chữ cái 1 với xác suất $\frac{0.125 \cdot 0.1}{0.8} = 0.0156$, và biến chữ cái 1 thành chữ cái 0 với xác suất $\frac{0.875 \cdot 0.1}{0.2} = 0.4375$. Với một đồng xu cân đối và $D = 0.1$, ta được $R = 0.5310$, đúng bằng dung lượng của kênh với nhiễu 0.1.
:::

## Một chữ cái có phân phối đều

::: proposition prop:ratd-uniform (Một chữ cái có phân phối đều) {lean="none: chưa có trong Mathlib"}
Cho $X$ có phân phối đều trên $m \ge 2$ chữ cái, cho các câu trả lời là chính các chữ cái đó, và cho $d$ là tỉ lệ sai. Khi đó
$$ R(D) = \log m - h(D) - D \log(m - 1) \qquad \text{với } 0 \le D \le 1 - \frac1m , $$ {#eq:ratd-uniform}
và $R(D) = 0$ với $D \ge 1 - \frac1m$.
:::

::: proof
Một câu trả lời không đổi bị sai với xác suất $1 - \frac1m$. Từ đó suy ra khẳng định cuối.

Cho $D \le 1 - \frac1m$, và cho $W$ là một kênh thử với $e = \mathbb{P}(\hat X \ne X) \le D$. Hãy xem $\hat X$ là một phép đoán cho $X$. Bất đẳng thức Fano (@thm:cnvs-fano) nói rằng $H(X \mid \hat X) \le \varphi_m(e)$, trong đó $\varphi_m(e) = h(e) + e \log(m - 1)$. Hàm $\varphi_m$ tăng trên $[0, 1 - \frac1m]$, nên $I(X; \hat X) \ge \log m - \varphi_m(D)$.

Để có dấu bằng, cho $\hat X$ có phân phối đều. Khi biết $\hat X$, cho $X = \hat X$ với xác suất $1 - D$, và cho $X$ là mỗi chữ cái khác với xác suất $\frac D{m-1}$. Theo tính đối xứng, $X$ có phân phối đều. Tỉ lệ sai là $D$, và $H(X \mid \hat X) = \varphi_m(D)$. Với $D = 1 - \frac1m$, mọi chữ cái có xác suất $\frac1m$ khi biết $\hat X$, và công thức cho 0.
:::

Với một con xúc xắc cân đối và $D = \frac12$, giá trị này là $2.585 - 1 - \frac12 \cdot 2.322 = 0.424$ bit. Vậy 424 bit là đủ để nhắc lại đúng khoảng 500 trong 1000 lần gieo. Một phép đoán không dùng bit nào chỉ đúng 167 trong 1000 lần gieo.

## Một bức tranh cho đồng xu cân đối

Số $1 - h(D)$ cũng xuất hiện từ một phép đếm. Toàn bộ $2^n$ từ gồm $n$ bit là các điểm của một không gian, và khoảng cách Hamming đếm các vị trí mà hai từ khác nhau. Lấy một bảng có $M$ từ. Các từ cách một hàng không quá $Dn$ tạo thành một hình cầu. Nếu với mỗi từ đều có một hàng cách từ đó không quá $Dn$ thì các hình cầu phủ không gian.

@fig:ratd-cover cho thấy trường hợp nhỏ nhất không tầm thường, với $n = 3$ và hai hình cầu. Đây là mã đa số trong @ex:ratd-three-bits.

::: figure fig:ratd-cover {fig=p5-ratd-cover width=1.0 panels=2}
Tám từ gồm ba bit là các đỉnh của một hình lập phương. (a) Hình cầu quanh 000 chứa các từ có nhiều nhất một lỗi. (b) Các hình cầu quanh 000 và 111 phủ hình lập phương, và chúng không chồng lên nhau.
:::

::: proposition prop:ratd-cover (Các hình cầu phủ) {lean="none: chưa có trong Mathlib"}
Cho $0 \le a \le \frac12$. Nếu mỗi từ trong $2^n$ từ gồm $n$ bit cách một trong $M$ từ nào đó không quá $an$ thì $M \ge 2^{n (1 - h(a))}$.
:::

::: proof
Theo @cor:aepr-ball, một hình cầu chứa nhiều nhất $2^{n h(a)}$ từ. Cả $M$ hình cầu cùng nhau chứa tất cả $2^n$ từ, nên $M \cdot 2^{n h(a)} \ge 2^n$.
:::

Với $n = 1000$ và $a = 0.1$, một hình cầu có $2^{464.6}$ từ, nên một bảng cần ít nhất $2^{535.4}$ hàng. Cận của mệnh đề là $2^{531.0}$. Mệnh đề đòi hỏi khoảng cách nhỏ với *mỗi* từ. Hàm $R(D)$ chỉ đòi hỏi một trung bình nhỏ. Theo @thm:ratd-converse, cận dưới của tốc độ vẫn như vậy đối với trung bình.

::: check chk:ratd-examples
1. Tính $R(\frac14)$ cho đồng xu có $p = \frac12$, rồi cho đồng xu có $p = \frac14$.
2. Trong chứng minh của @thm:ratd-binary, $\hat X$ là gì khi $D = 0$?
3. Một chữ cái có phân phối đều trên 4 chữ cái, và một nửa số câu trả lời được phép sai. Cần bao nhiêu bit cho mỗi chữ cái?
4. Cho ba từ gồm 5 bit. Các hình cầu bán kính 1 quanh ba từ này có thể phủ tất cả 32 từ không?
:::
