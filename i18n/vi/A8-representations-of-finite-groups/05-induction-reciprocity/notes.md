---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/notes.md
source_hash: "1900a6e2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1898, Frobenius định nghĩa các đặc trưng cảm sinh bằng công thức của @def:indr-induced-character, và ông chứng minh luật thuận nghịch @thm:indr-frobenius-reciprocity trong cùng bài báo đó [@frobenius1898]. Cuốn sách năm 1911 của Burnside dùng các đặc trưng hoán vị để nghiên cứu các nhóm bắc cầu kép [@burnside1911]. Artin chứng minh @thm:indr-artin năm 1931, và dùng nó để viết một lũy thừa của mỗi chuỗi L của ông thành một tích các lũy thừa nguyên của các chuỗi L của các đặc trưng tuyến tính [@artin1931b]. Brauer chứng minh @thm:indr-brauer năm 1947, và suy ra rằng các chuỗi L này là hàm phân hình trên toàn mặt phẳng [@brauer1947].

## Đi tiếp từ đây

Chương 6 tính $\operatorname{Res}\operatorname{Ind}\psi$ bằng các lớp kề kép, đó là lý thuyết Mackey, và đưa ra một phép thử để $\operatorname{Ind}\psi$ bất khả quy. Chương 7 dùng các đặc trưng cảm sinh để chứng minh định lý của Frobenius về các nhóm có một nhóm con chỉ giao mỗi liên hợp khác của nó tại phần tử đơn vị. Chương 8 dựng các đặc trưng của các nhóm đối xứng từ các đặc trưng hoán vị, được cảm sinh từ các tích của các nhóm đối xứng nhỏ hơn.

Trong Mathlib [@mathlib2026], biểu diễn cảm sinh là `Representation.ind`, với hàm tử `Rep.indFunctor` và phép thu hẹp `Rep.resFunctor`. Dạng môđun của @thm:indr-frobenius-reciprocity là `Rep.indResHomEquiv` và `Rep.indResAdjunction`. Mô hình hàm của Mục 5.7 là phép đối cảm sinh, và `Rep.indCoindIso` cùng `Rep.coindResAdjunction` cho cặp liên hợp thứ hai. Tính bắc cầu bội là `MulAction.IsMultiplyPretransitive`, và đặc trưng của một tích tensor là `Representation.char_tensor`. @thm:indr-induced-character, @thm:indr-doubly-transitive, @thm:indr-artin và @thm:indr-brauer chưa có trong Mathlib.

## Sách khác

[@serre1977, Chapters 7, 9 and 10] chứng minh đầy đủ công thức cho các đặc trưng cảm sinh, luật thuận nghịch, và cả hai định lý cảm sinh. [@fultonharris1991, Lecture 3] cảm sinh các biểu diễn với nhiều ví dụ nhỏ. [@jamesliebeck2001, Chapters 20, 21 and 29] tính các đặc trưng cảm sinh một cách chậm rãi và dựng các bảng bằng chúng. [@isaacs1976, Chapters 5 and 8] trình bày phép cảm sinh, các đặc trưng hoán vị và định lý của Brauer với các hệ số tổng quát hơn.
