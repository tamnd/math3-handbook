---
title: Một số có bình phương bằng -1
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/index.md
source_hash: "d678947b"
translator: agent
reviewed_by: ""
---

Năm 1572, Rafael Bombelli xuất bản một cuốn sách đại số, trong đó có một phép tính lạ. Ông xét phương trình $x^3 = 15x + 4$. Phương trình này có nghiệm $x = 4$, vì $64 = 60 + 4$, và đồ thị của nó cắt trục $x$ tại ba điểm (@fig:cx-opening). Nhưng công thức nghiệm của phương trình bậc ba, được biết từ năm 1545, lại cho nghiệm này dưới dạng tổng của hai căn bậc ba của những số có chứa $\sqrt{-121}$. Không có số thực nào có bình phương âm, nên $\sqrt{-121}$ dường như không có nghĩa gì. Dù vậy, Bombelli vẫn tính toán với nó theo những quy tắc do ông tự đặt ra, và ông nhận được đáp số 4.

::: figure fig:cx-opening {fig=s23-cx-opening width=0.6}
Đồ thị của $y = x^3 - 15x - 4$. Nó cắt trục $x$ tại $4$ và tại $-2 \pm \sqrt{3}$, nên phương trình $x^3 = 15x + 4$ có ba nghiệm thực. Công thức nghiệm của phương trình bậc ba chỉ đi đến các nghiệm này qua $\sqrt{-121}$.
:::

Chương này làm cho các quy tắc của ông trở nên chính xác. Ta thêm vào tập số thực một số mới $i$ với $i^2 = -1$, và tính toán với các biểu thức $a + bi$ theo các quy tắc đại số thông thường. Kết quả là một tập số trong đó mọi số âm đều có căn bậc hai, và mọi phương trình bậc hai đều có nghiệm.

## Mục tiêu

Học xong chương này, bạn có thể:

1. giải thích vì sao công thức nghiệm của phương trình bậc ba dẫn đến căn bậc hai của số âm;
2. viết một số phức dưới dạng $a + bi$, chỉ ra phần thực và phần ảo của nó, và kiểm tra hai số phức có bằng nhau hay không;
3. cộng, trừ, nhân các số phức, và tính các lũy thừa của $i$;
4. dùng số phức liên hợp để chia một số phức cho một số phức khác;
5. giải mọi phương trình bậc hai với hệ số thực, và tìm các căn bậc hai của một số phức.

## Kiến thức cần có

Bạn cần biết biến đổi đại số với dấu ngoặc, chẳng hạn $(a + b)^2 = a^2 + 2ab + b^2$ và $(a + b)(a - b) = a^2 - b^2$, và khai triển $(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$. Từ các tập trước, bạn cần công thức nghiệm của phương trình bậc hai, biệt thức, và quy tắc $\sqrt{a}\sqrt{b} = \sqrt{ab}$ với $a, b \ge 0$. Chương này không dùng các vectơ của Chương 1 đến Chương 5. Chúng sẽ trở lại ở Chương 7.

::: note {for=teachers}
Chương này bắt đầu từ phương trình bậc ba chứ không từ $x^2 = -1$. Học sinh bắt đầu từ $x^2 = -1$ thường hỏi vì sao ta không nói “vô nghiệm” rồi dừng lại, và với phương trình bậc hai thì câu trả lời đó là đúng. Phương trình bậc ba của Bombelli cho thấy một nghiệm thực mà công thức chỉ đi đến được qua căn bậc hai của số âm. Mục 1 là phần tạo động lực và có thể kể như một câu chuyện; chỉ có phép kiểm tra $(2 + i)^3$ ở Mục 3 là phụ thuộc vào nó. Các lỗi thường gặp là viết $\operatorname{Im}(3 + 4i) = 4i$ (@pit:cx-imaginary-part), chia riêng từng phần (@pit:cx-divide-parts), và quy tắc sai $\sqrt{-4}\sqrt{-9} = \sqrt{36}$ (@pit:cx-root-product). Hình ảnh số phức như các điểm được để đến Chương 7, để phần đại số đứng vững trước đã.
:::
