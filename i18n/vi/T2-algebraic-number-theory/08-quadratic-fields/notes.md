---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/08-quadratic-fields/notes.md
source_hash: "10205068"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler gửi nhận xét của ông về $41 - x + xx$ cho Bernoulli trong một lá thư được in trong tập của năm 1772 [@euler1772]. Câu hỏi đứng sau chương này, một dạng nhận những số nào, được Lagrange xem xét trong một luận văn gồm hai phần. Ông rút gọn các dạng có một biệt thức cho trước về số dạng ít nhất có thể và in các bảng của chúng [@lagrange1775]. Cuốn sách năm 1798 của Legendre phát biểu luật thuận nghịch với ký hiệu mang tên ông [@legendre1798]. Weil kể lịch sử của chủ đề cho tới thời điểm này [@weil1984].

Phép hợp thành các lớp và lý thuyết giống là của Gauss, trong *Disquisitiones Arithmeticae* năm 1801 [@gauss1801]. Các dạng của ông có hệ số giữa chẵn, nên cách đếm lớp của ông khác với cách của chúng ta khi biệt thức lẻ. Các dạng ra đời trước các iđêan. Các iđêan của Dedekind xuất hiện bảy mươi năm sau, và @thm:qfld-forms nối hai ngôn ngữ.

Rabinowitsch nối phân tích duy nhất với các giá trị nguyên tố của một đa thức [@rabinowitsch1913]. Heegner chứng minh năm 1952 rằng không có trường ảo thứ mười có số lớp $1$ [@heegner1952]. Người ta từng nghĩ chứng minh của ông có một lỗ hổng. Baker [@baker1966] và Stark [@stark1967] đưa ra các chứng minh được chấp nhận, và sau đó chứng minh của Heegner cũng được chấp nhận. Việc $\mathbb{Z}[\sqrt{14}]$ có một hàm Euclid được Harper chứng minh [@harper2004].

## Đi tiếp từ đây

Chương 6 chứng minh cho mọi trường số rằng nhóm lớp là hữu hạn, bằng một phương pháp khác, và dùng nó để tính các nhóm lớp. Chương 7 mô tả các phần tử khả nghịch của mọi trường số. Phần tử khả nghịch cơ bản của @prop:qfld-units là trường hợp đầu tiên. Trong Chương 10, đặc trưng $\chi_d$ trở lại trong một công thức cho $h(d)$. Chương 11 dùng @thm:qfld-legendre khi nó so sánh các nghiệm trong $\mathbb{Q}$ với các nghiệm modulo mọi lũy thừa nguyên tố.

Trong Mathlib [@mathlib2026], các biệt thức cơ bản là `Int.IsFundamentalDiscr`, và `Int.isFundamentalDiscr_iff_squarefree` là mô tả của @def:qfld-fundamental. Ký hiệu Jacobi là `jacobiSym`, và đặc trưng của một trường hữu hạn cho biết các bình phương là `quadraticChar`. Vành $\mathbb{Z}[\sqrt m]$ là `Zsqrtd`, và `QuadraticAlgebra` là vành tổng quát với một cơ sở $1, \omega$. Các định lý của chương này về các lớp dạng và về các giống chưa có trong Mathlib.

## Sách khác

[@cox2013, Chapter 1] trình bày các dạng và các giống theo trình tự lịch sử, và các chương sau của cuốn đó trả lời câu hỏi về $x^2 + ny^2$ cho mọi $n$. [@marcus2018] có nhiều bài tập về các trường bậc hai. [@stewarttall2015] chứng minh những trường bậc hai ảo nào là Euclid theo chuẩn và áp dụng các nhóm lớp vào các phương trình. [@cohen1993, Chapter 5] cho các thuật toán với các dạng, cho những biệt thức lớn hơn nhiều so với ở đây.
