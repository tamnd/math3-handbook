---
title: "Tiên đề cho mặt phẳng xạ ảnh"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/index.md
source_hash: "eead2654"
translator: agent
reviewed_by: ""
---

Trong một trò chơi bài, mỗi lá bài có vài hình. Hai lá bất kỳ của bộ bài có đúng một hình chung, và người chơi tìm ra hình đó trước là người thắng. Một bộ bài như vậy có thể có bao nhiêu lá? @fig:plax-deck cho một đáp án đầy đủ khi mỗi lá có ba hình. Có bảy lá bài, và chúng là bảy đường thẳng của một mặt phẳng xạ ảnh.

::: figure fig:plax-deck {fig=g25-plax-deck width=0.95}
Trái: bảy lá bài, mỗi lá có ba hình, trong đó các hình mang số từ 0 đến 6. Hai lá bất kỳ có chung đúng một hình. Phải: cũng những lá bài đó, xem như các đường thẳng của một mặt phẳng có bảy điểm. Lá bài 2, 3, 5 là đường tròn.
:::

G2 đã giới thiệu mặt phẳng xạ ảnh bằng ba tiên đề rồi làm việc với tọa độ. Chương này ở lại với các tiên đề. Chương hỏi các tiên đề cho ta điều gì khi không có trường, không có khoảng cách và không có hình vẽ. Câu trả lời có hai mặt. Các tiên đề xác định số điểm và số đường thẳng, và chúng kiểm soát các mặt phẳng con và các ánh xạ có nhiều điểm bất động. Nhưng chúng không cho ta hình Desargues. Ta dựng một mặt phẳng trong đó hình này đôi khi không khép kín, và một mặt phẳng trong đó nó không bao giờ khép kín.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một danh sách hữu hạn các điểm và đường thẳng có phải là một mặt phẳng xạ ảnh hay không, từ danh sách đó hoặc từ đồ thị liên thuộc của nó;
- chứng minh rằng $v$ điểm không cùng nằm trên một đường thẳng cần ít nhất $v$ đường thẳng, và tìm các trường hợp có đúng $v$ đường thẳng;
- chứng minh rằng mặt phẳng Moulton thỏa các tiên đề, và nối hai điểm của nó bằng một đường thẳng;
- dựng bổ sung tự do của một mặt phẳng bộ phận theo từng giai đoạn, và chứng minh rằng không hình Desargues nào khép kín trong đó;
- chặn cấp của một mặt phẳng con, và nhận ra một mặt phẳng con Baer;
- tìm tâm và trục của một phép cộng tuyến, và với một phép cộng tuyến cấp hai, quyết định nó có tâm và trục hay không.

## Kiến thức cần có

Chương này dùng Chương 8 của G2: các tiên đề của một [[projective-plane|mặt phẳng xạ ảnh]] (@def:rpp-projective-plane), các phép đếm điểm và đường thẳng (@thm:rpp-counts), [[order-of-projective-plane|cấp]] (@def:rpp-order), [[projective-duality|đối ngẫu]] (@thm:rpp-duality), và mặt phẳng mở rộng của một mặt phẳng afin (@thm:rpp-affine-completion). Chương dùng [[desargues-theorem|định lý Desargues]] (@thm:rpp-desargues) như một mệnh đề có thể sai. [[collineation|Phép cộng tuyến]] được định nghĩa trong @def:pmap-collineation, và mặt phẳng Moulton trong @ex:rpp-moulton-plane. Từ A5, chương dùng các trường $\mathbb{F}_q$, và từ A3, chương dùng nhóm, cấp của một phần tử, hoán tử và nhóm con chuẩn tắc. Các từ về đồ thị được định nghĩa ở đây.
