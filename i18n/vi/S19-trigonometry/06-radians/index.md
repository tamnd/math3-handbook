---
title: "Radian: đo góc bằng cung"
source: content/S19-trigonometry/06-radians/index.md
source_hash: "b6b06f2f"
translator: agent
reviewed_by: ""
---

Một con lắc có sợi dây dài 1 m. Nó lệch $20^\circ$ sang bên phải so với phương thẳng đứng, như ở @fig:rad-opening. Quả nặng đi được bao xa dọc theo đường đi của nó? Đường đi là một cung của đường tròn bán kính 1 m, và góc bằng $\frac{20}{360}$ của một vòng quay trọn. Vậy cung bằng $\frac{20}{360}$ của chu vi $2\pi$ m, tức là $\frac{\pi}{9} \approx 0.349$ m.

::: figure fig:rad-opening {fig=s19-rad-opening width=0.4}
Một con lắc dài 1 m lệch một góc $20^\circ$. Quả nặng chuyển động dọc theo cung $s$ của một đường tròn có tâm tại điểm treo.
:::

Đáp số chứa một thừa số khó chịu $\frac{2\pi}{360}$. Thừa số này đến từ 360 độ của một vòng quay trọn, một lựa chọn cũ không có lý do hình học nào. Trong chương này, ta đo một góc bằng cung mà nó chắn trên một đường tròn bán kính 1. Với cách đo này, con lắc dài 1 m lệch một góc 0,349, và quả nặng đi được 0,349 m. Đơn vị mới là radian. Nó làm cho các công thức về cung, hình quạt và tốc độ quay trở nên đơn giản. Nó cũng biến sin và côsin thành các hàm số của số thực, mà ta có thể vẽ đồ thị ở Chương 7.

::: note {for=teachers}
Mục 1 định nghĩa số đo radian của một góc là cung trên đường tròn đơn vị, với dấu và số vòng quay như ở Chương 5. Mục này cho quy tắc $180^\circ = \pi$ radian. Mục 2 cho cung $r\theta$, hình quạt $\frac12 r^2\theta$ và tốc độ $r\omega$ của một điểm trên một bánh xe đang quay. Mục 3 quấn trục số quanh đường tròn đơn vị và định nghĩa $\sin t$ và $\cos t$ với mọi số thực $t$. Mục 4 chứng minh $\sin x < x < \tan x$ với $0 < x < \frac{\pi}{2}$ bằng diện tích, và giải thích vì sao $\sin x \approx x$ khi $x$ nhỏ. Lỗi thường gặp nhất là máy tính để sai chế độ. Hãy yêu cầu học sinh dự đoán dấu và độ lớn của mỗi giá trị trước khi bấm nút.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. giải thích góc 1 radian là gì, và đổi giữa độ và radian;
2. tìm độ dài của một cung và diện tích của một hình quạt từ bán kính và góc tính bằng radian;
3. dùng tốc độ góc của một bánh xe đang quay để tìm tốc độ của một điểm trên bánh xe;
4. tìm $\sin t$, $\cos t$ và $\tan t$ với các số thực $t$ như $\frac{5\pi}{6}$, $-\frac{\pi}{4}$ và $7\pi$;
5. chứng minh rằng $\sin x < x < \tan x$ với $0 < x < \frac{\pi}{2}$, và dùng $\sin x \approx x$ cho các góc nhỏ.

## Trước khi bắt đầu

Từ Chương 5, bạn cần [[unit-circle|đường tròn đơn vị]], điểm $P(\theta) = (\cos\theta, \sin\theta)$ của một góc ở vị trí chuẩn (@def:uci-sin-cos), các góc cùng cạnh cuối, và các quy tắc của @thm:uci-symmetry. Từ S7, bạn cần chu vi $2\pi r$ của đường tròn (@prop:circum-formula) và diện tích hình quạt (@prop:disc-sector).
