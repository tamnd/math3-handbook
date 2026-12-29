---
title: Tính vô ước
source: content/F12-history-of-mathematics/03-greek-mathematics/03-eucl-incommensurable.md
source_hash: "8ff0c502"
translator: agent
reviewed_by: ""
---

Quyển X của bộ Elements mở đầu bằng từ mà mục này nghiên cứu. Trong bản dịch của Heath, Định nghĩa 1 viết [@heath1908, vol. III, p. 10]:

> “Những đại lượng được gọi là thông ước là những đại lượng được đo bởi cùng một độ đo, và vô ước là những đại lượng không thể có độ đo chung nào.”

Vậy hai đại lượng cùng một loại là thông ước nếu có một đại lượng thứ ba đo được cả hai, nghĩa là đặt vừa khít một số nguyên lần vào mỗi đại lượng. Hai đại lượng là **vô ước** nếu không đại lượng nào đo được cả hai. Từ này nói về một cặp, không nói về một độ dài. Một đường thẳng có thể thông ước với một đường thẳng này và vô ước với một đường thẳng khác. Từ “hữu tỉ” của Euclid trong Định nghĩa 3 cũng khác với từ của chúng ta, vì nó bao gồm cả những đường thẳng mà bình phương của chúng thông ước với hình vuông trên một đường thẳng cho trước (p. 10). Chương này dùng từ “vô ước” và tránh từ “hữu tỉ” cho các đường thẳng.

## Cạnh và đường chéo bằng phép lùi vô hạn

Chứng minh của @sec:eucl-opening đếm các đơn vị trong cạnh và trong đường chéo, rồi hỏi các số đếm đó là lẻ hay chẵn. Một chứng minh thứ hai làm việc trên hình vẽ. Heath đưa ra nó trong ghi chú của ông về X.2 [@heath1908, vol. III, pp. 19-20]. @fig:eucl-descent cho thấy bước đầu tiên của nó.

::: theorem thm:eucl-side-diagonal (Cạnh và đường chéo) {lean="none: Mathlib has irrational_sqrt_two for the modern form, and magnitudes are no Mathlib structure"}
Cạnh và đường chéo của một hình vuông là vô ước.
:::

::: proof
Gọi $ABCD$ là một hình vuông có cạnh $s = AB$ và đường chéo $d = AC$. Đánh dấu $E$ trên $AC$ với $AE = AB$, và vẽ đường thẳng qua $E$ vuông góc với $AC$. Nó cắt $BC$ tại một điểm $F$.

