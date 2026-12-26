---
title: "Mã Huffman"
source: content/P5-information-theory/05-source-coding/05-srcd-huffman.md
source_hash: "b93a926f"
translator: agent
reviewed_by: ""
---

Mã Shannon làm tròn mỗi độ dài lên và lãng phí một phần của tổng Kraft. Bây giờ ta dựng một mã có độ dài trung bình nhỏ nhất có thể. Ý tưởng của Shannon bắt đầu từ các chữ cái có xác suất lớn. David Huffman bắt đầu từ đầu bên kia, với các chữ cái có xác suất nhỏ nhất.

Quy tắc cho hai chữ số thì ngắn. Gộp hai chữ cái có xác suất nhỏ nhất thành một chữ cái mới, có xác suất bằng tổng hai xác suất đó. Lặp lại cho đến khi chỉ còn một chữ cái. Các lần gộp tạo thành một cây, và các cạnh của cây mang các chữ số. D12 đặt tên cho thuật toán này và chứng minh rằng nó tối ưu cho hai chữ số và các trọng số dương (@alg:grd-huffman, @thm:grd-huffman). D12 cũng tìm ra thời gian chạy: với một đống, cần $O(m \log m)$ thao tác cho $m$ chữ cái. Ở đây ta cần cả các xác suất 0 và nhiều hơn hai chữ số.

::: example ex:srcd-huffman (Năm chữ cái)
Các xác suất là 0.4, 0.2, 0.2, 0.1, 0.1. Trước hết gộp $d$ và $e$ thành $de$, với xác suất 0.2. Bây giờ có ba chữ cái có xác suất 0.2, đó là $b$, $c$ và $de$, và có thể gộp hai chữ cái bất kỳ trong ba chữ cái này.

- Gộp $c$ và $de$ thành $cde$ với xác suất 0.4. Khi đó còn lại 0.4, 0.4 và 0.2. Gộp $a$ và $b$, rồi gộp hai chữ cái cuối cùng. Cách này cho mã A, với các độ dài 2, 2, 2, 3, 3.
- Bắt đầu theo cùng cách đó, nhưng sau đó gộp $b$ và $cde$, và cuối cùng gộp thêm $a$. Cách này cho mã B, với các độ dài 1, 2, 3, 4, 4.

@fig:srcd-huffman cho thấy cả hai cách. Tổng các xác suất của các chữ cái mới là $0.2 + 0.4 + 0.6 + 1 = 2.2$ trong cả hai trường hợp, và đây là độ dài trung bình. Các độ dài của mã A ít chênh lệch nhau hơn, và điều này có ích nếu một từ mã phải nằm vừa trong một thanh ghi nhỏ.
:::

::: figure fig:srcd-huffman {fig=p5-srcd-huffman panels=2 width=1.0}
Các lần gộp cho năm chữ cái. Mỗi cột cho thấy các xác suất sau khi gộp thêm một lần, và hai đoạn thẳng tại một chữ cái mới cho thấy nó gộp những chữ cái nào. Bên trái: mã A. Bên phải: mã B. Các chữ cái mới có các xác suất 0.2, 0.4, 0.6 và 1 trong cả hai hình.
:::

## Nhiều hơn hai chữ số

Với $D$ chữ số, ta gộp $D$ chữ cái có xác suất nhỏ nhất. Mỗi lần gộp làm số chữ cái giảm đi $D - 1$. Để lần gộp cuối cùng có đúng $D$ chữ cái, số $m$ các chữ cái phải thỏa mãn $m \equiv 1 \pmod{D - 1}$. Nếu điều kiện này không đúng, trước hết ta bổ sung vào bảng chữ cái những chữ cái có xác suất 0. Cần nhiều nhất $D - 2$ chữ cái như vậy. Với $D = 2$ thì không cần chữ cái nào.

