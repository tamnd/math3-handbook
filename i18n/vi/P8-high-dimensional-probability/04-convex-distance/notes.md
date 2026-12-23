---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/04-convex-distance/notes.md
source_hash: "4688dfbd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Michel Talagrand công bố khoảng cách lồi và bất đẳng thức này năm 1995, trong một bài báo dài về các không gian tích [@talagrand1995]. Các ứng dụng ở đó gồm bài toán xếp đồ vào thùng, các dãy con tăng, thời gian đi qua đầu tiên, và chuẩn của các tổng ngẫu nhiên. Một bài báo ngắn hơn năm 1996 giải thích các ý tưởng [@talagrand1996]. Chứng minh trong chương này là phép quy nạp của ông.

Talagrand đã có một dạng đầu tiên cho hình lập phương của các dấu vào năm 1988 [@talagrand1988]. Với các lộ trình và các thùng, những cận trước đó có được từ martingale, trong một bài báo của Wansoo T. Rhee và Talagrand năm 1987 [@rheetalagrand1987]. Hằng số $4$ của @lem:tcd-squares có trong Bài toán 57 của cuốn sách của Donald Newman [@newman1982].

Câu hỏi về dãy con tăng dài nhất là của Stanislaw Ulam. Jinho Baik, Percy Deift và Kurt Johansson tìm ra phân phối giới hạn vào năm 1999 [@baikdeiftjohansson1999].

Thuật toán của @sec:tcd-computing là của B. F. Mitchell, V. F. Dem'yanov và V. N. Malozemov [@mitchell1974].

## Đi tiếp từ đây

Chương 5 chứng minh sự tập trung bằng entropy, kể cả đối với xích tăng dài nhất. Chương 6 chặn độ lớn của chuẩn của một ma trận ngẫu nhiên.

## Sách khác

Stéphane Boucheron, Gábor Lugosi và Pascal Massart trình bày chi tiết khoảng cách lồi và các ứng dụng của nó [@boucheron2013, Chương 7]. Các bài giảng của Michael Steele nói về lý thuyết xác suất của các lộ trình, các cặp ghép và các dãy con [@steele1997].

## Lean

Mathlib có khoảng cách Hamming với tên `hammingDist` và bao lồi với tên `convexHull` [@mathlib2026]. Chúng tôi không tìm thấy ở đó khoảng cách lồi và bất đẳng thức Talagrand. Chúng tôi dự định thêm @lem:tcd-exponent và @prop:tcd-hull làm các liên kết mới.
