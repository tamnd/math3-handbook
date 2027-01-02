---
title: "Phần tiếp theo"
source: content/C21-game-theory/07-repeated-games/09-rpgm-next.md
source_hash: "e3c43ccb"
translator: agent
reviewed_by: ""
---

Các định lý của chương này giả sử rằng các người chơi thấy mọi hành động trong quá khứ. Trong nhiều ứng dụng, họ không thấy. Các hãng thấy giá và doanh số, nhưng không thấy các khoản giảm giá bí mật của các đối thủ. Khi đó một doanh số thấp có thể đến từ một sự đi lệch hoặc từ sự không may, và một sự trừng phạt đôi khi phải rơi vào các người chơi đã không đi lệch. Abreu, Pearce và Stacchetti xây dựng lý thuyết sự tự sinh của họ cho trường hợp các tín hiệu công khai này [@abreu1990], và Fudenberg, Levine và Maskin cho các điều kiện trên các tín hiệu mà dưới chúng định lý dân gian vẫn đúng [@fudenberg1994]. Kandori tổng quan lý thuyết này, và cả trường hợp khó hơn của các tín hiệu riêng, trong đó mỗi người chơi chỉ thấy tín hiệu của chính mình [@kandori2008].

Một trò chơi lặp là một trò chơi ngẫu nhiên có một trạng thái, như trong @def:zsum-stochastic-game nhưng với một hàm lợi ích cho mỗi người chơi. Trong một trò chơi ngẫu nhiên tổng quát, các hành động cũng làm dịch chuyển một trạng thái, để các người chơi có thể tích lũy hoặc tiêu hao một lượng dự trữ. @sec:zsum-stochastic đã xét trường hợp tổng bằng không, có chiết khấu. Phép đệ quy @eq:rpgm-recursion và ánh xạ co đứng sau @eq:rpgm-state-values là cùng các công cụ đó.

Định lý cav u là kết quả đầu tiên của một lý thuyết lớn về các trò chơi lặp với thông tin không đầy đủ. Bài tổng quan của Zamir xét các trò chơi trong đó người chơi 2 chỉ thấy các tín hiệu của các hành động, các trò chơi với thông tin không đầy đủ ở cả hai phía, và tốc độ hội tụ của $v_n$ [@zamir1992]. Các ghi chép của Renault nối các trò chơi này với các trò chơi ngẫu nhiên và với quy hoạch động [@renault2015].

Chương 8 giữ sự lặp lại nhưng bỏ giả thiết rằng các người chơi tính một cân bằng. Ở đó các người chơi học từ quá khứ bằng các quy tắc đơn giản, chẳng hạn độ hối tiếc vì đã không chơi một hành động khác. Khi đó các tần suất dài hạn của lối chơi lập thành các cân bằng tương quan, một lớp rộng hơn các cân bằng Nash của chương này.

::: check chk:rpgm-next
1. Trong một trò chơi lặp với giám sát công khai không hoàn hảo, tại sao một cân bằng duy trì sự hợp tác không thể tránh các sự trừng phạt trên đường đi của nó?
2. Viết thế lưỡng nan của người tù thành một trò chơi ngẫu nhiên có một trạng thái. Các xác suất chuyển của nó là gì?
:::
