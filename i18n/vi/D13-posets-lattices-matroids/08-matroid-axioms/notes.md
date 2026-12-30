---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/notes.md
source_hash: "b9ed0499"
translator: agent
reviewed_by: ""
---

## Lịch sử

H. Whitney đưa ra khái niệm matroid năm 1935, trong một bài báo có nhan đề “On the abstract properties of linear dependence” (Về các tính chất trừu tượng của sự phụ thuộc tuyến tính) [@whitney1935]. Ông lấy các cột của một ma trận và các cạnh của một đồ thị làm ví dụ, như @sec:mtd-opening làm, và ông nêu các luật của tập độc lập, cơ sở, hạng và mạch. Bài tổng quan ngắn của J. Oxley kể lại câu chuyện này và nhiều điều khác [@oxley2014].

Năm 1942, R. Rado chứng minh định lý của @exr:mtd-rado về các hệ đại diện phân biệt độc lập [@rado1942]. Năm 1957, ông chứng minh rằng trong một matroid, lựa chọn tham lam đem lại một cơ sở có trọng số lớn nhất [@rado1957]. J. B. Kruskal đã công bố thuật toán của ông cho cây khung năm 1956 [@kruskal1956], không dùng matroid. Năm 1965, J. Edmonds và D. R. Fulkerson chứng minh rằng các hệ đại diện riêng phần của một họ tạo thành một matroid (@thm:mtd-transversal). Họ cũng chứng minh rằng trong một đồ thị bất kỳ, các tập đỉnh mà một cặp ghép có thể phủ tạo thành một matroid (@exr:mtd-matching-matroid) [@edmondsfulkerson1965]. Năm 1968, D. Gale chứng minh khẳng định theo từng phần tử của @exr:mtd-greedy-bottleneck [@gale1968]. Năm 1971, Edmonds chứng minh rằng thuật toán tham lam đúng với mọi trọng số chỉ trên các matroid, và biến matroid thành một công cụ của tối ưu tổ hợp [@edmonds1971].

Năm 2008, D. Mayhew và G. F. Royle liệt kê mọi matroid trên nhiều nhất chín phần tử [@mayhewroyle2008]; các số ở cuối @sec:mtd-small là của họ.

## Đi tiếp từ đây

Chương 9 nghiên cứu các phẳng của một matroid như một dàn. Các dàn các phẳng chính là các dàn hình học, và các phẳng của $M(K_n)$ là các phân hoạch của một tập $n$ phần tử; Chương 9 cũng đếm các phẳng theo hạng. Chương 10 dựng matroid đối ngẫu của một matroid và các minor của nó, và chứng minh rằng matroid Fano chỉ biểu diễn được trên các trường có đặc số 2. Chương đó cũng chứng minh bất đẳng thức Ingleton, cho một chứng minh thứ hai rằng không có họ vectơ nào cho matroid Vámos.

Ngoài cuốn sách này, Mục 7.5 của D12 nêu các luật của matroid cùng với matroid đồ thị và matroid đều, và định lý Rado và Edmonds về thuật toán tham lam. Chương 8 của C7 dùng matroid cho tối ưu hóa: giao và hợp của hai matroid, và đa diện matroid.

## Sách khác

[@oxley2011, Chapter 1] trình bày các luật của tập độc lập, cơ sở, hạng và mạch với mọi chứng minh, và [@oxley2011, Section 1.8] trình bày thuật toán tham lam. [@kortevygen2018, Chapter 13] trình bày matroid từ phía tối ưu hóa, với thuật toán tham lam và các matroid hoành. Bài tổng quan của Oxley [@oxley2014] là một phần giới thiệu ngắn với nhiều hình vẽ.

Mathlib có cấu trúc `Matroid`, với cơ sở, mạch, bao đóng, phẳng và hạng [@mathlib2026]. Hàm dựng `IndepMatroid.ofFinset`, mà @exr:mtd-lean-uniform dùng, dựng một matroid từ các tập độc lập hữu hạn của nó. Ở commit mà cuốn sách này dùng, Mathlib không có định lý về thuật toán tham lam và không có matroid hoành.
