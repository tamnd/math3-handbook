---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/07-unit-theorem/notes.md
source_hash: "581309d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trường hợp các trường bậc hai thực là phương trình Pell, và T1 kể lịch sử dài của nó. Lenstra giải thích ngày nay người ta giải phương trình này với các số lớn như thế nào [@lenstra2002]. Năm 1846, Dirichlet xác định các phần tử khả nghịch của vành $\mathbb{Z}[\vartheta]$ với một số nguyên đại số $\vartheta$ [@dirichlet1846]. Trước đó ông đã xử lý trường hợp bậc ba. Bài thông báo của ông là một phác thảo, và học trò của ông là Bachmann đưa ra các chi tiết sau này. Elstrodt kể câu chuyện này, và cả một nhận xét của Kummer: Dirichlet tìm ra ý tưởng của chứng minh khi đang nghe nhạc Phục sinh trong Nhà nguyện Sistina ở Rome [@elstrodt2007]. Jacobi gọi định lý này là một trong những định lý quan trọng nhất của lý thuyết số, nhưng cũng là một trong những định lý gai góc nhất. Dirichlet dùng nguyên lý chuồng bồ câu để tạo ra các phần tử khả nghịch. Con đường qua một vật lồi dựa vào định lý Minkowski [@minkowski1896], như trong Chương 5.

Định lý Kronecker về các số nguyên có mọi liên hợp nằm trong đĩa đơn vị là từ năm 1857 [@kronecker1857]. Trong chương này nó cho hạt nhân của các lôgarit, và thương $u/\bar u$ trong một trường CM.

Cận của @lem:unth-artin lấy từ các bài giảng của Emil Artin vào năm 1956 và 1957 [@artin1959, pages 169-170].

Remak hỏi với những trường nào thì số điều chỉnh kiểm soát biệt thức [@remak1952]. Ông thấy rằng phải loại đúng các trường CM. Bài báo của ông được gửi đăng năm 1938 và được in năm 1952, sau khi ông qua đời.

Phương trình $x + y = 1$ trong các phần tử khả nghịch có từ Siegel [@siegel1921a] và, với hữu hạn số nguyên tố trong $\mathbb{Q}$, từ Mahler [@mahler1933]. Định lý năm 1950 của Parry chứa trường hợp các phần tử $S$-khả nghịch của một trường số [@parry1950]. Evertse và Győry mô tả lịch sử về sau, cho tới các miền hữu hạn sinh và các cận tính được [@evertsegyory2013].

## Đi tiếp từ đây

Chương 8 trở lại các trường bậc hai thực. Ở đó, phần tử khả nghịch cơ bản là một vòng quanh một chu trình các dạng rút gọn. Chương 9 mô tả nhiều phần tử khả nghịch của $\mathbb{Q}(\zeta_p)$ và dùng việc mỗi phần tử khả nghịch là một căn của đơn vị nhân một phần tử khả nghịch thực. Trong Chương 10, số điều chỉnh đứng bên cạnh số lớp trong công thức cho thặng dư của hàm zeta của $K$. Để làm phép xuống thang trên các đường cong eliptic, T4 cần hai sự thật của tập này: nhóm lớp là hữu hạn, và các phần tử $S$-khả nghịch tạo thành một nhóm hữu hạn sinh.

Trong Mathlib [@mathlib2026], phép nhúng lôgarit của các phần tử khả nghịch là `NumberField.Units.logEmbedding`. Nó bỏ đi một phép nhúng, nên các giá trị của nó lấp đầy một không gian $\mathbb{R}^r$ chứ không phải một siêu phẳng. Dàn các phần tử khả nghịch là `NumberField.Units.unitLattice`, và `NumberField.Units.unitLattice_rank` là hạng của nó. Dạng $u = \zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$ là `NumberField.Units.exist_unique_eq_mul_prod`, và số điều chỉnh là `NumberField.Units.regulator`. Với các trường CM, chỉ số là $1$ hoặc $2$ theo `NumberField.IsCMField.indexRealUnits_eq_one_or_two`.

## Sách khác

[@marcus2018] và [@stewarttall2015] chứng minh định lý về các phần tử khả nghịch ở một mức tương tự, với nhiều bài tập. [@neukirch1999, Chapter I] cho một chứng minh trong đó nhóm lớp và các phần tử khả nghịch xuất hiện cùng nhau. [@cohen1993] giải thích cách tính cả hai cho các trường có bậc cao hơn.
