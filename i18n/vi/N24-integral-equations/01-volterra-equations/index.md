---
title: "Phương trình Volterra và nhân giải"
source: content/N24-integral-equations/01-volterra-equations/index.md
source_hash: "732a6197"
translator: agent
reviewed_by: ""
---

Một chiếc đèn sáng suốt ngày đêm, và mỗi bóng đèn được thay đúng vào lúc bóng hỏng. Tuổi thọ của một bóng đèn là ngẫu nhiên. @fig:volt-lamps cho thấy mật độ $f$ của tuổi thọ và tốc độ thay thế bóng đèn $h$. Kỳ vọng của tuổi thọ là 2 đơn vị thời gian, và tốc độ thay thế ổn định dần ở một phần hai. Chứng minh nằm ở cuối chương này.

::: figure fig:volt-lamps {fig=n24-volt-lamps width=0.72}
Mật độ $f(t) = t e^{-t}$ của tuổi thọ một bóng đèn, với kỳ vọng 2, và tốc độ thay thế $h(t)$ tại thời điểm $t$. Các chấm là các giá trị của bảng trong @sec:volt-opening. Đường nét đứt có độ cao $\frac12$.
:::

Hàm $h$ là nghiệm của một phương trình, trong đó chính $h$ nằm dưới dấu tích phân từ 0 đến $t$. Vậy $h(t)$ chỉ phụ thuộc vào quá khứ. Các phương trình như vậy mang tên Vito Volterra. Nửa đầu của chương chứng minh rằng một phương trình Volterra loại hai tuyến tính với nhân liên tục có đúng một nghiệm liên tục. Một nhân mới duy nhất, gọi là nhân giải, cho nghiệm ấy với mọi vế phải.

Nửa sau hỏi điều gì xảy ra khi $t$ lớn. Nếu nhân chỉ phụ thuộc vào hiệu của hai thời điểm, thì biến đổi Laplace quyết định nhân giải có tích phân hữu hạn hay không. Định lý này của R. Paley và N. Wiener cho giới hạn của $h$ với mọi mật độ bị chặn tiến tới 0 và có kỳ vọng hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

- viết một phương trình vi phân tuyến tính có các giá trị ban đầu thành một phương trình Volterra loại hai;
- tìm nhân giải từ các nhân lặp, và dùng nhân giải để giải phương trình;
- giải một phương trình mà nhân có kỳ dị yếu như $(t - s)^{\beta - 1}$, và tính hàm Mittag-Leffler;
- chặn một hàm thỏa mãn một bất đẳng thức tích phân, và nói được nghiệm thay đổi thế nào theo dữ kiện;
- đưa một phương trình loại một về một phương trình loại hai, và nói được khi nào cách này không dùng được;
- dựa vào các không điểm của $1 - \hat a$ để quyết định nhân giải của một nhân tích chập có tích phân hữu hạn hay không;
- chứng minh định lý đổi mới cho một tuổi thọ có mật độ và có kỳ vọng hữu hạn.

## Kiến thức cần có

Từ N3 bạn cần chuỗi Neumann (@prop:cmap-neumann) và, cho một bài tập, định lý điểm bất động Banach (@thm:cmap-banach). Từ N6 bạn cần định lý Tonelli và định lý Fubini (@thm:fub-tonelli, @thm:fub-fubini), định lý hội tụ bị trội (@thm:mct-dominated) và tích chập (@prop:fub-convolution-l1). Các hàm bậc thang trù mật trong $L^1$, và phép tịnh tiến liên tục trong không gian này (@thm:lsp-dense, @prop:lsp-translation). @sec:volt-first-kind dùng các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc).

@sec:volt-weak dùng hàm gamma và hàm beta của N5 (@prop:gz-beta-gamma). @sec:volt-paley-wiener dùng các đại số Banach từ N7 (@lem:gelf-character-norm, @prop:gelf-maximal), và từ N5 dùng định lý Morera (@thm:cif-morera) cùng với nguyên lý acgumen (@thm:argp-argument-principle). @sec:volt-renewal cần một kết quả từ N8: một hàm khả tích được xác định bởi biến đổi Fourier của nó (@cor:ftr-injective). Hai bài tập dùng định lý đồng nhất (@thm:cif-identity) và nguyên lý bị chặn đều (@thm:baire-uniform-boundedness).

Các hàm nhận giá trị phức nếu bài viết không ghi “thực”. Các tích phân là tích phân Lebesgue, và hai hàm trong $L^1$ bằng nhau hầu khắp nơi được coi là một. Các định lý của N6 cho hàm thực được áp dụng cho phần thực và phần ảo. Trong chương này, thừa số $\lambda$ của phần mở đầu cuốn sách thuộc về nhân.
