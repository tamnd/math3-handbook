---
title: "Định lý Hopf-Rinow"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/index.md
source_hash: "4d5ee7a8"
translator: agent
reviewed_by: ""
---

Bỏ gốc tọa độ khỏi mặt phẳng, rồi đi từ $(-1, 0)$ đến $(1, 0)$. Bạn có thể đến gần độ dài $2$ bao nhiêu tùy ý, nhưng không đường đi nào có độ dài $2$. Trong @fig:hori-opening có vài đường đi như vậy. Trên cả mặt phẳng, trên một mặt cầu và trên một xuyến phẳng, giữa hai điểm bất kỳ luôn có một đường đi ngắn nhất.

::: figure fig:hori-opening {fig=g8-hori-opening width=0.85}
Bốn đường cong từ $p = (-1, 0)$ đến $q = (1, 0)$ trong mặt phẳng bỏ đi gốc tọa độ. Chúng đi qua $(0, h)$ với $h = 1$, $0.5$, $0.25$ và $0.1$, và độ dài của chúng là $2.828$, $2.236$, $2.062$ và $2.010$. Infimum của các độ dài là $2$, nhưng đoạn thẳng có độ dài $2$ đi qua điểm bị thiếu.
:::

Mặt phẳng bỏ đi một điểm bị lỗi ở đâu? Có những đường trắc địa dừng lại sau một thời gian hữu hạn. Có những dãy Cauchy không có giới hạn. Có những tập đóng và bị chặn mà không compact. Định lý của Hopf và Rinow nói rằng ba lỗi này là một. Khi không có lỗi này, giữa hai điểm bất kỳ của một đa tạp liên thông luôn có một đường trắc địa ngắn nhất.

Các Mục 6.1 và 6.2 đưa ra ví dụ và định nghĩa, và Mục 6.3 chứng minh định lý. Mục 6.4 cho biết những đa tạp nào là đầy đủ, và làm cho một mêtric trở nên đầy đủ nhờ một nhân tử. Mục 6.5 chứng minh một dạng của định lý cho các không gian mêtric. Các mục còn lại dùng định lý: cho các phủ (6.6), cho các tia và các đường trắc địa đóng (6.7), và cho các ánh xạ bảo toàn khoảng cách (6.8). Cuối cùng, một chương trình tìm các vòng kín ngắn nhất (6.9).

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định xem một đa tạp Riemann có đầy đủ hay không;
- chứng minh định lý của Hopf và Rinow từ bổ đề Gauss;
- tìm một mêtric đầy đủ và một mêtric bị chặn trong mỗi lớp bảo giác;
- chứng minh định lý cho các không gian độ dài bằng các trung điểm;
- chứng minh rằng một phép đẳng cự địa phương từ một đa tạp đầy đủ đến một đa tạp liên thông là một ánh xạ phủ;
- tìm các tia, và tìm các đường trắc địa đóng dưới dạng các vòng kín ngắn nhất;
- chứng minh rằng một ánh xạ toàn ánh và bảo toàn khoảng cách là một phép đẳng cự;
- rút ngắn một vòng kín bằng một chương trình, và nói rõ kết quả chứng minh được điều gì.

## Kiến thức cần có

Từ Chương 3 của cuốn này, bạn cần [[riemannian-exponential-map|ánh xạ mũ]], bổ đề Gauss, các đường trắc địa ngắn và các lân cận chuẩn tắc đều. Từ Chương 1, bạn cần khoảng cách, các thương và các mêtric bất biến trái. Từ G4, bạn cần phân hoạch đơn vị và phép nhúng một đa tạp compact vào $\mathbb{R}^N$. Từ G5, bạn cần các phủ và cách nâng các đường đi. Từ G1, bạn cần các không gian mêtric compact và định lý Ascoli.
