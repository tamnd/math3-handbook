---
title: Ghi chú
source: content/F7-type-theory/10-universes/notes.md
source_hash: "583d2290"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hệ thứ bậc các kiểu của Russell [@russell1908] và lý thuyết đầu tiên của Martin-Löf, với `V : V` [@martinlof1971], là hai câu trả lời của @sec:univ-why. Trong luận án của mình, Girard chỉ ra rằng hệ U, và do đó câu trả lời thứ hai, là không nhất quán [@girard1972]. Martin-Löf sau đó thay kiểu của mọi kiểu bằng một hệ thứ bậc các vũ trụ.

Coquand nghiên cứu tính nhất quán của các mở rộng của logic bậc cao và của phép tính các cấu trúc, và tìm ra thêm các hệ mà nghịch lý áp dụng được [@coquand1986]. Hurkens rút gọn hạng thức của nghịch lý thành một hạng thức ngắn trong λU⁻, dựng trên một vũ trụ với các ánh xạ $\sigma$ và $\tau$, và nghiên cứu cách nó rút gọn [@hurkens1995]. Harper và Pollack chỉ ra cách một bộ kiểm tra có thể suy ra các cấp vũ trụ và giải các ràng buộc giữa chúng, điều làm cho tính đa hình vũ trụ trở nên dùng được trong thực tế [@harper1991]. Carneiro viết ra lý thuyết kiểu của Lean, với các cấp, `Prop` phi vị từ, tính không phân biệt chứng minh theo định nghĩa và phép khử đơn tử, và dựng một mô hình tập hợp cho nó với các bản số không đạt tới được [@carneiro2019].

## Đi tiếp từ đây

Chương 11 đọc `Eq` như một kiểu đồng nhất, và tính không phân biệt của @prop:univ-irrelevance cho ra tính duy nhất của các chứng minh đồng nhất. Chương 12 cho thấy chỗ nhân của Lean kiểm tra tính không phân biệt chứng minh và các cấp, và thêm `Classical.choice`, lối thoát duy nhất khỏi `Nonempty`. Chương 13 so sánh sức mạnh của Lean với sức mạnh của ZFC.

## Sách khác

[@avigad2024tpil] giới thiệu các vũ trụ của Lean, tính đa hình vũ trụ và `Prop` phi vị từ từ phía người dùng. [@carneiro2019] đưa ra đầy đủ các quy tắc của lý thuyết kiểu của Lean, cùng các điều kiện cho phép khử lớn.
