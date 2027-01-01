---
title: "Phần tiếp theo"
source: content/C21-game-theory/06-bayesian-games/09-bayg-next.md
source_hash: "f5ab9432"
translator: agent
reviewed_by: ""
---

Chương này đưa thông tin riêng vào các trò chơi. Các kiểu của Harsanyi và tiên nghiệm chung biến một trò chơi như vậy thành một trò chơi có một nước đi của tự nhiên, và các cân bằng của nó là các cân bằng Bayes-Nash, trong đó mỗi kiểu phản ứng tốt nhất với niềm tin của chính mình. Với một tiên nghiệm chung, tri thức chung về các hậu nghiệm buộc phải có sự đồng thuận. Trong các cuộc đấu giá với giá trị riêng, đấu giá giá thứ hai có một chiến lược trội, và đấu giá giá thứ nhất có một cân bằng đối xứng với cùng doanh thu kỳ vọng. Các cú sốc riêng nhỏ giải thích các cân bằng hỗn hợp như lối chơi thuần và chọn ra một cân bằng của một trò chơi phối hợp. Trong các trò chơi phát tín hiệu, các niềm tin ngoài đường đi quyết định những cân bằng nào tồn tại.

Nhiều mạch ý tiếp tục ở nơi khác.

**Vô hạn kiểu.** @prop:bayg-existence cần các tập kiểu và tập hành động hữu hạn. Trong các cuộc đấu giá và các trò chơi toàn cục, ta đã tìm các cân bằng bằng tay. Milgrom và Weber xét các trò chơi có vô hạn kiểu bằng các chiến lược phân phối, tức là các phân phối đồng thời của kiểu và hành động của một người chơi. Bản tóm tắt của họ công bố các định lý về sự tồn tại của các cân bằng hỗn hợp, của các cân bằng thuần và của các ε-cân bằng thuần, và một định lý về cách tập các cân bằng thay đổi theo các tham số [@milgromweber1985]. Chúng tôi không mở bài báo.

**Chơi lặp với thông tin riêng.** Khi một trò chơi với thông tin không đầy đủ được chơi nhiều lần, người chơi có thông tin để lộ kiểu của mình qua các nước đi, và cô phải quyết định để lộ bao nhiêu. Chương 7 xét các trò chơi lặp, và Mục 7.8 xét các trò chơi lặp tổng bằng không với thông tin không đầy đủ ở một phía, trong đó giá trị đến từ phép lõm hóa một hàm của tiên nghiệm.

**Thiết kế luật chơi.** Hai cuộc đấu giá của chương này là hai luật trong số rất nhiều luật. Luật nào cho người bán doanh thu kỳ vọng lớn nhất, và vì sao nhiều luật cho cùng một doanh thu, là các câu hỏi của thiết kế cơ chế. Tập C34 xét chúng, với định lý tương đương doanh thu và các cuộc đấu giá tối ưu.

**Trò chơi dạng mở rộng.** Các trò chơi phát tín hiệu của @sec:bayg-signaling là các trò chơi đơn giản nhất có thông tin riêng trong đó những người chơi đi lần lượt. Chương 5 đưa ra lý thuyết tổng quát của các trò chơi dạng mở rộng, với các tập thông tin, tính hoàn hảo trò chơi con và cân bằng tuần tự, mà cân bằng Bayes hoàn hảo là một họ hàng của nó.

**Hệ phân cấp niềm tin.** Tiên nghiệm chung của @def:bayg-bayesian-game là một giả thiết mạnh. @thm:bayg-mertens-zamir nói rằng các hệ phân cấp niềm tin có một mô hình hình thức khép kín thành một trò chơi Bayes, mà các kiểu của nó chính là các hệ phân cấp. @exr:bayg-no-common-prior cho thấy điều gì thay đổi khi các niềm tin của các kiểu không đến từ một tiên nghiệm.

::: check chk:bayg-next
1. Kết quả nào của chương này cần tính hữu hạn của các tập kiểu, như đã phát biểu, và chương này đã tìm các cân bằng ở đâu mà không cần nó?
2. Giả thiết nào của @thm:bayg-aumann-agreement bị thiếu trong @exr:bayg-no-common-prior?
:::
