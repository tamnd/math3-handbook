---
title: Tóm tắt
source: content/D4-probabilistic-method/05-local-lemma/summary.md
source_hash: "a0912af1"
translator: agent
reviewed_by: ""
---

- Một đồ thị phụ thuộc của các biến cố nối mỗi biến cố với các biến cố mà nó có thể phụ thuộc vào; mỗi biến cố độc lập toàn phần với các biến cố không kề với nó. Các biến cố phụ thuộc vào những biến độc lập cho ta một đồ thị như vậy: nối hai biến cố khi chúng có chung một biến.
- Bổ đề địa phương: nếu $\mathbb{P}(A_i) \le x_i \prod_{j \in \Gamma(i)} (1 - x_j)$ với các trọng số $x_i \in [0, 1)$ thì với xác suất ít nhất $\prod_i (1 - x_i) > 0$, không biến cố nào xảy ra. Dạng đối xứng đòi hỏi $e \, p \, (d + 1) \le 1$.
- Một siêu đồ thị $k$-đều trong đó mỗi cạnh gặp không quá $d$ cạnh khác có tính chất B khi $e (d + 1) \le 2^{k - 1}$. Một công thức $k$-SAT trong đó mỗi mệnh đề tuyển gặp không quá $d$ mệnh đề tuyển khác thì thỏa được khi $e (d + 1) \le 2^k$.
- Bổ đề cho $R(k, k) \ge (\sqrt{2}/e + o(1)) \, k \, 2^{k/2}$, một cận cỡ $(k/\ln k)^2$ cho $R(3, k)$, và $W(k) > \lfloor 2^{k - 1} (k - 1)/(e k^2) \rfloor$.
- Các danh sách $2ed$ màu cho một cách tô màu đúng khi mỗi màu xung đột với không quá $d$ đỉnh kề. Một đồ thị có hướng với $e (\Delta \delta + 1) 2^{-\delta} \le 1$ có một chu trình chẵn.
- Thuật toán lấy mẫu lại rút lại các biến của một biến cố xấu cho đến khi không biến cố xấu nào xảy ra. Dưới điều kiện của bổ đề, trung bình nó thực hiện không quá $\sum_i x_i/(1 - x_i)$ lần lấy mẫu lại. Chứng minh đếm các cây chứng kiến.
- Dạng lệch chỉ cần các biến cố trở nên ít khả năng xảy ra hơn khi các biến cố không kề với chúng được tránh. Nó cho các tập ngang Latinh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma(i)$ | tập các đỉnh kề với $i$ trong một đồ thị phụ thuộc của các biến cố | @sec:lll-opening |
| $W(k)$ | số van der Waerden $W(2, k)$ | @sec:lll-ramsey |
| $N^+(v)$ | tập các đỉnh ra kề của $v$ | @sec:lll-colorings |
| $C(t)$ | biến cố được lấy mẫu lại ở bước $t$ | @sec:lll-moser-tardos |
| $\tau(t)$ | cây chứng kiến của bước $t$ | @sec:lll-moser-tardos |
