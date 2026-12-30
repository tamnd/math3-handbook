---
title: "Phân số nào có thể là nghiệm?"
source: content/S17-functions-and-graphs/09-rational-roots/index.md
source_hash: "9ebeb15b"
translator: agent
reviewed_by: ""
---

Hãy giải phương trình
$$ 2x^3 + 3x^2 - 8x + 3 = 0. $$
Định lý về nghiệm và nhân tử của Chương 8 cho ta biết phải làm gì sau khi tìm được một nghiệm: chia cho $x - a$ và tiếp tục với một đa thức bậc hai. Nhưng nghiệm đầu tiên ở đâu? Ta không thể thử mọi số. Trong chương này ta chứng minh rằng một phân số tối giản $\frac{p}{q}$ chỉ có thể là nghiệm khi $p$ là ước của hạng tử tự do 3 và $q$ là ước của hệ số cao nhất 2. Vậy các phân số duy nhất cần thử là $\pm 1$, $\pm 3$, $\pm \frac{1}{2}$ và $\pm \frac{3}{2}$. Tám phép thử tìm ra ba nghiệm $-3$, $\frac{1}{2}$ và 1, như trong @fig:rrt-opening.

::: figure fig:rrt-opening {fig=s17-rrt-opening width=0.8}
Đồ thị của $y = 2x^3 + 3x^2 - 8x + 3$. Chỉ có tám phân số có thể là nghiệm, và chúng được đánh dấu trên trục $x$. Đồ thị cắt trục tại ba trong số đó, $-3$, $\frac{1}{2}$ và 1, là các điểm được tô đậm.
:::

Cùng phép thử đó cũng cho ta biết khi nào không có nghiệm hữu tỉ nào cả. Khi đó các nghiệm là vô tỉ, và ta có một cách mới để chứng minh rằng những số như $\sqrt{2}$, $\sqrt[3]{5}$ và $\sqrt{2} + \sqrt{3}$ là vô tỉ. Ở cuối chương ta xem xét các phương trình bậc ba có nghiệm không hữu tỉ. Với một số phương trình trong đó, một công thức từ thế kỷ mười sáu cho một nghiệm bằng căn bậc ba và căn bậc hai.

::: note {for=teachers}
Chương này có một kết quả chính, định lý về nghiệm hữu tỉ (@thm:rrt-rational-root). Mục 1 chứng minh trường hợp nghiệm nguyên, và Mục 2 chứng minh định lý đầy đủ từ một bổ đề về các số nguyên tố cùng nhau (@lem:rrt-coprime). Mục 3 biến định lý thành một cuộc tìm kiếm, cùng với định lý về nghiệm và nhân tử và sơ đồ Horner. Mục 4 dùng định lý để chứng minh tính vô tỉ (@thm:rrt-roots). Mục 5 là phần mở rộng: nó xây dựng công thức Cardano cho một phương trình bậc ba thu gọn (@thm:rrt-cardano) và cho thấy ở đâu công thức không cho một nghiệm hữu tỉ ở dạng dễ thấy. Các lỗi thường gặp là quên các nghiệm khả dĩ âm (@pit:rrt-negative), coi một nghiệm khả dĩ là một nghiệm (@pit:rrt-candidates-not-roots), và dừng việc tìm kiếm sau một nghiệm (@pit:rrt-repeated).
:::

## Mục tiêu

Sau chương này bạn có thể:

1. liệt kê các số nguyên và các phân số có thể là nghiệm của một đa thức với hệ số nguyên;
2. phát biểu và chứng minh định lý về nghiệm hữu tỉ, và giải thích vì sao một đa thức monic với hệ số nguyên không có nghiệm nào là phân số mà không phải số nguyên;
3. tìm tất cả các nghiệm hữu tỉ của một đa thức và phân tích nó thành nhân tử bằng định lý về nghiệm và nhân tử và sơ đồ Horner;
4. chứng minh rằng một số như $\sqrt[m]{n}$ hay $\sqrt{2} + \sqrt{3}$ là vô tỉ, nhờ một đa thức nhận số đó làm nghiệm;
5. biến đổi một phương trình bậc ba thành một phương trình bậc ba thu gọn, và giải một số phương trình bậc ba thu gọn bằng công thức Cardano.

## Kiến thức cần có

Bạn cần [[root-of-polynomial|nghiệm]] của một đa thức và định lý về nghiệm và nhân tử của Chương 8 (@thm:rft-factor), cùng với sơ đồ Horner của Chương 7 (@thm:pdiv-synthetic) và các đa thức [[monic-polynomial|monic]]. Từ S10, bạn cần quan hệ chia hết, các số nguyên tố cùng nhau và sự kiện về một số nguyên tố là ước của một tích (@prop:prm-euclid). Bạn cần số hữu tỉ và số vô tỉ, và phân số tối giản (@prop:gcl-simplest). F1 chứng minh rằng $\sqrt{2}$ là vô tỉ (@thm:no-rational-square-two); trong chương này ta có lại sự kiện đó bằng một phương pháp tổng quát.
