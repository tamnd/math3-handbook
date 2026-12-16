---
title: "Sóng: đồ thị của sin và côsin"
source: content/S19-trigonometry/07-waves/index.md
source_hash: "6ab1c165"
translator: agent
reviewed_by: ""
---

Vòng quay lớn của Chương 5 có bán kính 10 m, và tâm của nó cao 12 m so với mặt đất. Cho nó quay một vòng trọn trong 8 phút. Một ghế xuất phát ở độ cao của tâm và đi lên. Sau $t$ phút, vòng quay đã quay được $\frac{t}{8}$ vòng, tức là góc $\frac{2\pi t}{8} = \frac{\pi t}{4}$ radian. Theo Chương 5, khi đó ghế ở độ cao
$$ h(t) = 12 + 10\sin\frac{\pi t}{4} $$
mét. @fig:wav-opening vẽ độ cao này trong 16 phút đầu tiên.

::: figure fig:wav-opening {fig=s19-wav-opening width=0.85}
Độ cao của một ghế trên vòng quay. Nó tăng từ 12 m lên 22 m, giảm xuống 2 m và trở lại 12 m trong 8 phút. Sau đó cùng một làn sóng lặp lại.
:::

Đồ thị là một làn sóng. Nó lặp lại sau mỗi 8 phút, nó dao động 10 m phía trên và phía dưới đường thẳng $h = 12$, và nó có cùng hình dạng với đồ thị của $y = \sin x$. Trong chương này, ta vẽ đồ thị của sin, côsin và tang, và ta chứng minh các tính chất của chúng. Sau đó ta co giãn và dời đồ thị của sin, như ở S17, và ta được mọi làn sóng thuộc loại này. Những làn sóng có hình dạng này mô tả thủy triều, số giờ có ánh sáng ban ngày, âm thanh và dòng điện xoay chiều.

::: note {for=teachers}
Mục 1 vẽ $y = \sin x$ và $y = \cos x$ từ đường tròn đơn vị, định nghĩa hàm số tuần hoàn, và chứng minh rằng $2\pi$ là chu kỳ nhỏ nhất và các giá trị lấp đầy $[-1, 1]$. Mục 2 nghiên cứu $y = A\sin Bx$, với biên độ $|A|$ và chu kỳ $\frac{2\pi}{B}$. Mục 3 thêm các phép dời và đọc công thức từ một đồ thị. Mục 4 vẽ tang và chứng minh các tiệm cận đứng bằng định nghĩa của S17. Mục 5 xây dựng mô hình từ dữ liệu. Lỗi thường gặp nhất là độ lệch pha của $\sin(Bx - c)$: đồ thị dời đi $\frac{c}{B}$, chứ không phải $c$. Hãy để học sinh kiểm tra mỗi công thức tại hai điểm của đồ thị.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. vẽ đồ thị của $y = \sin x$, $y = \cos x$ và $y = \tan x$, và đọc từ đó các nghiệm, các giá trị lớn nhất và nhỏ nhất và các khoảng mà hàm số tăng;
2. giải thích hàm số tuần hoàn và chu kỳ của nó là gì, và chứng minh rằng chu kỳ của sin là $2\pi$;
3. tìm biên độ, chu kỳ, đường trung bình và độ lệch pha của $y = A\sin\big(B(x - h)\big) + D$, và vẽ đồ thị của nó;
4. tìm công thức của một làn sóng từ đồ thị của nó hoặc từ một bảng dữ liệu;
5. chứng minh rằng các đường thẳng $x = \frac{\pi}{2} + k\pi$ là các tiệm cận đứng của đồ thị của tang.

## Trước khi bắt đầu

Từ Chương 6, bạn cần sin, côsin và tang của một số thực (@def:rad-trig), các quy tắc cho $t + 2k\pi$ (@prop:rad-repeat) và các quy tắc đối xứng của @prop:rad-symmetry. Từ Chương 1, bạn cần @prop:rtt-increasing: với các góc nhọn, góc lớn hơn có sin lớn hơn và tang lớn hơn. Từ S17, bạn cần các phép biến đổi đồ thị (@thm:tr-horizontal, @thm:tr-vertical-stretch, @thm:tr-horizontal-stretch, @thm:tr-combined), các hàm số [[odd-function|lẻ]] và [[even-function|chẵn]] (@def:eo-odd, @def:eo-even), và tiệm cận đứng (@def:rfn-vertical).
