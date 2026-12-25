---
title: "Tóm tắt"
source: content/C6-signal-processing/08-image-processing/summary.md
source_hash: "3130f9cf"
translator: agent
reviewed_by: ""
---

- Một ảnh số là một bảng các mức xám (@def:imgp-image). Nếu mặt nạ có hạng $1$, hai lượt là đủ (@def:imgp-separable, @prop:imgp-separable).
- Sai khác một thừa số, các hàm Gauss là những hàm liên tục khả tích duy nhất trong mặt phẳng vừa là tích vừa không thay đổi qua các phép quay (@thm:imgp-gaussian). Phép làm trơn ở mọi độ rộng giải phương trình truyền nhiệt và không bao giờ vượt quá các cận cũ (@prop:imgp-scale-space).
- Gradient của một bước nhảy đã làm trơn lớn nhất trên cạnh và hướng ngang qua cạnh (@def:imgp-gradient, @prop:imgp-edge). Bộ phát hiện của Canny giữ các giá trị lớn nhất theo hướng ngang qua cạnh và dùng hai ngưỡng (@alg:imgp-canny).
- Cân bằng biểu đồ tần số trải rộng các mức xám (@prop:imgp-equalization). Bộ lọc trung vị loại bỏ các giá trị sai đơn lẻ và giữ nguyên các hàng đơn điệu, nên nó giữ được các cạnh (@prop:imgp-median).
- Phép chia cho $\hat h$ khử được độ nhòe nhưng khuếch đại nhiễu (@def:imgp-blur). Bộ lọc Wiener có sai số trung bình nhỏ nhất trong mọi ánh xạ tuyến tính (@prop:imgp-wiener-deconvolution).
- Khử nhiễu bằng biến phân toàn phần trừ khỏi $f$ hình chiếu của nó lên một tập lồi (@def:imgp-total-variation, @thm:imgp-chambolle, @alg:imgp-chambolle).
- Các côsin loại II là các vectơ riêng của hiệu bậc hai với hai đầu phản xạ (@prop:imgp-dct). Biến đổi Karhunen-Loève giữ được nhiều năng lượng trung bình nhất trong $k$ hệ số, với mọi $k$ (@thm:imgp-karhunen-loeve). JPEG làm tròn các hệ số của các khối với các bước lấy từ một bảng (@alg:imgp-jpeg).
- Biến đổi Fourier của một hình chiếu là $\hat f$ trên một đường thẳng qua $0$ (@def:imgp-radon, @thm:imgp-fourier-slice). Chiếu ngược có lọc trả lại $f$, hoặc $f$ đã được làm trơn bằng một hàm đã biết (@thm:imgp-filtered-back-projection, @alg:imgp-back-projection).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G_s$ | hàm Gauss có độ rộng $s$ trong mặt phẳng, với tích phân 1 | @sec:imgp-gaussian |
| $\nabla f[i,j]$ | cặp các sai phân trung tâm tại một điểm ảnh | @sec:imgp-edges |
| $\hat f$ | biến đổi Fourier trong mặt phẳng, và trong @sec:imgp-deblurring là DFT của một ảnh | @sec:imgp-deblurring |
| $S_f$ | phổ công suất của một ảnh ngẫu nhiên | @sec:imgp-deblurring |
| $D$ | ánh xạ cho các sai phân tiến dọc theo các hàng và các cột | @sec:imgp-total-variation |
| $\operatorname{TV}(u)$ | biến phân toàn phần rời rạc của một ảnh | @sec:imgp-total-variation |
| $c_k$ | các vectơ của biến đổi côsin loại II | @sec:imgp-jpeg |
| $Rf$ | biến đổi Radon, tức là các tích phân trên mọi đường thẳng | @sec:imgp-radon |
| $\theta^\perp$ | hướng của các đường thẳng ở góc $\varphi$ | @sec:imgp-radon |
