---
title: "Định lý bỏ qua kiểu và các mô hình đếm được"
source: content/F8-model-theory/08-omitting-types/index.md
source_hash: "7b059fdc"
translator: agent
reviewed_by: ""
---

Lấy tất cả các câu đúng trong tập các số tự nhiên với phép cộng và phép nhân. Mỗi mô hình của các câu này chứa giá trị của các số hạng số $0, 1, 2, \dots$, và các giá trị ấy tạo thành một đoạn đầu. Một số mô hình có nhiều hơn thế: một phần tử nằm trên mọi số hạng số. Chính các số tự nhiên là một mô hình không có phần tử nào như vậy. Vậy một mô hình phải chứa một số phần tử, và có thể thiếu những phần tử khác. @fig:omty-opening cho thấy hình ảnh này.

::: figure fig:omty-opening {fig=f8-omty-opening width=0.68}
Một mô hình của các câu đúng của số học. Giá trị của các số hạng số $0, 1, 2, \dots$ có mặt trong mỗi mô hình, và chúng tạo thành một đoạn đầu. Đám mây nằm trên các giá trị ấy chứa các phần tử không chuẩn. Đám mây này khác rỗng trong một số mô hình, và rỗng trong mô hình chuẩn.
:::

Chương 7 mô tả các phần tử bằng các kiểu, và dựng những mô hình thực hiện nhiều kiểu. Chương này đi theo hướng ngược lại. Ta hỏi một mô hình có thể bỏ qua những kiểu nào, và dùng câu trả lời để nghiên cứu các mô hình đếm được của một lý thuyết đầy đủ.

Câu trả lời là định lý bỏ qua kiểu. Một kiểu được một công thức cô lập thì được thực hiện trong mỗi mô hình của một lý thuyết đầy đủ. Trong một ngôn ngữ đếm được, một mô hình đếm được có thể bỏ qua từng kiểu mà không công thức nào cô lập, và có thể bỏ qua đồng thời đếm được kiểu như vậy. Từ định lý này ta có mô hình nhỏ nhất của một lý thuyết, tức là mô hình nguyên tố, và có định lý Ryll-Nardzewski. Định lý sau nói rằng một lý thuyết đầy đủ trong một ngôn ngữ đếm được có đúng một mô hình đếm được, sai khác một đẳng cấu, khi và chỉ khi lý thuyết ấy có hữu hạn kiểu theo mỗi số biến. Ta đếm các mô hình đếm được. Số mô hình ấy không bao giờ bằng 2, và nếu tập các kiểu là không đếm được, thì số mô hình ấy bằng $2^{\aleph_0}$. Cuối cùng, ta bỏ qua các kiểu trong các mô hình của số học và thêm các phần tử mới nằm trên mọi phần tử cũ.

Mục 8.1 xét các câu đúng của số học. Mục 8.2 định nghĩa các kiểu cô lập, và Mục 8.3 chứng minh định lý bỏ qua kiểu. Mục 8.4 dựng các mô hình nguyên tố, và Mục 8.5 dựng các mô hình bão hòa đếm được. Mục 8.6 chứng minh định lý Ryll-Nardzewski và đếm các kiểu bằng một chương trình. Mục 8.7 đếm các mô hình đếm được trong các ví dụ và chứng minh rằng số mô hình ấy không bao giờ bằng 2. Mục 8.8 chứng minh rằng số các kiểu là đếm được hoặc bằng $2^{\aleph_0}$. Mục 8.9 dựng các mở rộng về cuối của các mô hình của số học.

## Mục tiêu

Sau chương này bạn có thể:

1. quyết định một kiểu có cô lập hay không, và dùng các kiểu cô lập trong các chứng minh;
2. dựng một mô hình đếm được bỏ qua đếm được kiểu;
3. tìm mô hình nguyên tố của một lý thuyết, hoặc chứng minh rằng lý thuyết ấy không có mô hình nguyên tố;
4. quyết định một lý thuyết có đúng một mô hình đếm được hay không, và đếm các kiểu của lý thuyết ấy;
5. đếm các mô hình đếm được của một lý thuyết trong các ví dụ;
6. dựng các mở rộng sơ cấp về cuối của các mô hình của số học, và các mô hình của phủ định của câu Gödel.

## Kiến thức cần có

Từ F2, bạn cần định lý compact (@thm:lsk-compactness), tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught), định lý Cantor (@thm:dfn-cantor), [[peano-arithmetic|số học Peano]] (@def:pa-peano-arithmetic) cùng với các [[nonstandard-model|mô hình không chuẩn]] của nó (@prop:pa-standard-initial), và định lý bất toàn thứ nhất (@thm:inc-first). Từ F3, bạn cần các quy tắc về lũy thừa của bản số (@prop:crd-power-laws). Từ Chương 1, bạn cần các hằng mới (@lem:mstr-new-constants), các sơ đồ (@prop:mstr-diagram), các [[partial-elementary-map|ánh xạ sơ cấp bộ phận]] (@def:mstr-partial-elementary), các [[elementary-chain|xích sơ cấp]] (@thm:mstr-elementary-chain) và tiêu chuẩn Vaught (@thm:mstr-vaught). Từ Chương 7, bạn cần các kiểu, không gian kiểu và các mô hình bão hòa. Mục 8.4 dùng các trường nguyên tố của Chương 5 và 6, và Mục 8.6 dùng tính chất khử lượng từ của Chương 4 (@thm:qelm-examples).
