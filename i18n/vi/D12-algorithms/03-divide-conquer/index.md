---
title: "Chia để trị"
source: content/D12-algorithms/03-divide-conquer/index.md
source_hash: "e41109f6"
translator: agent
reviewed_by: ""
---

Nhân hai số có $n$ chữ số bằng cách tách mỗi số thành hai nửa. Phương pháp ở trường cần bốn tích của các nửa, còn phương pháp Karatsuba chỉ cần ba. @fig:dac-opening cho thấy việc tiết kiệm một tích làm được gì qua nhiều mức lời gọi. Mỗi lời gọi trên $n$ chữ số thực hiện ba lời gọi trên $n/2$ chữ số và khoảng $n$ bước nữa. Công việc của một mức bằng $\frac32$ lần công việc của mức ở trên, nên mức cuối chiếm ưu thế. Mức đó có $3^k$ lời gọi với $n = 2^k$, và $3^k = n^{\log_2 3} \approx n^{1.585}$.

::: figure fig:dac-opening {fig=d12-dac-opening width=0.9}
Cây đệ quy của $T(n) = 3T(n/2) + n$ với $T(1) = 1$. Mỗi ô chứa kích thước của một lời gọi, và cột bên phải cho công việc của mỗi mức. Công việc tăng theo hệ số $\frac32$ từ mỗi mức sang mức tiếp theo, và $3^k = n^{\log_2 3}$ lá chiếm ưu thế trong tổng $T(2^k) = 3^{k+1} - 2^{k+1}$.
:::

D1 đã gặp chia để trị qua sắp xếp trộn và đã giải hệ thức truy hồi $T(n) = aT(n/b) + cn^d$ bằng định lý thợ. Chương này đi xa hơn theo hai hướng. Trước hết, nó giải các hệ thức truy hồi có các phần với kích thước khác nhau, như $T(n) = T(n/5) + T(7n/10) + n$ cho trung vị của các trung vị của Chương 2. Định lý Akra-Bazzi cho bậc tăng trưởng của mọi hệ thức truy hồi như vậy bằng một tích phân. Sau đó nó nhân nhanh. Phương pháp Karatsuba nhân các số nguyên với $\Theta(n^{\log_2 3})$ tích chữ số. Biến đổi Fourier nhanh tính giá trị của một đa thức tại các căn bậc $n$ của đơn vị trong $O(n \log n)$ phép toán, và nhờ đó nó nhân các đa thức và các số nguyên trong $O(n \log n)$ phép toán.

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ cây đệ quy của một hệ thức truy hồi, đọc chi phí của nó từ tổng của các mức, và đếm số nghịch thế bằng sắp xếp trộn;
- tìm cặp gần nhất trong $n$ điểm của mặt phẳng trong $O(n \log n)$ bước, và chứng minh cận bảy điểm trong dải;
- giải các hệ thức truy hồi có các phần với kích thước khác nhau bằng định lý Akra-Bazzi, và chứng minh định lý khi các phép chia là chính xác;
- nhân các số nguyên bằng phương pháp Karatsuba, và đếm số tích chữ số của nó;
- nhân các đa thức qua giá trị của chúng, tính biến đổi Fourier nhanh và nghịch đảo của nó, và nhân chính xác theo môđun số nguyên tố 998244353.

## Kiến thức cần có

Từ Chương 16 của D1, bạn cần [[running-time|thời gian chạy]], [[big-theta-notation|ký hiệu $\Theta$]], sắp xếp trộn (@alg:merge-sort) và định lý thợ (@thm:master-theorem). Từ Chương 7 của F1, bạn cần [[strong-induction|quy nạp mạnh]]. Từ N1, bạn cần [[riemann-integral|tích phân Riemann]] và [[geometric-series|chuỗi hình học]]. Từ chương trình phổ thông, bạn cần số phức, các căn của đơn vị và các căn nguyên thủy của đơn vị trong Chương 10 của S23, và đa thức. Từ Chương 1, bạn cần máy RAM theo từ (@def:amz-word-ram), và từ Chương 2, bạn cần nghịch thế của một dãy (@def:srt-inversion) và trung vị của các trung vị (@alg:srt-select).
