---
title: Ghi chú
source: content/A1-linear-algebra/06-linear-maps/notes.md
source_hash: "9f483705"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ma trận đi vào toán học như một cách viết gọn các ánh xạ tuyến tính. Năm 1858, Arthur Cayley viết một phép thế tuyến tính $x' = ax + by$, $y' = cx + dy$ chỉ bằng bảng hệ số của nó. Ông tìm ra tích của hai bảng bằng cách thực hiện phép thế này rồi đến phép thế kia, đó chính là @thm:composition-matrix cho các cơ sở chính tắc [@cayley1858]. Vậy ngay từ ngày đầu, tích ma trận đã được định nghĩa là phép hợp các ánh xạ, dù khi đó các ánh xạ được viết bằng công thức chứ chưa phải là hàm số trên một không gian.

Giuseppe Peano đưa ra hệ tiên đề đầu tiên của không gian vectơ thực vào năm 1888, dưới tên gọi hệ tuyến tính [@peano2000]. Trong cùng cuốn sách, ông định nghĩa các ánh xạ tuyến tính giữa các hệ như vậy và gọi chúng là các phép toán phân phối. Ông nhận xét rằng các ánh xạ từ một hệ vào một hệ khác lại lập thành một hệ tuyến tính, tức không gian $\mathcal{L}(V, W)$ của @sec:maps-and-examples. Thời đó ít nhà toán học đọc phần này trong sách của ông. Cách nhìn trừu tượng về ánh xạ tuyến tính đi vào giáo trình chuẩn muộn hơn nhiều, cùng với hệ tiên đề của không gian vectơ [@moore1995].

Tọa độ thuần nhất bắt nguồn từ hình học xạ ảnh thế kỷ mười chín, ở đó chúng biểu diễn các điểm ở vô cùng của mặt phẳng bằng các vectơ có thành phần cuối bằng 0, như trong @sec:graphics. Đồ họa máy tính tiếp nhận chúng vào những năm 1960, vì chúng biến mọi bước từ mô hình đến màn hình thành một tích ma trận. [@foley1990, Chapter 5] trình bày đầy đủ các phép biến đổi dưới dạng này.

## Đi tiếp từ đây

Chương 7 bổ sung định thức vào danh sách của @thm:invertible-matrix, và chỉ ra rằng các ma trận đồng dạng có cùng định thức. Vậy mỗi toán tử trên không gian hữu hạn chiều có một định thức, giống như nó có một vết. Chương 8 tìm một cơ sở mà theo đó ma trận của toán tử là ma trận đường chéo, như với ánh xạ của @fig:two-bases-one-map. Các vectơ của cơ sở đó là các vectơ riêng, và @eq:change-of-basis trở thành $A = PDP^{-1}$. Chương 9 dùng điều này để tính các lũy thừa $A^k$ cho đường đi và xích Markov. Chương 10 bổ sung độ dài và góc, và phép đổi cơ sở trở nên đơn giản nhất với các cơ sở trực chuẩn, khi đó $P^{-1} = P^{\mathsf T}$. Chương 12 chỉ ra rằng mỗi ma trận đối xứng đồng dạng với một ma trận đường chéo qua một ma trận trực giao $P$ như vậy.

Định lý hạng và số khuyết trở lại dưới nhiều dạng. Trong lý thuyết phương trình vi phân, nó đếm các nghiệm của một phương trình tuyến tính. Trong lý thuyết mã, nó liên hệ độ dài của một mã với số phép kiểm tra của mã đó. Trong tôpô, cùng phép đếm ấy, thực hiện dọc theo một dãy các ánh xạ tuyến tính, cho đặc trưng Euler của một mặt.

Ma trận phối cảnh của @sec:graphics chính là phép chiếu của mọi bộ kết xuất, với thêm hai số cho độ sâu gần nhất và xa nhất mà nó vẽ. Card đồ họa của máy tính và điện thoại được chế tạo để nhân các ma trận cỡ $4 \times 4$ với các vectơ bốn thành phần, hàng tỷ lần mỗi giây.

## Sách khác

[@axler2024, Chapter 3] trình bày rất cẩn thận ánh xạ tuyến tính giữa các không gian trừu tượng, chứng minh định lý hạng và số khuyết như ta đã làm, và định nghĩa ma trận của một ánh xạ theo hai cơ sở; ký hiệu ở đó là $\mathcal{M}(T)$. [@halmos1958, Chapter 2] là trình bày kinh điển về các phép biến đổi tuyến tính của không gian hữu hạn chiều, có cả đổi cơ sở và quan hệ đồng dạng. [@treil2026, Chapters 1 and 2] viết ma trận của một ánh xạ là $[T]_{\mathcal{C}\mathcal{B}}$, như sách này, và viết phép đổi tọa độ theo cùng dạng. [@strang2023, Chapter 8] đưa ra nhiều ví dụ về phép biến đổi tuyến tính và ma trận của chúng, với đạo hàm và tích phân. Về đồ họa, [@foley1990, Chapters 5 and 6] trình bày các phép biến đổi và các phép chiếu dùng để quan sát trong không gian ba chiều. [@hornjohnson2013, Section 0.4] tập hợp các sự kiện về hạng, cùng bất đẳng thức của @exr:sylvester-rank. Thư viện Lean của sách này xây dựng trên Mathlib [@mathlib2026], trong đó ánh xạ tuyến tính là kiểu `V →ₗ[K] W`.
