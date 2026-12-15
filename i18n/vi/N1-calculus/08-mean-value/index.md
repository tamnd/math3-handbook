---
title: Định lý giá trị trung bình
source: content/N1-calculus/08-mean-value/index.md
source_hash: "22b46222"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô đi được 150 kilômét trong 2 giờ, nên vận tốc trung bình của nó là 75 kilômét mỗi giờ. Có thời điểm nào đồng hồ tốc độ chỉ đúng 75 không? Câu trả lời là có. Nếu lúc nào vận tốc cũng dưới 75, chiếc xe không thể đi được 150 kilômét trong 2 giờ, và điều tương tự đúng khi vận tốc luôn trên 75. Định lý giá trị trung bình làm cho lập luận này trở nên chính xác. Với một hàm khả vi $f$ trên $[a, b]$, tại một điểm $c$ nào đó nằm giữa $a$ và $b$, tiếp tuyến song song với dây cung nối $(a, f(a))$ với $(b, f(b))$, như trong @fig:mvt-slope.

::: figure fig:mvt-slope {fig=n1-mvt-slope width=0.8}
Đồ thị của $\sqrt x$ trên $[0, 4]$ và dây cung của nó từ $(0, 0)$ đến $(4, 2)$, với hệ số góc $\tfrac12$. Tại $c = 1$, đạo hàm $1/(2\sqrt c)$ cũng bằng $\tfrac12$, nên tiếp tuyến tại $(1, 1)$, được vẽ bằng màu, song song với dây cung.
:::

Chương 7 tính đạo hàm từ hàm số. Chương này đi theo chiều ngược lại: nó rút ra các kết luận về một hàm từ đạo hàm của hàm đó. Công cụ là một chuỗi gồm ba kết quả. Quy tắc Fermat nói rằng tiếp tuyến nằm ngang tại một cực đại địa phương. Định lý Rolle dùng quy tắc này, cùng với định lý giá trị lớn nhất nhỏ nhất của Chương 6, để tìm một tiếp tuyến nằm ngang giữa hai giá trị bằng nhau. Định lý giá trị trung bình làm nghiêng hình vẽ của định lý Rolle. Từ định lý này suy ra rằng một hàm có đạo hàm bằng 0 trên một khoảng là hàm hằng, và một hàm có đạo hàm dương thì tăng. Sau đó chương chứng minh định lý Darboux, nói rằng đạo hàm không thể có bước nhảy, và quy tắc L'Hôpital cho giới hạn của thương. Chương kết thúc với hàm lồi, bất đẳng thức Jensen, và việc phác họa đồ thị một hàm từ dấu của $f'$ và $f''$.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm giá trị lớn nhất và giá trị nhỏ nhất của một hàm khả vi trên một khoảng đóng;
- phát biểu và chứng minh định lý Rolle và định lý giá trị trung bình, và dùng chúng để đếm nghiệm và chứng minh bất đẳng thức;
- xác định từ dấu của $f'$ những nơi một hàm tăng, và tính giới hạn của thương bằng quy tắc L'Hôpital;
- xác định từ dấu của $f''$ những nơi một hàm lồi, áp dụng bất đẳng thức Jensen, và phác họa đồ thị của một hàm từ các đạo hàm của nó.

## Kiến thức cần có

Bạn cần đạo hàm và các quy tắc tính đạo hàm của Chương 7: @def:derivative, @def:differentiable-on, @thm:derivative-rules, @thm:chain-rule và @def:higher-derivative. Từ Chương 6, bạn cần định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value), với giá trị lớn nhất và giá trị nhỏ nhất như trong @def:int-extremum, và định lý giá trị trung gian (@thm:intermediate-value). Từ Chương 5, bạn cần giới hạn một phía (@def:one-sided-limit) và giới hạn tại vô cùng (@def:limit-at-infinity). Sự kiện giới hạn bảo toàn bất đẳng thức không ngặt là @prop:limit-preserves-le của Chương 2; cùng với tiêu chuẩn dãy (@thm:sequential-criterion), nó cũng đúng cho giới hạn của hàm số.