Vì sao bổ sung ở lúc bắt đầu mà không phải ở lúc cuối? Một lần gộp với ít hơn $D$ chữ cái để lại những chỗ trống trong cây. Một chỗ trống gần gốc là một từ ngắn mà không chữ cái nào dùng, trong khi các chữ cái khác có từ dài. Các chữ cái bổ sung có xác suất nhỏ nhất, nên ta có thể đưa tất cả chúng vào lần gộp đầu tiên. Khi đó các chỗ trống nằm ở độ sâu lớn nhất và không gây hại.

::: example ex:srcd-ternary (Sáu chữ cái và ba chữ số)
Các xác suất là 0.25, 0.25, 0.2, 0.15, 0.1, 0.05. Vì 6 là số chẵn và $D - 1 = 2$, ta thêm một chữ cái có xác suất 0. Lần gộp thứ nhất lấy 0, 0.05 và 0.1 và cho 0.15. Lần thứ hai lấy 0.15, 0.15 và 0.2 và cho 0.5. Lần thứ ba lấy 0.25, 0.25 và 0.5. Các độ dài là 1, 1, 2, 2, 3, 3, và $L = 0.15 + 0.5 + 1 = 1.65$. Entropy cơ số 3 là $H_3 = 1.529$.

Không có chữ cái bổ sung, các lần gộp sẽ là $0.05 + 0.1 + 0.15 = 0.3$, rồi $0.2 + 0.25 + 0.25 = 0.7$, và sau đó chỉ còn hai chữ cái cho gốc. Mã này có $L = 0.3 + 0.7 + 1 = 2$, và một từ có độ dài 1 không được dùng.
:::

## Chứng minh

Một mã là tối ưu cho $p$ nếu không mã giải mã được duy nhất nào cho $\mathcal{X}$ có độ dài trung bình nhỏ hơn. Theo @thm:srcd-mcmillan và @thm:srcd-kraft, ta chỉ cần so sánh các mã tiền tố. Một mã tối ưu tồn tại. Chỉ các độ dài của những chữ cái có $p(x) > 0$ là quan trọng, và chúng thỏa mãn $\ell_x \le L/p(x)$, nên chỉ có hữu hạn cách chọn các độ dài này cạnh tranh được với một mã cho trước.

Ta vẽ một mã tiền tố như một cây, trong đó các từ mã là các lá. Một nút trong là một đoạn đầu thực sự của một từ mã. Nút trong có $D$ chỗ bên dưới nó, và một chỗ là trống nếu ở chỗ đó không có lá và cũng không có nút trong.

::: lemma lem:srcd-brothers (Các chữ cái có xác suất nhỏ nhất là các nút anh em) {lean="none: chưa có trong Mathlib"}
Cho $m \ge D$ chữ cái có phân phối $p$, trong đó cho phép các xác suất 0, và giả sử $m \equiv 1 \pmod{D-1}$. Chọn $D$ chữ cái sao cho không chữ cái nào khác có xác suất nhỏ hơn xác suất của bất kỳ chữ cái nào được chọn. Khi đó, trong một mã tiền tố tối ưu nào đó, các chữ cái được chọn có những từ chỉ khác nhau ở chữ số cuối cùng.
:::

::: proof
Trong các mã tối ưu, lấy một mã mà tổng $\sum_x \ell_x$ trên mọi chữ cái là nhỏ nhất. Gọi $l$ là độ dài lớn nhất. *Ta chỉ ra rằng cây của mã này không có chỗ trống.*

Một chỗ trống ở độ sâu nhỏ hơn $l$ có thể nhận một lá từ độ sâu $l$. Việc này không làm tăng $L$ và làm giảm tổng các độ dài, điều không thể xảy ra. Vậy mọi chỗ trống có độ sâu $l$, và chúng nằm dưới các nút trong có độ sâu $l - 1$. Mọi nút con của các nút này là lá. Nếu một nút như vậy chỉ có đúng một nút con, ta có thể chuyển lá này lên nút đó, và tổng các độ dài lại giảm. (Nút này không phải là gốc, vì có ít nhất hai chữ cái.) Vậy mỗi nút như vậy có ít nhất hai nút con.

