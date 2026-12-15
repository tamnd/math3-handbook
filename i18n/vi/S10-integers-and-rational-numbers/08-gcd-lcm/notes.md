---
title: "Ghi chú"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/notes.md
source_hash: "10125130"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp của Euclid nằm trong Quyển VII của bộ *Elements* (Cơ sở). Mệnh đề 1 dùng nó để xét xem hai số có “nguyên tố đối với nhau” không, tức là nguyên tố cùng nhau theo cách nói của ta. Mệnh đề 2 dùng nó để tìm “độ đo chung lớn nhất” của hai số, tức là ước chung lớn nhất của ta [@joyce1996d]. Euclid lấy số lớn trừ đi số nhỏ lặp đi lặp lại, như trong phần đầu của @sec:euclids-method.

::: note {for=history}
Bạn có biết? Phương pháp của Euclid cần nhiều bước với hai số đứng cạnh nhau trong dãy 1, 1, 2, 3, 5, 8, 13, 21, ... Mỗi số trong dãy này bằng tổng của hai số đứng trước nó. Hãy thử $\gcd(21, 13)$: mọi thương trừ thương cuối cùng đều bằng 1, và phương pháp cần 6 phép chia. Các hình vuông của @fig:gcl-squares với một hình chữ nhật 13 nhân 8 có cạnh 8, 5, 3, 2, 1 và 1.
:::

## Kiến thức này dẫn tới đâu

Chương 9 dùng ước chung lớn nhất để rút gọn các phân số âm về dạng tối giản, và dùng bội chung nhỏ nhất để cộng chúng. Ở S15, các khái niệm tương tự áp dụng cho biểu thức: nhân tử chung lớn nhất của $6x^2$ và $9x$ là $3x$. Ở F1, phương pháp của Euclid chạy ngược lại viết $\gcd(a, b)$ thành $a \times x + b \times y$ với các số nguyên $x$ và $y$. Điều này dẫn tới chứng minh của sự kiện về số nguyên tố ở Chương 7, và tới số học của các số dư.

## Sách tham khảo

Rusczyk và các đồng tác giả [@rusczyk2011] có nhiều bài toán về ước chung lớn nhất và bội chung nhỏ nhất, với xe buýt, bánh răng và gạch lát. Kodaira [@kodaira1992] dùng phân tích ra thừa số nguyên tố để tìm cả hai. Hardy và Wright [@hardy2008] trình bày phương pháp của Euclid và lý thuyết của nó để học sau này. Stillwell [@stillwell2010] đặt phương pháp của Euclid trong lịch sử của lý thuyết số. Van de Walle và các đồng tác giả [@vandewalle2019] bàn về cách dạy ước chung và bội chung bằng hình vẽ.
