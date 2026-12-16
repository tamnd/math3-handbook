---
title: "Thu hẹp không gian mẫu"
source: content/S21-counting-and-probability/08-given-information/01-cnd-restrict.md
source_hash: "01c626c6"
translator: agent
reviewed_by: ""
---

Một con xúc xắc được gieo sau một tấm màn. Xác suất ra mặt 6 là $\frac{1}{6}$. Sau đó một người bạn nhìn và nói: “Số đó là số chẵn.” Bây giờ chỉ có 2, 4 và 6 là có thể xảy ra, và chúng vẫn đồng khả năng. Vì vậy, bây giờ xác suất ra mặt 6 là $\frac{1}{3}$. Tin này không thay đổi con xúc xắc. Nó thay đổi điều ta biết, và xác suất đo điều ta biết.

## Không gian mẫu mới

Khi ta biết rằng một biến cố $B$ đã xảy ra, các kết quả nằm ngoài $B$ không còn có thể xảy ra. Các kết quả trong $B$ vẫn còn, và không có gì trong tin này làm cho một kết quả có khả năng cao hơn một kết quả khác. Vì vậy, nếu các kết quả của $\Omega$ là đồng khả năng, thì các kết quả của $B$ cũng đồng khả năng, và $B$ trở thành không gian mẫu mới.

Bây giờ một biến cố $A$ xảy ra khi kết quả nằm trong $A$ và trong $B$. Điều này cho một quy tắc cho các kết quả đồng khả năng:
$$ P(A \text{ khi biết } B) = \frac{|A \cap B|}{|B|}. $$
Ta chia cho $|B|$ chứ không chia cho $|\Omega|$, vì $B$ là không gian mẫu mới.

::: example ex:cnd-dice (Hai số giống nhau, khi tổng bằng 8)
Gieo hai con xúc xắc, và ta biết rằng tổng bằng 8. Xác suất ra hai số giống nhau là bao nhiêu?

Trong @sec:eql-space, biến cố “tổng bằng 8” là $B = \{(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)\}$, với 5 kết quả. Biến cố “hai số giống nhau” có 6 kết quả, và chỉ có $(4, 4)$ nằm trong $B$. Vì vậy, xác suất ra hai số giống nhau, khi biết tổng bằng 8, là $\frac{1}{5}$. Trước khi có tin, nó là $\frac{6}{36} = \frac{1}{6}$. @fig:cnd-restrict cho thấy phép đếm.
:::

::: figure fig:cnd-restrict {fig=s21-cnd-restrict width=0.6}
Tin “tổng bằng 8” giữ lại 5 trong 36 kết quả của hai con xúc xắc, và tô xám các kết quả khác. Trong 5 ô còn lại, có một ô có hai số giống nhau. Vì vậy, xác suất ra hai số giống nhau trở thành $\frac{1}{5}$.
:::

Phần còn lại của bảng không còn quan trọng nữa. Chỉ 5 ô của $B$ được tính, và một trong số đó nằm trong biến cố.

Câu hỏi mở đầu là cùng một kiểu đếm. Không gian mẫu là $\{\mathrm{BB}, \mathrm{BG}, \mathrm{GB}, \mathrm{GG}\}$, với con lớn viết trước. Giả sử bốn gia đình là đồng khả năng. Tin là $B = \{\mathrm{BG}, \mathrm{GB}, \mathrm{GG}\}$, và biến cố “hai con gái” là $\{\mathrm{GG}\}$. Giao của chúng có một kết quả, nên xác suất là $\frac{1}{3}$.

::: example ex:cnd-face (Một lá già trong các lá hình)
Rút một lá bài từ một cỗ bài 52 lá. Ta biết rằng nó là một lá hình: một lá bồi, một lá đầm hoặc một lá già. Xác suất để nó là một lá già là bao nhiêu?

Có 12 lá hình, và 4 lá trong số đó là lá già. Xác suất là $\frac{4}{12} = \frac{1}{3}$. Trước khi có tin, nó là $\frac{4}{52} = \frac{1}{13}$. Bây giờ đảo ngược câu hỏi: ta biết rằng lá bài là một lá già. Xác suất để nó là một lá hình là bao nhiêu? Mỗi lá già là một lá hình, nên xác suất là 1.
:::

Ví dụ cuối cho thấy thứ tự là quan trọng. “Một lá già, khi biết đó là lá hình” và “một lá hình, khi biết đó là lá già” là hai câu hỏi khác nhau, với hai đáp số khác nhau. @sec:cnd-reverse quay lại vấn đề này.

## Bảng tần số

Cùng quy tắc đó dùng được cho một bảng đếm người. Khi ta chọn ngẫu nhiên một người từ một nhóm, mỗi người là một kết quả đồng khả năng. Khi đó một hàng hoặc một cột của bảng là một biến cố, và tin “người đó nằm trong hàng này” làm cho hàng đó trở thành không gian mẫu mới.

::: example ex:cnd-revision (Ôn tập và bài kiểm tra)
Một trường mở một khóa ôn tập trước một bài kiểm tra. Trong 200 học sinh làm bài kiểm tra, 80 em đã học khóa ôn tập. Bảng cho thấy kết quả.

| | Có học khóa ôn | Không học khóa ôn | Tổng |
|---|---:|---:|---:|
| Đạt | 72 | 48 | 120 |
| Không đạt | 8 | 72 | 80 |
| Tổng | 80 | 120 | 200 |

Chọn ngẫu nhiên một học sinh. Xác suất để học sinh đó đạt là $\frac{120}{200} = 0.6$. Nếu ta biết rằng học sinh đó đã học khóa ôn tập, chỉ cột 80 học sinh được tính, và 72 em trong số đó đạt. Vì vậy, xác suất là $\frac{72}{80} = 0.9$. Nếu ta biết rằng học sinh đó không học khóa ôn tập, xác suất là $\frac{48}{120} = 0.4$.
:::

Bảng này không chứng minh rằng khóa ôn tập làm cho học sinh đạt. Có thể những học sinh chọn khóa ôn tập đã học chăm hơn ở tất cả các môn. Một bảng tần số cho thấy hai biến cố đi cùng nhau như thế nào. Nó không cho thấy cái gì gây ra cái gì.

::: pitfall pit:cnd-older (Tin và cách nó đến)
Đáp số $\frac{1}{3}$ của phần mở đầu phụ thuộc vào chính xác tin nhận được. Giả sử thay vào đó ta biết “con lớn là con gái”. Khi đó không gian mẫu mới là $\{\mathrm{GB}, \mathrm{GG}\}$, và xác suất có hai con gái là $\frac{1}{2}$. Tin “ít nhất một đứa là con gái” giữ lại ba gia đình. Tin “đứa lớn là con gái” chỉ giữ lại hai. Hãy viết không gian mẫu mới mỗi lần, và đừng đoán từ câu chữ.
:::

::: check chk:cnd-restrict
1. Gieo một con xúc xắc, và ta biết rằng số đó ít nhất là 3. Tìm xác suất để nó là số chẵn.
2. Tung hai đồng xu, và ta biết rằng ít nhất một đồng xu ra mặt ngửa. Tìm xác suất để cả hai đều ra mặt ngửa.
3. Trong @ex:cnd-revision, chọn ngẫu nhiên một học sinh đã đạt. Tìm xác suất để học sinh này đã học khóa ôn tập.
4. Gieo hai con xúc xắc, và ta biết rằng con xúc xắc đỏ ra 6. Tìm xác suất để tổng ít nhất là 10.
:::
