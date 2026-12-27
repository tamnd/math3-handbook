---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/08-matroids/notes.md
source_hash: "c7ff1ecf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Whitney đưa ra khái niệm matroid vào năm 1935 [@whitney1935]. Các ví dụ của ông là các cột của một ma trận và các cạnh của một đồ thị, và ông đã nêu các tiên đề cho các tập độc lập, các cơ sở, các mạch và hạng. Rado chứng minh định lý của ông về các phần tử đại diện độc lập vào năm 1942 [@rado1942]. Năm 1961, Tutte và Nash-Williams tìm ra định lý về các cây khung rời nhau, độc lập với nhau và trong cùng một tập của một tạp chí [@tutte1961a; @nashwilliams1961]. Công thức cho số rừng có sau đó, vào năm 1964 [@nashwilliams1964].

Edmonds nhận ra rằng các kết quả này thuộc về cùng một lý thuyết. Bài báo năm 1970 của ông nghiên cứu các tập đa diện có vế phải dưới môđun và giao của hai tập đa diện như vậy. Chúng tôi trích dẫn bản in lại năm 2003 [@edmonds1970]. Năm 1971, ông mô tả đa diện matroid và thuật toán tham lam [@edmonds1971], và một bài báo năm 1979 viết về giao của hai matroid [@edmonds1979]. Lawler đưa ra các thuật toán tìm tập độc lập chung lớn nhất và tập độc lập chung nặng nhất vào năm 1975 [@lawler1975]. Phép tách trọng số lấy từ bài báo năm 1981 của Frank [@frank1981].

Trò chơi trong @exr:mati-shannon mang tên Shannon. Năm 1964, Lehman xác định được ai thắng trò chơi này, và ông làm điều đó cho các matroid [@lehman1964]. Lovász nghiên cứu bài toán chẵn lẻ trên matroid vào năm 1980 [@lovasz1980].

## Đi tiếp từ đây

Chương 9 của tập sách này nghiên cứu mọi hàm có tính chất thứ ba của @thm:mati-rank-axioms. Hàm hạng là một trường hợp, và định lý về hai matroid trở thành một định lý về hai hàm dưới môđun. Cấu trúc của các matroid là một chủ đề của D13. Chẳng hạn, tập sách đó hỏi những matroid nào đến từ các đồ thị, hoặc từ các vectơ trên một trường cho trước.

## Sách khác

[@schrijver2003, Chapters 39 to 42] trình bày các matroid, giao và hợp của chúng, và Chương 51 viết về xếp và phủ bằng các cây và các rừng. [@kortevygen2018, Chapter 13] có các kết quả ấy ở dạng ngắn hơn, cùng với các thuật toán. Cuốn sách chuẩn về chính các matroid là [@oxley2011]. Các Chương 1 đến 3 của sách đó trình bày hạng, mạch, tính đối ngẫu và minor, và Chương 11 có các định lý về giao và hợp.

Mathlib có các matroid trên các tập hữu hạn và vô hạn dưới tên `Matroid` [@mathlib2026]. Nó có phép trao đổi giữa các cơ sở dưới tên `Matroid.IsBase.exchange`, hạng của một tập dưới tên `Matroid.eRk`, mạch của @lem:mati-unique-circuit dưới tên `Matroid.fundCircuit`, còn matroid đối ngẫu và phép co dưới tên `Matroid.dual` và `Matroid.contract`. Theo những gì chúng tôi tìm thấy, nó không có các định lý về giao và hợp của các matroid.
