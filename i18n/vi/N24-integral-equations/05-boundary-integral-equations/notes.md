---
title: "Ghi chú"
source: content/N24-integral-equations/05-boundary-integral-equations/notes.md
source_hash: "0357d9ed"
translator: agent
reviewed_by: ""
---

## Lịch sử

Carl Friedrich Gauss đặt nền móng cho lý thuyết tổng quát về thế vị trong một bài báo được in năm 1840 [@gauss1840]. Về các bước tiếp theo, ta dựa vào phần lịch sử trong [@archibald1996]. Năm 1870, Carl Neumann công bố một phương pháp cho bài toán Dirichlet, và ông trình bày chi tiết trong một cuốn sách năm 1877. Ông xét góc nhìn một mảnh của đường cong từ một điểm. Vậy ông có các số $2\pi$, $\pi$ và 0 của @lem:layr-gauss, và bước nhảy của thế vị ứng với một mật độ. Lớp kép của một đường cong lồi cho một trung bình của các giá trị biên, và Neumann lặp lại bước này. Ông gọi đó là phương pháp trung bình cộng. Chứng minh trong cuốn sách của ông dành cho một lớp hẹp các đường cong lồi.

Henri Poincaré nghiên cứu sự hội tụ của chuỗi Neumann cho các miền không lồi trong một bài báo năm 1897 [@poincare1897]. Theo bài tổng quan [@ando2020], trong các chương cuối của bài báo này, ông so sánh năng lượng của một trường ở miền trong và ở miền ngoài. Đó là hai tích phân của @eq:layr-two-energies. Sự hội tụ của chuỗi này cũng là một vấn đề đối với Ivar Fredholm. Toán tử của bài toán Dirichlet là compact, và lý thuyết năm 1903 của ông cho biết khi nào phương trình có nghiệm [@fredholm1903]. Cuốn sách năm 1911 của Josip Plemelj trình bày lý thuyết thế vị bằng các công cụ mới [@plemelj1911]. Bài tổng quan nêu cuốn sách này là nguồn của hệ thức $S_0K' = KS_0$.

Torsten Carleman nghiên cứu phương trình cho một miền có một điểm gãy trong luận án của ông. Ở đó, phổ không còn là một dãy các trị riêng [@ando2020]. Johann Radon xét các đường cong có độ quay bị chặn năm 1919 [@radon1919]. Trên các đường cong Lipschitz, ta phải dùng $L^2(\Gamma)$, và định lý của Gregory Verchota có từ năm 1984 [@verchota1984].

Các trị riêng của $K$ còn có vai trò ở bên ngoài bài toán Dirichlet. Năm 1952, Lars Ahlfors liên hệ trị riêng lớn nhất trong các trị riêng nhỏ hơn $\frac12$ với các phép phản xạ tựa bảo giác qua đường cong [@ahlfors1952]. Với một đường cong trơn trong mặt phẳng, các trị riêng khác $-\frac12$ xuất hiện thành từng cặp $\pm\lambda$, như trong các ví dụ của ta. Bài tổng quan [@ando2020] giải thích điều này và dẫn các nguồn. Khavinson, Putinar và Shapiro tiếp tục ý tưởng của Poincaré bằng các phương pháp của thời nay [@khavinson2007].

## Đi tiếp từ đây

Với một mật độ thực $\varphi$, hàm $-D\varphi$ là phần thực của một tích phân Cauchy. Chương 6 nghiên cứu các tích phân Cauchy theo nghĩa giá trị chính, và ở đó các hệ thức bước nhảy là các công thức Sokhotski và Plemelj. Mục 7.6 giải phương trình loại một $S_0\psi = f$. Chương 12 chứng minh sự hội tụ của @alg:layr-dirichlet, xử lý lôgarit trong $S_0$, và sửa các giá trị ở gần đường cong.

Với các miền Lipschitz, chuẩn cực đại và không gian $L^2(\Gamma)$ cho các kết quả khác nhau. Năm 2021, Chandler-Wilde và Spence tìm ra các đường cong Lipschitz mà khoảng cách từ $K$ đến tập các toán tử compact trong $L^2(\Gamma)$ ít nhất là $\frac12$ [@chandlerwildespence2021]. Vậy với các đường cong này không có định lý đơn giản nào như định lý Radon, mặc dù định lý Verchota nói rằng phương trình có nghiệm.

## Sách khác

Phần [@kress2014, Chương 6] viết về lý thuyết thế vị, và [@kress2014, Chương 7] viết về các phương trình tích phân biên kỳ dị. Cuốn [@kellogg1929] là cuốn sách kinh điển về thế vị trong không gian. Chương 6 của cuốn này có các giới hạn của các thế vị tại một mặt, và Chương 11 có các phương trình tích phân. Cuốn [@kral1980] viết về các miền có biên tổng quát.

Trong Mathlib [@mathlib2026], một hàm điều hòa trên một lân cận của một tập là `InnerProductSpace.HarmonicOnNhd`. Với một toán tử compact, `IsCompactOperator.hasEigenvalue_or_mem_resolventSet` nói rằng một số $\lambda \ne 0$ là một trị riêng hoặc thuộc tập giải. Mathlib không có đường cong kín cùng với miền trong, không có thế vị của các lớp và không có các hệ thức bước nhảy. Mathlib cũng không có dung lượng lôgarit.
