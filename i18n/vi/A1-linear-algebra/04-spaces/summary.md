---
title: Tóm tắt
source: content/A1-linear-algebra/04-spaces/summary.md
source_hash: "ba05efcd"
translator: agent
reviewed_by: ""
---

- Không gian vectơ là một tập hợp có phép cộng và phép nhân với vô hướng tuân theo tám quy tắc của Chương 1 (@def:vector-space). Vectơ không và mỗi vectơ đối là duy nhất, và các đẳng thức $0\mathbf{v} = \mathbf{0}$, $c\mathbf{0} = \mathbf{0}$, $(-1)\mathbf{v} = -\mathbf{v}$ suy ra từ các quy tắc.
- Các không gian $\mathbb{R}^n$, $\mathbb{R}^{m \times n}$ và $\mathcal{P}_n$ tác động trên các danh sách số. Các hàm số trên một tập $S$ bất kỳ lập thành không gian vectơ $\mathcal{F}(S)$, với các phép toán theo từng điểm; các dãy số là trường hợp $S = \{0, 1, 2, \dots\}$.
- Không gian con là một tập con mà là không gian vectơ với cùng các phép toán. Phép thử không gian con: tập đó phải chứa $\mathbf{0}$ và đóng với phép cộng và phép nhân vô hướng (@thm:subspace-test). Tập nghiệm của các phương trình tuyến tính thuần nhất luôn là một không gian con.
- Bao tuyến tính của một danh sách vectơ là không gian con nhỏ nhất chứa chúng (@thm:span-smallest). Một vectơ thuộc bao tuyến tính có thể được thêm vào danh sách, và một vectơ của danh sách là tổ hợp của các vectơ còn lại có thể được bỏ đi, mà bao tuyến tính không đổi.
- Không gian cột $C(A)$ là bao tuyến tính của các cột của $A$, tức là tập mọi $A\mathbf{x}$; hệ $A\mathbf{x} = \mathbf{b}$ có nghiệm đúng khi $\mathbf{b}$ thuộc $C(A)$. Không gian null $N(A)$ là tập nghiệm của $A\mathbf{x} = \mathbf{0}$.
- Phép khử tìm được cả hai: các nghiệm đặc biệt sinh ra $N(A)$, và các hàng không của $[A \mid \mathbf{b}]$ sau khi khử cho các phương trình của $C(A)$. Các phép biến đổi hàng giữ nguyên $N(A)$ nhưng làm thay đổi $C(A)$.
- Tổng $U + W$ và giao $U \cap W$ của các không gian con là các không gian con; nói chung hợp thì không. Tổng là trực tiếp, ký hiệu $U \oplus W$, khi mỗi vectơ tách được theo đúng một cách, và điều này xảy ra đúng khi $U \cap W = \{\mathbf{0}\}$ (@thm:direct-sum-criterion).
- Trường là một hệ thống số với các quy tắc thông thường của phép cộng, phép nhân và phép chia. Không gian vectơ, phép khử và các kết quả của chương này dùng được trên mọi trường, chẳng hạn $\mathbb{Q}$, $\mathbb{C}$ hay $\mathbb{F}_2$.
- Mã Hamming là không gian null của một ma trận cỡ $3 \times 7$ trên $\mathbb{F}_2$. Hội chứng của một từ nhận được là cột của $H$ ở vị trí của lỗi đơn, nên một lỗi có thể được sửa.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{P}_n$ | không gian vectơ các đa thức có bậc không quá $n$ | @sec:examples |
| $\mathcal{P}$ | không gian vectơ mọi đa thức | @sec:examples |
| $\mathcal{F}(S)$ | không gian vectơ các hàm số từ tập $S$ vào $\mathbb{R}$ | @sec:examples |
| $C(A)$ | không gian cột của $A$, bao tuyến tính của các cột của nó | @sec:column-and-null-space |
| $N(A)$ | không gian null của $A$, tập nghiệm của $A\mathbf{x} = \mathbf{0}$ | @sec:column-and-null-space |
| $U + W$ | tổng của hai không gian con | @sec:subspace-sums |
| $U \cap W$ | giao của hai không gian con | @sec:subspace-sums |
| $U \oplus W$ | tổng trực tiếp của hai không gian con | @sec:subspace-sums |
| $\mathbb{Q}$ | trường các số hữu tỉ | @sec:other-fields |
| $\mathbb{F}_2$ | trường có hai phần tử 0 và 1, trong đó $1 + 1 = 0$ | @sec:other-fields |
