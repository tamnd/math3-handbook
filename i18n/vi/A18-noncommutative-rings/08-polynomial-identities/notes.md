---
title: "Ghi chú"
source: content/A18-noncommutative-rings/08-polynomial-identities/notes.md
source_hash: "7cfff734"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ý tưởng về một đồng nhất thức đa thức xuất hiện lần đầu vào thập niên 1920, trong một bài báo năm 1922 của M. Dehn về cơ sở của hình học xạ ảnh. Đồng nhất thức @eq:plyi-wagner của các ma trận $2 \times 2$ xuất hiện năm 1937 trong một bài báo của W. Wagner [@kassel2010].

Trong một bài báo năm 1941, A. G. Kurosh đặt ra những bài toán về vành có liên hệ với bài toán Burnside cho các nhóm tuần hoàn [@procesi2014b]. Vào cuối thập niên 1940, N. Jacobson, I. Kaplansky và J. Levitzki đã giải dạng bị chặn của bài toán Kurosh. Procesi phát biểu định lý của @sec:plyi-kaplansky dưới tên định lý Kaplansky. Ông liệt kê bài báo năm 1948 của Kaplansky, “Rings with a polynomial identity” (Các vành có một đồng nhất thức đa thức) [@procesi2014b].

S. A. Amitsur và J. Levitzki công bố định lý của hai ông vào năm 1950, với một chứng minh trực tiếp. Các chứng minh sau đó đến từ B. Kostant (1958), người dùng đối đồng điều của các đại số Lie, và từ R. G. Swan (1963), người dùng đồ thị. E. Formanek suy ra định lý từ định lý Cayley-Hamilton, và S. Rosset đưa ra một chứng minh ngắn với các biến Grassmann vào năm 1976 [@procesi2014]. @sec:plyi-amitsur-levitzki đi theo con đường của Rosset. Procesi đưa ra một chứng minh cùng loại với đồng nhất thức Cayley-Hamilton cho một ma trận trên một đại số Grassmann [@procesi2014, Section 2]. @exr:plyi-trails là bước đầu tiên của con đường của Swan.

W. Specht đặt ra bài toán cơ sở hữu hạn cho các đại số kết hợp vào năm 1950 [@drensky2026]. A. R. Kemer đã giải bài toán này trong đặc số $0$ [@drensky2026, Theorem 4.15]; bài báo của ông về tính chất cơ sở hữu hạn xuất hiện năm 1987. Những đa tạp đầu tiên không có cơ sở hữu hạn trong đặc số dương đến từ A. Belov vào năm 1999, và gần như cùng lúc từ A. V. Grishin trong đặc số $2$ và từ V. V. Shchigolev [@drensky2026, Section 9].

Belov và Kharitonov ghi năm 1958 cho định lý của Shirshov về độ cao [@belovkharitonov2012]. Procesi viết rằng vào thời đó, phương Tây không biết đến công trình của A. I. Shirshov [@procesi2014b]. Chứng minh cổ điển chỉ ra rằng các từ không $d$-phân tách được có độ cao bị chặn, tính theo các từ ngắn [@belovkharitonov2012, Section 1.1]. Bell, Drensky và Sharifi chứng minh bổ đề Shirshov theo một biến thể gần của con đường trong @sec:plyi-shirshov, qua các từ hồi quy đều và số từ con có cùng một độ dài. Ba ông theo một chứng minh của G. Pirillo [@belldrenskysharifi2013, Theorem 2.4].

Năm 1964, E. S. Golod và I. R. Shafarevich công bố công trình của hai ông, và Golod đã dựng các đại số nil của @thm:plyi-golod [@ershov2012, Theorem 2.4]. Golod cũng dựng những nhóm vô hạn, hữu hạn sinh và $p$-xoắn [@ershov2012, Theorem 2.5]. Ershov viết rằng các nhóm Golod-Shafarevich đã cho những phản ví dụ đầu tiên cho bài toán Burnside tổng quát [@ershov2012].

Vào cuối thập niên 1980, Amitsur đưa ra giả thuyết rằng $\sqrt[n]{c_n(A)}$ có giới hạn là một số nguyên với mỗi PI-đại số kết hợp $A$ trên một trường có đặc số $0$. A. Giambruno và M. Zaicev đã chứng minh điều này trong các bài báo năm 1998 và 1999 [@repovszaicev2020].

## Đi tiếp từ đây

Chương 9 nghiên cứu các đa thức tâm của $M_n(k)$ và chứng minh định lý Posner về các PI-đại số nguyên tố. Các câu hỏi mở về đa thức tâm và về các đồng nhất thức của đại số Lie nằm trong @sec:plyi-next.

## Sách khác

Bài tổng quan của Procesi [@procesi2014b] cho một lịch sử ngắn của lý thuyết. Bài tổng quan của Drensky [@drensky2026] bàn về bài toán cơ sở hữu hạn cho các đại số kết hợp, các đại số Lie và những đại số khác. Bài tổng quan của Ershov [@ershov2012] trình bày bất đẳng thức Golod-Shafarevich và các ứng dụng của nó trong lý thuyết nhóm. Belov và Kharitonov [@belovkharitonov2012] đưa ra các cận cho độ cao trong định lý Shirshov. Bài tổng quan của Kassel [@kassel2010] liên kết các đồng nhất thức đa thức với các đại số Hopf.

Mathlib có `FreeAlgebra.lift`, ánh xạ từ đại số tự do cho các giá trị của một đa thức. Mathlib có `Algebra.TensorProduct.tmul_mul_tmul`, định lý Cayley-Hamilton `Matrix.aeval_self_charpoly`, và `ExteriorAlgebra`. Mathlib không có đồng nhất thức đa thức và không có vành nguyên thủy [@mathlib2026].
