---
title: "Hàm số lượng giác ngược"
source: content/S19-trigonometry/11-inverse-trig/index.md
source_hash: "394cdf8d"
translator: agent
reviewed_by: ""
---

Một chiếc thang dài 5 m dựa vào tường, và đầu thang cách mặt đất 4 m. Thang tạo với mặt đất một góc bao nhiêu? Sin của góc này là $\frac45 = 0.8$, nên ta cần góc có sin bằng $0.8$. Máy tính có một phím cho việc này, thường mang nhãn $\sin^{-1}$. Nó cho $53.13^\circ$.

Nhưng $\sin 126.87^\circ$ cũng bằng $0.8$, và sin của mọi góc $53.13^\circ + 360^\circ k$ và $126.87^\circ + 360^\circ k$ cũng vậy. @fig:atr-opening cho thấy điều tương tự với giá trị $\frac12$. Đường thẳng $y = \frac12$ cắt làn sóng sin tại vô số điểm. Vậy câu hỏi “góc nào có sin bằng $0.8$?” có vô số câu trả lời, và máy tính chọn một trong số đó.

::: figure fig:atr-opening {fig=s19-atr-opening width=1}
Đồ thị của $y = \sin x$ và đường thẳng $y = \frac12$. Đường thẳng cắt làn sóng tại vô số điểm. Chỉ một trong số đó nằm trên phần được tô màu, phía trên khoảng từ $-\frac{\pi}{2}$ đến $\frac{\pi}{2}$: điểm có $x = \frac{\pi}{6}$.
:::

Trong chương này ta xem máy tính chọn câu trả lời nào, và vì sao. Như trong S17, ta làm cho một hàm số trở thành đơn ánh bằng cách thu hẹp tập xác định của nó, rồi lấy hàm số ngược. Cách này cho ba hàm số mới: hàm arcsin, hàm arccos và hàm arctan. Chúng biến một giá trị của sin, côsin hoặc tang trở lại thành một góc.

::: note {for=teachers}
Mục 1 định nghĩa hàm arcsin bằng phép thu hẹp của S17 và giới thiệu giá trị chính. Mục 2 làm tương tự với côsin và tang. Mục 3 chứng minh $\arcsin x + \arccos x = \frac{\pi}{2}$ và tìm các hàm hợp như $\cos(\arcsin x)$ bằng một tam giác vuông. Mục 4 cộng các arctan bằng công thức của Chương 9 và kết thúc với công thức Machin cho $\pi$. Cuốn sách viết $\arcsin x$ và chỉ nhắc tới $\sin^{-1}$ như nhãn trên phím máy tính; xem ghi chú về lỗi này ở phần đầu sách. Quy tắc $\arcsin(\sin x) = x$ sai bên ngoài $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, và học sinh nên thử nó với $x = \frac{5\pi}{6}$.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. định nghĩa $\arcsin$, $\arccos$ và $\arctan$, và cho biết tập xác định, tập giá trị và đồ thị của chúng;
2. tìm các giá trị chính xác như $\arcsin\left(-\frac12\right)$ và $\arccos\left(-\frac{\sqrt3}{2}\right)$, và dùng máy tính cho các giá trị khác;
3. dùng các quy tắc triệt tiêu một cách cẩn thận, và tìm các giá trị như $\cos\left(\arcsin\frac35\right)$ bằng một tam giác vuông;
4. cộng hai arctan bằng công thức của $\tan(a + b)$, và chứng minh rằng $\arctan\frac12 + \arctan\frac13 = \frac{\pi}{4}$.

## Trước khi bắt đầu

Từ S17 bạn cần hàm số ngược (@def:finv-inverse), các quy tắc triệt tiêu (@prop:finv-cancel), thu hẹp của một hàm số trên một tập xác định nhỏ hơn (@def:finv-restriction) và phép đối xứng qua đường thẳng $y = x$ (@thm:finv-mirror). Từ Chương 2 bạn cần các giá trị chính xác của $30^\circ$, $45^\circ$ và $60^\circ$. Từ Chương 5 và 6 bạn cần điểm $(\cos\theta, \sin\theta)$ và radian. Từ Chương 7 bạn cần đồ thị của sin, côsin và tang. Sin đồng biến trên $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ (@prop:wav-increasing) và nhận mọi giá trị từ $-1$ đến 1 (@prop:wav-range). Côsin nghịch biến trên $[0, \pi]$ (@exr:wav-cos-decreasing). Tang đồng biến trên $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ và nhận mọi giá trị thực trên đó (@thm:wav-tangent). Từ Chương 8 bạn cần quy tắc $\sin^2\theta + \cos^2\theta = 1$. Từ Chương 9 bạn cần công thức của $\tan(a + b)$ (@thm:afm-tangent), và từ Chương 10 cần công thức nhân đôi (@thm:dha-double). Một ví dụ dùng định lý côsin của Chương 4.
