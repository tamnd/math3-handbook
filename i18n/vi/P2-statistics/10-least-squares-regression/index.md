---
title: "Hồi quy bình phương tối thiểu"
source: content/P2-statistics/10-least-squares-regression/index.md
source_hash: "78e3d323"
translator: agent
reviewed_by: ""
---

Những người cha cao thường có con trai cao, nhưng con trai của những người cha cao nhất thì trung bình thấp hơn cha mình. Francis Galton phát hiện điều này năm 1886 qua chiều cao của 928 người con đã trưởng thành và cha mẹ của họ, và ông gọi nó là sự hồi quy về mức tầm thường [@galton1886]. @fig:ols-opening cho thấy hiệu ứng này trên dữ liệu mô phỏng. Đám mây điểm có dạng một hình elip. Đường nét đứt đi theo trục dài của elip. Đường nét liền, tức đường bình phương tối thiểu, thoải hơn: nó cho chiều cao trung bình của những người con trai ứng với mỗi chiều cao của người cha.

::: figure fig:ols-opening {fig=p2-ols-opening width=1}
Chiều cao của 150 cặp cha và con trai mô phỏng, tính bằng centimét, với hệ số tương quan 0.5. Đường SD nét đứt có hệ số góc $\frac{s_y}{s_x} = 1.12$. Đường bình phương tối thiểu có hệ số góc $r\frac{s_y}{s_x} = 0.59$, nên trung bình người con gần giá trị trung bình hơn người cha.
:::

A1 tìm đường bình phương tối thiểu như một bài toán của đại số tuyến tính: chiếu vectơ các đáp ứng lên không gian cột của một ma trận (@prop:lsq-projection, @def:regression-line). Chương này thêm một mô hình cho các sai số. Khi các đáp ứng là ngẫu nhiên, các hệ số khớp được là những ước lượng. Chúng có một kỳ vọng và một ma trận hiệp phương sai, và khi sai số có phân phối chuẩn thì phân phối của chúng là chính xác. Các phân phối này cho các sai số chuẩn, các khoảng cho các hệ số, và các khoảng cho một đáp ứng mới.

Một phép khớp chỉ tốt bằng dữ liệu của nó. Các mục giữa chương cho thấy một điểm có thể làm dịch chuyển đường thẳng ra sao, cách tìm những điểm như vậy bằng giá trị mũ và khoảng cách Cook, và vì sao một $R^2$ cao không chứng minh được điều gì. Các cột tương quan với nhau làm các hệ số kém ổn định, và hồi quy ridge chấp nhận một độ chệch nhỏ để đổi lấy một mức giảm lớn của phương sai. Kiểm định chéo chọn giữa các mô hình có kích cỡ khác nhau, và một công thức với các giá trị mũ làm cho nó chỉ tốn một lần khớp. Mục cuối giải thích vì sao một chương trình nên giải các bài toán bình phương tối thiểu bằng phân tích QR chứ không bằng hệ phương trình chuẩn.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một mô hình hồi quy tuyến tính bằng một ma trận thiết kế, kể cả các số hạng đa thức, các cột chỉ thị và các tương tác;
- dẫn ra ước lượng bình phương tối thiểu, và dùng ma trận mũ để tính các giá trị khớp và các phần dư;
- tính kỳ vọng và ma trận hiệp phương sai của ước lượng, và chứng minh rằng $s^2$ không chệch;
- chứng minh rằng ước lượng có phân phối chuẩn và độc lập với $s^2$ khi sai số có phân phối chuẩn, và đưa ra các khoảng $t$ cho một hệ số, cho đáp ứng trung bình và cho một đáp ứng mới;
- tìm các điểm bất thường bằng biểu đồ phần dư, giá trị mũ, phần dư chuẩn hóa và khoảng cách Cook;
- đo mức cộng tuyến bằng các hệ số phóng đại phương sai, và giải thích độ chệch và phương sai của hồi quy ridge;
- chọn một mô hình bằng kiểm định chéo bỏ một, tính từ một lần khớp;
- tính một hồi quy trong Go bằng QR Householder, và giải thích sự mất chữ số trong hệ phương trình chuẩn.

## Kiến thức cần có

Từ A1, bạn cần bình phương tối thiểu và hệ phương trình chuẩn (@thm:normal-equations, @thm:ata-invertible, @thm:least-squares-unique, @prop:lsq-projection). Bạn cũng cần các ma trận chiếu (@def:orthogonal-projection, @prop:orth-projection-matrix), đường hồi quy (@def:regression-line, @prop:regression-line), phân tích QR bằng các phép phản xạ Householder (@thm:least-squares-qr, @alg:householder-qr), phân tích giá trị kỳ dị (@thm:svd) và số điều kiện (@def:condition-number). Từ Chương 2, bạn cần các vectơ chuẩn và các phép chiếu của chúng (@thm:sdist-mvn-affine, @thm:sdist-projection-chi-squared) và phân phối $t$ (@def:sdist-t). Từ Chương 3, bạn cần độ chệch và sai số bình phương trung bình (@def:pest-bias, @def:pest-mse, @thm:pest-bias-variance). Từ P1, bạn cần ý niệm về một [[confidence-interval|khoảng tin cậy]] và về một [[standard-error|sai số chuẩn]].
