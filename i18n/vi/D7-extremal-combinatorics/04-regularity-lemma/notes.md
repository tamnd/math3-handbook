---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/04-regularity-lemma/notes.md
source_hash: "4e10653c"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. Szemerédi chứng minh năm 1975 rằng mọi tập số nguyên dương có mật độ trên dương đều chứa các cấp số cộng có độ dài tùy ý [@szemeredi1975]. Một bổ đề về đồ thị hai phía trong chứng minh này là dạng đầu tiên của bổ đề chính quy. Dạng cho mọi đồ thị, với phép đếm các cặp không chính quy, xuất hiện trong một bài báo ngắn năm 1978 có tên “Regular partitions of graphs”.

Các đồ thị tựa ngẫu nhiên bắt nguồn từ A. Thomason, và từ F. Chung, R. Graham và R. Wilson. Thomason gọi chúng là các đồ thị “jumbled” và đưa ra các cận với sai số tường minh [@thomason1987]. Chung, Graham và Wilson tìm ra danh sách dài các tính chất tương đương [@chunggrahamwilson1989]. @thm:szrl-quasirandom là một phần của danh sách đó. N. Alon, R. Duke, H. Lefmann, V. Rödl và R. Yuster biến bổ đề chính quy thành một thuật toán, với phép kiểm tra bằng đỉnh kề chung trong @sec:szrl-computing [@alonduke1994].

A. Frieze và R. Kannan công bố dạng yếu năm 1999 và dùng nó cho các thuật toán xấp xỉ nhanh, chẳng hạn để tìm lát cắt lớn nhất của một đồ thị dày [@friezekannan1999]. Các cận dưới trong @rem:szrl-lower-bounds có từ năm 1997 và năm 2017, còn G. Moshkovitz và A. Shapira đưa ra một chứng minh ngắn cho một cận dưới kiểu tháp [@moshkovitzshapira2016].

## Đi tiếp từ đây

Chương 5 chứng minh bổ đề xóa bỏ, định lý Ruzsa-Szemerédi, và định lý Roth về các cấp số cộng có độ dài ba. Chương 11 nhìn bổ đề theo một cách khác: không gian các giới hạn đồ thị là compact, và bổ đề chính quy yếu là một bước của chứng minh. Các số $\hom(H, G)$ trở lại ở đó và trong Chương 10 dưới dạng các mật độ. Cuốn D8 Tổ hợp cộng tính có các dạng của bổ đề cho các tập con của các nhóm, trong đó các phần được cho bởi các nhóm con hoặc bởi các đặc trưng.

## Sách khác

Zhao trình bày bổ đề chính quy và các đồ thị tựa ngẫu nhiên với nhiều ứng dụng, và các chứng minh của ông gần với các chứng minh của chúng ta [@zhao2023, Chapters 2 and 3]. Diestel chứng minh bổ đề ở dạng có một tập ngoại lệ: một tập nhỏ các đỉnh được để riêng ra, và mọi phần khác có kích thước đúng bằng nhau [@diestel2017, Chapter 7]. Lovász giải thích cả hai dạng theo quan điểm của các giới hạn đồ thị [@lovasz2012, Chapter 9].

Mathlib có một chứng minh của bổ đề chính quy, `szemeredi_regularity` [@mathlib2026]. Nó cho một phân hoạch cân bằng sao cho trong các cặp có thứ tự gồm hai phần khác nhau, có không quá $\varepsilon k(k-1)$ cặp không đều. Một cặp đều, `SimpleGraph.IsUniform`, là cặp chính quy của chúng ta với bất đẳng thức ngặt $< \varepsilon$. Năng lượng `Finpartition.energy` tính mỗi cặp gồm hai phần khác nhau với trọng số $\frac{1}{k^2}$, và `Finpartition.energy_le_one` là cận của nó. Bổ đề yếu và định lý về các đồ thị tựa ngẫu nhiên không có trong Mathlib, theo những gì ta tìm được.
