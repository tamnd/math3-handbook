---
title: "Ghi chú"
source: content/N8-fourier-analysis/03-l2-theory/notes.md
source_hash: "bd13a4fc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Parseval đọc chuyên khảo của ông trước Viện Hàn lâm Paris ngày 5 tháng 4 năm 1799, và nó được in năm 1806 [@parseval1806]. Chuyên khảo phát biểu, không chứng minh, một đẳng thức cho tích của hai chuỗi, mà @eq:ltwo-polarized là dạng của nó cho chuỗi Fourier. Fischer và F. Riesz công bố định lý của Mục 3.3 trong các ghi chú năm 1907 đăng trên Comptes rendus [@riesz1907a; @fischer1907]. Fischer đưa ra khái niệm hội tụ trung bình và chứng minh rằng $L^2$ đầy đủ. Riesz chứng minh rằng mỗi dãy bình phương khả tổng là dãy hệ số của một hàm, với mọi hệ trực chuẩn.

Bernstein chứng minh @thm:ltwo-bernstein trong một ghi chú năm 1914 [@bernstein1914]. Bài báo năm 1911 của Herglotz biểu diễn các chuỗi lũy thừa có phần thực dương trên hình tròn bằng các tích phân Stieltjes, dạng của @exr:ltwo-herglotz-harmonic [@herglotz1911]. Wiener chứng minh bổ đề của ông trong bài báo dài về các định lý Tauber [@wiener1932]. Gelfand đưa ra chứng minh bằng các iđêan tối đại của một đại số Banach năm 1941 [@gelfand1941].

## Đi tiếp từ đây

Chương 4 chứng minh bất đẳng thức Wirtinger và bất đẳng thức đẳng chu bằng đẳng thức Parseval. Chương 6 chứng minh dạng tương tự của Mục 3.3 trên $\mathbb{R}^n$, tức định lý Plancherel. Chương 8 định nghĩa $H^s(\mathbb{R}^n)$ với cùng các trọng $(1 + |\xi|^2)^s$, và chứng minh phép nhúng của nó với $s > \frac{n}{2}$. Chương 10 mở rộng @thm:ltwo-herglotz cho các nhóm abel compact địa phương thành định lý Bochner, và tập xác suất P3 phát biểu nó cho các hàm đặc trưng.

## Sách khác

[@steinshakarchi2003a, Chapter 3] chứng minh sự hội tụ bình phương trung bình và đẳng thức Parseval ở mức của Mục 3.1 tới 3.3. [@katznelson2004, Chapter I] trình bày các chuỗi hội tụ tuyệt đối cùng định lý Bernstein, và các hệ số Fourier-Stieltjes cùng định lý Herglotz. Chương VIII của sách chứng minh bổ đề Wiener bằng các đại số Banach.

Mathlib có hệ trực chuẩn $(e_n)$ trong $L^2$ của `AddCircle T` là `orthonormal_fourier`, tính trù mật của nó là `span_fourierLp_closure_eq_top`, và cơ sở Hilbert là `fourierBasis`, với các hệ số `fourierBasis_repr` [@mathlib2026]. Đẳng thức Parseval là `tsum_sq_fourierCoeff` và `hasSum_sq_fourierCoeff`, và sự hội tụ trong $L^2$ là `hasSum_fourier_series_L2`. Độ đo ở đó là `haarAddCircle`, có tổng khối lượng $1$. Mathlib có nhân của @exr:ltwo-herglotz-harmonic là `herglotzRieszKernel`, và các không gian Sobolev trên các không gian vectơ thông qua các phân bố tăng chậm. Nó không có $H^s(\mathbb{T})$ cũng như các định lý của Bernstein và Herglotz.
