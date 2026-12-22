---
title: "Tóm tắt"
source: content/D5-coding-theory/13-list-decoding/summary.md
source_hash: "42dd3bee"
translator: agent
reviewed_by: ""
---

- Giải mã danh sách trả về mọi từ mã trong một quả cầu quanh từ nhận được (@def:ldec-list-decodable).
- Cận Johnson: trong một mã có khoảng cách tương đối $\delta$, một quả cầu có bán kính tương đối nhỏ hơn $J_q(\delta) = \theta(1 - \sqrt{1 - \delta/\theta})$ chứa nhiều nhất $qdn$ từ mã (@thm:ldec-johnson). Nó chứng minh cận Elias-Bassalygo (@prop:ldec-elias-bassalygo).
- Với $\operatorname{RS}_q[n, k]$, các danh sách là ngắn cho tới bán kính $n - \sqrt{n(k - 1)}$ (@prop:ldec-rs-johnson).
- Dung lượng giải mã danh sách là $1 - h_q(\rho)$. Các mã ngẫu nhiên có tốc độ nhỏ hơn số này có danh sách với độ dài hằng (@thm:ldec-capacity, @prop:ldec-capacity-converse).
- Thuật toán Sudan tìm một đa thức $Q(x, y) \ne 0$ bằng 0 tại các điểm nhận được, rồi tìm các nhân tử $y - f(x)$ của nó. Với các mã dài, nó sửa được nhiều hơn một nửa khoảng cách nếu $R < 1/3$ (@thm:ldec-sudan).
- Bội $r$ tại một điểm là $r(r + 1)/2$ điều kiện tuyến tính. Nếu $rt > D$ thì một đa thức có $t$ vị trí trùng khớp cho một nhân tử (@prop:ldec-hasse-conditions, @thm:ldec-multiplicity).
- Thuật toán Guruswami-Sudan sửa được mọi số lỗi $e < n - \sqrt{n(k - 1)}$, với một bội $r \le n(k - 1)$, trong thời gian đa thức (@thm:ldec-guruswami-sudan).
- Thuật toán Roth-Ruckenstein tìm các nhân tử $y - f(x)$ lần lượt từng hệ số một (@thm:ldec-roth-ruckenstein).
- Các mã Reed-Solomon gấp tiến gần tùy ý tới dung lượng $1 - R$, với các bảng chữ cái lớn (@prop:ldec-folded).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J_q(\delta)$ | bán kính tương đối của cận Johnson | @sec:ldec-johnson |
| $N_k(D)$ | số các đơn thức có bậc có trọng số không quá $D$ | @sec:ldec-sudan |
| $Q$ | đa thức nội suy $Q(x, y)$ của một bộ giải mã danh sách | @sec:ldec-sudan |
| $Q^{[u,v]}$ | đạo hàm Hasse | @sec:ldec-multiplicity |
| $r$ | bội của đa thức nội suy tại các điểm nhận được | @sec:ldec-gs |
| $D$ | cận cho bậc có trọng số của đa thức nội suy | @sec:ldec-gs |
| $t$ | số vị trí trùng khớp mà một bộ giải mã danh sách cần | @sec:ldec-gs |
