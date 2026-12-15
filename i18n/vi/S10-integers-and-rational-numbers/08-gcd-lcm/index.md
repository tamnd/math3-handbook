---
title: "Ước chung lớn nhất và bội chung nhỏ nhất"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/index.md
source_hash: "73269349"
translator: agent
reviewed_by: ""
---

Một nền nhà dài 18 đơn vị và rộng 12 đơn vị. Bạn muốn lát nó bằng các viên gạch vuông bằng nhau, và bạn không muốn cắt viên gạch nào. Những viên gạch nào dùng được, và viên lớn nhất là viên nào? Một viên gạch cạnh 4 vừa với chiều rộng 12, nhưng không vừa với chiều dài 18, như @fig:gcl-opening cho thấy. Cạnh của viên gạch phải chia hết 18 và cũng phải chia hết 12. Các số chia hết cả hai số là 1, 2, 3 và 6. Vậy viên gạch lớn nhất có cạnh 6, và 6 viên gạch lát kín nền nhà.

::: figure fig:gcl-opening {fig=s10-gcl-opening width=0.9}
Bên trái: các viên gạch cạnh 6 lát kín nền nhà 18 nhân 12 mà không phải cắt. Bên phải: các viên gạch cạnh 4 vừa với chiều rộng nhưng không vừa với chiều dài, và còn thừa một dải.
:::

Đây là câu hỏi thứ hai. Xe buýt A rời bến cứ 4 phút một chuyến, và xe buýt B cứ 6 phút một chuyến. Cả hai cùng rời bến lúc 08:00. Khi nào chúng lại cùng rời bến lần tiếp theo? Các thời điểm của xe A là 4, 8, 12, 16, ... phút sau 08:00, và các thời điểm của xe B là 6, 12, 18, ... phút sau 08:00. Thời điểm đầu tiên có trong cả hai danh sách là 12. Vậy lần tiếp theo chúng cùng rời bến là lúc 08:12.

Câu hỏi thứ nhất hỏi số lớn nhất chia hết hai số. Câu hỏi thứ hai hỏi số nhỏ nhất mà cả hai số đều chia hết. Chương này đặt tên cho các số đó, chỉ ra ba cách tìm chúng, và dùng chúng cho phân số.

::: note {for=teachers}
Chương này định nghĩa ước chung lớn nhất và bội chung nhỏ nhất từ các danh sách, để ý nghĩa rõ ràng trước khi có bất kỳ phương pháp nào. Sau đó chương tìm chúng từ phân tích ra thừa số nguyên tố (Chương 7), và cuối cùng bằng phương pháp của Euclid dùng phép trừ và số dư. Phương pháp của Euclid là phương pháp mà máy tính dùng, và nó không cần phân tích ra thừa số. Mối liên hệ $\gcd(a, b) \times \operatorname{lcm}(a, b) = a \times b$ đi kèm một lý do từ các số mũ. Các lỗi hay gặp là lẫn lộn hai khái niệm, nghĩ rằng bội chung nhỏ nhất luôn là tích, và nghĩ rằng “nguyên tố cùng nhau” có nghĩa là “cả hai đều là số nguyên tố”. Chương này làm việc với các số tự nhiên. Các khái niệm tương tự cho số âm để dành cho những cuốn sách sau.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm các ước chung và ước chung lớn nhất của hai số, và xét xem hai số có nguyên tố cùng nhau không;
- rút gọn một phân số về dạng tối giản bằng ước chung lớn nhất;
- tìm các bội chung và bội chung nhỏ nhất của hai số, và dùng nó để tìm mẫu số chung;
- tìm ước chung lớn nhất và bội chung nhỏ nhất từ phân tích ra thừa số nguyên tố, và dùng $\gcd(a, b) \times \operatorname{lcm}(a, b) = a \times b$;
- tìm ước chung lớn nhất của hai số bằng phương pháp của Euclid.

## Trước khi bắt đầu

Bạn cần [[factorization-into-primes|phân tích ra thừa số nguyên tố]] từ Chương 7. Bạn cũng cần ước, bội, phép chia có dư, và các phân số bằng nhau từ những cuốn sách trước. Trong chương này, “số” có nghĩa là một số tự nhiên lớn hơn 0, trừ khi bài viết nói khác.