Giả sử có $i$ nút trong và $M$ chỗ trống. Khi đó có $iD$ chỗ, và chúng chứa $m$ lá, $i - 1$ nút trong và $M$ chỗ trống. Vậy
$$ m = 1 + i(D - 1) - M . $$ {#eq:srcd-places}
Do đó $M$ là một bội của $D - 1$. Giả sử $M \ge D - 1$. Cho $v$ là một nút có độ sâu $l - 1$ với $e \ge 1$ chỗ trống. Nút $v$ có $D - e \ge 2$ nút con, và các nút khác có tổng cộng ít nhất $D - 1 - e$ chỗ trống, tất cả ở độ sâu $l$. Chuyển $D - 1 - e$ nút con của $v$ đến các chỗ đó, không làm thay đổi độ dài nào. Khi đó $v$ còn một nút con, và ta chuyển nút con này lên $v$. Tổng các độ dài giảm, điều không thể xảy ra. Vậy $M = 0$.

Bây giờ lấy một lá có độ sâu lớn nhất. Nút ở phía trên lá này có $D$ nút con, và tất cả đều là lá có độ sâu $l$. Gọi $Z$ là tập các chữ cái của chúng và $Y$ là tập các chữ cái được chọn. Ghép các chữ cái của $Y$ không nằm trong $Z$ với các chữ cái của $Z$ không nằm trong $Y$, một với một, và đổi chỗ hai từ mã trong mỗi cặp. Nếu $y$ và $z$ là một cặp như vậy, thì $p(y) \le p(z)$ và $\ell_y \le \ell_z = l$. Phép đổi chỗ này làm $L$ thay đổi một lượng
$$ p(y) \ell_z + p(z) \ell_y - p(y) \ell_y - p(z) \ell_z = -\big(p(z) - p(y)\big)(\ell_z - \ell_y) \le 0 . $$
Vậy mã mới cũng tối ưu, và các từ của những chữ cái được chọn là các nút con của cùng một nút.
:::

::: theorem thm:srcd-huffman (Mã Huffman là tối ưu) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên một bảng chữ cái hữu hạn có $m \ge 2$ chữ cái. Bổ sung vào bảng chữ cái các chữ cái có xác suất 0 cho đến khi số chữ cái $\equiv 1 \pmod{D-1}$. Gộp $D$ chữ cái có xác suất nhỏ nhất, lặp đi lặp lại, cho đến khi chỉ còn một chữ cái. Cây của các lần gộp cho một mã tiền tố có $L$ nhỏ nhất trong tất cả các mã giải mã được duy nhất. Với $m = 1$, một từ gồm một chữ số là tối ưu.
:::

::: proof
*Không cần bổ sung.* Cho $m \equiv 1 \pmod{D-1}$, và dùng quy nạp theo số lần gộp. Với một lần gộp, $m = D$, mọi từ có một chữ số, và $L = 1$ là giá trị nhỏ nhất có thể. Bây giờ giả sử có nhiều lần gộp hơn, nên $m > D$. Gọi $Y$ là tập các chữ cái của lần gộp thứ nhất. Gọi $p'$ là phân phối trong đó một chữ cái mới $y'$ với $p'(y') = \sum_{y \in Y} p(y)$ thay cho các chữ cái này.

