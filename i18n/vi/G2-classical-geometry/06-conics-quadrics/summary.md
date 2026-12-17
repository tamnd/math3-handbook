---
title: Tóm tắt
source: content/G2-classical-geometry/06-conics-quadrics/summary.md
source_hash: "6356315a"
translator: agent
reviewed_by: ""
---

- Một cônic với tiêu điểm $F$, đường chuẩn $d$ và tâm sai $e$ là tập các điểm thỏa $|PF| = e \operatorname{dist}(P, d)$. Nó là một elip, một parabol hay một hypebol tùy theo $e < 1$, $e = 1$ hay $e > 1$ (@def:cnq-conic-focus, @def:cnq-eccentricity), và elip và hypebol có hai tiêu điểm (@thm:cnq-two-foci).
- Các mặt cầu Dandelin chứng minh rằng một mặt phẳng cắt một mặt nón tròn xoay theo một cônic (@thm:cnq-dandelin). Tiếp tuyến của một elip tạo các góc bằng nhau với các đường thẳng nối tới các tiêu điểm (@prop:cnq-reflective).
- Một cônic $q = x^{\mathsf T} A x + 2 b^{\mathsf T} x + c$ có ma trận $3 \times 3$ là $\hat A$ (@def:cnq-conic-matrix). Một ánh xạ afin biến đổi $\hat A$ bằng phép tương đẳng (@eq:cnq-change), và $q$ là tích của hai đường thẳng khi và chỉ khi $\det \hat A = 0$ (@prop:cnq-degenerate-det).
- Một phép đẳng cự đưa mỗi cônic về một trong chín dạng chuẩn Euclid (@thm:cnq-euclidean-normal-form), được xác định bởi $\operatorname{tr} A$, $\det A$ và $\det \hat A$ (@prop:cnq-invariants).
- Sai khác các ánh xạ afin, một cônic thuộc một trong chín loại, cho bởi ký số của $A$ và $\hat A$ (@thm:cnq-affine-classification). Mỗi elip là ảnh của một đường tròn (@cor:cnq-ellipse-image-circle).
- Một mặt bậc hai trong không gian thuộc một trong mười bảy loại afin (@thm:cnq-quadric-classification). Mặt hyperboloid một tầng và mặt paraboloid hyperbolic mang hai họ đường sinh thẳng (@thm:cnq-rulings).
- Một điểm $P$ của một cônic không suy biến có tiếp tuyến $\hat P^{\mathsf T} \hat A \hat x = 0$ (@prop:cnq-tangent). Năm điểm, không có bốn điểm nào trên một đường thẳng, nằm trên đúng một cônic (@thm:cnq-five-points), và các cônic qua bốn điểm, không có ba điểm nào trên một đường thẳng, tạo thành một chùm cônic có ba cặp đường thẳng (@prop:cnq-pencil).
- @alg:cnq-classify tìm loại của một cônic bằng phép khử đối xứng chính xác, và @alg:cnq-five-points tìm cônic qua năm điểm như không gian null của một ma trận $5 \times 6$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e$ | tâm sai của một cônic | @sec:cnq-conics |
| $\hat x$ | điểm $x$ được thêm tọa độ $1$ | @sec:cnq-matrices |
| $\hat A$ | ma trận của một cônic hay một mặt bậc hai | @sec:cnq-matrices |
| $Z(q)$ | tập các điểm của một cônic hay một mặt bậc hai $q$ | @sec:cnq-matrices |
| $(n_+, n_-)$ | ký số của một ma trận đối xứng | @sec:cnq-affine |
| $s q_1 + t q_2$ | một phần tử của chùm sinh bởi $q_1$ và $q_2$ | @sec:cnq-five-points |
