---
title: Tóm tắt
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/summary.md
source_hash: "870e3c0c"
translator: agent
reviewed_by: ""
---

1. Nếu $A$ là một phần của một tập hữu hạn $U$, thì $|A^{c}| = |U| - |A|$. Để đếm những gì bạn muốn, hãy đếm tất cả rồi trừ đi những gì bạn không muốn. Đây là đếm phần bù, và đó là cách thường dùng để đếm với cụm từ “ít nhất một”.
2. “Trước hết chọn một trong các đối tượng đặc biệt, rồi chọn phần còn lại” đếm cùng một thứ nhiều lần. Hãy chữa lỗi này bằng phần bù, hoặc chia số đếm theo số chính xác các đối tượng đặc biệt.
3. Hợp $A \cup B$ chứa các phần tử thuộc $A$ hoặc thuộc $B$ hoặc thuộc cả hai, và giao $A \cap B$ chứa các phần tử thuộc cả hai. Một biểu đồ Venn vẽ các tập là những đường cong kín chồng lên nhau bên trong một hình chữ nhật biểu diễn $U$.
4. Với hai tập hữu hạn, $|A \cup B| = |A| + |B| - |A \cap B|$. Tổng $|A| + |B|$ đếm các phần tử thuộc cả hai tập hai lần, nên ta trừ chúng một lần.
5. Với ba tập, $|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|$. Để chứng minh một quy tắc như vậy, hãy đếm số lần vế phải đếm mỗi phần tử.
6. Nguyên lý bao hàm và loại trừ: $|A_1 \cup \dots \cup A_n| = S_1 - S_2 + S_3 - \dots + (-1)^{n-1} S_n$, trong đó $S_k$ là tổng số phần tử của các giao của $k$ tập. Khi tất cả các giao của $k$ tập có cùng số phần tử $N_k$, thì $S_k = \binom{n}{k} N_k$.
7. Một hoán vị không điểm bất động của $n$ đối tượng là một hoán vị trong đó không đối tượng nào ở đúng vị trí của nó. Có $D_n = n!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \dots + (-1)^n \frac{1}{n!}\right)$ hoán vị như vậy, và $D_1, D_2, \dots, D_6$ là 0, 1, 2, 9, 44 và 265.
8. Tỉ lệ $\frac{D_n}{n!}$ của các hoán vị là hoán vị không điểm bất động gần với $\frac{1}{e} \approx 0.368$ khi $n$ từ khoảng 5 trở lên. Trong trò Ông già Noel bí mật với 5 người trở lên, một lần rút thất bại khoảng 63 lần trong 100 lần.
9. Đúng $k$ đối tượng ở lại đúng vị trí của chúng trong $\binom{n}{k} D_{n-k}$ hoán vị, với $D_0 = 1$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert A \rvert$ | số phần tử của một tập hữu hạn $A$ | @sec:inx-complement |
| $A^{c}$ | phần bù của $A$: các phần tử của $U$ không thuộc $A$ | @sec:inx-complement |
| $A \cup B$ | hợp của $A$ và $B$ | @sec:inx-two |
| $A \cap B$ | giao của $A$ và $B$ | @sec:inx-two |
| $D_n$ | số hoán vị không điểm bất động của $n$ đối tượng | @sec:inx-derange |
