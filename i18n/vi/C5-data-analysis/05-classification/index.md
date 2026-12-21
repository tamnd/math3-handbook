---
title: "Phân loại"
source: content/C5-data-analysis/05-classification/index.md
source_hash: "ae210eff"
translator: agent
reviewed_by: ""
---

@fig:clf-opening cho thấy 569 khối u vú theo hai số đo của nhân tế bào. Mỗi khối u là ác tính hoặc lành tính, và hai loại chồng lên nhau. Một bộ phân loại là một quy tắc gọi tên lớp của một khối u mới từ các số đo của nó. Chương này dựng các quy tắc như vậy và hỏi chúng sai thường xuyên đến đâu.

::: figure fig:clf-opening {fig=c5-clf-opening width=0.95}
569 khối u của dữ liệu WDBC theo bán kính trung bình của các nhân (trục ngang) và số điểm lõm trung bình trên đường viền của chúng (trục dọc). Các chấm đặc là 212 khối u ác tính và các chấm rỗng là 357 khối u lành tính. Đường nét đứt là quy tắc của @sec:clf-opening: một khối u nằm trên 0.04846 được gọi là ác tính. Quy tắc này mắc 13 lỗi trên 169 khối u kiểm tra.
:::

Quy tắc tốt nhất có thể, bộ phân loại Bayes, cần đến luật phân phối của dữ liệu, thứ mà ta không biết. Mỗi phương pháp của chương ước lượng nó theo cách riêng. Các lớp Gauss cho các biên tuyến tính và bậc hai. Mô hình logistic khớp trực tiếp xác suất của mỗi lớp, bằng phương pháp Newton. Quy tắc láng giềng gần nhất hỏi các điểm huấn luyện ở gần điểm mới. Cuối chương, ta so sánh bốn quy tắc trên cùng các khối u kiểm tra theo số lỗi và theo các đường cong ROC của chúng.

Các chương trình nằm trong `examples/C5/classify/`.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng bộ phân loại Bayes có tỉ lệ lỗi nhỏ nhất, và dời ngưỡng của nó khi các chi phí không bằng nhau;
- khớp phân tích biệt thức tuyến tính và bậc hai, và tìm các hướng biệt thức Fisher như một bài toán trị riêng suy rộng;
- khớp một mô hình hồi quy logistic bằng bình phương tối thiểu có trọng số lặp, và quyết định khi nào ước lượng tồn tại;
- khớp mô hình logistic đa thức bằng phương pháp Newton với ma trận Hesse của hàm softmax;
- phân loại theo k láng giềng gần nhất, và thấy tác động của k và của việc đổi thang đo;
- vẽ một đường cong ROC, và đọc diện tích dưới nó như xác suất để một khối u ác tính có điểm cao hơn một khối u lành tính.

## Kiến thức cần có

Từ P1, bạn cần [[conditional-probability|xác suất có điều kiện]] và quy tắc Bayes (@def:conditional-probability, @thm:bayes). Từ P2, bạn cần [[multivariate-normal-distribution|phân phối chuẩn nhiều chiều]] cùng mật độ của nó (@def:sdist-mvn, @prop:sdist-mvn-density), [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] (@def:mle-mle) và [[fisher-scoring|phương pháp điểm Fisher]] (@alg:mle-newton, @prop:mle-fisher-scoring). Từ C4, bạn cần [[newton-method-minimization|phương pháp Newton cho bài toán cực tiểu]] với tốc độ hội tụ bậc hai của nó (@def:qnwt-newton-step, @thm:qnwt-local-quadratic), [[logistic-loss|hàm mất mát logistic]] (@def:sgd-logistic-loss) và phép kiểm tra tính lồi bằng [[hessian-matrix|ma trận Hesse]] (@prop:cvxf-hessian-test). Từ A1, bạn cần các ma trận [[positive-definite|xác định dương]] (@def:positive-definite), [[cholesky-factorization|phân tích Cholesky]] (@thm:cholesky) và định lý Rayleigh (@thm:rayleigh). Từ S21, bạn cần [[test-sensitivity|độ nhạy]] và [[test-specificity|độ đặc hiệu]], và từ S24 là [[logistic-function|hàm logistic]] (@def:twf-logistic). Từ tập này, bạn cần [[standardized-data|dữ liệu chuẩn hóa]] và [[mahalanobis-distance|khoảng cách Mahalanobis]] của Chương 1 (@def:dmx-standardized, @def:dmx-mahalanobis), mục của chương đó về [[curse-of-dimensionality|lời nguyền của số chiều]] (@sec:dmx-dimension), và [[iteratively-reweighted-least-squares|bình phương tối thiểu có trọng số lặp]] từ Chương 2 (@def:linm-irls).
