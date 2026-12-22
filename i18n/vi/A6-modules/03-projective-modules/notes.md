---
title: Ghi chú
source: content/A6-modules/03-projective-modules/notes.md
source_hash: "0bf6b9f7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Môđun xạ ảnh đã xuất hiện trong lý thuyết số trước khi có tên gọi. Năm 1911, Steinitz nghiên cứu các môđun hữu hạn sinh trên vành các số nguyên của một trường số [@steinitz1911]. Ông chứng minh rằng mỗi môđun như vậy không có xoắn là một tổng trực tiếp của các iđêan, và $I \oplus J \cong R \oplus IJ$, tức là @thm:proj-steinitz. Vậy các lớp iđêan đo xem các môđun này còn cách môđun tự do bao xa.

Giải thức tự do còn có từ sớm hơn nữa. Bài báo năm 1890 của Hilbert về lý thuyết các dạng đại số [@hilbert1890] đã chứng minh định lý cơ sở và định lý syzygy. Định lý thứ hai nói rằng các quan hệ giữa các phần tử sinh của một môđun trên một vành đa thức lại có những quan hệ riêng của chúng, và chuỗi này dừng sau nhiều nhất $n$ bước với $n$ biến.

Cartan và Eilenberg đặt tên cho môđun xạ ảnh trong cuốn *Homological Algebra* [@cartaneilenberg1956], lấy tính chất nâng làm định nghĩa, và xây dựng các hàm tử dẫn xuất trên các giải thức xạ ảnh. Năm 1958, Kaplansky chứng minh rằng môđun xạ ảnh trên một vành địa phương là tự do, kể cả khi không có điều kiện hữu hạn sinh [@kaplansky1958]; @exr:proj-kaplansky là trường hợp hữu hạn sinh.

Năm 1955, Serre hỏi liệu mọi môđun xạ ảnh hữu hạn sinh trên $k[x_1, \dots, x_n]$ có tự do hay không [@serre1955]. Năm 1976, Quillen và Suslin trả lời là có, một cách độc lập và bằng những chứng minh khác nhau [@quillen1976; @suslin1976]. @thm:proj-quillen-suslin phát biểu định lý của họ.

## Đi tiếp từ đây

Chương 6 chứng minh rằng $\operatorname{Hom}(P, -)$ giữ các dãy khớp là khớp khi và chỉ khi $P$ xạ ảnh, và Chương 7 chứng minh rằng môđun xạ ảnh là phẳng: lấy tích tensor với chúng, như trong Chương 5, giữ nguyên các đơn ánh. Chương 12 chứng minh bổ đề Nakayama trên một vành bất kỳ, công cụ của @exr:proj-kaplansky. A7 chứng minh @thm:proj-steinitz cho mọi miền Dedekind, lớp vành chứa các iđêan của @sec:proj-ideal, và T2 dùng định lý này cho các vành số nguyên. A10 định nghĩa các hàm tử Ext và Tor bằng giải thức xạ ảnh, chứng minh @thm:proj-syzygy, và đo một môđun bằng độ dài ngắn nhất của một giải thức như vậy, tức là chiều xạ ảnh của nó.

Trong Mathlib [@mathlib2026], `Module.Projective R P` là lớp các môđun xạ ảnh. Định nghĩa của nó đòi hỏi một lát cắt của ánh xạ từ môđun tự do trên $P$, tức là dạng 2 của @thm:proj-equivalent cho một dãy cụ thể, và `Module.projective_lifting_property` cho tính chất nâng của @def:proj-projective. `Module.Projective.of_free` là instance làm cho môđun tự do là xạ ảnh, `Module.Projective.of_split` nói rằng một hạng tử trực tiếp của một môđun xạ ảnh là xạ ảnh, và `Module.Projective.iff_split` là dạng 3. Trên một miền iđêan chính, instance `Module.free_of_finite_type_torsion_free'` làm cho một môđun hữu hạn sinh không xoắn là tự do, và điều này bao hàm @thm:proj-pid-free.

## Sách khác

[@lam1999, Chapter 1, Section 2] trình bày môđun xạ ảnh với nhiều ví dụ, trong đó có các iđêan của miền Dedekind. [@andersonfuller1992, Chapter 5] đưa ra bổ đề cơ sở đối ngẫu của @exr:proj-dual-basis. [@cartaneilenberg1956, Chapters I and V] trình bày môđun xạ ảnh và giải thức trong khuôn khổ của đại số đồng điều.
