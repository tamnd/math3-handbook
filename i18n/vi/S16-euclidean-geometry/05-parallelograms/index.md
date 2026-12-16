---
title: Hình bình hành và định lý đường trung bình
source: content/S16-euclidean-geometry/05-parallelograms/index.md
source_hash: "536172ea"
translator: agent
reviewed_by: ""
---

Hãy vẽ bốn điểm bất kỳ trên một tờ giấy và nối chúng lần lượt để được một tứ giác. Đánh dấu trung điểm của mỗi cạnh, và nối bốn trung điểm theo thứ tự. @fig:pgm-opening cho thấy hai lần thử. Lần nào tứ giác mới cũng là một hình bình hành. Hãy thử một tứ giác dài và hẹp, hoặc một tứ giác có một chỗ lõm. Kết quả vẫn là một hình bình hành.

::: figure fig:pgm-opening {fig=s16-pgm-opening width=0.83}
Hai tứ giác $ABCD$ và các tứ giác $PQRS$ tạo bởi trung điểm các cạnh của chúng. (a) Một tứ giác lồi. (b) Một tứ giác có một chỗ lõm tại $D$. Trong cả hai trường hợp, $PQRS$ trông giống một hình bình hành.
:::

Một hình vẽ không thể cho thấy tại sao điều này đúng, và nó không thể cho thấy điều này xảy ra với mọi tứ giác. Vì vậy ta cần một chứng minh. Chứng minh ngắn, nhưng nó cần hai công cụ mà ta chưa có. Công cụ thứ nhất là các dấu hiệu nhận biết khi nào một tứ giác là hình bình hành. Công cụ thứ hai là định lý đường trung bình: đoạn thẳng nối trung điểm hai cạnh của một tam giác thì song song với cạnh thứ ba và bằng một nửa cạnh đó. Chương này xây dựng hai công cụ đó và chứng minh kết quả trên trong @sec:pgm-intercepts.

S7 đã gặp hình bình hành, hình chữ nhật, hình thoi và hình vuông, và đã đo các cạnh và các góc của chúng. Ở đây ta chứng minh các tính chất của chúng từ các tiên đề, và ta kiểm tra từng mệnh đề đảo. Có mệnh đề đảo đúng và có mệnh đề đảo sai, và một chứng minh phải biết mệnh đề nào đúng.

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh rằng một hình bình hành có các cạnh đối bằng nhau, các góc đối bằng nhau và hai đường chéo cắt nhau tại trung điểm của mỗi đường;
2. chứng minh một tứ giác là hình bình hành bằng một trong bốn dấu hiệu nhận biết;
3. nhận biết hình chữ nhật, hình thoi và hình vuông qua hai đường chéo của chúng, và đưa ra một phản ví dụ cho mỗi mệnh đề đảo sai;
4. chứng minh định lý đường trung bình và mệnh đề đảo của nó, và dùng chúng để tìm độ dài;
5. chứng minh rằng các đường thẳng song song chắn trên một cát tuyến những đoạn bằng nhau thì chắn trên mọi cát tuyến những đoạn bằng nhau, và dùng điều này để chia một đoạn thẳng thành các phần bằng nhau;
6. chứng minh rằng trung điểm các cạnh của một tứ giác tạo thành một hình bình hành.

## Trước khi bắt đầu

Từ Chương 1, bạn cần tiên đề chia mặt phẳng và tiên đề thước đo góc (@def:prf-axiom-plane và @def:prf-axiom-protractor). Từ Chương 2, bạn cần các trường hợp bằng nhau c.g.c, g.c.g và c.c.c. Từ Chương 3, bạn cần các dấu hiệu nhận biết hai đường thẳng song song (@thm:pll-alternate-parallel và @cor:pll-corresponding-parallel) và sự kiện hai đường thẳng song song tạo ra các góc so le trong bằng nhau (@thm:pll-parallel-alternate). Bạn cũng cần Tiên đề 6 (@def:pll-axiom-parallel), đa giác lồi (@def:pll-convex) và tổng các góc của một tứ giác (@thm:pll-polygon-sum). Từ S7, Chương 3, bạn cần tên gọi của các tứ giác đặc biệt.

::: note {for=teachers}
Chương này nói về các mệnh đề đảo. Mỗi tính chất của hình bình hành có một mệnh đề đảo là một dấu hiệu nhận biết, và mỗi dấu hiệu nhận biết hình chữ nhật hoặc hình thoi có những “họ hàng” sai mà học sinh đoán ra từ hình vẽ. @pit:pgm-false-converses tập hợp các phản ví dụ, và @exr:pgm-true-false luyện tập chúng. Các chứng minh cũng cần cẩn thận với các phía của đường thẳng. Hình vẽ cho thấy hai đường chéo của một hình bình hành cắt nhau, nhưng một chứng minh phải chứng tỏ điều đó, và @lem:pgm-diagonals làm việc này bằng tiên đề thước đo góc. Cả lớp có thể chấp nhận bổ đề và đọc chứng minh của nó sau. Định lý đường trung bình (@thm:pgm-midpoint) có chứng minh dài nhất của chương; nên trình bày nó thành hai cột trên bảng. Mục 1 và 2 vừa hai tiết học, Mục 3 một tiết, Mục 4 một tiết và Mục 5 một hoặc hai tiết. Chương 6 dùng định lý các đoạn chắn bằng nhau (@thm:pgm-equal-intercepts) để bắt đầu lý thuyết về tam giác đồng dạng.
:::
