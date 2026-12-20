---
title: Ghi chú
source: content/F7-type-theory/09-inductive-constructions/notes.md
source_hash: "432f54ea"
translator: agent
reviewed_by: ""
---

## Lịch sử

Coquand và Huet định nghĩa phép tính các cấu trúc [@coquand1988], và Coquand cùng Paulin thêm các kiểu quy nạp vào nó, mỗi kiểu có các hàm tạo và hàm đệ quy nguyên thủy của nó [@coquand1990]. Paulin-Mohring trình bày các quy tắc của định nghĩa quy nạp trong Coq, cùng với các hạn chế trên phép khử từ `Prop` [@paulinmohring1993]. Werner chứng minh tính chuẩn hóa mạnh cho phép tính các cấu trúc có kiểu quy nạp và phép khử mạnh của các kiểu nhỏ, và tính hợp lưu có η trên các hạng thức có kiểu [@werner1994]. Giménez đưa ra điều kiện canh cho các điểm bất động trong phép tính các cấu trúc, và dịch các điểm bất động có canh sang hàm đệ quy nguyên thủy [@gimenez1995].

Lean 4 có một nhân với các hàm đệ quy nguyên thủy, không có tính tích lũy và có tính không phân biệt chứng minh theo định nghĩa [@demoura2021]. Carneiro trình bày các quy tắc của nhân Lean 3, dựng một mô hình chứng minh nó nhất quán, và chỉ ra rằng đẳng thức định nghĩa của nó không có tính bắc cầu và không quyết định được [@carneiro2019]. Abel và Coquand dựng một hạng thức có kiểu không có dạng chuẩn tắc trong một lý thuyết có một loại phi vị từ `Prop` gồm các mệnh đề và một đẳng thức không phân biệt chứng minh, qua đó bác bỏ một giả thuyết của Werner [@abel2020].

## Đi tiếp từ đây

Chương 10 dựng phân cấp các vũ trụ, `Prop` phi vị từ và quy tắc cho biết những mệnh đề nào khử vào mọi loại, và chạy nghịch lý của một kiểu của mọi kiểu. Chương 11 đọc đẳng thức như một họ quy nạp. Chương 12 đọc nhân của Lean 4, với các biểu thức, các phép kiểm tra đẳng thức định nghĩa và các kiểu thương của nó, và mở rộng nhân của chương này cho các khai báo mà Lean xuất ra.

## Sách khác

[@avigad2024tpil] trình bày các kiểu quy nạp của Lean 4, các kiểu tương hỗ và lồng, và các hàm đệ quy nguyên thủy mà nhân tạo ra. [@nederpelt2014] leo lên khối lập phương λ tới phép tính các cấu trúc và thêm các định nghĩa cùng các bước δ, như trong @sec:cic-rules.
