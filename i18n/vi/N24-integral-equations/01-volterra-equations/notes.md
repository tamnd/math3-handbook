---
title: "Ghi chú"
source: content/N24-integral-equations/01-volterra-equations/notes.md
source_hash: "dd0bb332"
translator: agent
reviewed_by: ""
---

## Lịch sử

Vito Volterra công bố lý thuyết của mình trong bốn ghi chép năm 1896. Ghi chép thứ nhất xuất phát từ việc đảo ngược một tích phân có nhân liên tục khác 0 trên đường chéo. Ghi chép này đưa phương trình loại một về một phương trình loại hai, như trong @thm:volt-first-kind. Sau đó nó giải phương trình này bằng các nhân lặp và tổng của chúng. Ghi chép thứ hai xét các nhân có thừa số $(x - y)^{-\lambda}$, $0 < \lambda < 1$, và trong hai ghi chép cuối, nhân được phép triệt tiêu tại một điểm của đường chéo. Một bài báo năm 1897 tiếp nối các ghi chép ấy [@volterra1897]. Hermann Brunner mô tả các công trình này. Theo ông, tên gọi “phương trình tích phân Volterra loại một” bắt nguồn từ một công trình năm 1908 của Traian Lalesco [@brunner2017].

Gösta Mittag-Leffler giới thiệu hàm $E_\alpha(x)$ như một hàm mới trong một ghi chép năm 1903. Năm 1930, Einar Hille và Jacob Tamarkin tìm ra rằng hàm này cho nghiệm của phương trình với nhân $(t - s)^{\beta - 1}$ [@gorenflomainardi1997].

Raymond Paley và Norbert Wiener xét phương trình Volterra trong Ghi chép VII của loạt bài của họ về biến đổi Fourier [@paleywiener1933]. Ghi chép này đã có định lý của @sec:volt-paley-wiener, với cả hai chiều. Sau đó họ đưa định lý vào cuốn sách của mình [@paleywiener1934]. Lý thuyết vành định chuẩn của Israel Gelfand ra đời năm 1941 [@gelfand1941], nên chứng minh bằng các đặc trưng trong @sec:volt-paley-wiener là một chứng minh muộn hơn.

William Feller nghiên cứu phương trình tích phân của lý thuyết đổi mới năm 1941 [@feller1941]. Định lý của David Blackwell cho các phân phối không có mật độ có từ năm 1948 [@blackwell1948].

## Đi tiếp từ đây

Chương 2 thay $\int_0^t$ bằng một tích phân trên một khoảng cố định. Khi đó chuỗi các nhân lặp chỉ hội tụ với các nhân nhỏ, và nhân giải trở thành thương của hai hàm nguyên của $\lambda$. Chương 4 giải phương trình loại một với nhân $(t - s)^{-\alpha}$, tức là phương trình Abel. Chương 9 xét tích chập trên nửa đường thẳng với một nhân nhìn cả vào tương lai. Điều kiện của @thm:volt-paley-wiener trở lại trong chương đó, cùng với một số vòng quấn. Chương 12 nghiên cứu các quy tắc như @alg:volt-trapezoid.

## Sách khác

Cuốn [@gripenberg1990] là tài liệu chuẩn. Chương 2 và 3 của cuốn này có các phương trình tích chập cùng với nhiều định lý kiểu Paley-Wiener, và Chương 9 có các nhân tổng quát. Cuốn [@brunner2017] là một cuốn nhập môn với nhiều ghi chú về lịch sử. Cuốn [@kress2014] đặt các phương trình Volterra bên cạnh các phương trình khác của tập này. Cuốn [@gorenflo2020] là một cuốn sách về hàm Mittag-Leffler.

Trong Mathlib [@mathlib2026], bất đẳng thức Grönwall có ở dạng vi phân, với hàm `gronwallBound` và định lý `norm_le_gronwallBound_of_norm_deriv_right_le`. Chuỗi đứng sau @prop:volt-convolution-resolvent là `isUnit_one_sub_of_norm_lt_one`, cho một phần tử của một vành định chuẩn đầy đủ. Tích phân beta là `Complex.betaIntegral`, và @eq:volt-beta-integral suy ra từ `Complex.Gamma_mul_Gamma_eq_betaIntegral`. Tích chập trên một nhóm là `MeasureTheory.convolution`. Mathlib không có phương trình Volterra, không có hàm Mittag-Leffler, không có định lý Paley-Wiener về các phương trình này và không có lý thuyết đổi mới.
