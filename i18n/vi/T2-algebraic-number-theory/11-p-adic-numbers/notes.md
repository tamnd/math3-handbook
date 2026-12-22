---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/notes.md
source_hash: "6647f8ae"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hensel đưa ra các số mới trong một ghi chú năm 1897 [@hensel1897]. Ông bắt đầu từ các chuỗi lũy thừa: một hàm một biến có một khai triển tại mỗi điểm, và một số phải có một khai triển tại mỗi số nguyên tố. Cuốn sách năm 1908 của ông xây dựng lý thuyết các số đại số trên chúng [@hensel1908]. Ostrowski tìm ra mọi giá trị tuyệt đối trên $\mathbb{Q}$ [@ostrowski1916], và Strassmann nghiên cứu các giá trị của chuỗi lũy thừa $p$-adic [@strassmann1928].

Hasse so sánh các số mà một dạng toàn phương biểu diễn trên $\mathbb{Q}$ với các số mà nó biểu diễn trên $\mathbb{R}$ và mọi $\mathbb{Q}_p$ [@hasse1923]. Với ba biến, phần số học đã có trong định lý Legendre. Selmer nghiên cứu các phương trình $ax^3 + by^3 + cz^3 = 0$ và thấy rằng ở đó nguyên lý không đúng [@selmer1951].

Định lý về $x^2 + 7 = 2^n$ mang tên Ramanujan và Nagell. Nagell công bố một chứng minh bằng tiếng Na Uy năm 1948 [@nagell1948] và trình bày nó bằng tiếng Anh năm 1961 [@nagell1961]. Ông làm việc trong $\mathbb{Q}(\sqrt{-7})$ như ta làm. Sau đó một đồng dư modulo $7$ để lại ba lớp số mũ modulo $42$, và ông xử lý từng lớp. Nửa sau của chúng ta dùng phương pháp của Skolem [@skolem1934a] thay cho điều đó.

## Đi tiếp từ đây

T5 nghiên cứu các mở rộng của $\mathbb{Q}_p$ và chứng minh định lý Hasse-Minkowski trong mọi số chiều. T6 dùng mọi bổ sung đầy đủ của một trường số cùng nhau. Phương trình của Selmer thuộc về T4 Đường cong eliptic, và phép xấp xỉ tại nhiều chỗ thuộc về T8.

Trong Mathlib [@mathlib2026], vành $\mathbb{Z}_p$ là `PadicInt` và trường là `Padic`. Định lý Ostrowski là `Rat.AbsoluteValue.equiv_real_or_padic`. @thm:padl-hensel là `hensels_lemma`, với cùng giả thiết. Công thức tích cho các trường số là `NumberField.prod_abs_eq_one`. Danh sách mọi chỗ của một trường số có trong Mathlib từ tháng 12 năm 2026, sau phiên bản mà chúng tôi trích dẫn. Chúng tôi không tìm thấy ở đó chứng minh nào của định lý Strassmann hay của định lý về $x^2 + 7 = 2^n$.

## Sách khác

[@gouvea1997] là một giáo trình đầu tiên đi chậm với nhiều bài toán. [@koblitz1984] đi tiếp tới giải tích trên $\mathbb{Q}_p$ và tới các hàm zeta. [@serre1973] chứng minh định lý Hasse-Minkowski trong vài trang. [@neukirch1999, Chapter II] trình bày các giá trị tuyệt đối và các bổ sung đầy đủ của trường số một cách tổng quát.
