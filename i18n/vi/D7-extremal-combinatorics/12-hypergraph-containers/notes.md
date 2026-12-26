---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/notes.md
source_hash: "021ddbda"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. Erdős, D. Kleitman và B. Rothschild đếm các đồ thị không chứa tam giác năm 1976. D. Kleitman và K. Winston công bố cận của họ cho các đồ thị không chứa chu trình độ dài 4 năm 1982 [@kleitmanwinston1982]. P. Erdős, P. Frankl và V. Rödl chứng minh @thm:hcon-count bằng bổ đề chính quy năm 1986 [@erdosfranklrodl1986].

Một định lý sớm về tam giác trong các đồ thị ngẫu nhiên thưa cũng có từ năm 1986. P. Frankl và V. Rödl dùng định lý này để tìm ra các đồ thị không chứa $K_4$ mà mỗi đồ thị con không chứa tam giác có số cạnh nhiều nhất chỉ hơn một nửa số cạnh của cả đồ thị một chút [@franklrodl1986]. P. Haxell, Y. Kohayakawa và T. Łuczak nghiên cứu các chu trình chẵn trong đồ thị ngẫu nhiên năm 1995 [@haxell1995]. Y. Kohayakawa, T. Łuczak và V. Rödl nghiên cứu $K_4$ năm 1997 [@kohayakawa1997]. D. Osthus, H. Prömel và A. Taraz tìm ra mật độ mà từ đó trở đi hầu hết các đồ thị không chứa tam giác có số cạnh cho trước là đồ thị hai phía [@osthus2003]. Định lý tổng quát là của D. Conlon và W. T. Gowers [@conlongowers2016] và của M. Schacht [@schacht2016]. Cả hai bài báo đều được đăng năm 2016, nhiều năm sau các phiên bản đầu tiên.

Phương pháp container cho siêu đồ thị là của J. Balogh, R. Morris và W. Samotij [@baloghmorris2015] và, một cách độc lập, của D. Saxton và A. Thomason [@saxtonthomason2015]. Cả hai bài báo đều được đăng năm 2015. W. Samotij viết một bài tổng quan về phương pháp này cho đồ thị, và bài đó cho thấy riêng trường hợp đồ thị đã làm được nhiều đến mức nào [@samotij2015]. Chứng minh bổ đề container của chúng tôi theo bài tổng quan năm 2018 [@baloghmorris2018] và chứng minh đầy đủ trong [@morrissamotij2024], với các hằng số của riêng chúng tôi.

P. Cameron và P. Erdős hỏi về số tập con không chứa tổng của $[n]$. B. Green trả lời câu hỏi này năm 2004 [@green2004], và A. Sapozhenko tìm ra một chứng minh khác vào khoảng cùng thời gian đó.

## Đi tiếp từ đây

Tập D8 Tổ hợp cộng tính tiếp tục với các tập số nguyên không chứa nghiệm của một phương trình. Tập D18 trình bày các đồ thị ngẫu nhiên, và mật độ $n^{-1/m_2(H)}$ lại xuất hiện trong tập đó. Các container của chương này dành cho các mẫu cấm có số phần tử cố định. Nếu cỡ của các mẫu tăng theo $n$, ta cần các dạng về sau trong @sec:hcon-computing.

## Sách khác

Bài giảng của Zhao về phương pháp xác suất có một chương về container [@zhao2024]. Chương này trình bày phép đếm các đồ thị không chứa tam giác và định lý Mantel trong một đồ thị ngẫu nhiên. Bài tổng quan của Balogh, Morris và Samotij ngắn và có nhiều ứng dụng [@baloghmorris2018].

Mathlib có các tập độc lập của đồ thị dưới tên `SimpleGraph.IsIndepSet` [@mathlib2026]. Theo những gì chúng tôi tìm được, Mathlib chưa có bổ đề container, cũng chưa có định lý về container cho các đồ thị không chứa $H$.
