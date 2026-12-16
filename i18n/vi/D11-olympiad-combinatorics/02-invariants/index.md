---
title: "Bất biến"
source: content/D11-olympiad-combinatorics/02-invariants/index.md
source_hash: "78bffc2f"
translator: agent
reviewed_by: ""
---

Trong trò chơi mười lăm ô, mười lăm quân được đánh số và một ô trống lấp đầy một hộp bốn nhân bốn, và một nước đi trượt một quân vào ô trống. Năm 1880, trò chơi này tràn qua nước Mỹ rồi sang châu Âu. Nhiều hộp được bán với hai quân 14 và 15 đổi chỗ cho nhau, như bên phải của @fig:ivt-opening, và nhiệm vụ là xếp chúng lại cho đúng thứ tự. Hàng nghìn người đã thử trong nhiều giờ. Không ai thành công, và Mục 5 chỉ ra rằng không ai có thể.

::: figure fig:ivt-opening {fig=d11-ivt-opening}
Trò chơi mười lăm ô. Bên trái: vị trí đã giải xong. Bên phải: cùng vị trí đó với hai quân 14 và 15 đổi chỗ. Không có dãy nước đi nào biến bàn bên phải thành bàn bên trái.
:::

Để chỉ ra rằng một vị trí có thể đạt tới, ta chỉ ra các nước đi. Để chỉ ra rằng nó không thể đạt tới, ta cần một thứ khác, vì ta không thể thử mọi dãy nước đi. Công cụ thường dùng là một bất biến: một đại lượng mà không nước đi nào làm thay đổi. Nếu đại lượng này có một giá trị ở lúc đầu và một giá trị khác ở đích, thì không thể đạt tới đích.

Mục 1 xây dựng ngôn ngữ: các trạng thái của một quá trình, các nước đi giữa chúng và đồ thị mà chúng tạo thành. Các Mục 2 tới 4 tìm ba loại bất biến: một tính chẵn lẻ, một số dư hay một tổng có trọng số, và một biểu thức đại số như một tích. Mục 5 tìm tính chẵn lẻ của một hoán vị và giải quyết trò chơi mười lăm ô. Mục 6 đặt câu hỏi ngược lại: khi một bất biến có cùng giá trị tại hai trạng thái, ta có đi được từ trạng thái này tới trạng thái kia không?

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả một quá trình bằng các trạng thái và các nước đi của nó, và vẽ đồ thị trạng thái của nó;
- chứng minh rằng một trạng thái không thể đạt tới bằng cách tìm một bất biến tách nó khỏi trạng thái đầu;
- tìm một bất biến trong số các tính chẵn lẻ, số dư, tổng có trọng số, tổng bình phương và tích;
- đếm các nghịch thế của một hoán vị và dùng tính chẵn lẻ của số đó;
- quyết định những vị trí nào của trò chơi mười lăm ô và trò chơi tám ô có thể giải được;
- chứng minh rằng một bất biến là đầy đủ, bằng cách đưa ra các nước đi giữa hai trạng thái bất kỳ có cùng giá trị.

## Kiến thức cần có

Bạn cần [[equivalence-relation|quan hệ tương đương]] cùng các [[equivalence-class|lớp tương đương]] của chúng từ F1 Chương 6, [[proof-by-induction|chứng minh bằng quy nạp]] từ F1 Chương 7, và [[congruence|đồng dư]] cùng [[residue-class|lớp đồng dư]] từ F1 Chương 9. Từ D1 bạn cần [[permutation|hoán vị]] (Chương 2) và [[cycle-decomposition|phân tích chu trình]] của một hoán vị (Chương 8). Bạn cũng cần ngôn ngữ đồ thị từ D1: [[vertex-degree|bậc]] của một đỉnh và bổ đề bắt tay, @thm:handshake (Chương 9), [[walk|hành trình]], [[connected-component|thành phần liên thông]] và [[breadth-first-search|tìm kiếm theo chiều rộng]] (Chương 10). Mục 1 nối các bất biến với các [[loop-invariant|bất biến vòng lặp]] của D1 Chương 16.
