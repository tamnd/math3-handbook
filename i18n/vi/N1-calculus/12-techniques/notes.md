---
title: Ghi chú
source: content/N1-calculus/12-techniques/notes.md
source_hash: "0bb9dc26"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gottfried Wilhelm Leibniz và Johann Bernoulli đã viết về việc tích phân các hàm hữu tỉ vào các năm 1702 và 1703. Họ tách mẫu số thành các thừa số và phân thức thành các phân thức đơn giản, như trong @thm:partial-fractions. Leibniz nghi ngờ rằng $x^4 + a^4$ có thể tách thành các thừa số bậc hai thực, và ông coi đó là dấu hiệu cho thấy một số hàm hữu tỉ cần những hàm siêu việt mới. Thực ra $x^4 + a^4 = (x^2 + \sqrt 2 a x + a^2)(x^2 - \sqrt 2 a x + a^2)$. Câu hỏi được giải quyết khi Euler và sau đó Gauss chứng minh rằng mỗi đa thức thực tách được thành các thừa số thực bậc 1 và bậc 2.

John Wallis tìm ra tích của mình vào năm 1656 trong *Arithmetica Infinitorum* [@wallis1656]. Ông biết diện tích dưới $(1 - x^2)^n$ với các số nguyên $n$, tức là các $W_{2n+1}$ của chúng ta, và ông muốn tìm diện tích của một phần tư hình tròn, tức là trường hợp $n = \frac12$. Ông đoán giá trị bằng phép nội suy giữa các trường hợp đã biết, không có chứng minh theo nghĩa của chúng ta. Tích của ông là tích vô hạn đầu tiên cho $\pi$ chỉ dùng các số hữu tỉ.

Leonhard Euler chứng minh trong một bài báo viết năm 1734 rằng $H_n - \ln n$ dần tới một hằng số, và ông tính hằng số đó tới năm chữ số thập phân [@euler1740]. Về sau ông dùng phép so sánh một tổng với một tích phân để tính nhiều hằng số như vậy. Đến nay vẫn chưa biết $\gamma$ có phải là số hữu tỉ hay không. [@havil2003] kể câu chuyện về $\gamma$. Colin Maclaurin phát biểu tiêu chuẩn tích phân trong *Treatise of Fluxions* năm 1742, và Augustin-Louis Cauchy cho nó dạng của @thm:integral-test.

Euler tìm ra hàm gamma trong hai bức thư gửi Christian Goldbach vào các năm 1729 và 1730. Ban đầu ông viết nó dưới dạng một tích vô hạn, rồi sau đó dưới dạng một tích phân, gần với @eq:tech-gamma [@davis1959]. Adrien-Marie Legendre đặt cho nó tên gọi và chữ cái $\Gamma$ vào đầu thế kỷ 19.

Abraham de Moivre nghiên cứu các hệ số nhị thức cho các câu hỏi về may rủi. Khoảng năm 1730 ông nhận thấy $n!$ gần với $C \, n^{n + 1/2} e^{-n}$ với một hằng số $C$ mà ông tính ra dưới dạng một con số [@oconnor2004m]. James Stirling, trong cùng những năm đó, trong *Methodus Differentialis* năm 1730, tìm ra rằng $C = \sqrt{2\pi}$ [@stirling1730]. Sau đó De Moivre dùng công thức này để xấp xỉ luật nhị thức bằng đường cong $e^{-x^2/2}$. Pierre-Simon Laplace tính $\int e^{-x^2} \, dx = \sqrt \pi$ trong một công trình năm 1774 về xác suất [@laplace1986], và luật chuẩn trở thành một đối tượng trung tâm của xác suất.

## Đi tiếp từ đây

Chương 13 tính các tích phân không có nguyên hàm dưới dạng biểu thức đóng, chẳng hạn $\int_0^1 e^{-x^2} \, dx$, bằng các quy tắc số và các chặn sai số. Các hình thang trong chứng minh của @thm:stirling trở lại ở đó dưới dạng công thức hình thang. Chương 14 chứng minh phép lấy đạo hàm dưới dấu tích phân cho các họ tổng quát hơn, bằng hội tụ đều. Chương 15 đưa ra các chuỗi Taylor sinh ra các chuỗi tiệm cận cho $H_n$ và cho $\ln n!$, và công thức Euler và Maclaurin làm mịn @thm:integral-test thành một khai triển. Tập sách về giải tích phức tính các tích phân như $\int_0^\infty \frac{\sin x}{x} \, dx = \frac\pi2$ bằng thặng dư, và nghiên cứu $\Gamma$ như một hàm của biến phức. Tập sách về xác suất dùng @thm:gaussian-integral cho luật chuẩn và công thức Stirling cho định lý giới hạn trung tâm của luật nhị thức. Tập sách về độ đo và tích phân thay phần lớn các tích phân suy rộng bằng tích phân Lebesgue và biến các giới hạn của chương này thành một trường hợp của một định lý tổng quát.

## Sách khác

[@spivak2008, Chapter 19] trình bày phép tính tích phân bằng các công cụ sơ cấp, với phân thức đơn giản, nhiều phép đổi biến và tích Wallis trong các bài toán. [@abbott2015, Sections 8.3 and 8.4] xây dựng hàm gamma và chứng minh công thức Stirling theo phong cách của chương này. [@rudin1976, Chapter 8] chứng minh các tính chất chính của $\Gamma$ và công thức Stirling. [@hairer2008, Chapter II] theo chân Wallis, Euler và Stirling với các phép tính nguyên bản của họ. [@graham1994, Chapter 9] so sánh tổng với tích phân theo phong cách của @sec:tech-integral-test và đưa ra các chuỗi tiệm cận của $H_n$ và $n!$. [@stillwell2010] đặt tích Wallis và công trình của Euler vào bối cảnh lịch sử.
