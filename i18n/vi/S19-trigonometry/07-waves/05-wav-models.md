---
title: "Sóng trong thế giới quanh ta"
source: content/S19-trigonometry/07-waves/05-wav-models.md
source_hash: "7bd31d74"
translator: agent
reviewed_by: ""
---

Độ cao của một ghế trên vòng quay, độ sâu của nước trong một bến cảng và số giờ có ánh sáng ban ngày tăng lên rồi giảm xuống, hết lần này đến lần khác. Trong mục này, ta mô hình hóa chúng bằng các hàm sin tổng quát.

## Cách xây dựng một mô hình

Để mô hình hóa một đại lượng lặp lại theo hình dạng của một làn sóng:

1. chọn biến và đơn vị của nó, chẳng hạn $t$ tính bằng giờ sau nửa đêm;
2. tìm giá trị lớn nhất $M$ và giá trị nhỏ nhất $m$, rồi tính $A = \frac{M - m}{2}$ và $D = \frac{M + m}{2}$;
3. tìm chu kỳ $T$ rồi tính $B = \frac{2\pi}{T}$;
4. tìm một thời điểm mà đại lượng lớn nhất, và dùng côsin với thời điểm này làm $h$; hoặc tìm một thời điểm mà nó cắt đường trung bình theo hướng đi lên, và dùng sin;
5. kiểm tra công thức tại hai điểm khác của dữ liệu.

Một mô hình chỉ mô tả dữ liệu một cách gần đúng. Các làn sóng thực không đúng là hàm sin tổng quát, và chu kỳ cũng như độ cao của chúng thay đổi một chút từ làn sóng này sang làn sóng tiếp theo.

## Trở lại vòng quay

::: example ex:wav-wheel (Lên ghế ở điểm thấp nhất)
Trên hầu hết các vòng quay lớn, hành khách lên ghế ở điểm thấp nhất. Vòng quay của ta có bán kính 10 m, tâm ở độ cao 12 m và quay một vòng trong 8 phút. Ghế xuất phát ở điểm thấp nhất, ở độ cao 2 m. Tìm độ cao của nó sau $t$ phút, và thời gian nó ở cao hơn 17 m trong mỗi vòng.

Ở đây $M = 22$, $m = 2$, nên $A = 10$ và $D = 12$, và $T = 8$ cho $B = \frac{\pi}{4}$. Tại $t = 0$, độ cao nhỏ nhất. Hàm số $-\cos$ có giá trị nhỏ nhất tại 0, nên
$$ h(t) = 12 - 10\cos\frac{\pi t}{4} . $$
Kiểm tra: $h(4) = 12 - 10\cos\pi = 22$ ở điểm cao nhất, và $h(2) = 12$ sau một phần tư vòng.

Ghế ở cao hơn 17 m khi $\cos\frac{\pi t}{4} < -\frac12$. Trong một vòng, $0 \le \frac{\pi t}{4} < 2\pi$, theo các giá trị của Chương 2 và đồ thị của côsin, côsin nhỏ hơn $-\frac12$ đúng khi nằm giữa $\frac{2\pi}{3}$ và $\frac{4\pi}{3}$. Điều này cho $\frac{8}{3} < t < \frac{16}{3}$. Vậy ghế ở cao hơn 17 m trong $\frac{8}{3}$ phút, tức là một phần ba mỗi vòng.
:::

## Thủy triều

Nước trong một bến cảng ven biển dâng lên và rút xuống khoảng hai lần mỗi ngày. Thời gian từ một lần nước lớn đến lần tiếp theo là khoảng 12 giờ 25 phút. Thủy triều đi theo Mặt Trăng, và mỗi ngày Mặt Trăng trở lại phía trên cùng một nơi muộn hơn một chút.

::: example ex:wav-tide (Một mô hình thủy triều)
Ở một bến cảng, độ sâu của nước lúc nước lớn là 4,6 m, vào lúc 3 giờ 00. Vào lần nước ròng tiếp theo, lúc 9 giờ 12, độ sâu là 0,8 m. Tìm một mô hình, và độ sâu lúc giữa trưa.

