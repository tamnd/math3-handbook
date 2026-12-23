---
title: Tóm tắt
source: content/D2-combinatorics/08-labelled-structures/summary.md
source_hash: "beab3b36"
translator: agent
reviewed_by: ""
---

- Một lớp gán nhãn có các đối tượng dựng trên các tập nhãn $[n]$, với hữu hạn đối tượng ở mỗi kích thước. Hàm sinh mũ của nó là tổng các $a_n x^n/n!$, và $a_n/n!$ là tổng các $1/s$ trên các hình dạng cỡ $n$, trong đó $s$ đếm các đối xứng của một hình dạng.
- Tích gán nhãn $\mathcal{A} \star \mathcal{B}$ chia các nhãn cho hai đối tượng theo mọi $\binom{n}{k}$ cách, và chuỗi của nó là $A(x) B(x)$. Các dãy, tập hợp và chu trình gồm các đối tượng của $\mathcal{A}$ có các chuỗi $1/(1 - A)$, $\exp A$ và $\log \frac{1}{1 - A}$.
- Các bình, các hoán vị, các hoán vị vòng và các phân hoạch tập hợp có các chuỗi $\exp x$, $1/(1 - x)$, $\log \frac{1}{1 - x}$ và $\exp(\exp x - 1)$. Các phân hoạch tập hợp có thứ tự có chuỗi $1/(2 - \exp x)$.
- Công thức mũ: nếu mỗi đối tượng là tập các phần liên thông của nó, thì $G = \exp C$, và $g_n = \sum_k \binom{n-1}{k-1} c_k \, g_{n-k}$. Một biến thứ hai $u$ cho các phần cho $\exp(u C)$.
- Các đồ thị gán nhãn liên thông có chuỗi $\log \sum_n 2^{\binom{n}{2}} x^n/n!$, và hầu hết mọi đồ thị gán nhãn đều liên thông.
- Các hạn chế trên kích thước các phần cho các phép đối hợp $\exp(x + x^2/2)$, các hoán vị không điểm bất động $e^{-x}/(1 - x)$ và các phân hoạch tập hợp với kích thước khối cho trước. Các số Stirling của cả hai loại có các chuỗi $\exp(u (\exp x - 1))$ và $(1 - x)^{-u}$, và công thức Dobiński là $B_n = \frac{1}{e} \sum_m m^n/m!$.
- Các cây có gốc gán nhãn thỏa mãn $T = x \exp T$, và các ánh xạ của $[n]$ là các tập các chu trình gồm các cây có gốc, với chuỗi $1/(1 - T)$.
- Các hoán vị luân phiên có chuỗi $\sec x + \tan x$. Các số zigzag Euler thỏa mãn $2 E_{n+1} = \sum_k \binom{n}{k} E_k E_{n-k}$, và bảng boustrophedon tính chúng chỉ bằng phép cộng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{A} \star \mathcal{B}$ | tích gán nhãn của hai lớp gán nhãn, với các nhãn được chia theo mọi cách | @sec:lbl-constructions |
| $\operatorname{SET}(\mathcal{A})$ | lớp các tập hữu hạn gồm các đối tượng của một lớp gán nhãn, với các nhãn được chia ra | @sec:lbl-constructions |
