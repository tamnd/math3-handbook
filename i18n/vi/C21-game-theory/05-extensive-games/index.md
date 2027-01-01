---
title: "Trò chơi dạng mở rộng và quy nạp lùi"
source: content/C21-game-theory/05-extensive-games/index.md
source_hash: "17e03220"
translator: agent
reviewed_by: ""
---

Trong nhiều trò chơi, các người chơi đi lần lượt và thấy một phần hay tất cả các nước đi trước đó. Một trò chơi như vậy là một cây. Chương này mô tả các cây có các nước đi may rủi và có thông tin mà một số người chơi không có. Chương hỏi những cân bằng Nash nào còn hợp lý khi mọi lời đe dọa phải là một lời đe dọa mà người chơi sẽ thực hiện. @fig:exgm-opening cho thấy ví dụ đầu tiên: một hãng đe dọa chống trả một người gia nhập, nhưng sẽ không làm vậy.

::: figure fig:exgm-opening {fig=c21-exgm-opening width=0.6}
Trò chơi gia nhập. Người gia nhập đi trước. Sau $\mathrm{In}$, người đương nhiệm chọn $F$ hoặc $A$. Các lợi ích là (người gia nhập, người đương nhiệm). Các cạnh đậm cho thấy các nước đi mà mỗi người chơi sẽ chọn tại nút của chính nó, tìm từ các lá đi lên.
:::

Câu trả lời cho các trò chơi thông tin hoàn hảo là quy nạp lùi, và định lý Zermelo nói rằng phương pháp này luôn dùng được trên các cây hữu hạn. Với các cây vô hạn, nguyên lý lệch một bước làm cùng việc đó, và nó cho định lý Rubinstein: hai người chơi thiếu kiên nhẫn lần lượt đưa ra các đề nghị thì đồng ý ngay về một cách chia. Khi các người chơi không thấy mọi thứ, định lý Kuhn cho phép họ rút các nước đi của mình từng nước một, và dạng dãy biến một cây tổng bằng không thành một quy hoạch tuyến tính có cỡ bằng cỡ của cây. Hai cách làm mịn, cân bằng hoàn hảo và cân bằng tuần tự, thử các chiến lược trước các sai lầm nhỏ. Các mục cuối so sánh các dự đoán sắc nét của quy nạp lùi với hành vi của con người trong các thí nghiệm.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả một trò chơi bằng các lịch sử của nó, viết dạng chiến lược của nó, và đếm các chiến lược thuần của nó;
- tìm các cân bằng hoàn hảo trò chơi con bằng quy nạp lùi, và chứng minh định lý Zermelo và nguyên lý lệch một bước;
- chứng minh định lý Kuhn về các chiến lược hỗn hợp và các chiến lược hành vi, và nói điều gì không đúng khi không có nhớ hoàn hảo;
- giải một trò chơi tổng bằng không có nhớ hoàn hảo bằng dạng dãy, như với poker của Kuhn;
- suy ra cân bằng hoàn hảo trò chơi con duy nhất của mặc cả bằng đề nghị luân phiên;
- chứng minh rằng các cân bằng hoàn hảo tồn tại, và kiểm tra xem một bộ đánh giá có là một cân bằng tuần tự không.

## Kiến thức cần có

Từ Chương 1 bạn cần các trò chơi dạng chiến lược, các chiến lược hỗn hợp, quan hệ trội và các cân bằng Nash (@def:sgam-strategic-game, @def:sgam-mixed-extension, @def:sgam-dominated, @def:sgam-nash-equilibrium, @prop:sgam-support), và từ Chương 2 bạn cần các trò chơi tổng bằng không và định lý minimax (@thm:zsum-minimax). @sec:exgm-perfect dùng định lý tồn tại cho các trò chơi lõm của Chương 3 (@thm:nfix-concave-games) và @thm:bolzano-weierstrass-rn từ N2. @sec:exgm-sequence-form dùng các quy hoạch tuyến tính và đối ngẫu của chúng từ C4 (@thm:lpsx-duality), và @sec:exgm-perfect dùng quy tắc Bayes từ P1 (@thm:bayes). Các cây có gốc từ D1 cho các hình vẽ.
