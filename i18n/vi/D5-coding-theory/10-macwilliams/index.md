---
title: "Đa thức trọng số và đồng nhất thức MacWilliams"
source: content/D5-coding-theory/10-macwilliams/index.md
source_hash: "fddf0da5"
translator: agent
reviewed_by: ""
---

Một bên nhận kiểm tra mỗi khối 7 bit bằng ba phép kiểm tra của mã Hamming. Nếu một phép kiểm tra không thỏa, nó yêu cầu gửi lại khối đó. Một khối sai vượt qua cả ba phép kiểm tra thường xuyên đến mức nào?

::: figure fig:macw-opening {fig=d5-macw-opening width=0.8}
Xác suất để một khối sai vượt qua mọi phép kiểm tra, theo xác suất lật $p$ của kênh. Với mã Hamming $[7, 4]$, xác suất này tăng dần tới $15/128$ tại $p = 1/2$. Với mã $\{0000000, 1000000\}$, giá trị lớn nhất đạt tại $p = 1/7$.
:::

Câu trả lời trong @fig:macw-opening phụ thuộc vào số từ mã có mỗi trọng số. Một mã dài có ít phép kiểm tra thì có quá nhiều từ mã để liệt kê. Định lý chính của chương này tính các số đó từ mã đối ngẫu, vốn nhỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính xác suất của một lỗi không bị phát hiện từ các trọng số của một mã;
- chứng minh đồng nhất thức MacWilliams bằng các đặc trưng, và tìm các trọng số của một mã đối ngẫu;
- dùng các đa thức Krawtchouk, và tìm các trọng số của các mã MDS;
- chặn khoảng cách tối thiểu của một mã tự đối ngẫu bằng định lý Gleason;
- chứng minh một cận trên cho $A_q(n, d)$ bằng một bài toán quy hoạch tuyến tính, và kiểm tra chứng nhận của nó.

## Kiến thức cần có

Bạn cần mã đối ngẫu (@def:lcod-dual, @thm:lcod-dual-dimension), các mã Hamming, mã đơn hình và mã Golay của Chương 3, các mã MDS (@def:cbd-mds) và vết (@thm:ffc-trace-functionals). Từ A1, bạn cần không gian con và ánh xạ tuyến tính. Từ A2, bạn cần biến đổi Fourier rời rạc (@def:cip-dft), và từ D2, công thức nghịch đảo Lagrange (@thm:lgi-lagrange-powers).

Với một đa thức hay một chuỗi lũy thừa $F$ theo $z$, ký hiệu $[z^k] F$ là hệ số của $z^k$.
