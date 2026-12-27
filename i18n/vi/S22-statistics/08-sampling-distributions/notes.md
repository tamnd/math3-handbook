---
title: Ghi chú
source: content/S22-statistics/08-sampling-distributions/notes.md
source_hash: "5e9a661d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Abraham de Moivre (1667 đến 1754) là một nhà toán học người Pháp sống ở London. Trong một cuốn sách nhỏ bằng tiếng Latin ngày 13 tháng 11 năm 1733, ông chỉ ra rằng phân phối nhị thức cho nhiều lần tung một đồng xu gần với một đường cong mà ngày nay ta gọi là đường cong chuẩn [@oconnor2004m]. Đây là lần đầu tiên đường cong chuẩn được dùng như một xấp xỉ. Ông in kết quả này bằng tiếng Anh trong các lần tái bản sau của cuốn sách của ông về may rủi [@demoivre1756]. Theo ngôn ngữ của chương này, ông phát hiện rằng số lần ngửa $X$ trong $n$ lần tung có phân phối với hình dạng chuẩn khi $n$ lớn.

Pierre-Simon Laplace (1749 đến 1827) viết cuốn Théorie analytique des probabilités năm 1812 [@laplace1812; @oconnor1999la]. Ông nghiên cứu tổng của nhiều sai số quan sát nhỏ, và ông cũng tìm thấy hình dạng chuẩn ở các tổng này. Các điều kiện chính xác của định lý đến muộn hơn. Fischer kể lại lịch sử này từ Laplace đến lý thuyết xác suất hiện đại [@fischer2011].

Năm 1908, William Gosset, người viết dưới tên Student, tìm ra phân phối mẫu chính xác của một thống kê cho các mẫu nhỏ từ một tổng thể chuẩn [@student1908]. Chương 9 kể phần này của câu chuyện.

## Đi tiếp đến đâu

Chương 9 đảo ngược @prop:sdi-95. Nếu $\hat{p}$ cách $p$ không quá $1.96\operatorname{SE}$ trong 95% tất cả các mẫu, thì $p$ cách $\hat{p}$ không quá $1.96\operatorname{SE}$ trong 95% tất cả các mẫu. Điều này cho ta khoảng tin cậy. Chương 10 hỏi xem một kết quả mẫu có cách xa một giá trị được khẳng định hay không, đo bằng sai số chuẩn. Cả hai chương đều cần sai số chuẩn của chương này. P1 chứng minh quy tắc cho phương sai của một tổng và luật số lớn cho các biến ngẫu nhiên tổng quát. Nó cũng suy ra định lý giới hạn trung tâm từ hai sự kiện về hàm sinh moment, và P3 chứng minh đầy đủ định lý này.

## Các sách khác

Freedman, Pisani và Purves [@freedman2007] giải thích sai số chuẩn bằng một mô hình hộp: tổng thể là một hộp phiếu, và một mẫu là một tập các lần rút từ hộp. Các bài tập của họ về luật căn bậc hai là cách luyện tập tốt. Diez, Çetinkaya-Rundel và Barr [@diez2019] xây dựng phân phối mẫu của $\hat{p}$ bằng mô phỏng, như Mục 2, và đưa ra quy tắc 10 lần thành công và 10 lần thất bại. Stigler [@stigler1986] kể lịch sử của xấp xỉ chuẩn từ de Moivre đến Laplace và sau đó.
