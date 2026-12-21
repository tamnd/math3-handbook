---
title: "Ma trận Laplace của đồ thị và phân cụm phổ"
source: content/C5-data-analysis/09-spectral-clustering/index.md
source_hash: "3c55c47e"
translator: agent
reviewed_by: ""
---

@fig:spc-opening vẽ 34 thành viên của một câu lạc bộ karate ở một trường đại học và 78 mối quan hệ giữa họ, như W. Zachary đã ghi lại trước khi câu lạc bộ tách làm hai [@zachary1977]. Hình dạng của mỗi thành viên cho biết câu lạc bộ mà thành viên đó gia nhập sau khi tách. Màu cho biết dấu của một vectơ riêng của ma trận Laplace của đồ thị.

::: figure fig:spc-opening {fig=c5-spc-opening width=0.95}
Câu lạc bộ karate của Zachary: 34 thành viên và 78 mối quan hệ. Một hình tròn đánh dấu thành viên gia nhập câu lạc bộ của huấn luyện viên, thành viên 1, và một hình vuông đánh dấu thành viên gia nhập câu lạc bộ của người quản lý, thành viên 34. Màu nhấn đánh dấu một phần tử âm của vectơ Fiedler của ma trận Laplace $L$, và màu xám một phần tử dương. Dấu xếp 32 trong 34 thành viên vào đúng phía mà họ đã gia nhập. Hai vòng tròn đánh dấu các thành viên 3 và 9, những người gia nhập câu lạc bộ của huấn luyện viên nhưng có phần tử dương.
:::

Vectơ riêng không hề thấy các câu lạc bộ. Nó thấy các mối quan hệ, và dấu của các phần tử của nó chia câu lạc bộ gần giống như các thành viên đã chia. Chương này biến nhận xét đó thành một phương pháp. Một đồ thị của các láng giềng gần thay cho các điểm, các vectơ riêng của một ma trận Laplace thay cho các tọa độ, và k-means của Chương 7 hoàn tất công việc.

Phương pháp này gọi là phân cụm phổ. Nó tìm ra hai vành của @fig:kmc-rings, điều mà k-means không làm được, và nó tìm ra phần lớn mười chữ số trong 1797 ảnh của Chương 1. Lý thuyết của nó có ba phần. Các lát cắt của một đồ thị được nới lỏng thành các bài toán trị riêng, lý thuyết nhiễu loạn chặn xem các vectơ riêng dịch chuyển bao xa, và bất đẳng thức Cheeger gắn trị riêng thứ hai với lát cắt tốt nhất.

Các chương trình nằm trong `examples/C5/spectral/`.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng đồ thị tương tự epsilon, đồ thị láng giềng gần nhất và đồ thị tương tự Gauss của một tập dữ liệu, và chọn tham số của chúng;
- định nghĩa ma trận Laplace $L$, ma trận Laplace chuẩn hóa $L_{\mathrm{sym}}$ và ma trận Laplace bước ngẫu nhiên $L_{\mathrm{rw}}$, chứng minh các tính chất cơ bản của chúng, và đọc số thành phần liên thông từ phổ của chúng;
- suy ra phân cụm phổ như một phép nới lỏng của lát cắt tỉ lệ và của lát cắt chuẩn hóa;
- chạy thuật toán của Ng, Jordan và Weiss, chứng minh rằng nó tìm đúng các thành phần liên thông của một đồ thị, và chặn sai số của nó bằng định lý Davis-Kahan;
- chứng minh cả hai nửa của bất đẳng thức Cheeger, và tìm một lát cắt có bảo đảm đó bằng một phép quét trên một vectơ riêng.

## Kiến thức cần có

Từ A1, bạn cần [[graph-laplacian|ma trận Laplace]] của một đồ thị, dạng toàn phương và không gian null của nó (@def:graph-laplacian, @prop:laplacian-form, @thm:laplacian-components), [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh) và các ma trận [[positive-semidefinite|nửa xác định dương]]. Từ D3, bạn cần [[algebraic-connectivity|độ liên thông đại số]] và [[fiedler-vector|vectơ Fiedler]] (@def:gmx-algebraic-connectivity, @thm:gmx-cheeger). Từ C3, bạn cần [[canonical-angles|các góc chính tắc]] và định lý Davis-Kahan (@def:ept-canonical-angles, @thm:ept-davis-kahan), cùng [[lanczos-iteration|quá trình Lanczos]] (@alg:arn-lanczos). Từ Chương 7 của tập này, bạn cần [[k-means-problem|bài toán k-means]], [[lloyds-algorithm|thuật toán Lloyd]] và cách khởi tạo [[k-means-plus-plus|k-means++]] (@alg:kmc-lloyd, @alg:kmc-plusplus), cùng [[adjusted-rand-index|chỉ số Rand hiệu chỉnh]] (@def:kmc-ari).
