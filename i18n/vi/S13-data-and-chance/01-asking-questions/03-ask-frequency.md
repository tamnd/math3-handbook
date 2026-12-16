---
title: Đếm các câu trả lời
source: content/S13-data-and-chance/01-asking-questions/03-ask-frequency.md
source_hash: "e90baa2f"
translator: agent
reviewed_by: ""
---

Kim hỏi 25 học sinh của lớp mình: “Bạn thích quả nào nhất: táo, chuối, xoài hay cam?”. Bạn ấy ghi các câu trả lời theo thứ tự nhận được: xoài, táo, xoài, chuối, cam, táo, và cứ thế. Một danh sách 25 từ thì khó đọc. Để thấy cả lớp thích gì, Kim phải đếm xem mỗi loại quả xuất hiện bao nhiêu lần. Bạn ấy lập một bảng kiểm đếm, như trong S2, mỗi câu trả lời một vạch, theo từng nhóm năm vạch. Rồi bạn ấy viết mỗi số đếm thành một con số, ở @fig:ask-tally.

::: figure fig:ask-tally {fig=s13-ask-tally width=0.85}
Loại quả yêu thích của 25 học sinh. Bên trái: một bảng kiểm đếm, với vạch thứ năm gạch ngang qua mỗi nhóm bốn vạch. Bên phải: bảng tần số của cùng dữ liệu đó, với tổng ở hàng cuối.
:::

## Tần số

::: definition def:ask-frequency (Tần số và bảng tần số) {lean="none: the school names for the number of data values equal to a given value and for the table of these numbers"}
**Tần số** của một giá trị là số giá trị dữ liệu bằng giá trị đó. Một **bảng tần số** liệt kê các giá trị có thể có ở một cột và tần số của chúng ở cột bên cạnh.
:::

Trong dữ liệu của Kim, tần số của xoài là 9 và tần số của cam là 4. Một giá trị không ai chọn có tần số 0. Bảng tần số cũng dùng được cho dữ liệu định lượng, khi dữ liệu chỉ có vài giá trị khác nhau. Ví dụ, số anh chị em của học sinh một lớp là 0, 1, 2, 3 và đôi khi 4.

Tổng của một bảng tần số là một phép kiểm tra mà ta không bao giờ bỏ qua.

::: proposition prop:ask-total (Các tần số cộng lại bằng số giá trị dữ liệu)
Giả sử mỗi giá trị dữ liệu bằng đúng một trong các giá trị của một bảng tần số. Khi đó các tần số của bảng cộng lại bằng số giá trị dữ liệu.
:::

::: proof
Tần số của một giá trị đếm các giá trị dữ liệu bằng giá trị đó. Mỗi giá trị dữ liệu bằng đúng một giá trị của bảng, nên nó được đếm trong đúng một tần số. Vậy khi ta cộng tất cả các tần số, ta đếm mỗi giá trị dữ liệu một lần, và tổng là số giá trị dữ liệu.
:::

Nếu tổng của một bảng không bằng số giá trị dữ liệu, thì có một giá trị dữ liệu đã bị đếm hai lần hoặc bị bỏ sót. Trong bảng của Kim, $7 + 5 + 9 + 4 = 25$, bằng số học sinh, nên phép đếm qua được phép kiểm tra.

## Các phần của toàn thể

Tần số cho ta biết bao nhiêu. Thường ta muốn biết phần nào của nhóm đã đưa ra một câu trả lời. Xoài có tần số 9 trên 25 học sinh, nên phân số chỉ phần của lớp thích xoài nhất là $\tfrac{9}{25}$. Viết dưới dạng [[percent|phần trăm]], đó là $\tfrac{36}{100}$, hay 36%. Đây là một [[part-to-whole-ratio|tỉ số phần với toàn thể]] của S9: phần là 9 và toàn thể là 25.

::: proposition prop:ask-fractions (Các phần tạo thành một toàn thể)
Giả sử mỗi giá trị trong $n$ giá trị dữ liệu bằng đúng một giá trị của một bảng tần số. Khi đó các phân số $\tfrac{f}{n}$, mỗi phân số ứng với một tần số $f$ của bảng, cộng lại bằng 1, và các phần trăm cộng lại bằng 100%.
:::

