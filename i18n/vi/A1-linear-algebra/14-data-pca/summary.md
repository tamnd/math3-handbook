---
title: Tóm tắt
source: content/A1-linear-algebra/14-data-pca/summary.md
source_hash: "d66879c7"
translator: agent
reviewed_by: ""
---

- Một tập dữ liệu với $N$ mẫu và $d$ đặc trưng là một ma trận $X$ cỡ $N \times d$. Phép quy tâm trừ trung bình $\mathbf{m}$ khỏi mỗi hàng và cho $X_c = X - \mathbf{1}\mathbf{m}^{\mathsf T}$, có các cột với tổng bằng 0 (@def:centred-data).
- Ma trận hiệp phương sai mẫu $S = X_c^{\mathsf T}X_c/(N - 1)$ chứa các phương sai trên đường chéo và các hiệp phương sai ở ngoài đường chéo. Nó đối xứng và nửa xác định dương, và vết của nó là phương sai toàn phần (@thm:covariance-psd).
- Phương sai của dữ liệu theo một vectơ đơn vị $\mathbf{w}$ là $\mathbf{w}^{\mathsf T}S\mathbf{w}$. Giá trị lớn nhất của nó là trị riêng lớn nhất của $S$, đạt tại hướng chính thứ nhất; mỗi hướng tiếp theo cho phương sai lớn nhất trong số các hướng vuông góc với các hướng trước đó (@thm:pca-variance).
- Các điểm thành phần chính $Z = X_cW$ là tọa độ của các điểm đã quy tâm theo các hướng chính. Các điểm thành phần chính theo các hướng khác nhau thì không tương quan, và phương sai của chúng là các trị riêng của $S$.
- Nếu $X_c = U\Sigma W^{\mathsf T}$ thì các hướng chính là các cột của $W$, các phương sai là $\sigma_k^2/(N - 1)$, và các điểm thành phần chính là $U\Sigma$ (@thm:pca-svd). Các chương trình tốt tính PCA từ SVD này và không bao giờ lập ma trận $S$.
- Bao tuyến tính của $k$ hướng chính đầu tiên là không gian con $k$ chiều gần dữ liệu đã quy tâm nhất theo tổng bình phương khoảng cách, với tổng bằng $(N - 1)(\lambda_{k+1} + \dots + \lambda_d)$ (@thm:best-subspace). Không gian con afin tốt nhất đi qua trung bình.
- Đường thẳng tốt nhất của PCA đo khoảng cách vuông góc, còn đường hồi quy đo độ lệch thẳng đứng. Hệ số góc của PCA nằm giữa hệ số góc của hai đường hồi quy.
- PCA phụ thuộc vào đơn vị đo, không cho câu trả lời khi các phương sai bằng nhau, chỉ tìm được cấu trúc phẳng, và một điểm ở xa có thể làm quay các hướng của nó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X_c$ | ma trận dữ liệu đã quy tâm, tức dữ liệu sau khi trừ trung bình khỏi mỗi hàng | @sec:data-matrix |
| $S$ | ma trận hiệp phương sai mẫu của một ma trận dữ liệu | @sec:covariance |
