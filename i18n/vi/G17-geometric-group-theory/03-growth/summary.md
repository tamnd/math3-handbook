---
title: "Tóm tắt"
source: content/G17-geometric-group-theory/03-growth/summary.md
source_hash: "86466244"
translator: agent
reviewed_by: ""
---

- Kiểu tăng trưởng của $b(n)$ là một bất biến tựa đẳng cự (@prop:grow-invariant). Giới hạn của $b(n)^{1/n}$ tồn tại, và việc nó lớn hơn $1$ không phụ thuộc vào các phần tử sinh (@prop:grow-rate).
- Các nhóm lũy linh hữu hạn sinh có tăng trưởng đa thức (@thm:grow-nilpotent). Với $H(\mathbb{Z})$, kiểu tăng trưởng là $n^4$ (@prop:grow-heisenberg).
- Nếu $G$ có tăng trưởng dưới hàm mũ và có một đồng cấu lên toàn bộ $\mathbb{Z}$, thì hạt nhân là hữu hạn sinh (@lem:grow-milnor). Một nhóm giải được hữu hạn sinh có tăng trưởng theo hàm mũ hoặc là lũy linh ảo (@thm:grow-milnor-wolf).
- Một nhóm vô hạn có tăng trưởng dưới hàm mũ có một hàm Lipschitz điều hòa không phải là hàm hằng (@thm:grow-harmonic-exists). Nếu sự tăng trưởng là đa thức, tất cả các hàm Lipschitz điều hòa, kể cả các hàm hằng, tạo thành một không gian hữu hạn chiều (@thm:grow-kleiner).
- Một nhóm hữu hạn sinh gồm các ma trận unita có tăng trưởng đa thức thì abel ảo (@thm:grow-unitary).
- Một nhóm hữu hạn sinh có tăng trưởng đa thức khi và chỉ khi nó lũy linh ảo (@thm:grow-gromov). Vậy một nhóm tựa đẳng cự với một nhóm lũy linh thì lũy linh ảo (@cor:grow-rigidity).
- Nhóm Grigorchuk là vô hạn, mỗi phần tử có cấp hữu hạn (@thm:grow-grigorchuk), và sự tăng trưởng của nó là trung gian (@thm:grow-intermediate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $b(n)$ | số phần tử của hình cầu $B(n)$ của một nhóm | @sec:grow-functions |
| $f \lesssim g$ | $f(n) \leq C g(Cn)$ với một $C$ nào đó và mọi $n \geq 1$ | @sec:grow-functions |
| $\omega$ | giới hạn của $b(n)^{1/n}$ | @sec:grow-functions |
| $\operatorname{Lip}(f)$ | hằng số Lipschitz nhỏ nhất của $f$ | @sec:grow-harmonic |
| $\lvert \nabla f \rvert^2(x)$ | tổng của $(f(xs) - f(x))^2$ theo $s \in S$ | @sec:grow-harmonic |
| $\rho(g)$ | phép tịnh tiến phải $(\rho(g)f)(x) = f(xg)$ | @sec:grow-harmonic |
| $\Delta$ | toán tử $1 - A$, trong đó $A$ là trung bình cộng của các $\rho(s)$ | @sec:grow-harmonic |
| $Q_R$ | dạng $Q_R(f) = \sum_{B(R)} f^2$ | @sec:grow-kleiner |
| $\mathfrak{G}$ | nhóm Grigorchuk | @sec:grow-intermediate |
| $(g_0, g_1)$ | hai phần của một phần tử cố định $0$ và $1$ | @sec:grow-intermediate |
