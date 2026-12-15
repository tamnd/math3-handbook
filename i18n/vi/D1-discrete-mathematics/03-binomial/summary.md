---
title: Tóm tắt
source: content/D1-discrete-mathematics/03-binomial/summary.md
source_hash: "36375f95"
translator: agent
reviewed_by: ""
---

- Hệ số nhị thức $\binom{n}{k}$ của quy tắc Pascal đếm các tập con $k$ phần tử của một tập $n$ phần tử (@thm:choose-counts-subsets). Chứng minh cố định một phần tử và hỏi xem một tập con có chứa nó hay không. Do đó $\binom{n}{k} = n!/(k!\,(n-k)!)$, và tổng của hàng $n$ bằng $2^n$ (@cor:bin-row-sum).
- Một hệ số nhị thức có ba cách đọc: một số đếm, một số trong tam giác Pascal, và hệ số của $x^k$ trong $(1+x)^n$ (@prop:bin-expansion). Mỗi cách đọc cho một kiểu chứng minh.
- Phép đếm chứng minh tính đối xứng (@prop:bin-symmetry), đẳng thức gậy khúc côn cầu $\sum_{j=k}^{n}\binom{j}{k} = \binom{n+1}{k+1}$ (@thm:hockey-stick) và đẳng thức Vandermonde $\sum_j \binom{m}{j}\binom{n}{k-j} = \binom{m+n}{k}$ (@thm:vandermonde), với tổng các bình phương $\sum_j \binom{n}{j}^2 = \binom{2n}{n}$ là một trường hợp riêng.
- Các giá trị của $x$ và đạo hàm trong $(1 + x)^n$ cho các tổng đan dấu (@prop:bin-partial-alternating) và $\sum_k k\binom{n}{k} = n 2^{n-1}$ (@prop:bin-moments). Trọng lượng của một hàng tập trung quanh $n/2$, trong một cửa sổ có độ rộng khoảng $\sqrt{n}$.
- Mỗi hàng tăng dần tới điểm giữa rồi giảm dần (@prop:bin-unimodal). Hệ số nhị thức trung tâm $\binom{2n}{n}$ (@def:central-binomial) nằm giữa $4^n/(2n+1)$ và $4^n$ (@prop:central-binomial-bounds), và xấp xỉ $4^n/\sqrt{\pi n}$.
- Nguyên lý phản xạ ghép các đường đi trên lưới từ $A$ tới $B$ chạm một đường thẳng với tất cả các đường đi từ ảnh đối xứng của $A$ tới $B$ (@def:lattice-path, @thm:reflection-principle). Nó đếm các đường đi nằm dưới đường chéo (@cor:bin-paths-below) và giải bài toán lá phiếu: $A$ luôn dẫn trước với xác suất $(a - b)/(a + b)$ (@thm:ballot).
- Theo môđun một số nguyên tố $p$, $(1 + x)^p \equiv 1 + x^p$ (@prop:bin-prime-row). Theo môđun 2, tam giác lặp lại theo các khối $2^j$ hàng (@prop:pascal-mod-2), và hàng $n$ có $2^{s(n)}$ số lẻ (@cor:bin-odd-entries). Định lý Lucas cho $\binom{n}{k}$ theo môđun $p$ từ các chữ số cơ số $p$ của $n$ và $k$ (@thm:lucas).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\binom{n}{k}$ | hệ số nhị thức, số tập con $k$ phần tử của một tập $n$ phần tử, bằng 0 khi $k < 0$ hoặc $k > n$ | @sec:two-meanings |
| $\binom{2n}{n}$ | hệ số nhị thức trung tâm | @sec:central-binomial |
| $a \equiv b \pmod{n}$ | $a$ và $b$ đồng dư theo môđun $n$; với đa thức, đồng dư theo từng hệ số | @sec:binomial-mod-p |
