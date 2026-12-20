---
title: Ghi chú
source: content/G4-manifolds/12-lie-groups/notes.md
source_hash: "782470d9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hamilton tìm ra các quaternion ngày 16 tháng 10 năm 1843 và công bố chúng vào năm sau [@hamilton1844]. Rodrigues đã đưa ra phép hợp các phép quay bằng nửa góc từ năm 1840 [@rodrigues1840], chính là công thức của @exr:lgp-rodrigues1840, mà không dùng quaternion. Phép quay $v \mapsto q v \bar{q}$ được Cayley và Hamilton nhận ra ngay sau đó, và nó cho phủ kép của @thm:lgp-su2-so3.

Lie bắt đầu từ các đối xứng của phương trình vi phân. Tập đầu tiên trong ba tập sách ông viết cùng Engel [@lie1888] nghiên cứu các nhóm phép biến đổi thông qua các phần tử sinh vô cùng bé của chúng, tức là các trường của @eq:lgp-generator, và chứng minh rằng các phần tử sinh căng một không gian đóng với móc. Với Lie, một nhóm là một đối tượng địa phương, cho bởi các hàm gần phần tử đơn vị. Killing phân loại các đại số Lie đơn trên $\mathbb{C}$ trong một loạt bài báo [@killing1888], và Cartan hoàn thiện và sửa chữa sự phân loại này trong luận án năm 1894 của ông. Hawkins kể lại câu chuyện của những năm này [@hawkins2000].

Cách nhìn toàn cục đến muộn hơn. Bài tổng quan năm 1930 của Cartan [@cartan1930] xem các nhóm Lie là đa tạp, và chứng minh rằng mỗi nhóm con đóng của một nhóm Lie là một nhóm Lie, chính là định lý của @sec:lgp-closed-subgroups. Von Neumann đã chứng minh trường hợp các nhóm ma trận vào năm trước đó [@vonneumann1929], bằng lôgarit và lập luận của Bước 2. Cartan đưa các số Betti của các nhóm compact về các dạng bất biến của chúng [@cartan1929], và phỏng đoán định lý mà de Rham chứng minh năm 1931. Cuốn sách năm 1946 của Chevalley [@chevalley1946] lần đầu trình bày đầy đủ các nhóm Lie như các đa tạp trơn, với các định nghĩa của chương này.

## Đi tiếp từ đây

Đại số Lie chi phối nhóm gần phần tử đơn vị, nhưng không chi phối toàn cục: $SU(2)$ và $SO(3)$ có chung một đại số Lie và khác nhau bởi hạt nhân $\{\pm 1\}$. G5 xây dựng nhóm cơ bản, công cụ đo sự khác biệt này, và các không gian phủ, vốn biến phép nâng của @lem:lgp-lifting thành một công cụ tổng quát. G12 nghiên cứu cấu trúc của các nhóm Lie: phân loại các nhóm Lie compact và các đại số Lie nửa đơn, hệ nghiệm, và các biểu diễn. Hình học Riemann trong G8 cho mỗi nhóm Lie compact một mêtric bất biến, mà các đường trắc địa đi qua $e$ là các nhóm con một tham số, và chứng minh rằng $\exp$ là toàn ánh với các nhóm compact liên thông.

## Sách khác

Stillwell [@stillwell2008] giới thiệu ngắn gọn qua các nhóm ma trận và quaternion, ở mức của chương này, có kèm lịch sử. Hall [@hall2015] trình bày đầy đủ các nhóm Lie ma trận, với định lý nhóm con đóng, công thức tích Lie và lý thuyết của $\mathfrak{sl}(2, \mathbb{C})$. [@lee2013, Chapters 7, 8, 19, 20 and 21] trình bày các nhóm Lie như đa tạp, ánh xạ mũ, các nhóm con đóng và các không gian thuần nhất, với chứng minh đầy đủ cho các phác thảo của @thm:lgp-homogeneous và @prop:lgp-subalgebra. [@tu2011, Chapters 15 and 16] tính các đại số Lie của các nhóm ma trận. Trong Mathlib [@mathlib2026], một nhóm Lie là lớp `LieGroup`, và đường tròn cùng nhóm các phần tử khả nghịch của một đại số định chuẩn là các thể hiện của lớp này. Đẳng thức $\det e^A = e^{\operatorname{tr} A}$ của @prop:lgp-det-exp vẫn còn được đánh dấu là TODO ở đó.
