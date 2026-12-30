---
title: "Các cận dưới"
source: content/G26-convex-geometry/10-polar-bodies/08-plbd-lower.md
source_hash: "25dd70b9"
translator: agent
reviewed_by: ""
---

Các trường hợp trong @sec:plbd-mahler và @sec:plbd-cases dùng tính đối xứng hoặc một dạng đặc biệt của vật thể. Mục này phát biểu các kết quả cho số chiều tổng quát: các cận yếu hơn, trường hợp đối xứng trong không gian ba chiều, và các bản thảo tuyên bố đã chứng minh các giả thuyết. Mục này không chứng minh các kết quả đó.

::: theorem thm:plbd-bourgain-milman (Bourgain và Milman, theo Kuperberg) {lean="none: Mathlib không có tích thể tích"}
Với mỗi vật thể lồi $K = -K$ trong $\mathbb{R}^n$ có điểm trong,
$$ \operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge \frac{2^n}{\binom{2n}{n}} \, \kappa_n^2 > 2^{-n} \kappa_n^2 . $$
:::

Ta không chứng minh định lý này ở đây. Bourgain và Milman [@bourgainmilman1987] chứng minh một cận $c^n \kappa_n^2$ với một hằng số $c > 0$ không phụ thuộc vào $n$. Hằng số trong định lý là Hệ quả 1.6 của Kuperberg [@kuperberg2008], ở trang 2 của bản mở arXiv math/0610904v3. Bất đẳng thức cuối đúng vì $\binom{2n}{n} < 4^n$. Với $n = 2$, cận này là $\frac46 \pi^2 = 6.58$, nhỏ hơn giá trị đúng $8$.

::: theorem thm:plbd-dimension-three (Giả thuyết đối xứng trong không gian) {lean="none: Mathlib không có tích thể tích"}
Với mỗi vật thể lồi $K = -K$ trong $\mathbb{R}^3$ có điểm trong, $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge 32/3$. Dấu bằng xảy ra khi và chỉ khi $K$ hoặc $K^\circ$ là một hình hộp.
:::

Ta không chứng minh định lý này ở đây. Đó là Định lý 1.1 của Iriyeh và Shibata [@iriyehshibata2020], trong bản mở arXiv 1706.01749v3. Một chứng minh ngắn hơn là Định lý 1 của Fradelizi, Hubard, Meyer, Roldán-Pensado và Zvavitch [@fradelizi2022], trong arXiv 1904.10765v4. Cả hai chứng minh đều dùng ba mặt phẳng qua $0$ cắt $K$ thành tám phần có thể tích bằng nhau (Định lý 2 của bài báo thứ hai; bài báo này nói rằng đó là công thức (15) của bài báo thứ nhất).

Bài tổng quan của Fradelizi, Meyer và Zvavitch [@fradelizimeyerzvavitch2023] tập hợp các kết quả này trong các Mục 3.5 và 4 của nó. Với mọi vật thể lồi có điểm trong, Hệ quả 1.8 của Kuperberg [@kuperberg2008] cho $\mathcal{P}(K) \ge 4^n \kappa_n^2/\binom{2n}{n}^2$. Chứng minh của hệ quả này áp dụng trường hợp đối xứng cho vật thể hiệu $K - K$. Theo công thức Stirling, căn bậc $n$ của vế phải là $(\pi e/2 + o(1))/n$, và bài tổng quan nêu hằng số $\pi e/2$ này sau công thức (19) của nó. Ta không chứng minh điều này ở đây.

Một bản thảo ngày 22 tháng 9 năm 2026 [@openai2026mahlersym] tuyên bố đã chứng minh giả thuyết đối xứng trong mọi số chiều, với dấu bằng xảy ra đúng cho các ảnh tuyến tính của các đa diện Hanner. Một bản thảo thứ hai cùng ngày [@openai2026mahlergen] tuyên bố đã chứng minh giả thuyết cho mọi vật thể lồi, với dấu bằng xảy ra đúng cho các đơn hình. Một bản thảo thứ ba [@openai2026cd] trình bày một con đường qua hình học symplectic. Các bản thảo này chưa được bình duyệt, và trong cuốn sách này hai khẳng định đó vẫn là giả thuyết. Kho lưu trữ của các bản thảo này còn có các tệp Lean cho bất đẳng thức đối xứng và bất đẳng thức tổng quát cùng với các trường hợp dấu bằng xảy ra. Chúng tôi chưa kiểm tra các tệp này.

::: check chk:plbd-lower

1. Tính cận của @thm:plbd-bourgain-milman với $n = 3$ và so sánh nó với $32/3$.
2. Những vật thể nào trong $\mathbb{R}^3$ đạt đến cận của @thm:plbd-dimension-three? Nêu hai vật thể như vậy sao cho không ánh xạ tuyến tính nào biến vật thể này thành vật thể kia.
:::
