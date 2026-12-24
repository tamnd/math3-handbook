---
title: Tóm tắt
source: content/C5-data-analysis/03-pca/summary.md
source_hash: "ccf9790f"
translator: agent
reviewed_by: ""
---

- Các vectơ tải là các vectơ kỳ dị phải của dữ liệu đã quy tâm $X_c = U \Sigma V^{\mathsf T}$, các điểm là $X_c V_k = U_k \Sigma_k$, và $\lambda_j = \sigma_j^2 / (n - 1)$ (@def:eym-scores, @eq:eym-s-from-svd).
- Bản dựng lại từ $k$ thành phần là SVD cắt cụt, với sai số bình phương $(n - 1) \sum_{j > k} \lambda_j$ (@prop:eym-reconstruction-error).
- Một chương trình tính SVD của $X_c$ và không bao giờ lập $S$, vì việc đó sẽ bình phương tỉ số $\sigma_1 / \sigma_j$ (@alg:eym-pca). Khi số biến nhiều hơn số hàng, nó có thể dùng ma trận Gram $X_c X_c^{\mathsf T}$ (@prop:eym-gram-trick).
- Số thành phần đến từ tỉ lệ phương sai, biểu đồ scree (@def:eym-scree), quy tắc Kaiser hoặc phân tích song song (@alg:eym-parallel). Với các chữ số, tỉ lệ 80 phần trăm cho 13, quy tắc Kaiser cho 14 và phân tích song song cho 9, còn biểu đồ scree không có khuỷu rõ ràng.
- Một chuẩn bất biến unita là một hàm cỡ đối xứng của các giá trị kỳ dị (@def:eym-symmetric-gauge, @prop:eym-ui-gauge), và một hàm cỡ đơn điệu theo các giá trị tuyệt đối (@prop:eym-gauge-monotone).
- Định lý Eckart-Young-Mirsky: trong mọi chuẩn bất biến unita, SVD cắt cụt $A_k$ là một xấp xỉ hạng $k$ tốt nhất. Sai số của nó là chuẩn của phần đuôi các giá trị kỳ dị (@thm:eym-mirsky-approximation, @cor:eym-ky-fan, @cor:eym-nuclear). Trong chuẩn Frobenius nó là xấp xỉ duy nhất khi $\sigma_k > \sigma_{k+1}$ (@thm:eym-frobenius-unique).
- Không gian con chính mẫu nằm trong phạm vi $\lVert S - \Sigma \rVert_2 / \delta$ quanh không gian con chính thật, tính theo sin của góc chính tắc lớn nhất (@thm:eym-direction-stability).
- Một ma trận bình phương khoảng cách đến từ các điểm khi và chỉ khi phép quy tâm kép của nó nửa xác định dương (@def:eym-double-centring, @thm:eym-torgerson). Phép co giãn cổ điển giữ các vectơ riêng hàng đầu của $B$, là tối ưu trong chuẩn Frobenius, và cho các điểm thành phần chính khi các khoảng cách đến từ các điểm (@def:eym-classical-mds, @thm:eym-mds-optimal, @alg:eym-mds).
- Biểu đồ kép vẽ các điểm và các vectơ tải trong cùng một mặt phẳng. Các thành phần chính xác suất có SVD làm ước lượng hợp lý cực đại (@def:eym-ppca, @thm:eym-ppca). Một điểm ngoại lai có thể xoay các thành phần đi rất xa.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_k$ | ma trận $p$ nhân $k$ gồm $k$ vectơ tải đầu tiên | @sec:eym-svd |
| $A_k$ | SVD cắt cụt hạng $k$ của một ma trận $A$ | @sec:eym-svd |
| $\Phi(x)$ | một hàm cỡ đối xứng, một chuẩn trên $\mathbb{R}^\nu$ bất biến dưới các phép hoán vị và các phép đổi dấu | @sec:eym-milestone |
| $\lVert A \rVert_*$ | chuẩn hạt nhân của một ma trận, tổng các giá trị kỳ dị của nó | @sec:eym-milestone |
| $B$ | ma trận quy tâm kép $-JDJ/2$ của một ma trận $D$ gồm các bình phương khoảng cách | @sec:eym-mds |
