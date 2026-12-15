---
title: Ghi chú
source: content/F4-formal-mathematics/02-terms-and-types/notes.md
source_hash: "5382a795"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kiểu ra đời như một liều thuốc chữa một nghịch lý. Năm 1901 Russell phát hiện rằng tập hợp mọi tập không là phần tử của chính nó dẫn tới một mâu thuẫn. Năm 1908 ông đề xuất một thứ bậc các kiểu, trong đó một tập hợp chỉ có thể chứa các đối tượng có kiểu thấp hơn [@russell1908]. Năm 1940 Church đưa ra lý thuyết kiểu đơn giản dưới dạng một phép tính lambda có kiểu [@church1940]. Trong đó mỗi hạng thức có một kiểu, các hàm có kiểu hàm, và một mệnh đề là một hạng thức của một kiểu các giá trị chân lý. Các kiểu `α → β` của @sec:typ-functions bắt nguồn từ Church.

Cách đọc mệnh đề là kiểu đến từng bước. Năm 1934 Curry nhận thấy rằng kiểu của các tổ hợp tử cơ bản trong logic tổ hợp của ông chính là các tiên đề của logic phép kéo theo [@curry1934]. Howard mở rộng sự tương ứng này tới suy diễn tự nhiên của toàn bộ logic trực giác trong một bản thảo năm 1969, với các kiểu phụ thuộc cho các lượng từ; bản thảo được in năm 1980 [@howard1980]. Cũng trong những năm đó, de Bruijn dựng Automath trên cùng ý tưởng, một cách độc lập: trong Automath một chứng minh là một hạng thức của kiểu là mệnh đề của nó, và kiểm tra một chứng minh là kiểm tra một kiểu [@debruijn1970].

Martin-Löf đưa ra một lý thuyết kiểu phụ thuộc làm nền tảng cho toán học kiến thiết. Phiên bản đầu tiên năm 1971 của ông có một kiểu của mọi kiểu, và Girard chỉ ra trong luận án năm 1972 của mình rằng nó mâu thuẫn [@girard1972]. Martin-Löf thay nó bằng một lý thuyết vị từ tính với một dãy các vũ trụ [@martinlof1975], và các bài giảng năm 1984 [@martinlof1984] là tài liệu chuẩn mực. Luận án của Girard cũng đưa ra System F, phép tính của các hàm đa hình. Năm 1988 Coquand và Huet kết hợp kiểu phụ thuộc với kiểu phi vị từ tính của các mệnh đề trong System F thành phép tính các cấu trúc [@coquand1988], và năm 1990 Coquand và Paulin thêm các kiểu quy nạp vào đó [@coquand1990]. Kết quả, phép tính các cấu trúc quy nạp, là logic của Rocq (trước đây là Coq). Với một số thay đổi, nó cũng là logic của Lean, vốn thêm tính không phân biệt chứng minh theo định nghĩa, kiểu thương, và các vũ trụ `Sort u` với `Prop` ở dưới cùng [@demoura2021]. Dạng ngắn của nghịch lý Girard trong @prop:typ-no-type-in-type là của Hurkens [@hurkens1995].

## Đi tiếp từ đây

Chương 3 cho thấy một tactic thêm gì vào hạng thức của một chứng minh, và nhân kiểm tra kiểm tra những gì khi nó chấp nhận hạng thức đó. Chương 4 dựng các cấu trúc và các lớp từ các kiểu quy nạp của @sec:typ-inductive. Chương 8 quay lại với tập hợp như các vị từ trên kiểu, từ @sec:typ-terms. Ngoài cuốn sách này, F2 Logic đưa ra các quy tắc của suy diễn tự nhiên, chính là các quy tắc đưa vào và khử của @fig:typ-connectives-table. F7 Lý thuyết kiểu đưa ra các quy tắc hình thức của phép tính các cấu trúc quy nạp, chứng minh của nghịch lý Girard, và các định lý về nhân kiểm tra mà chương này dùng mà không chứng minh.

## Sách khác

*Theorem Proving in Lean 4* [@avigad2024tpil] trình bày nội dung của chương này trong các chương về lý thuyết kiểu phụ thuộc, mệnh đề và chứng minh, kiểu quy nạp, và quy nạp và đệ quy, chi tiết hơn về cú pháp. Natural Number Game [@buzzard2023] dựng các số tự nhiên từ `zero` và `succ` như trong @sec:typ-inductive, và chứng minh từng quy tắc của số học một. Về lý thuyết, các bài giảng của Martin-Löf [@martinlof1984] ngắn và rõ ràng, còn bài báo của Howard [@howard1980] đáng đọc vì cách chính tác giả trình bày ý tưởng mệnh đề là kiểu.
