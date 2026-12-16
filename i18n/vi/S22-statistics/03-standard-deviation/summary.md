---
title: Tóm tắt
source: content/S22-statistics/03-standard-deviation/summary.md
source_hash: "c565bb0a"
translator: agent
reviewed_by: ""
---

1. Căn bậc hai của trung bình bình phương của một dãy số là căn bậc hai của trung bình các bình phương của chúng. Nó ít nhất bằng trung bình của các giá trị tuyệt đối của chúng.
2. Độ lệch chuẩn $\sigma$ của một dãy là căn bậc hai của trung bình bình phương các độ lệch so với trung bình, với số chia $n$. Phương sai là $\sigma^2$. Độ lệch chuẩn có đơn vị của dữ liệu.
3. Độ lệch chuẩn bằng 0 đúng khi mọi giá trị bằng nhau.
4. Công thức rút gọn: phương sai bằng trung bình của các bình phương trừ bình phương của trung bình. Nó cần nhiều chữ số của trung bình.
5. Nếu $y = a + bx$, thì $\sigma_y = |b| \, \sigma_x$. Cộng thêm một hằng số không làm thay đổi độ lệch chuẩn.
6. Với mọi số $c$, $\frac1n \sum (x_i - c)^2 = \sigma^2 + (\bar{x} - c)^2$. Vậy trung bình làm cho trung bình bình phương độ lệch nhỏ nhất.
7. Bất đẳng thức Chebyshev: nhiều nhất $\frac{1}{k^2}$ của một dãy nằm cách trung bình của nó từ $k$ độ lệch chuẩn trở lên. Có những dãy đạt đúng cận này.
8. Độ lệch chuẩn mẫu $s$ dùng số chia $n - 1$. Nó bằng $\sigma \sqrt{n/(n - 1)}$. Nó ước lượng độ lệch chuẩn của một tổng thể từ một mẫu, vì các độ lệch so với trung bình mẫu quá nhỏ.
9. Dãy 1, 2, 3 có $\sigma \approx 0.816$ và $s = 1$. Hãy dùng nó để phân biệt hai phím trên máy tính cầm tay.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu$ | trung bình của một dãy là cả một tổng thể | @sec:sdv-sd |
| $\sigma$ | độ lệch chuẩn của một dãy, với số chia $n$ | @sec:sdv-sd |
| $s$ | độ lệch chuẩn mẫu, với số chia $n - 1$ | @sec:sdv-sample |
