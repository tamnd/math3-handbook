---
title: "Phương trình Wiener-Hopf"
source: content/N24-integral-equations/09-wiener-hopf/index.md
source_hash: "b53775eb"
translator: agent
reviewed_by: ""
---

Một hạt xuất phát từ một điểm $x > 0$ của một đường thẳng. Tại mỗi điểm mà hạt đến, nó dừng lại với xác suất $\frac14$. Nếu không dừng, hạt nhảy sang trái hoặc sang phải một khoảng ngẫu nhiên có mật độ $\frac12 e^{-|t|}$. Nếu hạt rơi vào một điểm nhỏ hơn 0, thì hạt bị mất. Số trung bình các điểm $\ge 0$ mà hạt đến, kể cả điểm xuất phát, thỏa mãn
$$ u(x) = 1 + \frac38 \int_0^\infty e^{-|x - y|} \, u(y) \, dy , \qquad x > 0 . $$
Nếu không có mép tại 0, thì câu trả lời là hằng số 4. Khi có mép, câu trả lời là $u(x) = 4 - 2e^{-x/2}$. Ta tìm hàm này bằng cách nào? Và vì sao giá trị tại mép đúng bằng căn bậc hai của giá trị ở xa?

::: figure fig:whop-edge {fig=n24-whop-edge width=0.8}
Nghiệm $u(x) = 4 - 2e^{-x/2}$ của phương trình với $\lambda = \frac38$, và giới hạn 4 của nó (nét đứt). Tại mép, giá trị là 2. Cứ thêm độ dài 2 thì hiệu giảm $e$ lần.
:::

Trên cả đường thẳng, một phương trình có nhân $k(x - y)$ là dễ: biến đổi Fourier đưa nó về phép chia cho một hàm, gọi là ký hiệu. Trên nửa đường thẳng, cách này không dùng được, vì phương trình không nói gì về các điểm $x < 0$. Năm 1931, Norbert Wiener và Eberhard Hopf tìm ra một cách để vượt qua khó khăn này. Họ viết ký hiệu thành tích của hai hàm, một hàm chỉnh hình ở phía trên đường thẳng thực và một hàm chỉnh hình ở phía dưới. Đây là bài toán Riemann-Hilbert của Chương 8, với một đường thẳng thay cho đường tròn.

Như trong Chương 8, một số vòng quấn quyết định mọi việc. Nếu đường cong của ký hiệu không quay quanh 0, thì phương trình có đúng một nghiệm với mỗi vế phải, trong mỗi không gian $L^p$. Nếu đường cong quay quanh 0, thì phương trình thuần nhất có nghiệm khác 0, hoặc vế phải phải thỏa mãn các điều kiện. Số nghiệm độc lập hay số điều kiện chính là số vòng quay.

Cùng ý tưởng ấy giải được những bài toán mà thoạt nhìn không giống phương trình tích phân. Ta tính thông lượng nhiệt tại một điểm mà ở đó hai điều kiện biên gặp nhau, và ánh sáng ở mép của một ngôi sao. Trong @sec:whop-finite-section, ta cắt nửa đường thẳng tại một điểm $T$, như một máy tính buộc phải làm, và hỏi khi nào thì việc này an toàn.

## Mục tiêu

Sau chương này bạn có thể:

- tìm ký hiệu của một nhân, và nói được phương trình trên cả đường thẳng có nghiệm với mỗi vế phải hay không;
- phân tích một ký hiệu thành nhân tử bằng các không điểm và cực điểm của nó, bằng một lôgarit, hoặc bằng một phép biến đổi Fourier nhanh;
- nói được một phương trình Wiener-Hopf có bao nhiêu nghiệm, và vế phải phải thỏa mãn những điều kiện nào;
- viết ra nhân giải, và các giá trị của nghiệm tại mép và ở xa mép;
- chuyển một phương trình có ký hiệu hữu tỉ thành một bài toán biên cho một phương trình vi phân;
- giải một bài toán biên có hai loại điều kiện biên bằng kỹ thuật của Wiener và Hopf;
- giải phương trình Milne, và tính hằng số Hopf bằng hai cách;
- nói được khi nào các phương trình trên $(0, T)$ cho nghiệm trên nửa đường thẳng khi qua giới hạn.

## Kiến thức cần có

Từ tập này bạn cần @sec:volt-paley-wiener, với đại số gồm một khối lượng điểm và $L^1(0, \infty)$ (@lem:volt-half-plane, @lem:volt-characters), và số vòng quấn của một hàm trên một đường cong kín (@def:rhpr-index, @prop:rhpr-index).

Từ N7 bạn cần lý thuyết các đại số Banach giao hoán (@thm:gelf-transform, @prop:gelf-maximal, @thm:gelf-wiener) và định lý ánh xạ mở (@thm:omap-open-mapping). Bạn cũng cần các toán tử compact và các toán tử Fredholm (@prop:fred-ideal, @def:fred-operator, @def:fred-index, @prop:fred-open) và một kết quả về chuẩn của $L^p$ (@prop:refl-holder-norm). Từ N8 bạn cần biến đổi Fourier trên $L^1$ và $L^2$ (@thm:ftr-riemann-lebesgue, @thm:ftr-convolution, @prop:ftr-derivative, @thm:ftr-inversion, @cor:ftr-injective, @thm:plch-plancherel), và một kết quả về không gian Sobolev (@prop:tdis-sobolev-integer). Ở đó biến đổi Fourier được chuẩn hóa theo cách khác, và @rem:whop-transform cho phép đổi biến tương ứng.

Từ N6 bạn cần bất đẳng thức Young (@prop:lsp-young-convolution), các tập trù mật và các phép tịnh tiến trong $L^p$ (@thm:lsp-dense, @prop:lsp-translation). Từ N5 bạn cần các định lý Morera và Liouville (@thm:cif-morera, @thm:cif-liouville, @prop:cif-polynomial-growth). Các công cụ nhỏ hơn là định lý Weierstrass của N3 (@thm:sw-weierstrass) và định lý phân kỳ của N2 (@prop:green-flux-form). Một số bài tập còn dùng nguyên lý phản xạ và định lý đồng nhất của N5, cùng các kết quả của Chương 1 về phương trình Volterra.
