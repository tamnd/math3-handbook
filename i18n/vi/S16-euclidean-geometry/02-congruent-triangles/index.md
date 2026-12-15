---
title: Hai tam giác bằng nhau
source: content/S16-euclidean-geometry/02-congruent-triangles/index.md
source_hash: "87b0d75b"
translator: agent
reviewed_by: ""
---

Nối ba thanh gỗ ở hai đầu bằng các chốt, sao cho các khớp nối có thể xoay. Đẩy và kéo khung tùy ý: nó vẫn giữ nguyên hình dạng. Nối bốn thanh gỗ thành một hình vuông theo cùng cách đó, và hình vuông lập tức xô lệch thành một hình thoi, như trong @fig:cgr-opening. Những người thợ xây biết rõ điều này. Một chiếc cần cẩu, một cây cầu và mái của một nhà kho được làm từ các hình tam giác, và một cánh cổng bốn thanh cần thêm một thanh thứ năm bắt chéo qua.

::: figure fig:cgr-opening {fig=s16-cgr-opening width=0.83}
(a) Một tam giác gồm ba thanh gỗ giữ nguyên hình dạng. (b) Bốn thanh gỗ cùng độ dài tạo thành một hình vuông, và cũng chính bốn thanh đó tạo thành nhiều hình thoi.
:::

Vì sao một tam giác thì cứng còn một tứ giác thì không? Ba thanh gỗ cố định ba cạnh. Vậy câu hỏi là: ba cạnh có xác định toàn bộ tam giác, cả các góc của nó không? Chương này trả lời là có, và chứng minh điều đó thành định lý c.c.c ở @sec:cgr-sss. Trên đường đi, chương này chứng minh hai trường hợp khác, c.g.c và g.c.g, nói rằng ba yếu tố được chọn đúng của một tam giác xác định ba yếu tố còn lại.

## Mục tiêu

Sau chương này, bạn có thể:

1. phát biểu khi nào hai tam giác bằng nhau, và viết hai tam giác bằng nhau với các đỉnh theo đúng thứ tự tương ứng;
2. giải thích vì sao c.g.c là một tiên đề, và dùng nó trong chứng minh;
3. chứng minh rằng hai góc ở đáy của một tam giác cân thì bằng nhau;
4. chứng minh các trường hợp g.c.g và c.c.c từ c.g.c và các tiên đề của Chương 1;
5. chứng minh các sự kiện về độ dài và góc bằng hai tam giác bằng nhau, theo hai cột và bằng câu văn;
6. chỉ ra bằng một ví dụ rằng c.c.g không phải là một trường hợp bằng nhau, và tìm lỗi trong một chứng minh dựa vào hình vẽ.

## Trước khi bắt đầu

Từ Chương 1, bạn cần các tiên đề thước thẳng, tiên đề chia mặt phẳng và tiên đề thước đo góc, cùng định lý về hai góc đối đỉnh. Từ S12 Hình học và các phép biến hình, Chương 5, bạn cần ý tưởng về hai hình bằng nhau: hai hình bằng nhau khi một phép dời hình của mặt phẳng đưa hình này trùng với hình kia. Chương này thay ý tưởng đó bằng một định nghĩa chỉ dùng độ dài và góc.

::: note {for=teachers}
Chương này dựa trên một tiên đề, c.g.c (@def:cgr-axiom-sas). Mọi trường hợp khác đều được chứng minh từ nó, để học sinh thấy toàn bộ chuỗi lý lẽ từ các tiên đề đến một công cụ dùng được. Chứng minh c.c.c ở @sec:cgr-sss có ba trường hợp, và cả lớp có thể cùng làm trường hợp đầu rồi đọc các trường hợp còn lại. Lỗi hay gặp nhất là viết hai tam giác bằng nhau với các đỉnh sai thứ tự (@pit:cgr-letter-order). Hãy yêu cầu viết phép tương ứng trước kết luận, như phần lớn các bài tập làm. Lỗi thứ hai là dùng c.c.g như một trường hợp bằng nhau (@pit:cgr-ssa). @pit:cgr-all-isosceles đưa ra một chứng minh sai có lỗi nằm ở hình vẽ. Nó đáng một tiết học trọn vẹn, vì nó cho thấy vì sao một chứng minh không được đọc quan hệ nằm giữa từ hình vẽ. Mục 1 đến 3 vừa hai tiết học, Mục 4 và 5 thêm hai tiết, và Mục 6 một tiết.
:::
