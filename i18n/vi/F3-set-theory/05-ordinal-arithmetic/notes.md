---
title: Ghi chú
source: content/F3-set-theory/05-ordinal-arithmetic/notes.md
source_hash: "a57c2605"
translator: agent
reviewed_by: ""
---

## Lịch sử

Georg Cantor định nghĩa tổng và tích của các số siêu hạn của ông năm 1883, trong chính bài báo đã giới thiệu chúng [@cantor1883]. Trong bài báo đó ông viết số nhân ở bên trái. Các trình bày sau này của ông đảo ngược điều này. Phần thứ nhất của *Beiträge* năm 1895 định nghĩa tổng và tích của các kiểu thứ tự, với số bị nhân ở bên trái và số nhân ở bên phải, như trong chương này [@cantor1895]. Phần thứ hai, năm 1897, áp dụng chúng cho các số thứ tự của các tập được sắp thứ tự tốt [@cantor1897]. Các mục của nó về lớp số thứ hai, các số thứ tự đếm được, bàn về các lũy thừa $\gamma^\alpha$, dạng chuẩn trong cơ số $\omega$ của @thm:oar-cantor-normal-form, và các số epsilon. Ở đó Cantor chỉ ra $\varepsilon_0$ là số epsilon nhỏ nhất.

Gerhard Gentzen chứng minh năm 1936 rằng số học của các số tự nhiên là nhất quán [@gentzen1936]. Chứng minh của ông dùng quy nạp siêu hạn tới $\varepsilon_0$. Điều này cho các số thứ tự dưới $\varepsilon_0$ một chỗ đứng trong logic. Bài báo năm 1944 của Reuben Goodstein nảy sinh từ công trình của Gentzen, và tiêu đề đầu tiên của nó là “A note on Gentzen's theorem” [@rathjen2015]. Paul Bernays phản biện nó, và nó được đăng với tên “On the restricted ordinal theorem” [@goodstein1944]. Định lý số thứ tự hạn chế nói rằng mỗi dãy giảm ngặt các số thứ tự dưới $\varepsilon_0$ là hữu hạn. Goodstein chứng minh nó tương đương với một phát biểu về các số tự nhiên, mà ngày nay được đọc là @thm:oar-goodstein.

Laurie Kirby và Jeff Paris chứng minh năm 1982 rằng số học Peano không chứng minh được định lý Goodstein [@kirby1982]. Chứng minh của họ dùng các mô hình không chuẩn của số học, và cùng bài báo đó giới thiệu trò chơi hydra, một phát biểu thứ hai thuộc loại này. Rathjen trình bày lịch sử và một chứng minh mới hơn [@rathjen2015]. Với dãy của 4, số hạng đầu tiên bằng $0$ là số hạng có chỉ số $3 \cdot 2^{402653211} - 3$ [@oeisa056193].

## Đi tiếp từ đây

Chương 6 định nghĩa tổng, tích và lũy thừa của các bản số. Chúng khác các phép toán của chương này: với tư cách bản số $1 + \aleph_0 = \aleph_0 + 1$, còn với tư cách số thứ tự $1 + \omega \ne \omega + 1$. Chương 8 tính độ đồng cuối của các số thứ tự dưới $\varepsilon_0$ từ dạng chuẩn của chúng, bằng gói `examples/F3/cnf`. Chương 10 gán cho mỗi tập một hạng, là một số thứ tự, và dùng số học của chương này để đặt các tập vào các tầng của chúng.

F2 bàn về số học Peano như một lý thuyết bậc nhất, cùng các mô hình của nó. Định lý Goodstein là một phát biểu về số tự nhiên đúng, theo chứng minh của chương này, mà số học Peano không chứng minh được.

## Sách khác

*Set Theory* của T. Jech [@jech2003, Chapter 2] trình bày số học số thứ tự và dạng chuẩn trong vài trang. *Set Theory* của K. Kunen [@kunen2011] và *Elements of Set Theory* của H. Enderton [@enderton1977] cũng trình bày số học số thứ tự.