Các tam giác $ABF$ và $AEF$ có góc vuông tại $B$ và tại $E$. Chúng có cạnh chung $AF$, và $AB = AE$. Vậy chúng bằng nhau, và $BF = EF$. Tam giác $CEF$ có góc vuông tại $E$ và góc tại $C$ bằng nửa góc vuông, vì đường chéo chia đôi góc vuông của hình vuông. Vậy góc tại $F$ của nó cũng bằng nửa góc vuông, và $EF = EC$. Dựng hình vuông $CEFG$ trên $CE$. Đường chéo của nó là $CF$, và
$$ CE = AC - AE = d - s, \qquad CF = CB - BF = s - (d - s) = 2s - d. $$ {#eq:eucl-descent}

Bây giờ giả sử một đại lượng $u$ đo được cả $s$ và $d$, với $d = mu$ và $s = nu$ cho các số nguyên $m$ và $n$. Theo @eq:eucl-descent, hình vuông mới có cạnh $(m - n)u$ và đường chéo $(2n - m)u$. Các số này là số nguyên, và chúng dương, vì $d > s$ và $d < 2s$ theo tam giác $ABC$. Vậy $u$ đo được cạnh và đường chéo của hình vuông mới. Số đếm cạnh của nó là $m - n$, và $m - n < n$ vì $d - s < s$.

Áp dụng cùng bước đó cho hình vuông mới, rồi lại cho hình vuông tiếp theo. Mỗi bước cho một hình vuông có cạnh và đường chéo đều được $u$ đo, và các số đếm cạnh tạo thành một dãy giảm ngặt các số nguyên dương $n > m - n > \cdots$. Một dãy như thế không thể kéo dài mãi, nhưng bước đó luôn làm được. Đây là một mâu thuẫn, nên không có $u$ nào đo được cả $s$ và $d$.
:::

Chứng minh này không bao giờ dùng $d^2 = 2s^2$. Nó chỉ dùng các tam giác bằng nhau, các góc của hình vuông và sự kiện rằng một dãy giảm các số nguyên dương phải dừng. Heath kết thúc lập luận theo một cách khác. Ở mỗi bước, cạnh giảm đi hơn một nửa, vì $d - s < s/2$. Vậy theo X.1 (@lem:eucl-x1), sẽ có “một hình vuông nhỏ tùy ý, mà cạnh và đường chéo của nó là các bội nguyên của một đơn vị hữu hạn: điều này là vô lý” [@heath1908, vol. III, p. 20]. Cách đó cần tiên đề Archimedes; cách dùng các số nguyên thì không cần.

Bước này đảo ngược được. Từ một hình vuông có cạnh $a$ và đường chéo $d$, hình vuông có cạnh $a + d$ có đường chéo $2a + d$. Áp dụng quy tắc này cho các số $a = d = 1$, bạn được các cặp $(2, 3)$, $(5, 7)$, $(12, 17)$ của @sec:eucl-opening. Heath nhận xét rằng đây là mối liên hệ giữa chứng minh này với số cạnh và số đường chéo (p. 20). @sec:eucl-anthyphairesis theo dõi mối liên hệ này.

## Theodorus và các căn cho tới 17

Văn bản cổ nhất đưa ra các đường thẳng vô ước ngoài đường chéo là cuộc đối thoại Theaetetus của Plato, từ thế kỷ 4 trước Công nguyên. Chàng trai trẻ Theaetetus nói về thầy của mình, nhà hình học Theodorus ở Cyrene. Trong bản dịch của Fowler, ở 147d [@plato1921, p. 25]:

> “Theodorus đây đã vẽ cho chúng tôi vài hình để minh họa về các căn, chỉ ra rằng các hình vuông chứa ba bộ vuông và năm bộ vuông không thông ước về chiều dài với đơn vị bộ, và cứ thế, chọn lần lượt từng hình một cho tới hình vuông chứa mười bảy bộ vuông; và tới đó thì ông dừng lại.”

Bằng lời hiện đại, cạnh của một hình vuông có diện tích $n$ là vô ước với đơn vị khi $n = 3, 5, 6, 7, 8, 10, \ldots, 17$, các số không phải là số chính phương. Đoạn văn không đưa ra chứng minh, và nó không nói vì sao Theodorus dừng ở 17. Heath thuật lại nhiều cố gắng lấp khoảng trống này [@heath1921v1, pp. 202-209]. Một cố gắng điều chỉnh chứng minh bằng lẻ và chẵn cho từng trường hợp. Heath thuật lại hai phản bác: sự điều chỉnh đó quá dễ để được coi là một phát hiện mới, và không cần lặp lại nó cho từng trường hợp tới 17. Ông thấy phản bác thứ hai là mạnh. Năm 1915, Zeuthen đề xuất rằng Theodorus đã dùng phép trừ qua lại, quá trình của X.2. Heath gọi giả thuyết này là tài tình và ghi nhận rằng chính Zeuthen thừa nhận nó phải mãi là một giả thuyết. @exr:eucl-theodorus yêu cầu bạn thử một giả thuyết như thế.

Với @thm:reals-nth-root từ N1, ta sẽ nói rằng $\sqrt n$ tồn tại với mọi $n$, và là số vô tỉ khi $n$ không phải là số chính phương. Theodorus có các đường thẳng, không có các số, và ông chứng minh lần lượt từng trường hợp.

## Hippasus, một truyền thuyết

@sec:srcm-legends đã đưa ra các câu chuyện cổ nhất về Hippasus. Chúng đến từ Iamblichus, khoảng 800 năm sau các sự kiện, trong những dị bản không thống nhất với nhau về tội lỗi và về kết cục. Một scholium của Quyển X, mà Heath thuật lại, kể câu chuyện không nêu tên [@heath1908, vol. III, p. 1]. Nó nói rằng “người đầu tiên trong phái Pythagoras công bố việc nghiên cứu những điều này đã chết trong một vụ đắm tàu”. Người viết scholium đã nghi ngờ câu chuyện, và phỏng đoán rằng những người kể nó “có lẽ đã nói theo lối ẩn dụ”. Cuốn sách này giữ câu chuyện như một truyền thuyết. Các nguồn cho thấy rằng những người đọc về sau đã gắn tính vô ước với phái Pythagoras. Chúng không cho thấy ai đã tìm ra nó, hay khi nào, hay điều gì đã xảy ra với người đó.

::: check chk:eucl-incommensurable

1. Trong chứng minh, hình vuông có cạnh 5 và đường chéo 7 sẽ cho một hình vuông có cạnh 2 và đường chéo 3. Hãy kiểm tra điều này, và nói vì sao chứng minh của @thm:eucl-side-diagonal không áp dụng cho cặp 5 và 7.
2. Vì sao các số $m - n$ và $2n - m$ dương?
3. 2 và $\sqrt 8$ có thông ước không? $\sqrt 2$ và $\sqrt 8$ có thông ước không?
:::
