---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/notes.md
source_hash: "8c923ad9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Georg Christian von Staudt đã viết cuốn *Geometrie der Lage* năm 1847 [@staudt1847]. Trong đoạn 103, ông gọi hai hình một chiều là xạ ảnh khi mỗi hình điều hòa của hình này tương ứng với một hình điều hòa của hình kia. Trong đoạn 106, ông chỉ ra rằng hai hình xạ ảnh có ba phần tử tương ứng chung thì có mọi phần tử chung. Lập luận của ông dùng thứ tự của đường thẳng thực. @thm:fprj-von-staudt thay thứ tự bởi đại số của trường, và khi đó các tự đẳng cấu của trường xuất hiện.

Garrett Birkhoff và John von Neumann đã viết *The logic of quantum mechanics* năm 1936 [@birkhoffvonneumann1936]. Trong Mục 14 và Phụ lục của bài báo, hai ông xét $\mathbf{P}^{n-1}(F)$ với $n \ge 4$ trên một vành chia $F$, và một phép toán $a \mapsto a'$ trên các không gian con của nó với $a'' = a$, với $a \cap a' = 0$ và $a \cup a' = 1$, đảo ngược quan hệ bao hàm. Hai ông chỉ ra rằng một phép toán như vậy đến từ một phản tự đẳng cấu đối hợp $w$ của $F$ và một dạng Hermite chéo xác định $\sum_i w(x_i)\gamma_iy_i$ với $w(\gamma_i) = \gamma_i$. Vậy hai ông xét các phép đối cực không có điểm tuyệt đối. Một chú thích nêu một bài báo của R. Brauer cho trường hợp ngược lại, trong đó các điểm nằm trên các đối cực của chúng. @thm:fprj-birkhoff-von-neumann gộp hai trường hợp lại với nhau.

## Đi tiếp từ đây

Bây giờ nhóm $\mathrm{P}\Gamma\mathrm{L}_{n+1}(D)$ là nhóm đầy đủ các phép đối xứng của $\mathbf{P}^n(D)$ với $n \ge 2$. Các Chương 5 và 6 chuyển sang các mặt phẳng không nhất thiết đến từ một vành chia, và với các mặt phẳng này thì không có định lý loại này. Các điểm tuyệt đối của một phép đối cực, và các không gian con $U$ với $U \subseteq U^{\perp}$, là điểm khởi đầu của các không gian cực trong Chương 7. Định lý của @sec:fprj-polarities là bước đi từ một phép đối cực tới một dạng ở đó. Trong Chương 11, các nhóm của chương này tác động lên các building.

Mathlib có ánh xạ trên các điểm của một ánh xạ nửa tuyến tính đơn ánh dưới dạng `Projectivization.map`, và có bổ đề `Projectivization.map_injective` [@mathlib2026]. Linh hóa tử `Submodule.dualAnnihilator` của Mathlib cần một vành giao hoán. Mathlib không có định lý cơ bản của hình học xạ ảnh và không có định lý của von Staudt về hàng điểm điều hòa.

## Các sách khác

Các bài giảng của Cameron [@cameronpps] phát biểu định lý cơ bản cho các không gian vectơ trái trong Định lý 1.5 của chúng, và đưa ra lập luận cho các phép cộng tuyến của một mặt phẳng. Hệ quả 1.7 của các bài giảng này mô tả hạt nhân của $\Gamma\mathrm{L} \to \mathrm{P}\Gamma\mathrm{L}$ bằng các vô hướng. Mệnh đề 4.21 của các bài giảng này đưa ra dạng điều hòa của định lý von Staudt cho đặc số khác $2$. Mục 6.1 của các bài giảng này thu được các phép đối xạ từ các dạng nửa song tuyến bằng định lý cơ bản, và phát biểu định lý về các dạng phản xạ trên một trường giao hoán. Các bài giảng này chứng minh $\sigma^2 = 1$ và trường hợp song tuyến tính, và để phần còn lại làm bài tập. Chương 9 của Tập G2 phát biểu định lý cho mặt phẳng thực.
