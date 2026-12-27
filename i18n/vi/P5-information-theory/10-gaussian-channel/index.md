---
title: "Entropy vi phân và kênh Gauss"
source: content/P5-information-theory/10-gaussian-channel/index.md
source_hash: "dd3cb21e"
translator: agent
reviewed_by: ""
---

Micrô, ăng ten và nhiệt kế không đưa ra các chữ cái. Chúng đưa ra các số thực, và mỗi số bị cộng thêm một sai số ngẫu nhiên nhỏ. Cho đến nay, các bảng chữ cái của ta đều hữu hạn. Chương này chuyển lý thuyết đó sang các số thực.

@fig:gchn-channel cho thấy điều gì xảy ra với một dãy số như vậy trên đường đi.

::: figure fig:gchn-channel {fig=p5-gchn-channel width=1.0}
Kênh tại 40 vị trí liên tiếp. Trên: các số được gửi đi. Giữa: nhiễu. Dưới: tổng của chúng, và đây là tất cả những gì bên nhận nhìn thấy. Tín hiệu được lấy ngẫu nhiên từ một phân phối chuẩn có phương sai 4, còn nhiễu từ một phân phối chuẩn có phương sai 1.
:::

Thoạt nhìn, dường như không có cách nào làm được. Một số thực có vô hạn chữ số, nên một số không có nhiễu có thể mang cả một thư viện. Hai điều cứu chúng ta. Nhiễu che khuất mọi chữ số sau vài chữ số đầu tiên. Và bên gửi có công suất hữu hạn, nên các chữ số đầu tiên cũng không thể lớn. Giữa hai giới hạn này, chỉ còn lại một số hữu hạn bit.

Nếu nhiễu có phân phối chuẩn thì có một công thức ngắn cho số bit này: $C = \frac12 \log(1 + \frac PN)$ bit cho mỗi số được gửi. Ở đây $P$ là công suất của tín hiệu và $N$ là công suất của nhiễu. Công thức này là của Shannon, và các kỹ sư dùng nó để so sánh các đường truyền vô tuyến và các modem.

Chương này đi theo ba bước. Trước hết, ta định nghĩa một entropy cho các mật độ và tìm phân phối có entropy lớn nhất. Sau đó ta chứng minh định lý mã hóa và phần đảo của định lý này cho nhiễu chuẩn. Cuối cùng, ta chia một công suất cho nhiều kênh, chuyển từ các số sang các tín hiệu trong một dải tần, và xét tổng của các biến độc lập.

## Mục tiêu

Sau chương này bạn có thể:

- tính entropy vi phân của một mật độ, và nói được ý nghĩa của nó đối với một giá trị làm tròn;
- chứng minh rằng phân phối chuẩn có entropy lớn nhất với một mômen bậc hai cho trước;
- tính dung lượng của một kênh có nhiễu chuẩn và có giới hạn công suất, và chứng minh cả hai nửa của định lý mã hóa cho kênh đó;
- chia một công suất cho nhiều kênh bằng phép rót nước (water-filling);
- tìm số bit lớn nhất trong một giây cho một dải tần, và năng lượng nhỏ nhất cho một bit;
- chặn entropy của một tổng các biến độc lập.

## Kiến thức cần có

Chương 1: @def:entr-entropy. Chương 2: @def:mutu-divergence, @thm:mutu-nonnegative, @def:mutu-information, @eq:mutu-mean-divergence. Chương 8: @def:cnvs-code, @def:cnvs-achievable, @thm:cnvs-weak-converse, @thm:cnvs-strong-converse. Chương 9: @def:ccth-density, @cor:ccth-real-output. P1: @def:density, @prop:rv-density-facts, @thm:lotus, @def:joint-density, @prop:jd-marginal-density, @thm:jd-lotus, @thm:convolution-density, @ex:jd-normal-sum, @prop:jd-functions-independent, @def:normal-law, @prop:cl-standard-normal-moments, @thm:normal-affine, @def:exponential-law, @thm:expectation-product-independent, @thm:variance-of-sum, @prop:mgf-normal, @ex:gf-mgf-moments, @thm:mgf-uniqueness, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:union-bound, @thm:clt-mgf. Các bài tập còn dùng @def:bivariate-normal và @prop:jd-bivariate-normal. N1: @thm:intermediate-value.

Hàm $\log$ có cơ số 2, và $\ln$ là lôgarit tự nhiên, nên $\log e = 1.443$. Ta viết $h(X)$, với một biến ngẫu nhiên, cho entropy của một mật độ. Entropy nhị phân $h(p)$ của một số $p$ không xuất hiện trong chương này. Các chữ $P$ và $N$ là các công suất, còn $\mathbb{P}$ là xác suất.

Các chương trình nằm trong `examples/P5/gaussian/`.
