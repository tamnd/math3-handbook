---
title: "Ghi chú"
source: content/N24-integral-equations/09-wiener-hopf/notes.md
source_hash: "f265ffab"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương trình Milne có trước lý thuyết tổng quát. Năm 1921, Edward Milne nghiên cứu nhiệt độ trong các lớp ngoài của một ngôi sao [@milne1921]. Mười năm sau, Norbert Wiener và Eberhard Hopf công bố một bài báo dài mười một trang về một lớp phương trình tích phân kỳ dị [@wienerhopf1931]. Wiener nghiên cứu các quá trình ngẫu nhiên, còn Hopf nghiên cứu sự cân bằng bức xạ trong các ngôi sao [@kisil2021]. Những nghiên cứu đầu tiên về phương trình trên nửa đường thẳng, với ý tưởng phân tích thành nhân tử, là của hai ông [@eomwienerhopfequation2026]. Cuốn sách năm 1934 của Hopf viết về bức xạ [@hopf1934]. Ông Hopf này không phải là Heinz Hopf của phân thớ Hopf.

Vladimir Fock nghiên cứu các nhân chẵn giảm theo hàm mũ, trong một bài báo năm 1944 [@eomwienerhopfequation2026]. Định lý trong @sec:whop-krein lấy từ bài báo dài của Mark Krein, xuất bản bằng tiếng Nga năm 1958 và bằng tiếng Anh năm 1962 [@krein1962]. Bài báo này xét phương trình trong nhiều không gian hàm cùng một lúc [@eomwienerhopfequation2026]. Số vòng quấn rất dễ bị quên. Mục từ về phương pháp này trong Encyclopedia of Mathematics lúc đầu phát biểu sự phân tích thành nhân tử mà không nhắc đến số vòng quấn, và một lời bình ở phía dưới sửa lại điều này [@eomwienerhopf2026].

Kỹ thuật này cũng được chuyển sang các bài toán biên. Cuốn sách của Ben Noble về đề tài này ra đời năm 1958 [@noble1958]. Một bài toán thuộc loại này, sự nhiễu xạ bởi một nửa mặt phẳng, đã được giải sớm hơn nhiều bằng một phương pháp khác: Arnold Sommerfeld giải nó năm 1896 [@sommerfeld1896; @merzon2021]. Frank Spitzer tìm ra đồng nhất thức của ông cho các bước đi ngẫu nhiên năm 1956 [@spitzer1956]. Một năm sau, ông công bố một bài báo về phương trình Wiener-Hopf có nhân là một mật độ xác suất [@spitzer1957]. Các phương trình cắt trong @sec:whop-finite-section là một đề tài chính của cuốn sách của Israel Gohberg và Israel Feldman [@gohbergfeldman1974].

## Đi tiếp từ đây

Chương 10 có dạng rời rạc. Hàm $k(x - y)$ trở thành một ma trận $(a_{j-k})$ có vô hạn hàng, nửa đường thẳng trở thành các số 0, 1, 2, ..., và các nhân tử trở thành các chuỗi lũy thừa theo $z$ và theo $\frac1z$. Trong @sec:tplz-strong-szego, ta nghiên cứu định thức của các ma trận cắt.

Chương 11 tìm lại chỉ số $-\kappa$ một lần nữa, cho các ký hiệu chỉ liên tục. Ở đó không cần phép xấp xỉ trong @lem:whop-approximation, vì trên $L^2$, chuẩn của một toán tử có ký hiệu nhỏ là nhỏ. Trong các mục cuối của chương đó, chỉ số này có vị trí của nó giữa các định lý chỉ số.

Nếu ký hiệu là một ma trận, sự phân tích thành nhân tử có các chỉ số riêng như trong @sec:rhpr-matrix, và nói chung người ta không biết công thức nào dùng lôgarit mà cho được các nhân tử. Bài tổng quan [@kisil2021] mô tả các phương pháp gần đúng cho trường hợp này và nhiều ứng dụng.

## Sách khác

Cuốn [@gohbergfeldman1974] là một chuyên khảo về đề tài của chương này và dạng rời rạc của nó. Cuốn [@bottchersilbermann2006] có một chương về các toán tử tích phân Wiener-Hopf, và Chương 7 của cuốn này viết về phương pháp cắt hữu hạn. Cuốn [@noble1958] viết về kỹ thuật này cho các phương trình đạo hàm riêng. Hai cuốn [@paleywiener1934] và [@muskhelishvili1977] là những tài liệu kinh điển về hai công cụ của chương này, biến đổi Fourier trong một nửa mặt phẳng và bài toán bước nhảy. Về phương trình Milne và ý nghĩa vật lý của nó, hãy xem cuốn [@hopf1934] và tập bài giảng [@rutten2003]. Về bước đi ngẫu nhiên, hãy xem [@feller1971].

Trong Mathlib [@mathlib2026], `MeasureTheory.convolution` là tích chập, và `Real.fourier_mul_convolution_eq` nói rằng biến đổi Fourier biến tích chập thành tích. Bước chuyển từ các đặc trưng sang các phần tử nghịch đảo trong @thm:whop-wiener là `WeakDual.CharacterSpace.exists_apply_eq_zero`. Định lý Liouville là `Differentiable.apply_eq_apply_of_bounded`, và `ContinuousLinearMap.IsFredholm` định nghĩa các toán tử Fredholm. Mathlib không có phân tích Wiener-Hopf và không có định lý Krein trên nửa đường thẳng.
