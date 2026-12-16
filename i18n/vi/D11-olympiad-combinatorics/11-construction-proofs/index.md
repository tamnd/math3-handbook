---
title: Xây dựng và thuật toán làm chứng minh
source: content/D11-olympiad-combinatorics/11-construction-proofs/index.md
source_hash: "5b5270d3"
translator: agent
reviewed_by: ""
---

Đặt $n$ quân xe lên một bàn cờ $n \times n$, mỗi hàng một quân và mỗi cột một quân. Có một khối vuông nào đó của bàn cờ không chứa quân xe nào. Ta có thể làm cho khối trống lớn đến mức nào trong mọi trường hợp? Bài 2 của kỳ thi Olympic năm 2014 hỏi $k$ lớn nhất sao cho mỗi bàn cờ như vậy có một hình vuông $k \times k$ trống. @fig:cons-opening cho thấy hai nửa của câu trả lời, $k = \lfloor \sqrt{n - 1} \rfloor$. Bên trái, một phép đếm tìm ra một hình vuông $3 \times 3$ trống trên một bàn cờ có 10 quân xe. Bên phải, 9 quân xe được đặt sao cho mọi hình vuông $3 \times 3$ đều chứa một quân.

::: figure fig:cons-opening {fig=d11-cons-opening}
Trái: 10 quân xe trên một bàn cờ $10 \times 10$. Ba hàng tô đậm chứa quân xe của cột thứ nhất. Chín cột còn lại chia thành ba khối, mỗi khối ba cột, và hai quân xe còn lại của các hàng này bỏ sót một khối, nên hình vuông $3 \times 3$ màu sẫm là trống. Phải: 9 quân xe với quân xe của hàng $3i + j$ nằm ở cột $3j + i$. Mọi hình vuông $3 \times 3$ đều chứa một quân xe, và hình vuông trống lớn nhất, được tô đậm, là $2 \times 2$.
:::

Nhiều bài toán Olympic hỏi giá trị lớn nhất hoặc nhỏ nhất của một đại lượng nào đó, hoặc hỏi một đối tượng có tồn tại hay không. Khi đó một câu trả lời đầy đủ gồm hai phần. Phần thứ nhất là một chứng minh rằng không đối tượng nào làm tốt hơn câu trả lời. Phần thứ hai là một đối tượng đạt được câu trả lời. Chương này nói về phần thứ hai. Một đối tượng được xây dựng theo một quy tắc: bằng quy nạp từ một đối tượng nhỏ hơn, bằng lựa chọn tốt nhất ở mỗi bước, hoặc bằng một thủ tục mà ta chứng minh được là kết thúc.

Mục 1 cho thấy cận và ví dụ khớp với nhau như thế nào, với các quân vua trên bàn cờ và các quân xe của năm 2014. Mục 2 xây dựng các đối tượng bằng quy nạp: mã Gray, liệt kê mọi từ nhị phân sao cho hai từ kề nhau khác nhau ở một vị trí, và các dãy de Bruijn, mà ta nhận được từ một chu trình Euler. Mục 3 đưa ra các lựa chọn tham lam, với phân số Ai Cập và đồng xu. Mục 4 chứng minh sự tồn tại bằng thuật toán: sáu cái hộp của kỳ thi Olympic năm 2010 và các lá bài của kỳ thi Olympic năm 2000. Mục 5 tìm các ví dụ chặt cho tam giác Nhật Bản của năm 2023 và các viên đá của năm 2018.

## Mục tiêu

Học xong chương này, bạn có thể:

- tách một bài toán cực trị thành một cận và một ví dụ, và kiểm tra rằng hai phần khớp nhau;
- xây dựng các đối tượng bằng quy nạp, và liệt kê các từ nhị phân thành một mã Gray hoặc một dãy de Bruijn;
- dùng một quy tắc tham lam, chứng minh rằng nó đúng, hoặc tìm một trường hợp nó thất bại;
- viết một thủ tục xây dựng một đối tượng, và chứng minh rằng nó kết thúc với đối tượng mà bạn muốn;
- tìm các ví dụ chặt cho các bài toán Olympic có câu trả lời là một công thức theo $n$.

## Kiến thức cần có

Bạn cần [[proof-by-induction|quy nạp]] và [[strong-induction|quy nạp mạnh]], [[pigeonhole-principle|nguyên lý chuồng bồ câu]], và các đơn biến của Chương 3, với thứ tự từ điển của @def:mono-lex. Từ D1 bạn cần [[hypercube-graph|đồ thị siêu lập phương]] $Q_d$ của @def:graph-hypercube, [[eulerian-circuit|chu trình Euler]] cùng định lý Euler (@thm:euler-trail) và thuật toán Hierholzer (@alg:hierholzer), và [[greedy-coloring|tô màu tham lam]] của @alg:greedy-coloring. Mục 2 dùng đồ thị có mũi tên, và ta đưa ra các định nghĩa ở đó.
