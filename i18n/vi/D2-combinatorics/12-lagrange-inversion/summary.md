---
title: Tóm tắt
source: content/D2-combinatorics/12-lagrange-inversion/summary.md
source_hash: "f9a40d46"
translator: agent
reviewed_by: ""
---

- Nếu $\phi(0) \ne 0$, phương trình $T = x \, \phi(T)$ có đúng một nghiệm $T$ với $T(0) = 0$, và phép lặp $T_{j+1} = x \, \phi(T_j)$ cố định thêm một hệ số sau mỗi bước. Một chuỗi $F$ với $F(0) = 0$ và $F'(0) \ne 0$ có nghịch đảo hợp, là nghiệm của $T = x \, \phi(T)$ với $\phi = w/F(w)$.
- Công thức nghịch đảo Lagrange: $[x^n] \, T = \frac{1}{n} [w^{n-1}] \, \phi(w)^n$, và $[x^n] \, T^k = \frac{k}{n} [w^{n-k}] \, \phi(w)^n$. Một chứng minh dùng chuỗi Laurent hình thức: thặng dư của một đạo hàm bằng 0, và thặng dư của $F'/F$ là cấp của $F$.
- Từ Łukasiewicz của một rừng phẳng liệt kê số con theo thứ tự trước. Theo bổ đề vòng, một từ với các chữ $c_i \ge 0$ và tổng $n - k$ có đúng $k$ phép quay là từ của rừng gồm $k$ cây. Vậy số rừng có $n_i$ nút với $i$ con là $\frac{k}{N}\binom{N}{n_0, n_1, \dots}$, và điều này chứng minh lại công thức của Lagrange.
- Số cây $m$-phân có $n$ nút trong là $C^{(m)}_n = \frac{1}{(m - 1)n + 1}\binom{mn}{n}$, các số Fuss-Catalan. Một cây phẳng ngẫu nhiên đều đến từ một từ ngẫu nhiên đều và phép quay tốt của nó.
- Từ $T = x \, e^T$: có $n^{n-1}$ cây có gốc được gán nhãn trên $[n]$, $n^{n-2}$ cây, $k \, n^{n-k-1}$ rừng có các gốc $1, \dots, k$, và $\binom{n-2}{d_1 - 1, \dots, d_n - 1}$ cây có các bậc $d_i$.
- Công thức Lagrange-Bürmann: $[x^n] \, H(T) = \frac{1}{n}[w^{n-1}] \, H'(w)\phi(w)^n$, và $[x^n] \, H(T)/(1 - x\phi'(T)) = [w^n] \, H(w)\phi(w)^n$. Nó cho $n^n$ ánh xạ, các ánh xạ liên thông, đẳng thức Abel và chuỗi $W(x) = \sum_n (-n)^{n-1} x^n/n!$ của hàm W Lambert.
- Kích thước $N$ của một cây Galton-Watson có hàm sinh xác suất $T = x \, \phi(T)$, và công thức Dwass $\mathbb{P}(N = n) = \frac{k}{n}\mathbb{P}(S_n = n - k)$ chính là công thức của Lagrange. Với một phân phối tới hạn có phương sai hữu hạn $\sigma^2 > 0$ mà không tập trung trên một lưới $d\mathbb{Z}$ với $d > 1$, ta có $\mathbb{P}(N = n) \sim n^{-3/2}/(\sigma\sqrt{2\pi})$. Phân phối hình học với điều kiện $N = n$ cho một cây phẳng đều.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[w^{-1}]$ | thặng dư hình thức, hệ số của $w^{-1}$ trong một chuỗi Laurent hình thức | @sec:lgi-formula |
| $W(x)$ | hàm $W$ Lambert, nghịch đảo của $w e^w$ | @sec:lgi-burmann |