Gọi $t$ là thời gian tính bằng giờ sau nửa đêm. Khi đó $M = 4.6$ và $m = 0.8$, nên $A = 1.9$ và $D = 2.7$. Từ nước lớn đến nước ròng là nửa chu kỳ, $6.2$ giờ, nên $T = 12.4$ và $B = \frac{2\pi}{12.4}$. Độ sâu lớn nhất tại $t = 3$, nên ta dùng côsin với $h = 3$:
$$ d(t) = 2.7 + 1.9\cos\frac{2\pi(t - 3)}{12.4} . $$
Lúc giữa trưa, $t = 12$ và máy tính cho $d(12) \approx 2.7 + 1.9 \cdot (-0.152) \approx 2.41$ m. Nước đang dâng: nước ròng là lúc 9 giờ 12, và lần nước lớn tiếp theo là tại $15.4$ giờ, tức là lúc 15 giờ 24. @fig:wav-tide vẽ mô hình trong một ngày.
:::

::: figure fig:wav-tide {fig=s19-wav-tide width=0.85}
Mô hình $d(t) = 2.7 + 1.9\cos\frac{2\pi(t - 3)}{12.4}$ của độ sâu của nước, với đường trung bình $d = 2.7$ vẽ nét đứt.
:::

Một chiếc thuyền cần nước sâu 2 m chỉ có thể vào cảng khi $d(t) \ge 2$. Trên đồ thị, đây là chỗ làn sóng nằm phía trên đường thẳng $d = 2$. Để tìm các thời điểm chính xác, ta phải giải một phương trình chứa côsin, và đó là chủ đề của Chương 12. Bây giờ ta có thể đọc các thời điểm gần đúng từ đồ thị.

## Ánh sáng ban ngày

Ở xa xích đạo, ngày dài vào mùa hè và ngắn vào mùa đông. Độ dài của ngày lặp lại mỗi năm, và đồ thị của nó trong một năm gần với một hàm sin tổng quát có chu kỳ 365 ngày.

::: example ex:wav-daylight (Số giờ có ánh sáng ban ngày)
Ở vĩ độ $21^\circ$ bắc, ngày dài nhất có khoảng 13,3 giờ có ánh sáng ban ngày, vào khoảng ngày 20 tháng 6, và ngày ngắn nhất có khoảng 10,7 giờ, vào khoảng ngày 21 tháng 12. Vào các ngày xuân phân và thu phân, khoảng ngày 21 tháng 3 và ngày 23 tháng 9, ngày và đêm mỗi thứ dài khoảng 12 giờ.

Gọi $t$ là số thứ tự của ngày trong năm, với $t = 1$ vào ngày 1 tháng 1. Khi đó $A = 1.3$, $D = 12$ và $B = \frac{2\pi}{365}$. Ngày 21 tháng 3, tức là ngày thứ 80, độ dài là 12 giờ và đang tăng. Vậy sin với $h = 80$ cho
$$ L(t) = 12 + 1.3\sin\frac{2\pi(t - 80)}{365} . $$
Nó đạt giá trị lớn nhất sau đó một phần tư năm, tại $t = 80 + 91.25 \approx 171$, tức là ngày 20 tháng 6. Vào ngày 15 tháng 5, ngày thứ 135, mô hình cho $L(135) \approx 12 + 1.3 \cdot 0.81 \approx 13.1$ giờ.
:::

Các số của mô hình này là gần đúng, nhưng nó cho thấy các đặc điểm chính: độ dài thay đổi nhanh nhất gần các ngày xuân phân và thu phân, nơi hàm sin tổng quát cắt đường trung bình của nó, và chậm nhất gần ngày dài nhất và ngày ngắn nhất.

::: check chk:wav-models
1. Trong @ex:wav-tide, lần nước ròng tiếp theo sau 15 giờ 24 vào lúc nào? Khi đó độ sâu là bao nhiêu?
2. Một lò xo làm một vật nặng chuyển động lên xuống giữa các độ cao 20 cm và 50 cm, và nó thực hiện 3 dao động trọn mỗi giây. Tại $t = 0$, vật ở điểm cao nhất. Viết độ cao của nó như một hàm số của $t$ tính bằng giây.
3. Trong @ex:wav-daylight, mô hình cho kết quả gì với ngày 21 tháng 12, ngày thứ 355?
:::
