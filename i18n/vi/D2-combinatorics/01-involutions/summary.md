---
title: Tóm tắt
source: content/D2-combinatorics/01-involutions/summary.md
source_hash: "af8c43d7"
translator: agent
reviewed_by: ""
---

- Một chứng minh song ánh giải thích một đẳng thức, theo dõi được các đối tượng, và cho một thuật toán. Một tập có trọng có hàm sinh $\sum_a x^{w(a)}$, và một song ánh giữ nguyên trọng số chứng minh một đẳng thức của các chuỗi.
- Một tập có dấu gán cho mỗi phần tử dấu $1$ hay $-1$, và tổng có dấu của nó đếm các phần tử dương trừ đi các phần tử âm.
- Một phép đối hợp thỏa mãn $\iota(\iota(a)) = a$. Nếu nó đổi dấu ở ngoài các điểm bất động, tổng có dấu bằng tổng có dấu trên các điểm bất động, và điều tương tự đúng với các trọng số mà phép đối hợp giữ nguyên.
- Một phép đối hợp phải thay đổi phần tử tại một vị trí mà sự thay đổi không làm dịch chuyển: phép bật tắt $n$, hay phép bật tắt tính chất xấu nhỏ nhất.
- Nguyên lý bao hàm và loại trừ là một phép đối hợp đổi dấu trên các cặp $(x, T)$ với $T \subseteq P(x)$. Nó đếm các hoán vị không điểm bất động và các toàn ánh, và chứng minh đẳng thức nằm sau phép nghịch đảo nhị thức.
- Một định thức là một tổng có dấu trên các hoán vị. Phép đối hợp của Gessel đổi chỗ hai người chơi đầu tiên có điểm số bằng nhau trong một giải đấu, và nó chứng minh công thức định thức Vandermonde.
- Nguyên lý đối hợp của Garsia và Milne biến hai phép đối hợp đổi dấu và một song ánh giữ nguyên dấu thành một song ánh giữa các tập điểm bất động.
- Đường Dyck, cây phẳng, cây nhị phân, phép tam giác phân và phân hoạch không cắt nhau đều được đếm bởi $C_n$, và các ánh xạ tường minh nối chúng với nhau.
- Bổ đề vòng: một dãy số nguyên, mỗi số nhiều nhất là 1, có tổng $k \ge 1$ có đúng $k$ phép quay với mọi tổng riêng phần dương. Nó cho $C_n = \frac{1}{2n+1}\binom{2n+1}{n}$ và định lý lá phiếu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{sgn} a$ | dấu của một phần tử của một tập có dấu | @sec:invol-signed-sets |
| $\operatorname{Fix} \iota$ | tập các điểm bất động của một phép đối hợp | @sec:invol-signed-sets |
