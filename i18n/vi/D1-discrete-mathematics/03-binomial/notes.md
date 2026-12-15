---
title: Ghi chú
source: content/D1-discrete-mathematics/03-binomial/notes.md
source_hash: "b43f3713"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tam giác các hệ số nhị thức lâu đời hơn B. Pascal rất nhiều. Ở Ấn Độ, các bản chú giải những quy tắc làm thơ của Pingala, trong đó có bản của Halayudha vào thế kỷ thứ mười, đã dựng tam giác này để đếm các âm tiết dài và ngắn của một thể thơ. Ở Ba Tư, al-Karaji và sau đó Omar Khayyam đã biết nó vào khoảng năm 1000 đến 1100, và ở Trung Quốc, Jia Xian dùng nó vào thế kỷ mười một để khai căn. Yang Hui in nó năm 1261, và Zhu Shijie năm 1303. Ở châu Âu, nó xuất hiện trong sách in từ năm 1527. *Treatise on the arithmetical triangle* của Pascal, viết năm 1654 và in năm 1665, chứng minh cẩn thận các tính chất của tam giác và dùng nó cho các bài toán may rủi, và tam giác mang tên ông từ đó. [@knuth2011, Section 7.2.1.7] kể chi tiết lịch sử này.

Đẳng thức @thm:vandermonde mang tên A.-T. Vandermonde, người công bố nó năm 1772, nhưng Zhu Shijie đã phát biểu nó từ năm 1303. Tên gọi “gậy khúc côn cầu” thì mới có gần đây và đến từ hình dạng ở @fig:pascal-identities.

J. Bertrand đặt ra bài toán lá phiếu năm 1887 và giải nó bằng một hệ thức truy hồi. Cùng năm đó, D. Andre đưa ra một chứng minh trực tiếp bằng cách đếm các thứ tự kiểm phiếu xấu. Chứng minh bằng phản xạ ở Mục 5 thường được gọi là phương pháp phản xạ của Andre, nhưng [@renault2008] chỉ ra rằng lập luận của chính Andre dùng một hoán vị của các lá phiếu, không phải một phép phản xạ các đường đi. W. Feller biến nguyên lý phản xạ thành một công cụ chuẩn của xác suất [@feller1968, Chapter III], nơi nó được dùng cho các bước đi ngẫu nhiên.

E. Lucas chứng minh định lý ở Mục 6 trong một công trình dài năm 1878 [@lucas1878]. E. Kummer đã tìm ra năm 1852 một quy tắc liên quan: lũy thừa lớn nhất của $p$ chia hết $\binom{n}{k}$ là $p^c$, trong đó $c$ là số lần nhớ khi cộng $k$ và $n - k$ trong cơ số $p$. Hình mẫu ở @fig:sierpinski-pascal là tam giác Sierpinski, mang tên W. Sierpinski, người nghiên cứu nó năm 1915 như một đường cong có những tính chất kỳ lạ.

Các chặn của @prop:central-binomial-bounds và các số nguyên tố chia hết $\binom{2n}{n}$ bắt nguồn từ P. Chebyshev, người chứng minh năm 1852 rằng luôn có một số nguyên tố nằm giữa $n$ và $2n$. Năm 1932, P. Erdos tìm ra một chứng minh ngắn chỉ dùng hệ số nhị thức trung tâm và chặn của @exr:bin-primes-product. [@aigner2018, Chapter 2] trình bày chứng minh này.

## Đi tiếp từ đây

Chương 5 dùng các tổng đan dấu của Mục 3 cho nguyên lý bao hàm và loại trừ. Chương 7 xem các hệ số của $(1 + x)^n$ là trường hợp đầu tiên của hàm sinh; chương đó cũng đếm các số Catalan của Mục 5 theo nhiều cách khác. Chương 8 viết các lũy thừa thành tổng các hệ số nhị thức với các số Stirling, như Mục 2 đã làm với $j^2$. Chương 16 so sánh tốc độ tăng của giai thừa và lũy thừa, với các ước lượng giống như ở Mục 4. P1 Xác suất biến các hàng của @fig:binomial-rows thành phân phối nhị thức và chứng minh định lý de Moivre-Laplace. Nguyên lý phản xạ là một công cụ cơ bản cho các bước đi ngẫu nhiên trong P1, và định lý Lucas trở lại trong lý thuyết số và trong việc nghiên cứu các trường hữu hạn.

## Sách khác

[@graham1994, Chapter 5] là tài liệu tham khảo chuẩn cho các đẳng thức nhị thức, với nhiều đẳng thức hơn nữa và một phương pháp để tìm ra chúng. [@lovasz2003, Chapter 3] trình bày tam giác Pascal và đường đi trên lưới với cùng nhịp độ như chương này. [@stanley2012, Chapter 1] đặt các hệ số này vào tổ hợp liệt kê. [@feller1968, Chapter III] trình bày đường đi trên lưới, phép phản xạ và bài toán lá phiếu như một phần của xác suất.
