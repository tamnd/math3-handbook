---
title: "Tóm tắt"
source: content/D11-olympiad-combinatorics/02-invariants/summary.md
source_hash: "efd03382"
translator: agent
reviewed_by: ""
---

- Một quá trình có các trạng thái và các nước đi. [[state-graph|Đồ thị trạng thái]] của nó có một mũi tên từ mỗi trạng thái tới mỗi trạng thái cách nó một nước đi (@def:ivt-state-graph). Ta đạt tới được một trạng thái khi và chỉ khi có một hành trình dẫn tới nó. Khi mọi nước đi đều có thể được hoàn tác, các thành phần là các lớp của một quan hệ tương đương.
- Một bất biến của một quá trình là một đại lượng mà không nước đi nào làm thay đổi (@def:ivt-invariant). Nếu nó nhận các giá trị khác nhau lúc đầu và tại một đích, không có dãy nước đi nào đạt tới đích (@prop:ivt-unreachable). Một bất biến không bao giờ chứng minh rằng ta có thể đạt tới một trạng thái.
- Tính chẵn lẻ là chỗ đầu tiên để tìm. Tổng trên bảng của các nước đi $\lvert a - b \rvert$, các cốc đứng ngửa, các bậc lẻ của một đồ thị và những ngọn đèn trên một hàng (@prop:ivt-lamps) đều cần một tính chẵn lẻ, hoặc một cặp tính chẵn lẻ.
- Số dư và tổng có trọng số đi xa hơn. Những con tắc kè hoa giữ nguyên các hiệu của chúng theo môđun 3, trò chơi ngũ giác giữ nguyên một tổng có trọng số theo môđun 5 (@prop:ivt-pentagon-unique), và câu đố MIU giữ số chữ cái I khác 0 theo môđun 3 (@prop:ivt-miu).
- Trên một bảng số, một bất biến là một biểu thức đối xứng. Hãy tìm $g$ với $g(a) + g(b) = g(c)$ hoặc $g(a) g(b) = g(c)$. Nước đi $a + b + ab$ giữ nguyên tích của $1 + x$ (@prop:ivt-product-board), và một phép quay giữ nguyên tổng bình phương.
- Một phép đổi chỗ thay đổi số nghịch thế của một hoán vị một số lẻ (@thm:ivt-swap-parity), nên tính chẵn lẻ của số phép đổi chỗ tạo nên một hoán vị là cố định (@cor:ivt-swap-count).
- Trong trò chơi mười lăm ô, tính chẵn lẻ của số nghịch thế cộng với khoảng cách từ chỗ trống tới góc của nó là một bất biến, nên không ai có thể giải vị trí có 14 và 15 đổi chỗ (@thm:ivt-fifteen).
- Một bất biến là đầy đủ khi các giá trị bằng nhau có nghĩa là cùng một thành phần. Để chứng minh điều đó, hãy đưa ra các nước đi: một lần quét cho những ngọn đèn (@prop:ivt-lamps-complete), một phép tìm kiếm theo chiều rộng cho trò chơi tám ô (@alg:ivt-bfs-states), và một đại lượng giảm dần cho những viên đá của USAMO 2015 (@ex:ivt-stones).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{inv}(p)$ | số nghịch thế của một hoán vị $p$ | @sec:ivt-permutations |
