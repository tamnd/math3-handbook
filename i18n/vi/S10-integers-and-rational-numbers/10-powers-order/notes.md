---
title: "Ghi chú"
source: content/S10-integers-and-rational-numbers/10-powers-order/notes.md
source_hash: "4361be67"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tích các thừa số bằng nhau đã có từ lâu. Quyển IX của bộ *Cơ sở* của Euclid nghiên cứu các số bắt đầu từ 1 và mỗi lần tăng gấp đôi: 1, 2, 4, 8, và cứ thế. Một số hoàn hảo là một số bằng tổng các ước của nó khác chính nó. Mệnh đề 36 nói rằng nếu tổng $1 + 2 + 4 + \cdots$ của các số như vậy là một số nguyên tố, thì số nguyên tố này nhân với số cuối cùng của dãy là một số hoàn hảo [@joyce1996b]. Chẳng hạn, $1 + 2 + 4 = 7$ là số nguyên tố, và $7 \times 4 = 28 = 1 + 2 + 4 + 7 + 14$.

Cách viết ngắn gọn ra đời muộn hơn nhiều. Trong một thời gian dài, người ta dùng chữ hoặc các ký hiệu riêng của mình cho bình phương và lập phương. René Descartes viết $a^{3}$ và $a^{4}$ với số mũ nhỏ đặt cao trong cuốn *Hình học* năm 1637 của ông, nhưng ông vẫn thường viết $aa$ thay cho $a^{2}$ [@cajori1928]. Cách viết số mũ đặt cao sau đó lan rộng qua sách của những người đọc ông.

::: note {for=history}
Bạn có biết? $2^{10} = 1024$ gần với $10^{3} = 1000$. Vì vậy mỗi 10 lần gấp đôi thì nhân lên khoảng 1000 lần. Sau 20 giờ, các tế bào ở phần mở đầu có số lượng $2^{20} = 1{,}048{,}576$, khoảng một triệu. Đây là lý do bộ nhớ máy tính có các kích thước như 1024 và 1,048,576.
:::

## Kiến thức này dẫn tới đâu

Chương 11 đặt các số hữu tỉ lên hai trục và tìm độ dài và diện tích trong toàn mặt phẳng, chẳng hạn diện tích $3^{2} = 9$ của một hình vuông cạnh 3. S15 mở rộng lũy thừa tới số mũ 0 và số mũ âm, với $a^{0} = 1$ và $a^{-n} = \tfrac{1}{a^{n}}$ khi $a$ khác 0, và chứng minh các quy tắc $a^{m} \times a^{n} = a^{m + n}$ và $(a^{m})^{n} = a^{m \times n}$. S15 cũng viết các số đo lớn và nhỏ dưới dạng ký hiệu khoa học, như $3 \times 10^{8}$ mét trên giây. Thứ tự thực hiện các phép tính được dùng trong mọi cuốn sách sau, và trong mọi chương trình máy tính làm tính số học.

## Sách tham khảo

Wu [@wu2020] coi thứ tự thực hiện các phép tính là một quy ước, và giải thích vì sao cần quy ước đó. Kodaira [@kodaira1992] có nhiều bài tập với lũy thừa của số âm và với các biểu thức kết hợp bốn phép tính. Rusczyk và các đồng tác giả [@rusczyk2011] đưa ra các bài toán về lũy thừa của 2 và của 10 và về các biểu thức dài. Van de Walle và các đồng tác giả [@vandewalle2019] bàn về những lỗi người học mắc phải với thứ tự thực hiện các phép tính và với số mũ.