::: proof
Tất cả các phân số có cùng mẫu số $n$, nên tổng của chúng bằng tổng các tần số chia cho $n$. Theo @prop:ask-total, tổng các tần số là $n$. Vậy tổng các phân số là $\tfrac{n}{n} = 1$. Mỗi phần trăm bằng 100 lần phân số của nó, nên các phần trăm cộng lại bằng $100 \times 1 = 100$.
:::

::: example ex:ask-percents (Các loại quả dưới dạng phần trăm)
Hãy viết mỗi tần số trong bảng của Kim dưới dạng phần trăm của lớp.

Bước 1. Toàn thể là 25 học sinh. Để biến một phân số có mẫu số 25 thành một phân số có mẫu số 100, hãy nhân cả tử số và mẫu số với 4.

Bước 2. Táo: $\tfrac{7}{25} = \tfrac{28}{100} = 28\%$. Chuối: $\tfrac{5}{25} = \tfrac{20}{100} = 20\%$. Xoài: $\tfrac{9}{25} = 36\%$. Cam: $\tfrac{4}{25} = 16\%$.

Bước 3. Kiểm tra bằng @prop:ask-fractions: $28 + 20 + 36 + 16 = 100$.
:::

Khi toàn thể không phải là ước của 100, các phần trăm không phải là số tự nhiên. Ta làm tròn chúng, và khi đó các phần trăm đã làm tròn có thể cộng lại bằng 99% hoặc 101%. Sai số nhỏ này đến từ việc làm tròn, không phải từ phép đếm. Bản thân các phân số luôn cộng lại bằng đúng 1.

::: example ex:ask-rounding (Một phản ví dụ: các phần trăm đã làm tròn)
Trong một lớp 30 học sinh, 10 bạn thích bóng đá nhất, 10 bạn thích bóng rổ và 10 bạn thích bơi. Mỗi môn có phân số $\tfrac{10}{30} = \tfrac{1}{3}$, khoảng 33.3%. Làm tròn đến phần trăm nguyên, bảng ghi 33%, 33% và 33%, với tổng 99%. Bảng không sai. Việc làm tròn đã làm mất $\tfrac{1}{3}$ phần trăm ở mỗi dòng.
:::

::: pitfall pit:ask-overlap (Một học sinh ở hai hàng)
Leo hỏi: “Bạn chơi những môn thể thao nào?”. Một số bạn chơi cả bóng đá và bơi, nên các bạn ấy được đếm ở hai hàng. Các tần số của Leo cộng lại bằng 34 cho một lớp 28 học sinh. Điều này không trái với @prop:ask-total, vì mệnh đề cần mỗi giá trị dữ liệu nằm ở đúng một hàng. Nhưng Leo không thể nói rằng $\tfrac{12}{34}$ của lớp chơi bóng đá. Mỗi môn thể thao là một câu hỏi riêng: 12 trong 28 học sinh chơi bóng đá, và đó là $\tfrac{12}{28} = \tfrac{3}{7}$ của lớp.
:::

::: check chk:ask-frequency
1. Câu trả lời của 12 học sinh cho câu hỏi “Bạn nuôi bao nhiêu con vật?” là 0, 2, 1, 0, 1, 1, 3, 0, 1, 2, 1, 0. Hãy lập một bảng tần số.
2. Phân số nào chỉ phần của 12 học sinh ở câu 1 không nuôi con vật nào? Hãy viết nó dưới dạng phần trăm.
3. Một bảng tần số của 40 câu trả lời có các tần số 12, 9 và 15. Tần số của giá trị thứ tư, cũng là giá trị cuối cùng, là bao nhiêu?
4. Ba phân số của một bảng là $\tfrac{1}{4}$, $\tfrac{1}{3}$ và $\tfrac{1}{6}$. Còn một giá trị nữa. Phân số của nó là bao nhiêu?
:::
