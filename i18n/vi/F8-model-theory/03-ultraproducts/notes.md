---
title: "Ghi chú"
source: content/F8-model-theory/03-ultraproducts/notes.md
source_hash: "0d662d96"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài tổng quan [@keisler2010] kể lại lịch sử. Theo bài này, ý tưởng đầu tiên nằm trong các mô hình không chuẩn của số học của Thoralf Skolem [@skolem1934], và bài cũng nhắc tới một nghiên cứu của Edwin Hewitt năm 1948 về các siêu tích của các trường. Jerzy Łoś định nghĩa cách xây dựng này cho mọi cấu trúc bậc nhất năm 1955 [@los1955]. Các công trình của Thomas Frayne, Anne Morel, Dana Scott và Alfred Tarski từ năm 1958 trở đi dẫn tới bài báo [@fraynemorelscott1962], và kết quả về cỡ theo một siêu lọc chính quy lấy từ bài báo đó. Bài báo của Simon Kochen ra đời trong cùng những năm ấy [@kochen1961]. H. Jerome Keisler chứng minh định lý về một số đếm được các điều kiện, và, dưới giả thuyết continuum suy rộng, chứng minh định lý về các siêu lũy thừa đẳng cấu [@keisler1961]. Với cùng giả thuyết ấy, ông dựng những siêu lọc cho phép giải cả những tập không đếm được các điều kiện [@keisler1964]. Mười năm sau, Saharon Shelah bỏ được giả thuyết này khỏi định lý về các siêu lũy thừa đẳng cấu [@shelah1971].

James Ax và Simon Kochen công bố định lý của họ về các trường địa phương năm 1965 [@axkochen1965], và Ax mô tả các trường giả hữu hạn năm 1968 [@ax1968]. Abraham Robinson công bố một bài báo với nhan đề *Non-standard analysis* năm 1961 [@robinson1961] và một cuốn sách năm 1966 [@robinson1966].

## Đi tiếp từ đây

Chương 5 so sánh $\mathbb{C}$ với các trường $\overline{\mathbb{F}_p}$, Chương 7 nghiên cứu tính chất ở Mục 3.4, và Chương 9 có các đồ thị giả hữu hạn. F9 lấy một siêu lũy thừa của vũ trụ các tập hợp. Siêu tích cũng là một công cụ để nghiên cứu các tập hữu hạn gần như đóng đối với phép nhân trong các nhóm, trong công trình của Ehud Hrushovski [@hrushovski2012] và của Emmanuel Breuillard, Ben Green và Terence Tao [@breuillardgreentao2012].

## Sách khác

Các cuốn [@changkeisler1990], [@hodges1993], [@marker2002] và [@tentziegler2012] là các giáo trình về lý thuyết mô hình. Bài tổng quan [@keisler2010] đi xa hơn chương này và ngắn gọn.

Mathlib có định lý Łoś cho các câu dưới tên `FirstOrder.Language.Ultraproduct.sentence_realize`, các hàm xét theo một lọc dưới tên `Filter.Germ`, trường ${}^*\mathbb{R}$ dưới tên `Hyperreal` và phần chuẩn dưới tên `ArchimedeanClass.stdPart` [@mathlib2026].
