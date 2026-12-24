---
title: "Tóm tắt"
source: content/N8-fourier-analysis/09-finite-abelian-groups/summary.md
source_hash: "9312aeb5"
translator: agent
reviewed_by: ""
---

- Một đặc trưng của một nhóm abel hữu hạn $G$ là một hàm có các giá trị môđun $1$ và $\chi(x + y) = \chi(x)\chi(y)$ (@def:fagr-character). Trên $\mathbb{Z}/N\mathbb{Z}$, các đặc trưng là $\chi_k(j) = e^{2\pi i jk/N}$ (@prop:fagr-cyclic-characters), và trên một tích chúng là các tích (@prop:fagr-product).
- Các đặc trưng là trực chuẩn (@thm:fagr-orthogonality), và có $|G|$ đặc trưng (@thm:fagr-dual-size).
- Biến đổi $\hat f(\chi)$ là trung bình của $f \overline{\chi}$ (@def:fagr-fourier). Nó có một công thức nghịch đảo (@thm:fagr-inversion), giữ các tích trong (@thm:fagr-plancherel) và biến tích chập thành tích (@prop:fagr-convolution). Đối ngẫu của đối ngẫu là $G$ (@thm:fagr-double-dual).
- Các đặc trưng Dirichlet đến từ các phần tử khả nghịch modulo $q$ (@def:fagr-dirichlet-character), và một tổ hợp tuyến tính của chúng chọn ra một lớp đồng dư (@prop:fagr-progression).
- Các đặc trưng chéo hóa các ánh xạ giao hoán với phép tịnh tiến (@prop:fagr-circulant). Bước đi lười trên $\mathbb{Z}/N\mathbb{Z}$ có các trị riêng $\cos^2 \frac{\pi k}{N}$ và cần khoảng $N^2$ bước để trộn.
- Biến đổi Walsh-Hadamard chỉ dùng các dấu và cần $n 2^n$ phép cộng và phép trừ (@prop:fagr-walsh).
- Biến đổi cơ số 2 cần $\frac N2 \log_2 N$ phép nhân thay cho $N^2$ (@thm:fagr-fft). Ba biến đổi nhân hai đa thức (@cor:fagr-multiplication).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi(x)$ | giá trị của một đặc trưng của một nhóm abel hữu hạn, hoặc của một đặc trưng Dirichlet | @sec:fagr-characters |
| $\chi_k$ | đặc trưng $e^{2\pi i jk/N}$ của $\mathbb{Z}/N\mathbb{Z}$; đặc trưng tầm thường là đặc trưng có chỉ số 0 | @sec:fagr-characters |
| $\hat G$ | nhóm đối ngẫu của $G$, các đặc trưng với phép nhân | @sec:fagr-fourier |
| $\hat f(\chi)$ | biến đổi Fourier của $f$ trên $G$, trung bình của $f$ nhân với liên hợp của đặc trưng | @sec:fagr-fourier |
| $f * g$ | tích chập trên $G$, trung bình của $f(x - y) g(y)$ theo $y$ | @sec:fagr-fourier |
| $W_n$ | ma trận Walsh-Hadamard cấp $2^n$ | @sec:fagr-uses |
| $\omega_N$ | căn của đơn vị $e^{2\pi i/N}$ | @sec:fagr-fft |
