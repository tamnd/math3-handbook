---
title: Ghi chú
source: content/F5-computability/08-computably-enumerable/notes.md
source_hash: "b6e91b5e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Post biến các tập đếm được đệ quy thành một đối tượng nghiên cứu năm 1944 [@post1944]. Ông chứng minh định lý phần bù, hỏi liệu mọi tập c.e. không quyết định được có khó như $K$ không, và dựng các tập đơn trong khi tìm câu trả lời. Kleene chứng minh định lý đệ quy năm 1938, trong một bài báo về các ký hiệu cho số thứ tự [@kleene1938], và cuốn sách của ông biến nó thành một công cụ chuẩn [@kleene1952]. Rice [@rice1956] và Shapiro [@shapiro1956] đặc trưng các lớp c.e. của tập và của hàm năm 1956, sau định lý Rice năm 1953 [@rice1953]. Hofstadter đặt tên cho quine năm 1979 [@hofstadter1979], và Thompson mô tả trình biên dịch của ông trong bài giảng nhận giải Turing, xuất bản năm 1984 [@thompson1984]. Năm 1996 Soare đề nghị dùng các từ “tính được” và “đếm được một cách hiệu quả” thay cho “đệ quy” và “đếm được đệ quy” [@soare1996].

## Đi tiếp từ đây

Chương 9 chứng minh các định lý bất toàn của F2 từ bài toán dừng, với các tập không tách được bằng tập quyết định được và định lý Tennenbaum. Chương 10 phân loại các tập như $\mathrm{Tot}$ và $\mathrm{Fin}$ theo số lượng lượng từ xen kẽ trong định nghĩa của chúng. Chương 11 so sánh các tập c.e. bằng các phép quy dẫn có lời sấm, và trả lời câu hỏi của Post bằng phương pháp ưu tiên. Chương 13 chứng tỏ rằng các tập c.e. đúng là các tập được định nghĩa bằng phương trình đa thức.

## Sách khác

[@rogers1967] trình bày các tập c.e., các tập chỉ số và định lý đệ quy với các thuật toán phi hình thức, gần với chương này. [@cutland1980] chứng minh cùng các kết quả cho các chương trình thanh ghi. [@mathlib2026] có các vị từ c.e. dưới tên `REPred`, định lý phần bù dưới tên `ComputablePred.computable_iff_re_compl_re`, và định lý đệ quy dưới tên `Nat.Partrec.Code.fixed_point`.
