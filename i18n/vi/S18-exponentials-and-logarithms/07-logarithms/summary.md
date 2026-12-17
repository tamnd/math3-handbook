---
title: Tóm tắt
source: content/S18-exponentials-and-logarithms/07-logarithms/summary.md
source_hash: "fe6b83c2"
translator: agent
reviewed_by: ""
---

1. Với $b > 0$ và $b \ne 1$, phương trình $b^x = y$ có đúng một nghiệm thực khi $y > 0$, và không có nghiệm nào khi $y \le 0$. Một phép dò theo từng chữ số thập phân tìm ra nghiệm, và mỗi bước dò so sánh hai lũy thừa nguyên: $b^{p/q} < y$ khi và chỉ khi $b^p < y^q$.
2. Lôgarit $\log_b y$ là số mũ $x$ với $b^x = y$. Nó chỉ tồn tại khi $y > 0$. Lôgarit là một số mũ: $\log_2 8 = 3$ vì $2^3 = 8$.
3. Lũy thừa và lôgarit triệt tiêu nhau: $b^{\log_b y} = y$ khi $y > 0$, và $\log_b b^x = x$ với mọi số thực $x$. Đặc biệt, $\log_b 1 = 0$ và $\log_b b = 1$.
4. Lôgarit thập phân là $\log y = \log_{10} y$, và $\log 10^k = k$. Một số tự nhiên $n$ có $k + 1$ chữ số, trong đó $k$ là phần nguyên của $\log n$. Vậy $2^{100}$, với $\log 2^{100} = 30.10\ldots$, có 31 chữ số.
5. Lôgarit tự nhiên là $\ln y = \log_e y$. Vì $b^h = e^{h \ln b}$, hệ số góc của $y = b^x$ tại $(0, 1)$ là $\ln b$: khoảng $0.693$ với cơ số 2.
6. Hàm số lôgarit $x \mapsto \log_b x$ là hàm số ngược của $x \mapsto b^x$. Tập xác định của nó là mọi $x > 0$, và tập giá trị của nó là mọi số thực. Đồ thị của nó là ảnh đối xứng của đồ thị của $b^x$ qua đường thẳng $y = x$, và nó đi qua $(1, 0)$ và $(b, 1)$.
7. Khi $b > 1$, lôgarit đồng biến, đi xuống không giới hạn gần tiệm cận đứng $x = 0$, và đi lên không giới hạn, nhưng chậm. Vì $\log_{1/b} x = -\log_b x$, một cơ số nằm giữa 0 và 1 cho một lôgarit nghịch biến.
8. Các phép so sánh lũy thừa nguyên kẹp một lôgarit giữa các phân số: $3^2 > 2^3$ và $3^5 < 2^8$ cho $\frac{3}{2} < \log_2 3 < \frac{8}{5}$.
9. Số $\log_2 3$ không phải là một phân số, vì $2^p = 3^q$ sẽ làm một số chẵn bằng một số lẻ. Vậy không chuỗi quãng năm nào khép lại thành một số nguyên quãng tám.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\log_b y$ | lôgarit cơ số $b$ của $y$: số mũ $x$ với $b^x = y$ | @sec:logd-definition |
| $\log y$ | lôgarit thập phân, $\log_{10} y$ | @sec:logd-common-natural |
| $\ln y$ | lôgarit tự nhiên, $\log_e y$ | @sec:logd-common-natural |
