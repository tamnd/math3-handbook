---
title: "Các thành phần chính và định lý Eckart-Young-Mirsky"
source: content/C5-data-analysis/03-pca/index.md
source_hash: "1a1e219d"
translator: agent
reviewed_by: ""
---

@fig:eym-opening cho thấy 1797 ảnh chữ số viết tay, mỗi ảnh là một vectơ gồm 64 mức xám, được vẽ thành các điểm trong mặt phẳng. Hai con số cho mỗi ảnh đặt các chữ số không ở phía dưới, các chữ số bốn ở bên phải, còn các chữ số một và bảy ở phía trên.

::: figure fig:eym-opening {fig=c5-eym-opening width=0.9}
1797 chữ số của @sec:eym-opening theo hai điểm thành phần chính đầu tiên $z_1$ và $z_2$, mỗi chữ số một màu và một dấu, với con số viết tại trung bình các điểm của nó. Hai thành phần giữ 14.89 và 13.62 phần trăm phương sai, cộng lại là 28.51 phần trăm. Các chữ số không có điểm trung bình $(2.0, -21.1)$ và các chữ số bốn có $(22.3, 0.6)$. Trên hai điểm này, 61.77 phần trăm số ảnh nằm gần trung bình của lớp mình nhất. Trên 13 điểm tỉ lệ đó là 89.26 phần trăm, và trên cả 64 điểm là 90.48 phần trăm.
:::

Hai con số đó là hai điểm thành phần chính đầu tiên của A1 Chương 14. Chương này đưa các thành phần chính từ một công cụ của đại số tuyến tính thành một phương pháp phân tích dữ liệu. Nó tính chúng bằng SVD của dữ liệu đã quy tâm, hỏi nên giữ bao nhiêu thành phần, và chứng minh rằng chúng cho xấp xỉ hạng thấp tốt nhất trong mọi chuẩn bất biến unita. Kết quả cuối này là định lý Eckart-Young-Mirsky, cột mốc của chương.

Chứng minh gồm ba bước. Trước hết, một chuẩn bất biến unita là một hàm cỡ đối xứng của các giá trị kỳ dị. Tiếp theo, một hàm cỡ tăng theo giá trị tuyệt đối của các thành phần của nó. Cuối cùng, bất đẳng thức Weyl so sánh các giá trị kỳ dị của $A - B$ với các giá trị kỳ dị của $A$. Sau đó chương hỏi các hướng mẫu có thể nằm xa các hướng thật đến đâu. Chương cũng đặt các điểm vào chỗ khi chỉ biết một bảng khoảng cách giữa chúng, và kết thúc với biểu đồ kép, một mô hình xác suất và sự thất bại của các thành phần chính trước một điểm ngoại lai.

Các chương trình nằm trong `examples/C5/pca/`.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các điểm và các vectơ tải của một ma trận dữ liệu bằng SVD rút gọn của dữ liệu đã quy tâm, và nói vì sao một chương trình không lập ma trận hiệp phương sai mẫu;
- chọn số thành phần theo tỉ lệ phương sai, biểu đồ scree, quy tắc Kaiser và phân tích song song;
- phát biểu và chứng minh định lý Eckart-Young-Mirsky trong mọi chuẩn bất biến unita, cùng tính duy nhất của xấp xỉ tốt nhất trong chuẩn Frobenius;
- chặn góc giữa không gian con chính mẫu và không gian con chính thật bằng khe giữa các trị riêng;
- quyết định một ma trận khoảng cách có đến từ các điểm hay không, và đặt các điểm vào chỗ bằng phép co giãn cổ điển;
- vẽ và đọc một biểu đồ kép, phát biểu mô hình xác suất của các thành phần chính, và chỉ ra tác động của một điểm ngoại lai.

## Kiến thức cần có

Từ A1 bạn cần [[data-matrix|ma trận dữ liệu]], [[centred-data|dữ liệu đã quy tâm]] và [[sample-covariance|ma trận hiệp phương sai mẫu]], các [[principal-direction|hướng chính]] và [[principal-score|điểm thành phần chính]] (@def:principal-direction, @def:principal-score), [[explained-variance|phương sai giải thích được]] (@def:explained-variance) và ba định lý của Chương 14 (@thm:pca-variance, @thm:pca-svd, @thm:best-subspace). Bạn cũng cần [[svd|phân tích giá trị kỳ dị]], các chuẩn tính từ các giá trị kỳ dị (@thm:norm-sigma), định lý của Eckart và Young (@thm:eckart-young) và bất đẳng thức Weyl (@lem:weyl-singular). Từ A2 bạn cần định lý của Courant và Fischer (@thm:man-courant-fischer) và định lý Weyl cho ma trận đối xứng (@cor:man-weyl). Từ C3 bạn cần các [[unitarily-invariant-norm|chuẩn bất biến unita]] (@def:cond-unitarily-invariant), [[schatten-norm|các chuẩn Schatten]] và [[ky-fan-norm|các chuẩn Ky Fan]] (@def:cond-schatten), [[truncated-svd|SVD cắt cụt]] (@eq:svdc-ak), định lý Mirsky (@thm:svdc-mirsky) và định lý của Davis và Kahan (@thm:ept-davis-kahan). Từ P2 bạn cần [[multivariate-normal-distribution|phân phối chuẩn nhiều chiều]], [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] và [[bootstrap|bootstrap]]. Chương 1 của tập này cho các tập dữ liệu, dữ liệu chuẩn hóa và ma trận quy tâm $J$.
