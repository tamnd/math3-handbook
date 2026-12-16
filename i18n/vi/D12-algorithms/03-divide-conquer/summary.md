---
title: "Tóm tắt"
source: content/D12-algorithms/03-divide-conquer/summary.md
source_hash: "a1aef10e"
translator: agent
reviewed_by: ""
---

- Một cây đệ quy có một nút cho mỗi lời gọi, và chi phí của một hệ thức truy hồi là tổng của các mức của nó (@def:dac-recursion-tree). Sắp xếp trộn đếm số nghịch thế của một dãy trong $O(n \log n)$ bước (@prop:dac-inversions).
- Tìm cặp gần nhất trong $n$ điểm của mặt phẳng cần $O(n \log n)$ bước (@thm:dac-closest-pair). Bước kết hợp kiểm tra mỗi điểm của dải có độ rộng $2\delta$ với nhiều nhất bảy điểm khác (@prop:dac-strip).
- Cho $\sum_i a_i b_i^p = 1$. Nếu $g$ có tăng trưởng đa thức, thì $T(x) = \sum_i a_i T(b_i x) + g(x)$ cho $T(x) = \Theta(x^p (1 + \int_1^x g(u) u^{-p-1} \, du))$ (@thm:dac-akra-bazzi). Trung vị của các trung vị cần $\Theta(n)$ bước, và định lý thợ là trường hợp một phần.
- Phương pháp Karatsuba thực hiện $3^k = n^{\log_2 3}$ tích chữ số với $n = 2^k$ (@thm:dac-karatsuba). Phương pháp Toom đạt tới $n^{\log_3 5}$, và phép biến đổi dẫn tới $O(n \log n)$ phép toán bit.
- Một đa thức bậc nhỏ hơn $n$ được xác định bởi các giá trị của nó tại $n$ điểm (@prop:dac-interpolation), và phép nhân qua các giá trị tốn $O(n)$.
- Bình phương của các căn bậc $n$ của đơn vị là các căn bậc $(n/2)$ (@lem:dac-halving). FFT tính phép biến đổi trong $O(n \log n)$ phép toán (@thm:dac-fft), phép biến đổi ngược của nó là một phép biến đổi với $\omega^{-1}$ (@prop:dac-inverse-transform), và do đó các đa thức nhân với nhau trong $O(n \log n)$ phép toán (@thm:dac-convolution). Theo môđun $998244353$ với căn 3, cùng thuật toán đó nhân chính xác.
