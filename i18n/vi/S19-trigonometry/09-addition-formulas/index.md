---
title: "Công thức cộng"
source: content/S19-trigonometry/09-addition-formulas/index.md
source_hash: "154065c9"
translator: agent
reviewed_by: ""
---

Từ Chương 2, ta biết chính xác sin và côsin của $30^\circ$, $45^\circ$ và $60^\circ$. Góc $75^\circ$ bằng $45^\circ + 30^\circ$. Liệu ta có thể tìm $\sin 75^\circ$ từ các giá trị của $45^\circ$ và $30^\circ$ không? Dự đoán đầu tiên là $\sin 45^\circ + \sin 30^\circ = \frac{\sqrt2}{2} + \frac12 \approx 1.21$. Dự đoán này sai, vì một giá trị sin không bao giờ lớn hơn 1. @fig:afm-opening cho thấy điểm của $75^\circ$ trên đường tròn đơn vị.

::: figure fig:afm-opening {fig=s19-afm-opening width=0.75}
Các điểm của $30^\circ$, $45^\circ$ và $75^\circ$ trên đường tròn đơn vị. Độ cao của điểm của $75^\circ$ là $\sin 75^\circ \approx 0.966$. Nó nhỏ hơn 1, và nhỏ hơn nhiều so với $\sin 45^\circ + \sin 30^\circ \approx 1.21$.
:::

Sin của một tổng không phải là tổng các sin. Nhưng có một quy tắc cho nó, và cho côsin của một tổng. Đó là các công thức cộng. Phần lớn các hằng đẳng thức lượng giác đến từ chúng: các công thức nhân đôi và các công thức góc chia đôi ở Chương 10, nhiều bước ở Chương 12, và sau này các quy tắc cho số phức ở S23 đều đến từ chúng. Trong chương này, ta chứng minh các công thức từ một sự kiện: một phép quay quanh tâm của một đường tròn không làm thay đổi độ dài của một dây cung.

::: note {for=teachers}
Mục 1 chứng minh công thức cho $\cos(a - b)$ cho mọi góc cùng một lúc, bằng công thức khoảng cách và một phép quay; không cần xét các trường hợp theo góc phần tư. Mục 2 suy ra ba công thức còn lại từ nó, bằng các giá trị tại $0$ và $\frac{\pi}{2}$, và kiểm tra công thức cho $\sin(a + b)$ bằng một hình vẽ cho các góc nhọn. Mục 3 đưa ra công thức cho $\tan(a + b)$ và góc giữa hai đường thẳng. Mục 4 viết $a\sin x + b\cos x$ thành một sóng $R\sin(x + \varphi)$. Lỗi $\sin(a + b) = \sin a + \sin b$ rất thường gặp; hãy yêu cầu học sinh thử mỗi công thức mới với hai góc mà các em đã biết giá trị.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh công thức cho $\cos(a - b)$ và suy ra từ nó các công thức cho $\cos(a + b)$, $\sin(a + b)$ và $\sin(a - b)$;
2. tìm các giá trị chính xác như $\sin 75^\circ$ và $\cos 15^\circ$;
3. dùng công thức cho $\tan(a + b)$, và tìm góc giữa hai đường thẳng từ hệ số góc của chúng;
4. viết $a\sin x + b\cos x$ thành $R\sin(x + \varphi)$, và tìm giá trị lớn nhất và nhỏ nhất của nó.

## Trước khi bắt đầu

Từ Chương 2, bạn cần các giá trị chính xác của sin và côsin của $30^\circ$, $45^\circ$ và $60^\circ$. Từ Chương 5, bạn cần điểm của một góc trên đường tròn đơn vị: góc $\theta$ có điểm $(\cos\theta, \sin\theta)$. Một phép quay quanh gốc tọa độ một góc $\varphi$ biến điểm của $\theta$ thành điểm của $\theta + \varphi$. Chương 5 cũng cho biết đường thẳng đi qua gốc tọa độ với góc $\theta$ có hệ số góc $\tan\theta$. Từ Chương 6, bạn cần radian, và từ Chương 8, bạn cần $\sin^2\theta + \cos^2\theta = 1$. Từ S16, bạn cần công thức khoảng cách @eq:pyt-distance, và từ S12, sự kiện rằng một phép quay là một phép dời hình, nên nó giữ nguyên mọi khoảng cách (@def:mov-rigid).
