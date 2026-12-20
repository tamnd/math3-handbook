---
title: Ghi chú
source: content/N7-functional-analysis/03-bounded-operators/notes.md
source_hash: "d325138c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các toán tử bị chặn ra đời từ các phương trình tích phân. Năm 1903 Ivar Fredholm giải các phương trình loại hai, $f - T_k f = g$ với một nhân liên tục, như giới hạn của các hệ phương trình tuyến tính hữu hạn [@fredholm1903]. Các bài thông báo của David Hilbert từ năm 1904 đến năm 1910 bắt đầu với các phương trình tích phân [@hilbert1904]. Bài thứ tư, năm 1906, biến chúng thành các dạng theo vô hạn biến, và gọi một dạng là bị chặn khi nó vẫn bị chặn với $\sum x_i^2 \le 1$ [@hilbert1906]. Năm 1911 Issai Schur chứng minh phép thử của @prop:bop-schur, và chỉ ra rằng $\pi$ là hằng số tốt nhất trong bất đẳng thức Hilbert (@thm:bop-hilbert-inequality) [@schur1911].

Các đối ngẫu đầu tiên được tìm ra năm 1907. Frigyes Riesz và Maurice Fréchet chỉ ra, một cách độc lập, rằng mỗi phiếm hàm tuyến tính bị chặn trên $L^2$ là một tích trong [@riesz1907; @frechet1907]. Riesz mô tả đối ngẫu của $C[a, b]$ bằng các tích phân Stieltjes năm 1909 [@riesz1909], và đối ngẫu của $L^p$ bằng $L^q$ năm 1910 [@riesz1910]. Bài báo năm 1918 của ông về các phương trình $x - K x = y$ làm việc trong không gian định chuẩn $C[a, b]$ với chuẩn của các toán tử, và khởi đầu lý thuyết các toán tử compact [@riesz1918].

Cuốn sách năm 1932 của Stefan Banach [@banach1932] xây dựng không gian các toán tử bị chặn giữa các không gian Banach, và gọi đối ngẫu của một không gian là không gian liên hợp của nó. Cuốn sách liệt kê các phiếm hàm bị chặn trên các không gian dãy và không gian hàm, như trong chương này, và dùng các đối ngẫu để so sánh các không gian.

## Đi tiếp từ đây

Chương 4 chứng minh rằng mỗi không gian định chuẩn có nhiều phiếm hàm bị chặn, bằng định lý Hahn-Banach. Chương đó dựng một phiếm hàm trên $\ell^\infty$ không có dạng $\varphi_b$, và Mục 4.7 biến nó thành một giới hạn Banach. Chương 5 chứng minh định lý nghịch đảo bị chặn ở Mục 5.4, và cùng với nó là chiều đảo của @thm:bop-closed-range. Chương 6 tìm đối ngẫu của các không gian $L^p$, và Chương 7 nghiên cứu tôpô yếu-sao trên một đối ngẫu, với định lý Alaoglu ở Mục 7.5. Chương 8 định nghĩa toán tử liên hợp và phổ của một toán tử, và Mục 8.5 chứng minh công thức của bán kính phổ. Các Chương 9 và 10 nghiên cứu các toán tử compact như $V$ và $K$, và chéo hóa $K$ và $V^* V$.

## Sách khác

[@folland1999, Section 5.1] định nghĩa toán tử bị chặn và không gian đối ngẫu, và [@folland1999, Section 7.3] tìm đối ngẫu của $C_0(X)$. [@brezis2011, Chapter 4] tìm đối ngẫu của các không gian $L^p$, và các không gian $\ell^p$ là trường hợp độ đo đếm.

Trong Mathlib [@mathlib2026], một toán tử bị chặn là một ánh xạ tuyến tính liên tục `E →L[𝕜] F`, với chuẩn `ContinuousLinearMap.opNorm` và chặn `le_opNorm` của nó. Đối ngẫu của một không gian định chuẩn là `StrongDual 𝕜 E`. Định lý `SeparatingDual.completeSpace_continuousLinearMap_iff` là @thm:bop-complete. `Units.isOpen` nói rằng các phần tử khả nghịch của một vành định chuẩn đầy đủ tạo thành một tập mở, và `NormedRing.inverse_one_sub` là chuỗi Neumann. Một đẳng cấu đẳng cự là một `LinearIsometryEquiv`. Phép ghép cặp $\ell^q$ với $\ell^p$ là một trường hợp riêng của `lp.dualPairing`, với chặn `lp.norm_dualPairing`. Việc ánh xạ này là toàn ánh lên đối ngẫu, như trong @thm:bop-dual-ellp, chưa có trong Mathlib.
