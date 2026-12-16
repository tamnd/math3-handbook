---
title: "Phân phối mẫu: khi bình phương, t và F"
source: content/P2-statistics/02-sampling-laws/index.md
source_hash: "abba4cff"
translator: agent
reviewed_by: ""
---

Lấy năm số từ một phân phối chuẩn và tính hai đại lượng tóm tắt: trung bình $\overline{X}$ và phương sai mẫu $S^2$. Làm như vậy 1000 lần và vẽ 1000 điểm $(\overline{X}, S^2)$. Sau đó làm y như thế với năm số từ một phân phối mũ. @fig:sdist-opening cho thấy hai đám mây điểm. Ở khung bên trái, một trung bình lớn không nói gì về độ phân tán. Ở khung bên phải, các điểm có trung bình lớn cũng thường có phương sai lớn.

::: figure fig:sdist-opening {fig=p2-sdist-opening width=1}
Mỗi điểm là một mẫu cỡ 5: trung bình $\overline{X}$ của mẫu trên trục ngang và phương sai mẫu $S^2$ trên trục đứng, cho 1000 mẫu. Bên trái: các mẫu từ $\mathcal{N}(1, 1)$. Hệ số tương quan của 1000 cặp là 0.00, và đám mây không nghiêng. Bên phải: các mẫu từ phân phối mũ có kỳ vọng 1, phân phối này cũng có phương sai 1. Hệ số tương quan là 0.70, và đám mây loe lên về phía bên phải.
:::

Khung bên trái là một định lý. Với một mẫu chuẩn, $\overline{X}$ và $S^2$ là các biến ngẫu nhiên độc lập, và phân phối của mỗi biến được biết chính xác: $\overline{X}$ có phân phối chuẩn, còn $S^2$ là một bội của một biến khi bình phương. Khung bên phải cho thấy định lý cần đến phân phối chuẩn. Với phân phối mũ, một mẫu có một giá trị lớn sẽ đồng thời có trung bình lớn và độ phân tán lớn.

Tính độc lập này là nền tảng của các phương pháp thống kê cho mẫu nhỏ. Năm 1908, W. S. Gosset, một người nấu bia ở hãng Guinness tại Dublin, cần phân phối của $\frac{\overline{X} - \mu}{S}$ cho các mẫu gồm bốn hay mười số. Nếu $\overline{X}$ và $S$ độc lập thì phân phối này không phụ thuộc vào $\sigma$ chưa biết: đó là phân phối $t$ của Student. Cùng một khuôn mẫu ấy cho mọi kiểm định chính xác và mọi khoảng chính xác của mô hình chuẩn trong cuốn sách này.

Từ @sec:sdist-statistics đến @sec:sdist-orthogonal, ta xây dựng các công cụ: thống kê và phân phối của chúng, phân phối chuẩn nhiều chiều, và các phép quay của một vectơ chuẩn tắc. @sec:sdist-chi-squared và @sec:sdist-normal-sample chứng minh rằng một hình chiếu có phân phối khi bình phương, và rằng $\overline{X}$ và $S^2$ độc lập. @sec:sdist-t và @sec:sdist-f dẫn ra các phân phối $t$ và $F$ và tính các điểm của chúng bằng Go, còn @sec:sdist-large-samples xét các mẫu lớn của một phân phối bất kỳ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính kỳ vọng và phương sai của $\overline{X}$ và $S^2$ với mọi phân phối, và phân biệt một thống kê với một tham số;
- làm việc với phân phối chuẩn nhiều chiều: ảnh qua ánh xạ affine, mật độ, tính độc lập của các khối không tương quan, các phép quay;
- chứng minh rằng bình phương độ dài của hình chiếu một vectơ chuẩn tắc có phân phối khi bình phương, và rằng $\overline{X}$ và $S^2$ của một mẫu chuẩn là độc lập;
- dẫn ra các phân phối $t$ và $F$ và tính các điểm của chúng bằng Go;
- dùng định lý Slutsky và phương pháp delta cho các mẫu lớn.

## Kiến thức cần có

Từ P1, bạn cần các phân phối chuẩn, gamma, beta, khi bình phương và Cauchy (@def:normal-law, @def:gamma-law, @def:beta-law, @def:cl-chi-squared, @def:cauchy-law). Bạn cũng cần phép đổi biến (@thm:jd-change-of-variables), hiệp phương sai (@def:covariance, @thm:variance-of-sum) và hàm sinh mômen (@def:mgf, @thm:mgf-sum-independent, @thm:mgf-uniqueness). Các định lý giới hạn là @thm:weak-law và @thm:clt, cùng với @def:convergence-in-distribution và @def:convergence-in-probability. Từ A1, bạn cần ma trận trực giao và ma trận chiếu (@def:orthogonal-matrix, @prop:orth-projection-matrix), vết (@def:trace), ma trận nửa xác định dương (@def:positive-semidefinite) và phân tích Cholesky (@thm:cholesky). Từ N2, bạn cần phép đổi biến trong $\mathbb{R}^n$ (@thm:change-of-variables). Chương 1 đã định nghĩa mẫu i.i.d. (@def:desc-iid-sample), trung bình mẫu $\overline{X}$ và phương sai mẫu $S^2$ với số chia $n - 1$ (@def:desc-sample-variance).
