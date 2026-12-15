---
title: Không gian tích trong phức
source: content/A2-advanced-linear-algebra/08-complex-inner-products/index.md
source_hash: "399a5d14"
translator: agent
reviewed_by: ""
---

Một card âm thanh ghi một tín hiệu thành một danh sách số, chẳng hạn tám mẫu $x_0, \dots, x_7$. Để tìm các tần số trong tín hiệu, hãy viết $x$ trong cơ sở gồm các sóng thuần túy của @fig:cip-opening. Các phần tử của những vectơ này là các số phức nằm trên một đường tròn. Tám vectơ này trực chuẩn, nên mỗi hệ số là một tích trong, như trong A1. Nhưng tích trong phải là một tích trong mới. Tích vô hướng $\sum_j z_jw_j$ của A1 cho $(1, i) \cdot (1, i) = 1 + i^2 = 0$, và một vectơ khác không có độ dài 0 phá vỡ mọi định lý về độ dài.

::: figure fig:cip-opening {fig=a2-cip-opening width=0.95}
Cơ sở Fourier của $\mathbb{C}^8$. Hàng $k$ cho thấy vectơ $f_k$: phần tử $j$ là số phức $e^{2\pi i jk/8}/\sqrt8$, được vẽ thành một mũi tên trong mặt phẳng phức nhỏ của riêng nó. Hàng 0 đứng yên, hàng 1 (tô màu) quay một phần tám vòng sang trái ở mỗi bước, hàng 4 lật ngược, và hàng 7 (tô màu) quay một phần tám vòng sang phải. Tám hàng này trực chuẩn đối với tích trong của chương này.
:::

Cách sửa là lấy liên hợp một trong hai phần tử: $\langle z, w \rangle = \overline{z_1}w_1 + \dots + \overline{z_n}w_n$. Khi đó $\langle z, z \rangle = |z_1|^2 + \dots + |z_n|^2$ dương với $z \neq 0$. Chỉ với một thay đổi này, hình học của A1 chuyển sang được các không gian phức. Sau đó chương nghiên cứu toán tử liên hợp $T^*$ của một toán tử, các toán tử unita, giữ nguyên độ dài, và các toán tử tự liên hợp $T = T^*$, có các trị riêng thực. Cơ học lượng tử được viết bằng ngôn ngữ này. Mục cuối quay lại với tín hiệu: các tọa độ của nó trong cơ sở Fourier là biến đổi Fourier rời rạc.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán với tích trong của $\mathbb{C}^n$ và của các hàm phức;
- chứng minh bất đẳng thức Cauchy-Schwarz và chạy quá trình Gram-Schmidt trên $\mathbb{C}$;
- viết một phiếm hàm tuyến tính thành một tích trong với một vectơ cố định;
- tìm toán tử liên hợp của một ánh xạ dưới dạng chuyển vị liên hợp của ma trận của nó;
- kiểm tra xem một toán tử có unita hay không;
- chứng minh rằng một toán tử tự liên hợp có các trị riêng thực, và tách một toán tử bất kỳ thành $A + iB$;
- tính các hệ số Fourier và biến đổi Fourier rời rạc.

## Kiến thức cần có

Từ A1 bạn cần [[inner-product|tích trong]], [[orthonormal-basis|cơ sở trực chuẩn]], [[gram-schmidt|quá trình Gram-Schmidt]], [[orthogonal-projection|phép chiếu trực giao]], [[orthogonal-matrix|ma trận trực giao]] và [[symmetric-matrix|ma trận đối xứng]]. Từ đại số phổ thông bạn cần số phức, số phức liên hợp $\bar z$, môđun $|z|$ và dạng $e^{i\theta}$. Từ cuốn sách này bạn cần không gian đối ngẫu của Chương 3 (@def:dual-space) và ánh xạ đối ngẫu $T'$ (@def:dual-map). @sec:cip-fourier dùng tích phân của các hàm liên tục từ N1.
