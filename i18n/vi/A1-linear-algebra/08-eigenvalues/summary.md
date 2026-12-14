---
title: Tóm tắt
source: content/A1-linear-algebra/08-eigenvalues/summary.md
source_hash: "5555b7b0"
translator: agent
reviewed_by: ""
---

- Một vectơ riêng của ma trận vuông $A$ là một vectơ khác không $\mathbf{v}$ thỏa $A\mathbf{v} = \lambda\mathbf{v}$. Số $\lambda$ là trị riêng của nó. Trên đường thẳng chứa một vectơ riêng, $A$ tác động như phép nhân với $\lambda$.
- Số $\lambda$ là một trị riêng khi và chỉ khi $\lambda I - A$ suy biến, tức là khi $p_A(\lambda) = \det(\lambda I - A) = 0$. Đa thức đặc trưng $p_A$ có bậc $n$ và hệ số cao nhất bằng 1, hệ số kế tiếp là $-\operatorname{tr} A$ và hệ số tự do là $(-1)^n \det A$.
- Với ma trận $2 \times 2$, $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$. Các trị riêng của một ma trận tam giác là các phần tử trên đường chéo của nó.
- Không gian riêng $E_\lambda = N(A - \lambda I)$ là một không gian con. Các vectơ riêng ứng với những trị riêng phân biệt thì độc lập, và ghép các cơ sở của những không gian riêng phân biệt lại cho một danh sách độc lập.
- Một ma trận chéo hóa được, $A = PDP^{-1}$, khi và chỉ khi nó có một cơ sở gồm các vectơ riêng. Các cột của $P$ là các vectơ riêng và đường chéo của $D$ chứa các trị riêng tương ứng. Một ma trận có $n$ trị riêng phân biệt thì chéo hóa được.
- Bội hình học $\dim E_\lambda$ không vượt quá bội đại số của $\lambda$ với tư cách là nghiệm của $p_A$. Khi $p_A$ phân tích được thành tích các nhân tử tuyến tính thực, $A$ chéo hóa được khi và chỉ khi hai bội bằng nhau với mỗi trị riêng.
- Các ma trận đồng dạng $A$ và $P^{-1}AP$ có cùng đa thức đặc trưng, do đó có cùng trị riêng, vết và định thức.
- Trên $\mathbb{C}$, mỗi ma trận $n \times n$ có $n$ trị riêng, tính cả bội. Tổng của chúng là $\operatorname{tr} A$ và tích của chúng là $\det A$. Các trị riêng không thực của một ma trận thực đi thành từng cặp liên hợp, và một ma trận thực $2 \times 2$ có các trị riêng $a \pm bi$ là một ma trận quay-co giãn trong một cơ sở thích hợp.
- Lũy thừa của một ma trận chéo hóa được là $A^k = PD^kP^{-1}$, nên $\mathbf{u}_{k+1} = A\mathbf{u}_k$ có nghiệm $\sum c_i\lambda_i^k\mathbf{v}_i$. Điều này cho công thức Binet của các số Fibonacci.
- Phương pháp lũy thừa nhân với $A$ lặp đi lặp lại và tìm ra trị riêng có độ lớn lớn nhất, với sai số giảm như $|\lambda_2/\lambda_1|^k$. Phép lặp nghịch đảo với độ dịch $\sigma$ tìm ra trị riêng gần $\sigma$ nhất.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p_A(\lambda)$ | đa thức đặc trưng $\det(\lambda I - A)$ | @sec:characteristic-polynomial |
| $\operatorname{tr} A$ | vết của $A$, tổng các phần tử trên đường chéo | @sec:characteristic-polynomial |
| $E_\lambda$ | không gian riêng $N(A - \lambda I)$ ứng với trị riêng $\lambda$ | @sec:eigenspaces |
| $\operatorname{diag}(d_1, \dots, d_n)$ | ma trận chéo có các phần tử trên đường chéo là $d_1, \dots, d_n$ | @sec:diagonalization |
| $R(\mathbf{x})$ | thương Rayleigh $\mathbf{x} \cdot A\mathbf{x} / \mathbf{x} \cdot \mathbf{x}$ | @sec:power-method |
