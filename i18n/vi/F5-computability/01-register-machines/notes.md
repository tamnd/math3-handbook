---
title: Ghi chú
source: content/F5-computability/01-register-machines/notes.md
source_hash: "b9952162"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert và Ackermann đặt ra bài toán quyết định trong cuốn sách về logic năm 1928 của họ [@hilbert1928], và gọi nó là bài toán chính của logic toán. Một câu trả lời “có” chỉ cần một thuật toán. Câu trả lời “không” cần một định nghĩa của mọi thuật toán. Năm 1936, Church, với phép tính λ và các hàm đệ quy, và Turing, với các máy của ông, đưa ra hai định nghĩa như vậy và chứng minh rằng không thuật toán nào quyết định được tính hằng đúng logic [@church1936; @turing1937]. Các Chương 2 đến 5 quay lại với các mô hình của họ.

Máy thanh ghi xuất hiện muộn hơn, như một mô hình gần hơn với các máy tính của thập niên 1950, những máy có vài thanh ghi và các bước nhảy có điều kiện. Melzak, Minsky và Lambek mô tả các máy như vậy một cách độc lập vào khoảng năm 1961. Minsky dùng chúng trong công trình về các hệ tag của Post, và chứng minh rằng một máy có hai bộ đếm có thể mô phỏng mọi máy Turing [@minsky1961]. Cuốn sách của ông [@minsky1967] làm cho “máy chương trình” với các lệnh cộng và trừ một được biết đến rộng rãi. “Bàn tính vô hạn” của Lambek có các vị trí với các bộ đếm và một sơ đồ cho mỗi chương trình [@lambek1961]. Shepherdson và Sturgis viết bản trình bày có hệ thống [@shepherdson1963]: họ định nghĩa máy thanh ghi không giới hạn, rút gọn các lệnh của nó về một tập nhỏ, và chứng minh rằng nó tính đúng các hàm đệ quy bộ phận.

Giáo trình của Cutland [@cutland1980] xây dựng một khóa học đầu tiên về tính toán được trên máy thanh ghi không giới hạn, và ký hiệu của chương này cho các hàm bộ phận, $f(x) \downarrow$, $f(x) \uparrow$ và $\simeq$, theo ký hiệu của ông. Thuật toán Euclid là thuật toán cổ nhất còn được dùng, và Knuth bắt đầu phần trình bày về thuật toán của ông với nó [@knuth1968, Section 1.1].

## Đi tiếp từ đây

Chương 2 định nghĩa máy Turing và biên dịch các chương trình thanh ghi thành các máy đó. Chương 3 định nghĩa các hàm đệ quy nguyên thủy, và Chương 4 thêm phép tìm kiếm của @exr:rgm-search và chứng minh rằng các hàm đệ quy bộ phận đúng là các hàm tính được của @def:rgm-computable. Chương 5 tính toán bằng phép tính λ. Phép đánh số của @sec:rgm-counting trở thành chương trình vạn năng của Chương 6, chương trình tính $\varphi_e(x)$ từ $e$ và $x$, và hàm đường chéo $d$ trở thành bài toán dừng. Các tập quyết định được của @def:rgm-decidable gặp các tập mà trên đó một chương trình dừng ở Chương 8. Chương 14 đếm các bước mà chương này bỏ qua.

## Sách khác

[@cutland1980, Chapters 1 and 2] trình bày máy thanh ghi không giới hạn và các hàm tính được của nó ở mức độ của chương này, với phép nối các chương trình và các chương trình con. [@minsky1967, Chapters 11 and 14] trình bày các máy chương trình có thanh ghi và sự tương đương của chúng với máy Turing. [@shepherdson1963] là nguồn gốc và vẫn dễ đọc.

Mathlib không có máy thanh ghi. Nó định nghĩa tính tính được qua `Nat.Partrec`, các hàm đệ quy bộ phận trên $\mathbb{N}$, với kiểu `Nat.Partrec.Code` của các chương trình của chúng và phép tính giá trị `Nat.Partrec.Code.eval` [@mathlib2026]. `Computable f` và `Partrec f` nói rằng một hàm giữa các kiểu có mã là tính được, và `ComputablePred p` nói rằng một vị từ là quyết định được theo nghĩa của @def:rgm-decidable. Một hàm bộ phận $A \rightharpoonup B$ là `PFun A B`, với giá trị trong kiểu `Part B` của các giá trị có thể không xác định. Phép ghép cặp là `Nat.pair`, với ánh xạ ngược `Nat.unpair` và các bổ đề `Nat.unpair_pair` và `Nat.pair_unpair` của @exr:rgm-lean, và `Primrec.nat_pair` nói rằng nó là đệ quy nguyên thủy. Phép ghép cặp của Mathlib là phép ghép cặp của Szudzik, không phải phép ghép cặp $\pi$ của F1, điều này cho thấy mọi song ánh tính được đều dùng được.
