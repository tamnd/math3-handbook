---
title: "Phép dìm, nguyên lý h và phép lộn mặt cầu"
source: content/G9-differential-topology/11-immersions-h-principle/index.md
source_hash: "7b5a5b8f"
translator: agent
reviewed_by: ""
---

Hãy sơn mặt ngoài của một mặt cầu màu đỏ và mặt trong màu xanh. Bây giờ hãy di chuyển mặt cầu trong không gian. Nó được phép tự xuyên qua chính nó, nhưng nó phải luôn trơn và không bao giờ được có nếp gãy hay điểm nhọn. Bạn có thể đưa mặt xanh ra ngoài không? Với một đường tròn trong mặt phẳng, điều này là không thể, và một chứng minh ngắn với một số nguyên cho thấy điều đó. Với mặt cầu thì có thể, nhưng những lần thử đầu tiên đều thất bại. @fig:hpri-opening cho thấy điều gì còn lại nếu bạn đẩy hai nửa xuyên qua nhau.

::: figure fig:hpri-opening {fig=g9-hpri-opening width=1.0}
Hai lần thử thất bại. (a) Một đường tròn có phần trên và phần dưới được đẩy xuyên qua nhau. Hai vòng nhỏ còn lại, và chúng phải co lại thành các điểm trước khi đường cong lại là một đường tròn. (b) Một mặt cầu có hai nửa được đẩy xuyên qua nhau, được cắt mở ra. Bây giờ mặt đỏ ở bên trong, nhưng một vòng hẹp chạy quanh toàn bộ xích đạo.
:::

Chứng minh đầu tiên đến từ một định lý tổng quát, không phải từ một hình vẽ. Định lý này nói rằng các phép dìm vào một đa tạp có số chiều lớn hơn thì mềm dẻo: nếu không có vật cản nào trong đại số tuyến tính của đạo hàm thì hoàn toàn không có vật cản nào. Chương này chứng minh định lý đó bằng phép tạo nếp gợn (corrugation). Các sóng nhỏ và nhanh cho một mặt những độ dốc mà ta muốn, và chúng không di chuyển điểm nào đi xa. Ở cuối chương, ta còn viết ra một công thức cho một phép lộn mặt cầu, và một chương trình kiểm tra rằng nó không có nếp gãy.

## Mục tiêu

Sau chương này bạn có thể:

- tính chỉ số quay của một đường cong đóng, và quyết định xem hai đường cong trong mặt phẳng có đồng luân chính quy với nhau hay không;
- mô tả một điều kiện đặt lên các đạo hàm cấp một như một quan hệ, và phân biệt các nghiệm hình thức với các nghiệm;
- tìm một vòng trơn trong một tập mở, có điểm bắt đầu cho trước và trung bình cho trước;
- tạo nếp gợn cho một ánh xạ theo một hướng, và chặn thay đổi của ánh xạ và của các đạo hàm của nó;
- quyết định xem một quan hệ có dồi dào hay không, và chứng minh nguyên lý h cho các quan hệ mở và dồi dào;
- phân loại các phép dìm bằng các đồng cấu phân thớ đơn ánh, và chứng minh rằng có thể lộn mặt trong của mặt cầu ra ngoài;
- kể ra các bài toán mềm dẻo khác, và một bài toán không mềm dẻo;
- chứng minh bằng số học khoảng rằng một họ ánh xạ không có nếp gãy.

## Kiến thức cần có

Từ G4 bạn cần các [[immersion|phép dìm]] và các [[submersion|phép ngập]] (@def:sie-immersion, @def:sie-submersion), các [[smooth-homotopy|đồng luân trơn]] (@def:pou-smooth-homotopy), các [[smooth-partition-of-unity|phân hoạch đơn vị]] (@thm:pou-partition-exists) và các [[bundle-homomorphism|đồng cấu phân thớ]]. Từ G5 bạn cần phép nâng một đường lên đường thẳng thực (@prop:fgrp-path-lifting), [[loop-degree|bậc của một vòng]] (@def:fgrp-loop-degree) và các [[covering-map|ánh xạ phủ]]. Từ Chương 1 bạn cần các phép nhúng đóng vào $\mathbb{R}^K$ (@thm:msrd-whitney), và từ Chương 2 bạn cần jet (@def:trnv-jet) và việc xấp xỉ các ánh xạ liên tục bằng các ánh xạ trơn (@thm:trnv-whitney-approximation). Chương này không dùng các Chương từ 3 đến 8.

Nếu bạn tự học, hãy đọc lần lượt từ @sec:hpri-opening đến @sec:hpri-immersions: đó là con đường chính. Khi đọc lần đầu, bạn có thể tạm chấp nhận @lem:hpri-loop và phần toàn cục trong chứng minh của @thm:hpri-ample, rồi trở lại với chúng sau khi đã thấy phép lộn mặt cầu trong @sec:hpri-immersions. @sec:hpri-flexible và @sec:hpri-computing có thể đọc sau, và hai mục này không phụ thuộc vào nhau.
