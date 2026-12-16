---
title: "Cùng một thừa số: cấp số nhân"
source: content/S20-sequences-and-series/04-geometric-sequences/index.md
source_hash: "99fd7cfd"
translator: agent
reviewed_by: ""
---

Một quả bóng rơi từ độ cao 2 m. Sau mỗi lần nảy, nó lên tới $\frac34$ độ cao mà nó vừa rơi xuống. Sau lần nảy thứ 10, nó lên cao bao nhiêu? Sau lần nảy nào thì nó lên cao chưa tới 1 cm? Nó có bao giờ ngừng nảy không?

::: figure fig:gsq-opening {fig=s20-gsq-opening width=0.8}
Quả bóng của câu hỏi mở đầu. Nó rơi từ 2 m rồi nảy lên 1,5 m; 1,125 m; 0,84 m và 0,63 m. Mỗi độ cao bằng $\frac34$ độ cao trước nó.
:::

Các độ cao là $2, 1.5, 1.125, 0.84375, \dots$ mét. Các hiệu của chúng không bằng nhau, nên chúng không lập thành một cấp số cộng. Nhưng mỗi độ cao bằng độ cao trước nó nhân với cùng một số $\frac34$. Sau 10 lần nảy, quả bóng lên tới $2 \cdot \left(\frac34\right)^{10} \approx 0.113$ m. Trong chương này ta nghiên cứu các dãy số trong đó mỗi số hạng bằng số hạng đứng trước nhân với cùng một thừa số. Chúng mô tả các lần nảy, khổ giấy, các nốt nhạc và tiền tiết kiệm.

::: note {for=teachers}
S18 đã gặp sự tăng theo một thừa số cố định, với các giá trị dương. Chương này biến ý tưởng đó thành một dãy số, với số hạng đầu bất kỳ và công bội bất kỳ khác 0. Các công cụ chính là $a_n = a_1 r^{n-1}$, lôgarit để tìm số hạng đầu tiên vượt qua một mức, và bất đẳng thức Bernoulli để đánh giá độ lớn của $r^n$. Tính chất $r^n$ tiến gần tới 0 khi $|r| < 1$ quay trở lại ở Chương 10 và 11. Tổng của cấp số nhân để dành cho Chương 5.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. xác định một dãy số có phải là cấp số nhân không, và tìm công bội của nó;
2. tìm số hạng bất kỳ của một cấp số nhân từ số hạng đầu và công bội, hoặc từ hai số hạng của nó;
3. xác định một số có phải là một số hạng không, và dùng lôgarit để tìm số hạng đầu tiên lớn hơn hoặc nhỏ hơn một mức;
4. mô tả cách các số hạng thay đổi với mỗi loại công bội: dương hay âm, có độ lớn lớn hơn hay nhỏ hơn 1;
5. dùng tính chất bình phương của mỗi số hạng bằng tích của hai số hạng kề nó, và đặt các trung bình nhân vào giữa hai số;
6. mô hình hóa khổ giấy, thang âm, các lần nảy và lãi kép bằng cấp số nhân.

## Kiến thức cần có

Từ Chương 1, bạn cần [[number-sequence|dãy số]], các [[sequence-term|số hạng]] $a_1, a_2, a_3, \dots$ của chúng, [[nth-term|công thức của số hạng thứ n]], và các [[increasing-sequence|dãy số tăng]] và [[decreasing-sequence|dãy số giảm]]. Từ Chương 2, bạn cần [[arithmetic-sequence|cấp số cộng]] và [[common-difference|công sai]] của nó. Từ S18, bạn cần [[growth-factor|hệ số tăng]], [[exponential-growth|tăng trưởng theo hàm mũ]] và [[exponential-decay|suy giảm theo hàm mũ]], bất đẳng thức Bernoulli (@prop:dbl-bernoulli) và [[logarithm|lôgarit]]. Từ S17, bạn cần [[geometric-mean|trung bình nhân]], và từ S15, tính chất trung bình cộng của hai số dương lớn hơn hoặc bằng trung bình nhân của chúng (@prop:mm-mean).
