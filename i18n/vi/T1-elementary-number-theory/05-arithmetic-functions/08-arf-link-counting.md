---
title: 'Liên hệ: bao hàm và loại trừ'
source: content/T1-elementary-number-theory/05-arithmetic-functions/08-arf-link-counting.md
source_hash: "32479f09"
translator: agent
reviewed_by: ""
---

Mục này liên hệ nghịch đảo Möbius với các phương pháp đếm của D1. Các chương sau không phụ thuộc vào nó.

## Nghịch đảo Möbius như bao hàm và loại trừ {#sec:arf-inclusion link=D1}

Cho $n$ có các ước nguyên tố phân biệt $p_1, \dots, p_r$. Để đếm các $k \leq n$ nguyên tố cùng nhau với $n$, gọi $A_i$ là tập các bội của $p_i$ trong $\{1, \dots, n\}$. Với một tập chỉ số $S$, giao của các $A_i$ với $i \in S$ là tập các bội của $d_S = \prod_{i \in S} p_i$, và nó có $n/d_S$ phần tử. [[inclusion-exclusion|Nguyên lý bao hàm và loại trừ]] cho
$$
\varphi(n) = \sum_{S \subseteq \{1, \dots, r\}} (-1)^{|S|} \frac{n}{d_S} = \sum_{d \mid n} \mu(d) \frac{n}{d} ,
$$
vì các số $d_S$ chính là các ước không có ước chính phương của $n$, và $\mu(d_S) = (-1)^{|S|}$. Đây lại là @prop:arf-phi-mobius; D1 chứng minh nó theo cách này.

Sự tương ứng này là tổng quát. Các ước của một số không có ước chính phương $n = p_1 \cdots p_r$ tương ứng với các tập con của $\{1, \dots, r\}$, và $d \mid e$ khi và chỉ khi tập con của $d$ nằm trong tập con của $e$. Qua tương ứng này, nghịch đảo Möbius trên các ước của $n$ là công thức bao hàm và loại trừ cho các tập con. Với một $n$ có ước chính phương lớn hơn 1, các ước tạo thành một lưới, như trong @fig:arf-divisor-lattice, và $\mu$ là tích của các hàm ứng với từng số nguyên tố. Vậy $\mu(e/d)$ khác 0 chỉ khi $e/d$ không có ước chính phương, tức là khi $d$ nằm dưới $e$ nhiều nhất một bước theo mỗi hướng của lưới.

Năm 1964, Rota nhận ra rằng cả hai là trường hợp riêng của một ý tưởng. Mọi [[partial-order|tập sắp thứ tự bộ phận]] hữu hạn đều có một hàm Möbius, định nghĩa bởi một nghịch đảo giống như của @thm:arf-convolution-group, và một công thức nghịch đảo. Với các tập con của một tập, nó cho bao hàm và loại trừ, và với các ước của $n$, nó cho hàm $\mu$ cổ điển.

D1 đếm mọi vòng cổ, nguyên thủy hay không, bằng các phép xoay của một đường tròn. Số đếm là
$$
\frac{1}{n} \sum_{d \mid n} \varphi(d) \, a^{n/d} ,
$$
theo bổ đề Burnside: phép xoay $k$ vị trí cố định $a^{\gcd(k, n)}$ chuỗi, và $\gcd(k, n) = n/d$ với đúng $\varphi(d)$ giá trị của $k$. Với $a = 2$ và $n = 4$, nó cho $(16 + 4 + 2 \cdot 2)/4 = 6$: 3 vòng cổ nguyên thủy của @sec:arf-mobius, cùng với $0000$, $1111$ và $0101$.
