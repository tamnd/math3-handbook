---
title: "Ghi chú"
source: content/A10-homological-algebra/03-resolutions/notes.md
source_hash: "40d928db"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert lấy giải thức của các môđun phân bậc trên các vành đa thức bằng các môđun tự do vào năm 1890, và chứng minh rằng quá trình này kết thúc [@hilbert1890]. Hopf lấy một môđun trên một vành bất kỳ, lấy giải thức của nó bằng các môđun tự do, và chỉ ra rằng đồng điều mà ông định nghĩa từ giải thức không phụ thuộc vào lựa chọn [@hopf1945]. Ông dùng điều này cho đồng điều của một nhóm. Baer nghiên cứu các môđun nội xạ vào năm 1940. Ông nhúng mỗi môđun vào một môđun nội xạ, và chứng minh tiêu chuẩn mang tên ông [@baer1940]. Các môđun xạ ảnh đến sau, trong cuốn sách của Cartan và Eilenberg [@cartaneilenberg1956]. Cuốn sách đó cũng đưa ra hai loại chiều.

Buchsbaum thêm việc có đủ vật xạ ảnh và đủ vật nội xạ làm tiên đề cho một phạm trù [@buchsbaum1955]. Grothendieck chứng minh rằng các bó nhóm abel trên một không gian có đủ vật nội xạ [@grothendieck1957]. Eckmann và Schopf tìm ra bao nội xạ [@eckmannschopf1953]. Bổ đề của @prop:resl-schanuel mang tên Stephen Schanuel. Weibel đã viết một lịch sử của chủ đề này [@weibel1999].

## Đi tiếp từ đây

Chương 4 áp dụng các hàm tử cho các giải thức, và dựa trên @thm:resl-comparison và @thm:resl-horseshoe. Chương 5 đọc các mở rộng từ mũi tên $\theta_1$ của móng ngựa. Chương 12 dựa trên @thm:resl-injective-qis.

Mathlib [@mathlib2026] có các lớp `EnoughProjectives` và `EnoughInjectives`, các cấu trúc `ProjectiveResolution` và `InjectiveResolution`, và `InjectiveResolution.homotopyEquiv` cho @cor:resl-unique. `projectiveDimension` của nó cho vật không giá trị $-\infty$, còn ta cho vật đó giá trị $0$. Lớp `IsGrothendieckAbelian` là @def:resl-grothendieck-category.

## Sách khác

Chương 2 của [@weibel1994] trình bày các giải thức cùng với các hàm tử dẫn xuất. [@gelfandmanin2003, Chapter III] lấy giải thức của các phức trên đường đi đến phạm trù dẫn xuất. [@kashiwaraschapira2006] chứng minh @thm:resl-grothendieck.
