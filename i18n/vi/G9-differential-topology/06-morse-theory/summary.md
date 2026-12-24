---
title: "Tóm tắt"
source: content/G9-differential-topology/06-morse-theory/summary.md
source_hash: "ce5646bf"
translator: agent
reviewed_by: ""
---

- Tại một điểm tới hạn, các đạo hàm cấp hai tạo thành một dạng song tuyến tính đối xứng trên không gian tiếp xúc. Điểm này không suy biến nếu dạng đó không suy biến, và chỉ số là số các hướng âm (@def:mrse-index).
- Ở gần một điểm tới hạn không suy biến chỉ số $\lambda$, hàm có dạng $f(p) - x_1^2 - \dots - x_\lambda^2 + x_{\lambda+1}^2 + \dots + x_n^2$ trong một bản đồ thích hợp (@thm:mrse-morse-lemma). Vậy các điểm như thế là cô lập (@cor:mrse-isolated).
- Với một đa tạp con của $\mathbb{R}^N$ và với hầu hết mọi $\mathbf{a}$, hàm $f + \mathbf{a} \cdot \mathbf{x}$ là một hàm Morse (@thm:mrse-existence). Mỗi đa tạp không có biên có một hàm Morse riêng bị chặn dưới (@cor:mrse-proper). Trên một đa tạp compact với $\partial X = V \sqcup V'$ có một hàm Morse bằng $0$ trên $V$ và bằng $1$ trên $V'$ (@cor:mrse-cobordism).
- Cho $\partial X = \emptyset$. Nếu $f^{-1}([a, b])$ compact và không chứa điểm tới hạn nào thì nó vi phôi với $f^{-1}(a) \times [a, b]$, và $X_a$ là một co rút biến dạng của $X_b$ (@thm:mrse-regular-interval).
- Một trường kiểu gradient cho mỗi điểm tới hạn chỉ số $\lambda$ một đĩa đi xuống có số chiều $\lambda$ và một đĩa đi lên có số chiều $n - \lambda$ (@def:mrse-discs, @prop:mrse-discs).
- Một đa tạp đóng có một hàm Morse với đúng hai điểm tới hạn thì đồng phôi với một mặt cầu (@thm:mrse-reeb).
- Một điểm tới hạn chỉ số $\lambda$ dán thêm một ô có số chiều $\lambda$, sai khác đồng luân (@thm:mrse-cell). Vậy một đa tạp đóng tương đương đồng luân với một phức CW có một ô cho mỗi điểm tới hạn (@thm:mrse-cw).
- Số $c_k$ các điểm tới hạn và các số Betti thỏa mãn $c_k \geq b_k$, các bất đẳng thức mạnh, và $\sum (-1)^k c_k = \chi(M)$ (@thm:mrse-inequalities). Nếu không có hai chỉ số nào hơn kém nhau đúng $1$ thì $H_k(M; \mathbb{Z})$ là nhóm tự do hạng $c_k$ (@cor:mrse-lacunary).
- Hàm $\sum j|z_j|^2$ trên $\mathbb{C}P^n$ có các chỉ số $0, 2, \dots, 2n$ (@ex:mrse-cpn), và vết $\operatorname{tr}(DX)$ trên $SO(3)$ có các chỉ số $0, 1, 2, 3$ (@ex:mrse-so3).
- Trên một đa tạp afin không kỳ dị có số chiều phức $n$, bình phương khoảng cách chỉ có các chỉ số không vượt quá $n$. Vậy đa tạp này tương đương đồng luân với một phức CW hữu hạn có số chiều không vượt quá $n$ (@prop:mrse-half-index, @thm:mrse-affine-varieties).
- Máy tính tìm được mọi điểm tới hạn của một đa thức lượng giác bằng hai phép thử trên các hình vuông (@alg:mrse-critical-points). Trên một phức tế bào, một gradient rời rạc thay cho hàm, và các ô tới hạn cho ta đồng điều (@thm:mrse-discrete, @alg:mrse-discrete-gradient).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Hess}_p f$ | dạng Hesse của $f$ tại một điểm tới hạn $p$ | @sec:mrse-lemma |
| $X_a$ | tập các điểm của $X$ mà tại đó $f$ không vượt quá $a$ | @sec:mrse-regular |
| $D_-(p)$, $D_+(p)$ | đĩa đi xuống và đĩa đi lên của một điểm tới hạn $p$ | @sec:mrse-regular |
| $S_-(p)$, $S_+(p)$ | các mặt cầu biên của hai đĩa này | @sec:mrse-regular |
| $c_\lambda$ | số điểm tới hạn chỉ số $\lambda$ | @sec:mrse-cells |
| $L_p$ | bình phương khoảng cách đến một điểm $p$ | @sec:mrse-affine |
| $[\sigma : \tau]$ | hệ số của ô $\tau$ trong biên của $\sigma$ | @sec:mrse-computing |
| $n(\sigma, \tau)$ | tổng các trọng số của các lộ trình từ $\sigma$ đến $\tau$ | @sec:mrse-computing |
