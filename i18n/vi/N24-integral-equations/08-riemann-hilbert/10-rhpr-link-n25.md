---
title: "Liên kết: phương trình vi phân"
source: content/N24-integral-equations/08-riemann-hilbert/10-rhpr-link-n25.md
source_hash: "d2710bde"
translator: agent
reviewed_by: ""
---

Mục này nối chương với các ánh xạ bảo giác và với hai tập dự kiến. Không có phần nào về sau phụ thuộc vào mục này. Các khẳng định về phương trình vi phân được phát biểu bằng lời và không có chứng minh.

## Ánh xạ bảo giác {#sec:rhpr-link-conformal link=N5}

[[riemann-mapping-theorem|Định lý ánh xạ Riemann]] của N5 (@thm:rmt-riemann-mapping) nói rằng một miền đơn liên $U \ne \mathbb{C}$ có một ánh xạ bảo giác lên hình tròn đơn vị. Đối với miền trong $D$ của đường cong $\Gamma$, ánh xạ này là nghiệm của một bài toán thuộc loại của @sec:rhpr-hilbert. Cho $0 \in D$ và cho $f \colon D \to \mathbb{D}$ là ánh xạ có $f(0) = 0$. Hàm $\frac{f(z)}{z}$ không có không điểm trong $D$, nên nó có một lôgarit $w$ trong $D$. Khi tiến ra biên, $|f| \to 1$. Vậy
$$ \operatorname{Re} w(t) = -\log |t| \qquad (t \in \Gamma) . $$ {#eq:rhpr-map}
Đây là bài toán Hilbert cho $D$ với $\lambda = 1$. Phần thực của $w$ là nghiệm của một bài toán Dirichlet, và hằng số ảo tự do làm hình tròn quay. Ngược lại, ánh xạ $f$ chuyển mỗi bài toán Hilbert từ $D$ sang hình tròn, và do đó @thm:rhpr-hilbert cho số đếm đối với $D$. Lập luận này cần $f$ và ánh xạ ngược của nó có đạo hàm liên tục Hölder đến tận biên. Với một đường cong thuộc lớp $C^2$, đây là một định lý của Kellogg mà ta không chứng minh. Nếu $D$ khác xa một hình tròn, thì người ta giải bài toán Dirichlet bằng một phương trình tích phân, như trong Chương 5.

## Phương trình có đơn đạo cho trước {#sec:rhpr-link-monodromy}

Xét một hệ $y'(z) = A(z) y(z)$ gồm $N$ phương trình vi phân tuyến tính, trong đó các phần tử của $A$ là các hàm hữu tỉ có các cực điểm $a_1, \ldots, a_p$. Nếu ta theo dõi một cơ sở nghiệm khi đi một vòng quanh một cực điểm $a_j$, thì ta trở lại với một cơ sở khác. Cơ sở này là cơ sở ban đầu nhân với một ma trận hằng khả nghịch $M_j$. Các ma trận này là *đơn đạo* của hệ. Riemann đã nghiên cứu trường hợp $N = 2$ với ba cực điểm, và năm 1900 Hilbert nêu câu hỏi ngược lại [@hilbert1902b]: cho trước các điểm và các ma trận, hãy tìm hệ phương trình.

Con đường dẫn đến @sec:rhpr-matrix như sau. Ta vẽ một đường cong kín $\Gamma$ đi qua $a_1, \ldots, a_p$. Ở phía trong, ta tìm một ma trận $Y$ gồm các nghiệm, và ở phía ngoài ta tìm một ma trận khác, sao cho trên cung giữa hai điểm kề nhau, ma trận ở phía trong bằng ma trận ở phía ngoài nhân với một ma trận hằng $G$. Như trong @eq:rhpr-fik, hằng số này đứng bên phải. Khi đi quanh một điểm, ta cắt qua hai cung, và hai hằng số ứng với chúng cho $M_j$. Vậy ẩn hàm $Y$ là nghiệm của một bài toán có hệ số ma trận, và hệ số này là hằng số trên mỗi cung và có bước nhảy tại mỗi $a_j$. Các bước nhảy được xử lý như trong @sec:rhpr-arcs. Nếu đã tìm được $Y$, thì $Y' Y^{-1}$ có cùng giới hạn từ hai phía, vì các ma trận hằng triệt tiêu nhau. Vậy đó là một hàm hữu tỉ, và hàm này là $A$. Đây là con đường của Plemelj [@plemelj1908a]. Tập dự kiến Phương trình vi phân và sai phân trong miền phức trình bày chi tiết. Các chỉ số riêng quyết định $A$ có loại cực điểm nào.

## Tham số lớn {#sec:rhpr-link-painleve}

Bài toán @eq:rhpr-fik mô tả các đa thức trực giao. Một bài toán tương tự mô tả các nghiệm của một số phương trình sóng phi tuyến. Ở đó, biến không gian và thời gian là các tham số trong bước nhảy. Các phương trình Painlevé, gồm sáu phương trình vi phân phi tuyến cấp hai, cũng có những bài toán như vậy. Trong tất cả các trường hợp này, ta đọc được nghiệm của phương trình từ hệ số thứ nhất của $\Phi$ tại $\infty$.

Điều này có ích vì đối với bài toán Riemann-Hilbert đã có một lý thuyết khi tham số lớn. Trong phương pháp có bước cuối là @thm:rhpr-small-norm, ta được các công thức khi $n$, $x$ hoặc $t$ lớn, kèm theo một cận cho sai số. Nhờ phương pháp này, Jinho Baik, Percy Deift và Kurt Johansson đã tìm ra phân phối của độ dài dãy con tăng dài nhất của một hoán vị ngẫu nhiên [@baikdeiftjohansson1999]. Tập dự kiến Phương trình Painlevé và bài toán Riemann-Hilbert bắt đầu từ Mục 8.8 và Mục 8.9.
