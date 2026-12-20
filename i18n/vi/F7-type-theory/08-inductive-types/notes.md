---
title: Ghi chú
source: content/F7-type-theory/08-inductive-types/notes.md
source_hash: "b1852052"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gödel định nghĩa Hệ T năm 1958, trong bài báo đưa ra phép diễn giải Dialectica của ông cho số học [@godel1958]. Tait chứng minh rằng các hạng thức của nó chuẩn hóa, bằng phương pháp của Chương 2 [@tait1967]. Martin-Löf phát biểu các quy tắc của mỗi kiểu trong lý thuyết của ông thành hình thành, đưa vào, khử và đẳng thức, và thêm các kiểu W của các cây bị chặn dưới tốt [@martinlof1984].

Coquand và Paulin thêm các kiểu quy nạp vào phép tính các cấu trúc, và chỉ ra rằng một hàm tạo dương nhưng không dương ngặt dẫn tới mâu thuẫn ở đó [@coquand1990]. Paulin-Mohring trình bày các quy tắc của định nghĩa quy nạp trong Coq, với các tham số, hàm đệ quy nguyên thủy và các hạn chế về phép khử từ `Prop` [@paulinmohring1993]. Dybjer đưa ra một lược đồ cho các họ quy nạp có chỉ số, với các quy tắc khử và đẳng thức của nó [@dybjer1994]. Mendler thêm các kiểu quy nạp vào phép tính λ bậc hai, với các điều kiện dương trên các kiểu [@mendler1991]. Lean 4 kiểm tra các khai báo quy nạp trong nhân của nó theo các quy tắc của chương này, và biên dịch các định nghĩa đệ quy về các hàm đệ quy nguyên thủy [@demoura2021].

## Đi tiếp từ đây

Chương 9 đặt các khai báo của chương này vào các quy tắc của phép tính các cấu trúc quy nạp, quy các kiểu lồng nhau và tương hỗ về các kiểu thông thường, và đặt các hàm đệ quy nguyên thủy của Lean bên cạnh các điểm bất động có canh gác của Coq. Chương 10 giải thích những mệnh đề quy nạp nào có thể khử vào `Type`, quy tắc đứng sau `Acc`. Chương 11 đọc đẳng thức như một họ quy nạp và quay lại tính ngoại diên của hàm và các kiểu W, còn Chương 12 chứng minh `funext` từ các thương của nhân.

## Sách khác

[@martinlof1984] cho các quy tắc của các kiểu W và của các kiểu khác trong lý thuyết. [@girard1989] trình bày Hệ T, tính chuẩn hóa của nó và các hàm nó định nghĩa được, bên cạnh Hệ F.
