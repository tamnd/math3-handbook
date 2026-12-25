---
title: "Liên phân số và phép biến đổi Gauss"
source: content/N16-ergodic-theory/06-continued-fraction-digits/index.md
source_hash: "fa437258"
translator: agent
reviewed_by: ""
---

Số $\pi$ bằng $3$ cộng một phân số có tử số $1$. Mẫu số của phân số này là $7$ cộng một phân số như vậy, và mẫu số tiếp theo là $15$ cộng một phân số như vậy. Quá trình này tiếp tục với các số nguyên $1, 292, 1, 1, 1, 2, 1, 3, \dots$ Trong $1000$ số đầu tiên của cả dãy này, kể từ số $7$, số $1$ chiếm tỉ lệ $0.413$, và số $2$ chiếm tỉ lệ $0.178$. @fig:gkm-opening so sánh các tỉ lệ này với một luật mà Gauss tìm ra. Luật này từ đâu đến, và những số nào tuân theo nó?

::: figure fig:gkm-opening {fig=n16-gkm-opening width=0.8}
Các cột: tỉ lệ của các chữ số từ $1$ đến $10$ trong $1000$ chữ số đầu tiên của liên phân số của $\pi$ sau chữ số $3$. Các chấm: luật Gauss.
:::

Các chữ số đến từ một ánh xạ $G$ của khoảng đơn vị. Ánh xạ $G$ không bảo toàn độ dài. Nó bảo toàn một độ đo có mật độ $\frac{1}{(1 + x) \log 2}$, và nó là ergodic. Vậy với hầu mọi số, định lý ergodic cho ta tỉ lệ của mỗi chữ số và tốc độ tăng của các mẫu số. Cũng với hầu mọi số, nó cho ta số các chữ số mà $n$ chữ số thập phân xác định. Về một số cho trước như $\pi$ thì định lý không nói gì.

## Mục tiêu

Sau chương này bạn có thể:

- tìm khoảng gồm mọi số bắt đầu bằng các chữ số cho trước;
- chứng minh rằng độ đo Gauss là bất biến và ergodic, và xem nó như cái bóng của một độ đo trên một hình vuông;
- tính các tần suất và các trung bình của các chữ số của hầu mọi số;
- chứng minh rằng phân phối của $G^n x$ hội tụ với tốc độ mũ, khi xuất phát từ một mật độ trơn;
- xác định các chữ số của hầu mọi số lớn đến đâu, và các phân số xấp xỉ số đó tốt đến đâu.

## Kiến thức cần có

Từ Chương 1 bạn cần toán tử chuyển (@prop:mps-transfer), ví dụ về phép biến đổi Gauss (@ex:mps-gauss), mở rộng tự nhiên (@thm:mps-natural-extension) và định nghĩa của một hệ ergodic (@def:mps-ergodic). Từ Chương 3 bạn cần định lý ergodic từng điểm (@thm:bkh-birkhoff, @cor:bkh-time-space), và từ Chương 4 phép thử tính trộn trên một họ trù mật (@prop:wmx-dense-family). N6 cho tính chính quy của độ đo Lebesgue (@thm:omeas-regularity) và bổ đề Borel-Cantelli thứ nhất (@prop:mct-borel-cantelli). Mục 6.2 chứng minh những gì ta cần về liên phân số.

Trong chương này $m$ là độ đo Lebesgue trên $[0, 1)$, $\mu$ là độ đo Gauss của @sec:gkm-gauss-measure, và $\log$ là lôgarit tự nhiên. Các số Fibonacci là $F_1 = F_2 = 1$ và $F_{n+2} = F_{n+1} + F_n$.
