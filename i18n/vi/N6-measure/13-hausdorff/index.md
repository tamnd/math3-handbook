---
title: "Độ đo Hausdorff và số chiều"
source: content/N6-measure/13-hausdorff/index.md
source_hash: "408b9bee"
translator: agent
reviewed_by: ""
---

Độ đo Lebesgue gán cho tập Cantor và cho một đường tròn trong mặt phẳng độ đo $0$. Nhưng các tập này không rỗng: đường tròn có một độ dài, và tập Cantor có nhiều điểm hơn mọi tập đếm được. Làm thế nào để đo các tập mỏng như vậy? Ta phủ tập bằng các tập nhỏ và cộng một lũy thừa của các đường kính của chúng. @fig:haus-opening làm việc này cho một đường cong, tập Cantor và một hình vuông. Mỗi tập có một lũy thừa mà với nó các tổng vẫn bị chặn và không dần tới $0$, và lũy thừa này là số chiều của tập.

::: figure fig:haus-opening {fig=n6-haus-opening width=0.95}
Ba tập được phủ bằng các tập nhỏ. Trái: một phần tư đường tròn đơn vị trong $12$ hình tròn có đường kính $2 \sin(\pi/48)$, với $\sum d_j \approx 1.570$, gần độ dài $\pi/2$. Giữa: các bước $C_0, \dots, C_3$ của tập Cantor và $8$ khoảng của $C_3$, với $\sum d_j^{\,s} = 1$ khi $s = \log 2/\log 3$. Phải: hình vuông đơn vị trong $16$ hình tròn có đường kính $\sqrt2/4$, với $\sum d_j^{\,2} = 2$.
:::

Các tổng cần một độ đo dùng được trong mọi không gian mêtric, nên ta bắt đầu với phép thử của Carathéodory cho các độ đo ngoài mêtric (@sec:haus-metric-outer). Tiếp theo là các độ đo Hausdorff $\mathcal{H}^s$ (@sec:haus-measure), và cùng với chúng là số chiều Hausdorff (@sec:haus-dimension). Với các tập tự đồng dạng, số chiều là nghiệm của một phương trình (@sec:haus-self-similar). Số chiều đếm hộp dễ tính hơn, và máy tính có thể ước lượng nó từ các điểm (@sec:haus-box). Mục cuối nhìn lại cả tập sách (@sec:haus-next).

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các độ đo Hausdorff và nói vì sao các tập Borel đo được đối với chúng;
- so sánh $\mathcal{H}^s$ với độ đo đếm và với độ đo Lebesgue, và nói hằng số nào xuất hiện;
- tìm số chiều Hausdorff của các tập đếm được, các tập mở, các đường cong và các tập tự đồng dạng;
- chứng minh các cận dưới bằng nguyên lý phân bố khối lượng;
- tính số chiều đếm hộp của một tập từ các điểm của nó.

## Kiến thức cần có

Từ Chương 3 bạn cần độ đo ngoài, định lý Carathéodory, tính duy nhất của độ đo Lebesgue và độ đo Cantor $\mu_c$ (@def:omeas-outer-measure, @thm:omeas-caratheodory, @thm:omeas-translation-unique, @prop:omeas-cantor-measure). Từ N3 bạn cần không gian mêtric, tập Cantor, các hệ hàm lặp và tập hút của chúng (@def:cpt-cantor-set, @def:cmap-ifs, @thm:cmap-hutchinson).
