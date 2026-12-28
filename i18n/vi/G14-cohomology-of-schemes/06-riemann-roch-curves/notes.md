---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/notes.md
source_hash: "f6c2c400"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1857, Riemann chứng minh bất đẳng thức $h^0(D) \geq \deg D + 1 - g$ cho các hàm trên một mặt [@riemann1857]. Năm 1865, học trò của ông là Roch tìm ra số hạng còn thiếu, đó là số các hàm dưới dấu tích phân độc lập triệt tiêu tại các cực điểm [@roch1865]. Năm 1874, Brill và Noether đặt tên cho định lý theo tên của cả hai người [@brillnoether1874]. Gray kể lại câu chuyện này, và theo lời kể của ông, Kraus là người đầu tiên, vào năm 1880, xem ánh xạ chính tắc như một ánh xạ vào một không gian xạ ảnh [@gray1998].

Hai phần của @thm:rrcv-petri mang tên của Noether [@noether1880] và của Petri [@petri1923], người học trò cuối cùng của Max Noether [@berkeschschreyer2015].

Năm 1952, Rosenlicht đưa ra bó trong @eq:rrcv-rosenlicht cho các đường cong kỳ dị [@rosenlicht1952]. Bài báo của ông cũng có định lý Clifford cho các đường cong như thế [@kleimanmartins2009]. Ông tìm ra khi nào bó này là tự do tại một điểm $P$. Điều kiện là $\dim_k\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P} = \dim_k\mathcal{O}_{C, P}/\mathfrak{c}$, trong đó $\mathfrak{c}$ là iđêan lớn nhất của $\widetilde{\mathcal{O}}_P$ chứa trong $\mathcal{O}_{C, P}$ [@huneke1999, tr. 3-4].

Năm 1957, Atiyah nghiên cứu các phân thớ vectơ trên một đường cong có giống $1$ [@atiyah1957]. Phân thớ $\mathcal{F}_2$ là phân thớ thứ hai của một dãy, trong đó ứng với mỗi hạng có đúng một phân thớ không phân tích được, có bậc $0$ và có lát cắt khác không [@biswasschaffhauser2016, Mục 3.1]. @exr:rrcv-atiyah cho ta mọi phân thớ có hạng $2$ và bậc $0$.

## Đi tiếp từ đây

Chương 7 định nghĩa các số giao trên một mặt bằng các đặc trưng Euler, và các quy tắc về bậc trong Mục 6.2 giúp ta tính được các số đó. G23 dựng các không gian mà các điểm là các phân thớ đường hoặc các phân thớ vectơ nửa ổn định trên một đường cong.

Mathlib [@mathlib2026] có nhóm Picard của một vành, với tên `CommRing.Pic`. Đồng cấu `WeierstrassCurve.Affine.Point.toClass` đi từ các điểm của một đường cong Weierstrass đến nhóm lớp của vành tọa độ của nó. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy ở đó giống của một đường cong, các bó đối ngẫu hóa hay một định lý Riemann-Roch.

## Sách khác

Hartshorne [@hartshorne1977] trình bày các đường cong trơn trên một trường đóng đại số trong chương thứ tư của cuốn sách của ông. Dự án Stacks [@stacksproject2026] có một chương về các đường cong đại số.
