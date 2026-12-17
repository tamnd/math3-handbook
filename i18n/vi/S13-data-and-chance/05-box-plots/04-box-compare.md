---
title: So sánh hai nhóm
source: content/S13-data-and-chance/05-box-plots/04-box-compare.md
source_hash: "099f8c1f"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi về độ dài bật xa của hai lớp. Ta tìm bộ năm số tóm tắt của mỗi lớp và vẽ hai biểu đồ hộp trên cùng một thang đo, cái này phía trên cái kia, như trong @fig:box-compare.

::: figure fig:box-compare {fig=s13-box-compare width=1}
Độ dài bật xa của hai lớp 7A và 7B dưới dạng các biểu đồ hộp trên cùng một thang đo. Số trung vị của lớp 7A, 152 cm, nằm bên phải toàn bộ hộp của lớp 7B.
:::

## Các biểu đồ hộp đặt cạnh nhau

::: definition def:box-parallel (Các biểu đồ hộp song song) {lean="none: a school picture of the box plots of several groups above one scale"}
**Các biểu đồ hộp song song** là các biểu đồ hộp của hai hay nhiều nhóm, vẽ cái này phía trên cái kia, phía trên cùng một thang đo.
:::

Với một thang đo chung cho mọi nhóm, mắt có thể so sánh vị trí và độ dài của các phần. Để so sánh hai nhóm, hãy xem bốn điều, và viết mỗi điều thành một câu về dữ liệu:

- trung tâm: số trung vị nào lớn hơn, và lớn hơn bao nhiêu;
- độ phân tán: nhóm nào có khoảng tứ phân vị lớn hơn và khoảng biến thiên lớn hơn;
- phần chồng lên nhau: bao nhiêu phần của hộp này nằm chồng lên hộp kia;
- giá trị ngoại lai: có nhóm nào có những giá trị nằm xa các giá trị còn lại không?

::: example ex:box-jumps (Lớp nào bật xa hơn?)
So sánh độ dài bật xa của hai lớp 7A và 7B.

Bước 1. Bộ năm số tóm tắt của lớp 7A là 128, 142, 152, 163, 182, và của lớp 7B là 118, 132, 140, 148, 160, tính bằng xăng-ti-mét.

Bước 2. Trung tâm. Số trung vị của lớp 7A lớn hơn số trung vị của lớp 7B là $152 - 140 = 12$ cm. Một học sinh bình thường của lớp 7A bật xa hơn một học sinh bình thường của lớp 7B.

Bước 3. Độ phân tán. Khoảng tứ phân vị của lớp 7A là $163 - 142 = 21$ cm, và của lớp 7B là $148 - 132 = 16$ cm. Các khoảng biến thiên là 54 cm và 42 cm. Độ dài bật xa của lớp 7A phân tán hơn.

Bước 4. Phần chồng lên nhau và giá trị ngoại lai. Hai hộp chồng lên nhau từ 142 đến 148 cm. Số trung vị của lớp 7A nằm trên toàn bộ hộp của lớp 7B. Các ngưỡng của lớp 7A là 110.5 và 194.5, và của lớp 7B là 108 và 172, nên không có giá trị ngoại lai nào.

Bước 5. Bằng lời: nhìn chung, lớp 7A bật xa hơn lớp 7B, và độ dài bật xa của lớp này dao động nhiều hơn. Nhưng hai nhóm chồng lên nhau, và những lần bật tốt nhất của lớp 7B tốt hơn nhiều lần bật của lớp 7A.
:::

Số trung vị của lớp 7A, 152, lớn hơn tứ phân vị trên của lớp 7B, 148. Điều này nói lên nhiều hơn là “lớp 7A giỏi hơn một chút”.

::: proposition prop:box-median-above (Một số trung vị nằm trên hộp kia)
Hai nhóm có dữ liệu định lượng. Nếu số trung vị của nhóm thứ nhất lớn hơn tứ phân vị trên $Q_3$ của nhóm thứ hai, thì ít nhất một nửa số giá trị của nhóm thứ nhất lớn hơn $Q_3$ này.
:::

::: proof
Giả sử nhóm thứ nhất có $n$ giá trị đã sắp xếp. Khi $n$ lẻ, số trung vị là giá trị ở vị trí chính giữa $\dfrac{n + 1}{2}$. Các giá trị từ vị trí này đến cuối đều không nhỏ hơn số trung vị, và có $\dfrac{n + 1}{2}$ giá trị như vậy, nhiều hơn một nửa. Khi $n$ chẵn, số trung vị là số trung bình cộng của các giá trị ở vị trí $\dfrac{n}{2}$ và $\dfrac{n}{2} + 1$. Các giá trị từ vị trí $\dfrac{n}{2} + 1$ đến cuối đều không nhỏ hơn số trung vị, và có $\dfrac{n}{2}$ giá trị như vậy, đúng một nửa số giá trị. Trong cả hai trường hợp, ít nhất một nửa số giá trị không nhỏ hơn số trung vị. Số trung vị lớn hơn $Q_3$ của nhóm thứ hai, nên các giá trị này cũng lớn hơn $Q_3$ đó.
:::

Với độ dài bật xa, ít nhất một nửa lớp 7A, tức 8 học sinh trở lên, đã bật xa hơn 148 cm. Thực tế có 9 học sinh lớp 7A làm được như vậy. Ở lớp 7B chỉ có 3 học sinh làm được, khoảng một phần tư lớp, đúng như tứ phân vị trên cho biết.

::: example ex:box-not-same-scale (Một phản ví dụ: hai thang đo)
Kim vẽ biểu đồ hộp của lớp 7A phía trên một thang đo từ 120 đến 190, và biểu đồ hộp của lớp 7B bên dưới nó, phía trên một thang đo từ 110 đến 170. Bạn ấy vẽ hai thang đo rộng bằng nhau trên trang giấy. Khi đó hai hộp có vẻ nằm ở cùng một chỗ, dù hai số trung vị chênh nhau 12 cm. Đây không phải các biểu đồ hộp song song, vì hai thang đo không giống nhau. Chỉ có thể so sánh các biểu đồ hộp bằng mắt trên cùng một thang đo.
:::

::: pitfall pit:box-every (Số trung vị cao hơn không có nghĩa là giỏi hơn với mọi người)
Sam nói: “Số trung vị của lớp 7A lớn hơn, nên mọi học sinh lớp 7A đều bật xa hơn mọi học sinh lớp 7B.” Điều này sai. Các biểu đồ hộp so sánh các nhóm, không so sánh từng học sinh. Học sinh giỏi nhất của lớp 7B bật được 160 cm, xa hơn 10 học sinh của lớp 7A. Hãy viết “nhìn chung” hoặc “một học sinh bình thường”, và cho biết hai nhóm chồng lên nhau đến đâu.
:::

::: check chk:box-compare
1. Nhóm P có bộ năm số tóm tắt 10, 14, 18, 21, 25, và nhóm Q có 8, 15, 22, 26, 31. Nhóm nào có số trung vị lớn hơn? Nhóm nào có khoảng tứ phân vị lớn hơn?
2. Với các nhóm ở câu 1, @prop:box-median-above cho biết điều gì?
3. Vì sao các biểu đồ hộp song song phải dùng cùng một thang đo?
4. Hai nhóm có cùng số trung vị, nhưng khoảng tứ phân vị khác nhau. Hãy viết một câu để so sánh chúng.
:::
