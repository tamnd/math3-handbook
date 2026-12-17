---
title: Giá trị ngoại lai, và cách chọn một số đo xu thế trung tâm
source: content/S13-data-and-chance/03-mean-median-mode/04-mid-outliers.md
source_hash: "9994a72a"
translator: agent
reviewed_by: ""
---

Minh bấm giờ quãng đường đi bộ đến trường trong 9 ngày: 6, 7, 7, 8, 8, 8, 9, 9 và 10 phút. Số trung bình cộng là 8 phút, và số trung vị cũng vậy. Vào ngày cuối, một con đường bị chặn, và quãng đi bộ mất 46 phút thay vì 10. @fig:mid-outlier cho thấy một ngày này tác động thế nào lên hai số đo xu thế trung tâm.

::: figure fig:mid-outlier {fig=s13-mid-outlier width=1}
Thời gian đi bộ của Minh trong 9 ngày. Trên: số trung bình cộng và số trung vị đều là 8. Dưới: thời gian cuối là 46 thay vì 10. Số trung vị vẫn là 8, còn số trung bình cộng chuyển thành 12.
:::

## Những giá trị ở xa phần còn lại

::: definition def:mid-outlier (Giá trị ngoại lai) {lean="none: the school name for a data value that lies far from the other values; the book gives a rule for far in Chapter 5"}
Một **giá trị ngoại lai** là một giá trị dữ liệu nằm xa các giá trị khác của dữ liệu, đến mức nó không khớp với khuôn mẫu của phần còn lại.
:::

Thời gian 46 phút là một giá trị ngoại lai. Ở Chương 5, ta đưa ra một quy tắc để quyết định khi nào một giá trị đủ xa để được tính là giá trị ngoại lai. Bây giờ, ta đánh giá bằng mắt, từ một biểu đồ chấm.

Một giá trị ngoại lai đặt ra một câu hỏi, như ở Chương 2. Nó có thể là một lỗi, chẳng hạn 46 được viết thay cho 4.6. Khi đó ta sửa nó. Hoặc nó có thể là thật, như con đường bị chặn của Minh. Khi đó ta giữ nó lại, và ta nói rõ điều gì đã xảy ra.

::: proposition prop:mid-outlier (Một giá trị ngoại lai làm dịch chuyển số trung bình cộng nhưng không làm dịch chuyển số trung vị)
Dữ liệu có $n \geq 3$ giá trị. Khi giá trị lớn nhất tăng thêm $d$, số trung bình cộng tăng thêm $\dfrac{d}{n}$, và số trung vị không thay đổi.
:::

::: proof
Tổng của dữ liệu tăng thêm $d$, nên số trung bình cộng, tức là tổng chia cho $n$, tăng thêm $\dfrac{d}{n}$. Giá trị lớn nhất vẫn là lớn nhất, nên nó vẫn ở vị trí cuối, vị trí $n$, và các giá trị khác giữ nguyên vị trí. Số trung vị chỉ dùng các vị trí ở giữa: vị trí $\dfrac{n + 1}{2}$ khi $n$ lẻ, và các vị trí $\dfrac{n}{2}$ và $\dfrac{n}{2} + 1$ khi $n$ chẵn. Với $n \geq 3$, các vị trí này đều nhỏ hơn $n$. Vậy số trung vị dùng cùng các giá trị như trước, và nó không thay đổi.
:::

Với Minh, $n = 9$ và $d = 46 - 10 = 36$. Số trung bình cộng tăng thêm $36 \div 9 = 4$, từ 8 lên 12. Số trung vị vẫn là 8. Ta nói rằng số trung vị vững trước các giá trị ngoại lai, còn số trung bình cộng thì không.

::: example ex:mid-not-outlier (Một phản ví dụ: giá trị lớn nhất trong một đuôi)
Với tiền tiêu vặt ở đầu chương, 25 là số lớn nhất trong chín số tiền đầu tiên. Nhưng nó chỉ hơn 20 là 5, và các giá trị từ 5 đến 25 trải đều. Giá trị 25 khớp với khuôn mẫu, nên nó không phải một giá trị ngoại lai. Giá trị 120 thì là giá trị ngoại lai.
:::

## Hình dạng và trung tâm

Với dữ liệu đối xứng, số trung bình cộng và số trung vị bằng nhau.

::: proposition prop:mid-symmetric (Số trung bình cộng của dữ liệu đối xứng)
Nếu dữ liệu đối xứng qua giá trị $c$, thì số trung bình cộng của chúng là $c$.
:::

