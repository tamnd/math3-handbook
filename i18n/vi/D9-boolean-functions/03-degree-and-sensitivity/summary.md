---
title: "Tóm tắt"
source: content/D9-boolean-functions/03-degree-and-sensitivity/summary.md
source_hash: "2dc78da5"
translator: agent
reviewed_by: ""
---

- Một cây quyết định đọc các bit cho đến khi nó biết giá trị, và $D(f)$ là độ sâu nhỏ nhất của một cây như vậy. Một chứng chỉ là một tập bit đủ để xác định giá trị của hàm. Khi đó $C(f) \le D(f) \le C^0(f) C^1(f)$ và $\deg f \le D(f)$ (@prop:dsen-certificates).
- Độ nhạy $s(f)$ đếm các bit làm đổi giá trị tại một điểm, và độ nhạy theo khối $\mathrm{bs}(f)$ đếm các khối bit rời nhau. Chúng thỏa mãn $s \le \mathrm{bs} \le C \le s \cdot \mathrm{bs}$ (@prop:dsen-block), và trung bình của $s(f, x)$ là $\mathbf{I}[f]$.
- Một hàm Boole bậc $d \ge 1$ có các hệ số trong $2^{1-d} \mathbb{Z}$ (@prop:dsen-granularity) và phụ thuộc vào không quá $d 2^{d-1}$ bit (@thm:dsen-nisan-szegedy).
- Một đa thức bậc $d$ bị chặn bởi 1 trên $[-1, 1]$ có độ dốc không quá $d^2$ trên khoảng đó (@thm:dsen-markov). Cùng với trung bình trên các lớp, điều này cho $\mathrm{bs}(f) \le 2 (\deg f)^2$ (@thm:dsen-degree-bs) và $D(f) \le 16 (\deg f)^8$ (@cor:dsen-depth-degree).
- Ma trận $A_n$ của Huang đặt các dấu lên các cạnh của $Q_n$ sao cho $A_n^2 = nI$. Các trị riêng của nó là $\pm \sqrt{n}$, mỗi trị riêng $2^{n-1}$ lần (@lem:dsen-signed-matrix).
- Mọi tập gồm $2^{n-1} + 1$ đỉnh của $Q_n$ đều có một đỉnh có ít nhất $\sqrt{n}$ đỉnh kề trong tập (@thm:dsen-huang), và có tập đạt giá trị $\lceil \sqrt{n} \rceil$ (@prop:dsen-sharp).
- Theo bổ đề của Gotsman và Linial (@lem:dsen-gotsman-linial), điều này cho $s(f) \ge \sqrt{\deg f}$ và $\mathrm{bs}(f) \le 2 s(f)^4$ (@thm:dsen-sensitivity). Vậy $s$, $\mathrm{bs}$, $C$, $D$ và $\deg$ đều bị chặn bởi các lũy thừa của nhau.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $D(f)$ | độ sâu nhỏ nhất của một cây quyết định tính $f$ | @sec:dsen-trees |
| $C(f, x)$ | kích thước nhỏ nhất của một chứng chỉ của $f$ tại $x$ | @sec:dsen-trees |
| $C(f)$ | độ phức tạp chứng chỉ, giá trị lớn nhất của $C(f, x)$ | @sec:dsen-trees |
| $C^0(f)$ | giá trị lớn nhất của $C(f, x)$ trên các điểm có $f(x) = 1$ | @sec:dsen-trees |
| $C^1(f)$ | giá trị lớn nhất của $C(f, x)$ trên các điểm có $f(x) = -1$ | @sec:dsen-trees |
| $x^{\oplus B}$ | điểm $x$ với dấu của các tọa độ trong $B$ đã đổi | @sec:dsen-sensitivity |
| $s(f, x)$ | số tọa độ nhạy của $f$ tại $x$ | @sec:dsen-sensitivity |
| $s(f)$ | độ nhạy của $f$, giá trị lớn nhất của $s(f, x)$ | @sec:dsen-sensitivity |
| $\mathrm{bs}(f)$ | độ nhạy theo khối của $f$ | @sec:dsen-sensitivity |
| $\deg f$ | bậc Fourier của $f$ | @sec:dsen-degree |
| $T_d$ | đa thức Chebyshev có $T_d(\cos \theta) = \cos d\theta$ | @sec:dsen-markov |
| $A_n$ | ma trận có dấu của Huang cho $Q_n$ | @sec:dsen-signs |
| $\lambda_i(A)$ | trị riêng thứ $i$ của một ma trận thực đối xứng, theo thứ tự giảm dần | @sec:dsen-huang |
| $h(n)$ | giá trị nhỏ nhất của bậc lớn nhất trong một tập gồm $2^{n-1} + 1$ đỉnh của $Q_n$ | @sec:dsen-opening |
