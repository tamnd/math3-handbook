---
title: "Ghi chú"
source: content/C21-game-theory/02-zero-sum-games/notes.md
source_hash: "8eac7f4e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1958 của Sion bắt đầu từ định lý năm 1928 của von Neumann cho các hàm song tuyến tính trên hai đơn hình [@sion1958]. Bài báo cho biết rằng J. Ville, trong một chương năm 1938 của bộ chuyên khảo về xác suất của E. Borel và các cộng sự, và A. Wald, trong một bài báo năm 1945, đã mở rộng định lý cho các tập trong một số không gian vô hạn chiều, vẫn với các hàm tuyến tính. Bài báo nêu tên Shiffman là người đầu tiên xét các hàm lõm-lồi, và nêu tên Kneser, Fan và Berge, những người đã dùng phép tách các tập lồi. Chứng minh của chính Sion dùng định lý của Knaster, Kuratowski và Mazurkiewicz, và ví dụ ở Remark 3.6 của ông là ví dụ ở @sec:zsum-sion. Karlin và Peres ghi chú rằng chứng minh ban đầu của von Neumann dùng một định lý điểm bất động và rằng Weyl đưa ra một chứng minh bằng siêu phẳng tách năm 1950 [@karlinperes2017, Notes to Chapter 2]. Cuốn sách của von Neumann và Morgenstern, xuất bản lần đầu năm 1944, đặt định lý này làm nền cho một lý thuyết trò chơi [@vonneumannmorgenstern2007].

Chứng minh của @thm:zsum-sion là chứng minh sơ cấp của Komiya năm 1988, với vai trò của hai người chơi đổi chỗ cho nhau [@komiya1988]. Komiya nói rằng phương pháp của ông bắt nguồn từ Định lý 2 trong một bài báo năm 1972 của Terkelsen. Chứng minh của @thm:zsum-minimax bằng tập $K$ theo Karlin và Peres [@karlinperes2017, Section 2.6], và @thm:zsum-square-minimax là Định lý 2.7.1 của họ, mà ghi chú của họ ghi công cho Glicksberg (1952) [@karlinperes2017]. Chứng minh bằng lưới ở đây là cách viết riêng của chúng tôi. Trong bài báo năm 1953 của Shapley, trò chơi dừng sau mỗi giai đoạn với một xác suất dương, thay cho chiết khấu [@shapley1953a]. Một xác suất dừng $1 - \delta$ cho trò chơi có chiết khấu. Shapley phát biểu cận của @prop:zsum-value-lipschitz như một điều dễ thấy. Ông chứng minh rằng toán tử của ông là một ánh xạ co có điểm bất động duy nhất cho các giá trị, và chứng minh rằng các chiến lược dừng tạo từ các chiến lược tối ưu của các trò chơi giai đoạn là tối ưu. Các chứng minh ở @sec:zsum-stochastic được viết cho trò chơi có chiết khấu. Chơi giả tưởng bắt nguồn từ một báo cáo năm 1949 của G. W. Brown, và sự hội tụ của nó là của Robinson năm 1951 [@robinson1951], như Daskalakis và Pan cho biết [@daskalakispan2014].

## Đi tiếp từ đây

Chương 3 chứng minh rằng mọi trò chơi hữu hạn đều có một cân bằng, bằng các điểm bất động thay cho phép tách. Chương 4 tính các cân bằng của các trò chơi hai ma trận bằng các đa diện lồi giống như các tập $X^*$ và $Y^*$ của @prop:zsum-equalizer. Chương 7 dùng @prop:zsum-value-lipschitz cho các trò chơi lặp với thông tin không đầy đủ, và Chương 8 chứng minh lại định lý minimax bằng phép học với độ hối tiếc nhỏ. Tập C17 xét các định lý minimax trong không gian vô hạn chiều.

## Sách khác

Karlin và Peres đưa ra một giáo trình sinh động với nhiều ví dụ về trò chơi tổng bằng không, với các trò trốn tìm ở Chương 3 của họ [@karlinperes2017]. Ghi chú của họ cho Chương 2 cũng liệt kê các định lý minimax khác, trong đó có định lý Sion.
