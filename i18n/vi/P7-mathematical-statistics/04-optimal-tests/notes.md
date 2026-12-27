---
title: "Ghi chú"
source: content/P7-mathematical-statistics/04-optimal-tests/notes.md
source_hash: "b3acb528"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jerzy Neyman và Egon Pearson công bố bổ đề của họ năm 1933 [@neyman1933]. Bài báo của Neyman về khoảng tin cậy ra đời sau đó, vào năm 1937 [@neyman1937]. Ronald Fisher mô tả kiểm định chính xác của ông trong những năm 1930, và chương thứ hai trong cuốn sách của ông về thí nghiệm mở đầu bằng câu chuyện người phụ nữ nếm trà [@fisher1935]. Cuộc tranh luận kéo dài giữa hai phía là chủ đề của một bài báo của Erich Lehmann [@lehmann1993]. Lehmann và Henry Scheffé đặt tên cho thống kê đầy đủ và dùng các thống kê này cho các kiểm định đồng dạng [@lehmann1950]. Gilbert Hunt và Charles Stein tìm ra định lý của họ trong những năm 1940, trong một số công trình sớm nhất của Stein [@eatongeorge2021]. Họ không bao giờ công bố định lý này, và nó được in lần đầu trong cuốn sách năm 1959 của Lehmann [@lehmann2009]. Jack Kiefer đưa ra các điều kiện cho các bài toán quyết định tổng quát năm 1957 [@kiefer1957]. Ernst Hellinger dùng các tích phân dạng $\int \sqrt{pq}$ trong một bài báo về các dạng toàn phương [@hellinger1909].

## Đi tiếp từ đây

Mục 8.4 dùng tổng sai lầm nhỏ nhất của một kiểm định để chặn dưới sai số của các ước lượng. Mục 10.2 dùng độ tương hợp để so sánh phân phối của các mẫu lớn có tham số gần nhau. Mục 9.7 dùng bổ đề làm quy tắc cho nhiều kiểm định cùng một lúc.

## Sách khác

Lehmann và Romano trình bày mọi kiểm định của chương này, với nhiều mô hình hơn [@lehmannromano2022]. Sách của van der Vaart có độ tương hợp và cách so sánh các kiểm định với mẫu lớn [@vandervaart1998].

## Lean

Mathlib có entropy tương đối `InformationTheory.klDiv`, bất đẳng thức `InformationTheory.klDiv_map_le` và lôgarit của tỉ số hợp lý `MeasureTheory.llr` [@mathlib2026]. Các kiểm định, kiểm định không chệch và khoảng cách Hellinger không có ở đó.