::: proof
Với mỗi số $d > 0$, các giá trị $c - d$ và $c + d$ có cùng tần số, gọi là $f$. Gộp lại, $2 \times f$ giá trị này có tổng $f \times (c - d) + f \times (c + d) = 2 \times f \times c$, như thể mỗi giá trị đều bằng $c$. Các giá trị bằng $c$ thì vốn đã là $c$. Vậy tổng của tất cả $n$ giá trị dữ liệu là $n \times c$, và số trung bình cộng là $n \times c \div n = c$.
:::

Trong một bài tập, bạn chứng minh rằng số trung vị của dữ liệu đối xứng cũng là $c$. Với dữ liệu lệch, số trung bình cộng và số trung vị tách nhau ra, ở @fig:mid-shapes. Vài giá trị lớn của một đuôi bên phải kéo số trung bình cộng sang phải, giống như một giá trị ngoại lai. Số trung vị không đi theo chúng. Vậy với dữ liệu lệch phải, số trung bình cộng thường lớn hơn số trung vị.

::: figure fig:mid-shapes {fig=s13-mid-shapes width=1}
Số trung bình cộng và số trung vị với ba hình dạng. (a) Đối xứng: cả hai đều là 5. (b) Lệch phải: số trung bình cộng 3.55 nằm bên phải số trung vị 3. (c) Lệch trái: số trung bình cộng 6.45 nằm bên trái số trung vị 7.
:::

## Chọn một số đo xu thế trung tâm

Mỗi số đo trả lời một câu hỏi khác nhau.

- Số trung bình cộng trả lời: nếu tổng được chia đều, mỗi người sẽ được bao nhiêu? Hãy dùng nó khi tổng là điều quan trọng, và khi dữ liệu không có giá trị ngoại lai và không có đuôi dài.
- Số trung vị trả lời: thành viên ở giữa của nhóm có bao nhiêu? Hãy dùng nó cho dữ liệu lệch và cho dữ liệu có giá trị ngoại lai, chẳng hạn giá nhà hoặc tiền tiêu vặt.
- Mốt trả lời: giá trị nào xuất hiện nhiều nhất? Hãy dùng nó cho dữ liệu định tính, và khi giá trị phổ biến nhất là điều quan trọng, chẳng hạn cỡ giày trong một cửa hàng.

::: example ex:mid-choose (Chọn số đo cho tiền tiêu vặt)
Số đo xu thế trung tâm nào mô tả tốt nhất tiền tiêu vặt ở đầu chương?

Bước 1. Nhìn hình dạng ở @fig:mid-opening. Chín giá trị nằm từ 5 đến 25, và một giá trị, 120, là giá trị ngoại lai.

Bước 2. Số trung bình cộng 25 bị giá trị ngoại lai kéo lên. Chín trong mười học sinh được ít hơn 25.

Bước 3. Số trung vị 15 có năm học sinh ở mỗi bên. Nó mô tả một học sinh bình thường, nên ta chọn số trung vị. Ta cũng có thể nêu số trung bình cộng, và nói rằng có một học sinh được nhiều hơn hẳn những bạn còn lại.
:::

::: pitfall pit:mid-mean-skewed (Coi số trung bình cộng của dữ liệu lệch là một giá trị thường gặp)
Một tờ báo viết: “Giá trung bình của một căn hộ trên con phố này là 900,000 đồng xu.” Phần lớn các căn hộ có giá khoảng 300,000 đồng xu, nhưng hai căn hộ lớn có giá vài triệu. Số trung bình cộng là đúng, nhưng người đọc nghĩ rằng đó là giá của một căn hộ bình thường. Với dữ liệu lệch, hãy đưa ra số trung vị, hoặc đưa ra cả hai.
:::

::: check chk:mid-outliers
1. Dữ liệu là 4, 5, 5, 6, 30. Tìm số trung bình cộng và số trung vị. Giá trị nào là giá trị ngoại lai?
2. Ở câu 1, số 30 là một lỗi, đúng ra là 3. Tìm số trung bình cộng và số trung vị sau khi sửa.
3. Dữ liệu đối xứng qua 7, và có 11 giá trị. Số trung bình cộng của chúng là bao nhiêu?
4. Bạn sẽ dùng số đo xu thế trung tâm nào cho thu nhập của các gia đình trong một thị trấn? Vì sao?
:::
