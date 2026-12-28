---
title: "Các phương pháp số: rời rạc hóa Nyström và các phương pháp đa cực nhanh"
source: content/N24-integral-equations/12-numerical-methods/index.md
source_hash: "dc97721a"
translator: agent
reviewed_by: ""
---

Ít phương trình tích phân có nghiệm mà ta viết ra được. Máy tính chỉ cần các tổng. Nếu một công thức cầu phương thay tích phân bằng một tổng trên $n$ điểm, thì phương trình tích phân trở thành $n$ phương trình tuyến tính, và máy tính nào cũng giải được các phương trình này. Ta đã làm như vậy trong Chương 1 với các ngọn đèn, trong Chương 2 với định thức và trong Chương 5 với một thế vị trong một elip. Mỗi lần, ta in các kết quả ra và tin vào chúng.

Chương này cho biết khi nào sự tin cậy ấy là đúng. Phương pháp dùng các tổng mang tên E. J. Nyström, người đã mô tả nó năm 1930 [@nystrom1930]. Điều bất ngờ đầu tiên của phương pháp là các tổng không hội tụ theo chuẩn tới toán tử tích phân, ngay cả với các công thức cầu phương tốt nhất. Tuy vậy, các nghiệm vẫn hội tụ. Mục 3 tìm ra tính chất làm cho điều này đúng, và các Mục 4 đến 6 tìm ra tốc độ. Với dữ kiện trơn trên một đường cong kín, sai số giảm nhanh hơn mọi lũy thừa của $\frac1n$. Hình đầu tiên cho thấy ba chữ số từ 32 bước bằng nhau, và chín chữ số từ năm điểm.

Sau đó ta xem những gì có thể hỏng. Nếu nhân có một lôgarit, thì các trọng số phải tính đến lôgarit ấy. Nếu ta muốn biết thế vị ở sát đường cong, thì hàm lấy tổng có một đỉnh nhọn mà tổng không nhìn thấy. Nếu $n$ lớn, thì ma trận là ma trận đặc, và mỗi bước lặp của một phương pháp giải tốn $n^2$ phép toán. Lời giải cho khó khăn cuối cùng này là phương pháp đa cực nhanh của V. Rokhlin và L. Greengard [@rokhlin1985; @greengardrokhlin1987]. Phương pháp này cộng các thế vị của $N$ điện tích tại mọi vị trí của chúng trong một thời gian tăng như $N$.

Mọi bảng của chương này đều do hai gói Go tạo ra, `examples/N24/nystrom` và `examples/N24/multipole`. Các chứng minh cho cỡ của các sai số, và các bảng cho thấy các cỡ ấy là đúng.

::: figure fig:nyst-errors {fig=n24-nyst-errors width=0.72}
Sai số lớn nhất trên $[0, 1]$ của phương pháp trong @sec:nyst-opening, với công thức hình thang, công thức Simpson và các công thức Gauss, theo số nút. Thang thẳng đứng là thang lôgarit. Các công thức Gauss đạt tới độ chính xác của các số trong máy tính với bảy nút.
:::

## Mục tiêu

Sau chương này bạn có thể:

- chuyển một phương trình tích phân loại hai thành một hệ tuyến tính, và tìm nghiệm ở giữa các nút;
- giải thích vì sao các toán tử xấp xỉ không hội tụ theo chuẩn, và vì sao các nghiệm vẫn hội tụ;
- dự đoán sai số từ độ trơn của nhân và từ công thức cầu phương, đối với nghiệm và đối với định thức;
- chọn số nút trên một đường cong kín từ độ rộng của một dải trong mặt phẳng phức;
- giải một phương trình có lôgarit trong nhân, kể cả phương trình Symm loại một;
- xử lý một kỳ dị yếu bằng cầu phương theo tích và bằng một lưới phân bậc;
- tính thế vị tại một điểm ở sát đường cong;
- viết ra các khai triển đa cực và các khai triển địa phương cùng với các cận của sai số, và nói được vì sao phương pháp nhanh cần khoảng $N$ phép toán;
- so sánh phương pháp Nyström với các phương pháp chiếu, và nói được vì sao các phương pháp lặp cần ít bước lặp với các phương trình loại hai.

## Kiến thức cần có

Từ tập này bạn cần định lý luân phiên Fredholm cho các nhân liên tục, và định thức cùng với chuỗi của nó (@sec:fdet-alternative, @sec:fdet-series). @sec:nyst-periodic, @sec:nyst-logarithm và @sec:nyst-close dùng thế vị lớp kép và elip của Chương 5 (@sec:layr-double, @sec:layr-dirichlet). @sec:nyst-close còn cần thế vị của mật độ 1 (@lem:layr-gauss) và hai chương trình của Chương 6 (@alg:plem-near, @alg:plem-singular). @sec:nyst-logarithm còn dùng phương trình Symm trên một đường cong kín (@sec:siec-logarithm) và các phương trình kỳ dị yếu của @sec:volt-weak. Bạn có thể đọc @sec:nyst-method, @sec:nyst-convergence và @sec:nyst-rates sau Chương 2.

Từ N1 bạn cần công thức hình thang (N1 cũng dùng tên này) và công thức Simpson cùng với các sai số của chúng (@thm:trapezoidal-error, @thm:simpson-error, @prop:num-trapezoid-expansion). Từ N3 bạn cần định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli) và chuỗi Neumann (@prop:cmap-neumann). Từ N5 bạn cần công thức Cauchy, định lý Morera (@thm:cif-morera), chuỗi Taylor và chuỗi Laurent (@thm:laur-laurent). Từ N7 bạn cần định lý Banach-Steinhaus (@thm:omap-banach-steinhaus), định lý Pólya về cầu phương (@prop:omap-quadrature) và định lý luân phiên Fredholm (@thm:fred-alternative). @sec:nyst-projection còn cần lý thuyết Riesz và phổ của một toán tử compact (@thm:fred-riesz, @thm:fred-spectrum), các xích hạt nhân và miền giá trị (@prop:fred-chains, @exr:fred-riesz1918) và công thức Gelfand (@thm:sptr-gelfand).

Chuẩn $\lVert \cdot \rVert$ của một hàm là chuẩn cực đại, và chuẩn của một toán tử là chuẩn toán tử tương ứng. Một *công thức cầu phương* là một danh sách hữu hạn các nút khác nhau với các trọng số thực. Trong các Mục 5 đến 7, một hàm trên một đường cong kín là một hàm của tham số $t$ có chu kỳ $2\pi$. Chữ $n$ chỉ số nút hoặc số bước, còn $N$ là số nút trên một đường cong hoặc số điện tích.
