---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/summary.md
source_hash: "d7315923"
translator: agent
reviewed_by: ""
---

- Một tổng $V_1 + \dots + V_k$ các không gian con là trực tiếp khi mỗi vectơ của nó tách được theo đúng một cách. Năm phép thử là tương đương: tách duy nhất, số không chỉ tách thành $0 + \dots + 0$, mỗi $V_j$ cắt tổng của các không gian con đứng trước chỉ tại $0$, các số chiều cộng lại, và các cơ sở ghép lại là một cơ sở (@thm:inv-direct-sum-many). Giao từng đôi một thì chưa đủ.
- Tổng trực tiếp ngoài của các không gian là không gian các danh sách $(v_1, \dots, v_k)$. Một tổng trực tiếp của các không gian con là một bản sao của nó.
- Mỗi không gian con của một không gian hữu hạn chiều có một phần bù, và nói chung có nhiều phần bù (@thm:inv-complement-exists).
- Một phép chiếu là một toán tử với $P^2 = P$. Các phép chiếu tương ứng với các cặp không gian con bù nhau: $V = \operatorname{im} P \oplus \ker P$, và $I - P$ chiếu lên $\ker P$ dọc theo $\operatorname{im} P$ (@thm:inv-projection-correspondence). Trong $F^n$, $P = M \operatorname{diag}(I, 0) M^{-1}$ với các cơ sở của $U$ và $W$ trong $M$. Một phép chiếu trên $\mathbb{R}^n$ là trực giao đúng khi $P^{\mathsf T} = P$.
- Một không gian con $U$ bất biến dưới $T$ khi $T$ biến nó vào chính nó. Hạt nhân, ảnh và không gian riêng đều bất biến, và các đường thẳng bất biến là các đường thẳng gồm các vectơ riêng. Bao tuyến tính của $v, Tv, T^2 v, \dots$ là không gian con bất biến nhỏ nhất chứa $v$.
- Một không gian con bất biến cho một ma trận tam giác trên khối $\begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$, với $A$ là ma trận của thu hẹp $T|_U$ và $D$ là ma trận của toán tử thương $T/U$. Hai phần bù bất biến cho một ma trận chéo khối. Đa thức đặc trưng là $\chi_{T|_U} \chi_{T/U}$.
- Một toán tử tam giác hóa được đúng khi đa thức đặc trưng của nó tách thành các nhân tử bậc nhất, nên luôn tam giác hóa được trên $\mathbb{C}$ (@thm:inv-triangularization). Đường chéo chứa các trị riêng. Phép hạ bậc tính dạng tam giác từng vectơ riêng một. Một toán tử thực có một không gian con bất biến số chiều $1$ hoặc $2$.
- Các toán tử giao hoán giữ hạt nhân, ảnh và không gian riêng của nhau. Trên $\mathbb{C}$ chúng có một vectơ riêng chung và một cơ sở tam giác chung, và các toán tử chéo hóa được giao hoán có một cơ sở chung gồm các vectơ riêng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_1 \oplus \dots \oplus V_k$ | tổng trực tiếp của nhiều không gian, trong hoặc ngoài | @sec:inv-direct-sums |
| $T\rvert_U$ | thu hẹp của một toán tử lên một không gian con bất biến | @sec:inv-invariant |
| $T/U$ | toán tử mà $T$ cho trên không gian thương $V/U$ | @sec:inv-block-triangular |