Lấy một mã tiền tố cho $p'$ với trung bình $L'$. Đặt lần lượt từng chữ số trong $D$ chữ số vào sau từ của $y'$, và gán các từ mới cho các chữ cái trong $Y$. Đây là một mã tiền tố cho $p$, và nó có trung bình
$$ L = L' + p'(y') . $$ {#eq:srcd-join}
Ngược lại, lấy mã tối ưu cho $p$ từ @lem:srcd-brothers với $Y$ là tập các chữ cái được chọn. Gọi các từ của chúng là $w0, w1, \ldots$ với cùng một $w$. Từ $w$ này không rỗng, vì còn có các chữ cái khác. Gán $w$ cho $y'$. Cả $D$ từ này dùng hết mọi chữ số đứng sau $w$, nên không từ nào khác bắt đầu bằng $w$. Không từ nào khác là đoạn đầu của $w$, vì khi ấy từ đó cũng là đoạn đầu của $w0$. Vậy kết quả là một mã tiền tố cho $p'$, và @eq:srcd-join lại đúng. Do đó trung bình nhỏ nhất cho $p$ bằng trung bình nhỏ nhất cho $p'$ cộng với $p'(y')$. Theo giả thiết quy nạp, các lần gộp sau cho một mã tối ưu cho $p'$. Vậy tất cả các lần gộp cùng nhau cho một mã tối ưu cho $p$.

*Có bổ sung.* Giả sử $f \ge 1$ chữ cái có xác suất 0 được thêm vào. Một mã cho bảng chữ cái lớn hơn cho ta một mã cho $\mathcal{X}$ có cùng trung bình. Vậy trung bình tối ưu $L_0$ cho $\mathcal{X}$ không vượt quá trung bình tối ưu cho bảng chữ cái lớn hơn. Ta phải chỉ ra rằng $L_0$ không nhỏ hơn. Lấy một mã tiền tố tối ưu cho $\mathcal{X}$ với độ dài lớn nhất $l$. Nếu tổng Kraft của mã này bằng 1, thì $\sum_x D^{l - \ell_x} = D^l$. Mọi lũy thừa của $D$ đều $\equiv 1 \pmod{D - 1}$, nên $m \equiv 1$, và khi ấy không chữ cái nào được thêm vào. Vậy tổng nhỏ hơn 1, và khi đó tổng không vượt quá $1 - D^{-l}$. Gán độ dài $l + f$ cho mỗi chữ cái được thêm vào. Việc này cộng thêm $f D^{-l-f} \le D^{-l}$, vì $f \le D^f$. Theo @thm:srcd-kraft, có một mã tiền tố với tất cả các độ dài này, và mã đó có trung bình $L_0$.
:::

Nếu cộng @eq:srcd-join trên mọi lần gộp, ta thấy rằng $L$ là tổng các xác suất của mọi chữ cái mới. Cùng với @thm:srcd-entropy-bound, trung bình tối ưu thỏa mãn $H_D(X) \le L < H_D(X) + 1$ nếu có ít nhất hai chữ cái và mọi xác suất đều dương.

## Phần mất thêm lớn bao nhiêu?

Cận $L - H < 1$ quá thận trọng đối với hầu hết các phân phối. Nếu xác suất lớn nhất là nhỏ, thì phần mất thêm nhỏ. Robert Gallager chứng minh cho hai chữ số rằng
$$ L - H \le p_1 + \log \frac{2 \log e}{e} , \qquad \log \frac{2 \log e}{e} = 0.0861 , $$ {#eq:srcd-gallager}
trong đó $p_1$ là xác suất của chữ cái có xác suất lớn nhất [@gallager1978]. Chúng tôi không chứng minh kết quả này ở đây. Với mười chữ cái của @ex:srcd-ten, cận này là 0.326, còn phần mất thêm thật sự là $3.05 - 3.015 = 0.035$.

Cận này cho thấy mã Huffman yếu ở đâu: khi một chữ cái có xác suất gần 1. Một bức ảnh gồm các điểm trắng và đen hay một tệp có các dãy dài lặp lại cùng một ký hiệu thuộc loại này. Khi đó mã tiêu cả một bit cho một chữ cái hầu như không mang thông tin. Mã hóa theo khối giúp được, như trong @ex:srcd-blocks, nhưng bảng chữ cái gồm các khối tăng nhanh. Một điểm yếu khác là khi phân phối thay đổi. Nếu các xác suất phụ thuộc vào các chữ cái đứng trước, ta cần một cây mới cho mỗi quá khứ. Các mã số học không gặp vấn đề nào trong hai vấn đề này.

::: check chk:srcd-huffman
1. Tìm mã Huffman cho các xác suất 0.5, 0.2, 0.2, 0.1, và tính $L$ theo hai cách.
2. Phải thêm bao nhiêu chữ cái có xác suất 0 với $m = 10$ và $D = 4$? Có bao nhiêu lần gộp?
3. Một mã do thuật toán Huffman tạo ra với $D = 2$ có thể có tổng Kraft nhỏ hơn 1 không?
:::
