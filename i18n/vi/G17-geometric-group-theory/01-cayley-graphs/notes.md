---
title: "Ghi chú"
source: content/G17-geometric-group-theory/01-cayley-graphs/notes.md
source_hash: "a42d482b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cayley vẽ đồ thị của một nhóm hữu hạn vào năm 1878, với một loại nét cho mỗi phần tử sinh [@cayley1878]. Dehn dùng đồ thị này cho các nhóm vô hạn. Năm 1911 ông đặt ra bài toán từ cho các nhóm với phần tử sinh và hệ thức [@dehn1911]. Novikov năm 1955 và Boone năm 1959 cho các phép trình bày hữu hạn có bài toán từ không giải được [@novikov1955; @boone1959]. Sabidussi nhận ra các đồ thị Cayley nhờ tính đối xứng của chúng vào năm 1958 [@sabidussi1958].

Malcev chứng minh năm 1940 rằng các nhóm ma trận hữu hạn sinh là hữu hạn thặng dư và là nhóm Hopfian [@malcev1940]. Lập luận của ông cho @thm:wmet-malcev. Trước đó Hopf đã đặt vấn đề tìm một nhóm hữu hạn sinh không phải là nhóm Hopfian. Các ví dụ đầu tiên, của B. H. Neumann và của Higman, xuất hiện khoảng năm 1950. Năm 1962 Baumslag và Solitar tìm được các ví dụ với một từ quan hệ [@baumslagsolitar1962]. Phương pháp hai phép tìm kiếm trong @thm:wmet-mckinsey thường được ghi công cho McKinsey, người đã dùng nó năm 1943 cho các lớp đại số [@mckinsey1943]. Với các nhóm, Dyson và Mostowski đã viết phương pháp này ra trong những năm 1960. Linton và Nyberg-Brodda kể lại lịch sử này cùng các nguồn của nó [@lintonnybergbrodda2025, Chapter 1].

## Đi tiếp từ đây

Chương 2 thay tỉ số bị chặn của hai mêtric từ bằng tựa đẳng cự. Chương 3 nghiên cứu sự tăng trưởng của $b(n)$, và Chương 4 nghiên cứu các nhóm có hàm Dehn tuyến tính. Chương 6 cho thấy $L_2$ không có trình bày hữu hạn, và tìm các dạng chuẩn tắc cho mọi nhóm $BS(m, n)$. Trong Chương 11, các đĩa của phức Cayley trở thành các hình lập phương. F5 có lý thuyết về các hàm tính được đứng sau @thm:wmet-word-problem, và G12 xét nhóm Heisenberg với các phần tử ma trận là số thực.

## Sách khác

Löh trình bày phần tử sinh, đồ thị Cayley và tựa đẳng cự với nhiều bài tập [@loh2017, Chapters 2, 3 and 5]. Druţu và Kapovich xét phép trình bày hữu hạn, diện tích và tính hữu hạn thặng dư, rồi đến độ méo [@drutukapovich2018, Chapters 7 and 8]. Bridson và Haefliger dùng phức Cayley và hàm Dehn cho các nhóm tác động lên không gian [@bridsonhaefliger1999, Chapter I.8].

Trong Mathlib [@mathlib2026], đồ thị Cayley đơn là `SimpleGraph.mulCayley`. Các nhóm có trình bày hữu hạn là `Group.IsFinitelyPresented`, và các nhóm hữu hạn thặng dư là `Group.ResiduallyFinite`. Phần 1 của @thm:wmet-finite-index là `Subgroup.fg_of_index_ne_zero`. Quan hệ `Subgroup.Commensurable` so sánh hai nhóm con của cùng một nhóm, nên nó hẹp hơn @def:wmet-commensurable. Độ dài từ là `Group.Generators.wordLength`, và `Group.Generators.normedGroup` cho mêtric từ. Ta không tìm thấy phức Cayley, hàm Dehn hay nhóm Hopfian ở đó.
