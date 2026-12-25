---
title: Ghi chú
source: content/F14-monoidal-categories/02-coherence/notes.md
source_hash: "2057e766"
translator: agent
reviewed_by: ""
---

## Lịch sử

Stasheff nghiên cứu các không gian có một tích thỏa mãn luật kết hợp sai khác một đường đi, rồi sai khác các đường đi giữa các đường đi. Năm 1963, ông mô tả các khối đa diện của mọi cách đặt dấu ngoặc [@stasheff1963]. Cùng năm đó, Mac Lane chứng minh định lý nhất quán bằng cách viết lại các từ [@maclane1963natural]. Danh sách tiên đề của ông dài hơn danh sách ngày nay, và Chương 1 kể Kelly đã rút ngắn nó như thế nào.

Epstein chứng minh một định lý nhất quán cho các hàm tử năm 1966 [@epstein1966b]. Chứng minh của @thm:mlch-strictification bằng các tự hàm tử môđun có trong bài báo của Joyal và Street về các phạm trù bện [@joyalstreet1993] và trong cuốn sách của Etingof, Gelaki, Nikshych và Ostrik [@etingof2015, Chapter 2]. Trong bốn bước, chúng tôi theo cuốn sách đó.

## Đi tiếp từ đây

Từ đây trở đi, tập sách này viết các tích tensor không có dấu ngoặc, theo quy ước của @sec:mlch-coherence. Chương 3 vẽ các cấu xạ thành biểu đồ dây. Một biểu đồ như thế không cho thấy dấu ngoặc cũng như vật đơn vị, và điều này an toàn nhờ @thm:mlch-coherence. Chương 5 thêm các ánh xạ đổi chỗ vào các cấu xạ hình thức, và ở đó dãy chữ không còn quyết định hai cấu xạ có bằng nhau hay không.

@prop:mlch-skeletal là khởi đầu của một phép phân loại: một đối chu trình $\omega$ là phần còn lại của phép kết hợp khi mọi vật đẳng cấu được làm cho bằng nhau.

## Mathlib

Phạm trù monoidal tự do là `FreeMonoidalCategory C` trong Mathlib [@mathlib2026], với một kiểu `C` gồm các chữ. Hàm tử $\operatorname{ev}_X$ của @prop:mlch-free là `FreeMonoidalCategory.project`. Định lý rằng có nhiều nhất một cấu xạ hình thức là thể hiện `FreeMonoidalCategory.subsingleton_hom`. Nó được suy ra từ `FreeMonoidalCategory.fullNormalizeIso`, đẳng cấu giữa một từ và dạng chuẩn của nó. Dạng chuẩn ở đó có các dấu ngoặc ở bên trái và bắt đầu bằng vật đơn vị, như trong @eq:mlch-normalize. Tệp đó nói rằng chứng minh theo một bài báo của Beylin và Dybjer năm 1996, hai người đã viết nó trong một trợ lý chứng minh.

Các chiến thuật là `monoidal`, `monoidal_nf` và `monoidal_coherence`. Cấu trúc monoidal trên các hàm tử $\mathcal{C} \to \mathcal{C}$ là `endofunctorMonoidalCategory`. Chúng tôi không tìm thấy phạm trù $\mathcal{E}(\mathcal{C})$, một định lý ngặt hóa hay ví dụ của Isbell trong Mathlib.

## Sách khác

[@maclane1998, Chapter VII] có chứng minh bằng cách viết lại và ví dụ của Isbell. [@etingof2015, Chapter 2] suy ra định lý nhất quán từ phép ngặt hóa bằng hình vẽ một lăng trụ. Cũng chương đó có một phạm trù ngặt, dựng bằng một nhóm lớn hơn, cho các không gian có số chiều $1$ với một bậc và một đối chu trình.
