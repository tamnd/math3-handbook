---
title: "Lũy thừa nào? Lôgarit"
source: content/S18-exponentials-and-logarithms/07-logarithms/index.md
source_hash: "3e3227cb"
translator: agent
reviewed_by: ""
---

Một đám vi khuẩn nuôi cấy tăng gấp đôi mỗi giờ. Sau bao nhiêu giờ nó lớn gấp 10 lần? Sau 3 giờ nó lớn gấp 8 lần, và sau 4 giờ nó lớn gấp 16 lần. Vậy câu trả lời nằm giữa 3 và 4. Viết bằng ký hiệu, ta tìm số $x$ với $2^x = 10$. @fig:logd-opening cho thấy câu hỏi trên đồ thị của $y = 2^x$: đường cong đạt độ cao 10 ở đâu?

::: figure fig:logd-opening {fig=s18-logd-opening width=0.85}
Lũy thừa nào của 2 bằng 10? Đường cong $y = 2^x$ cắt đường thẳng $y = 10$ tại một điểm. Hoành độ của điểm đó nằm giữa 3 và 4, vào khoảng $3.32$. Số này là lôgarit $\log_2 10$.
:::

Các chương trước đã trả lời câu hỏi “$2^x$ bằng bao nhiêu?” với một số mũ $x$ cho trước. Chương này hỏi theo chiều ngược lại: với một kết quả cho trước, số mũ nào cho ra nó? Câu trả lời có một cái tên, lôgarit, và một ký hiệu, $\log_2 10$. Ta chứng minh rằng câu trả lời tồn tại và là duy nhất. Rồi ta làm quen với hai loại lôgarit có trên mọi máy tính bỏ túi, vẽ đồ thị của các lôgarit, và ước lượng lôgarit mà không cần máy tính.

::: note {for=teachers}
Mục 1 nhắc lại từ Chương 4 rằng $b^x = y$ có đúng một nghiệm khi $y > 0$. Mục này tìm các chữ số thập phân của nghiệm bằng một phép dò, và biến mỗi bước dò thành một phép so sánh các số tự nhiên. Mục 2 định nghĩa $\log_b y$ như một số mũ. Hãy nhấn mạnh câu “lôgarit là một số mũ”: nó làm mọi quy tắc về sau trở nên dễ. Mục 3 giới thiệu lôgarit thập phân và lôgarit tự nhiên, và chứng minh quy tắc đếm số chữ số. Mục 4 xem lôgarit như một hàm ngược, như trong S17, Chương 6. Mục 5 ước lượng lôgarit bằng tay và chứng minh rằng $\log_2 3$ là số vô tỉ. Các quy tắc lôgarit đến ở Chương 8, nên chương này cố ý tránh chúng.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. giải thích vì sao phương trình $b^x = y$ có đúng một nghiệm khi $b > 0$, $b \ne 1$ và $y > 0$, và không có nghiệm nào khi $y \le 0$;
2. tính các lôgarit như $\log_2 32$, $\log_3 \frac{1}{9}$ và $\log_{10} 0.001$ từ định nghĩa;
3. dùng các quy tắc $b^{\log_b y} = y$ và $\log_b b^x = x$;
4. dùng lôgarit thập phân và lôgarit tự nhiên trên máy tính bỏ túi, và tìm số chữ số của một lũy thừa lớn;
5. phác họa đồ thị của một hàm số lôgarit, cùng với tập xác định, tập giá trị và tiệm cận của nó;
6. kẹp một lôgarit giữa hai phân số mà không cần máy tính, và chứng minh rằng $\log_2 3$ không phải là một phân số.

## Kiến thức cần có

Từ Chương 3 bạn cần [[real-exponent|số mũ thực]], quy tắc thứ tự (@prop:rexp-order-real) và các quy tắc tính lũy thừa (@thm:rexp-laws). Từ Chương 4 bạn cần [[exp-function|hàm số mũ]] và tập giá trị của nó (@thm:expf-range). Từ Chương 6 bạn cần [[number-e|số e]] và [[natural-exponential|hàm mũ tự nhiên]]. Từ S17, Chương 6, bạn cần [[inverse-of-function|hàm số ngược]] của một hàm số [[one-to-one-function|đơn ánh]] và phép đối xứng qua đường thẳng $y = x$ (@thm:finv-mirror). Từ S15, Chương 1, bạn cần [[scientific-notation|ký hiệu khoa học]].
