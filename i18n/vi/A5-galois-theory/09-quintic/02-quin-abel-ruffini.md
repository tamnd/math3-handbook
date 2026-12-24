---
title: Định lý Abel-Ruffini
source: content/A5-galois-theory/09-quintic/02-quin-abel-ruffini.md
source_hash: "8a47256b"
translator: agent
reviewed_by: ""
---

Nhóm của đa thức tổng quát là $S_n$, và A3 đã chứng minh rằng $S_n$ giải được đúng khi $n \leq 4$. Tiêu chuẩn Galois nối hai sự kiện này lại.

::: theorem thm:quin-abel-ruffini (Định lý Abel-Ruffini) {lean="none: Mathlib không tính nhóm Galois của đa thức tổng quát trên trường các hàm đối xứng, và phép tính này được để lại cho một lượt sau"}
Cho $K$ là một trường có đặc số 0 và $n \geq 5$. Khi đó đa thức tổng quát bậc $n$ trên $K$ không giải được bằng căn thức trên $K(s_1, \dots, s_n)$.
:::

::: proof
Trường $K(s_1, \dots, s_n)$ có đặc số 0, vì nó chứa $K$. Theo @thm:quin-general-group và phần thảo luận sau @def:quin-general-polynomial, nhóm Galois của đa thức tổng quát trên trường đó là $S_n$. Với $n \geq 5$, nhóm $S_n$ không giải được (@thm:solv-sn). Theo tiêu chuẩn Galois (@thm:kumm-criterion), đa thức này không giải được bằng căn thức.
:::

Mệnh đề này là **định lý Abel-Ruffini**. Với $n \leq 4$, cùng lập luận đó chạy theo chiều ngược lại: $S_n$ giải được, nên đa thức tổng quát giải được bằng căn thức, và Chương 8 đã tìm ra các công thức.

@fig:quin-tower-fails cho thấy một tháp căn bị kẹt ở đâu. Một tháp cho một dây chuyền các nhóm con trong đó mỗi bước có thương abel. Bước đầu tiên của nó có thể đến $A_n$, nhóm cố định của $\sqrt{\Delta}$, trong đó $\Delta = \delta^2$ với $\delta = \prod_{i<j} (t_i - t_j)$ (@exr:quin-general-discriminant). Dưới $A_n$ không có bước nào được. Với $n \geq 5$, nhóm $A_n$ là nhóm đơn, nên các nhóm con chuẩn tắc duy nhất của nó là $1$ và $A_n$, và $A_n$ không là nhóm abel.

::: figure fig:quin-tower-fails {fig=a5-quin-tower-fails width=0.9}
Đa thức bậc năm tổng quát. Trái: dãy dẫn xuất của $S_5$ dừng ở $A_5$, vì $A_5' = A_5$; các cạnh mang các chỉ số. Phải: các trường tương ứng. Bước $E \subset E(\sqrt\Delta)$ là một căn bậc hai. Bước từ $E(\sqrt\Delta)$ đến $F$ có nhóm đơn $A_5$ cấp 60, và không có bước căn nào dẫn vào nó.
:::

## Định lý nói gì

Một công thức bằng căn thức cho phương trình bậc năm sẽ là một biểu thức theo các hệ số $s_1, \dots, s_5$, dựng bằng các phép toán trường và các căn. Nó sẽ cho một nghiệm của đa thức bậc năm tổng quát trong một mở rộng căn của $K(s_1, \dots, s_5)$. Định lý Abel-Ruffini nói rằng không có biểu thức nào như vậy.

Định lý không nói trực tiếp điều gì về một đa thức bậc năm cụ thể có hệ số hữu tỉ. Đa thức $x^5 - 2$ giải được bằng căn thức, và $x^5 - 5x + 12$ cũng vậy; @sec:quin-solvable bàn về nhóm của nó. Đa thức tổng quát có nhóm lớn nhất có thể, và việc thay các chữ cái bằng các số chỉ có thể làm nhóm nhỏ đi (@pit:quin-specialize). Để chứng tỏ một đa thức bậc năm cụ thể không giải được, ta phải tính nhóm của nó, như @sec:quin-example làm.

Định lý cũng không nói gì chống lại các phương pháp khác. Các nghiệm của mọi đa thức có hệ số hữu tỉ có thể được tính với độ chính xác tùy ý, chẳng hạn bằng phương pháp chia đôi hoặc phương pháp Newton. Chúng thậm chí có thể được viết ở dạng đóng bằng các hàm khác ngoài căn, như @sec:quin-beyond giải thích. Định lý nói về một loại công thức.

::: pitfall pit:quin-one-polynomial (Tổng quát không giống với mọi)
“Không có công thức cho phương trình bậc năm” không có nghĩa là mỗi đa thức bậc năm đều không giải được. Nó có nghĩa là không có một biểu thức duy nhất bằng căn thức theo các hệ số đúng cho mọi đa thức bậc năm. Nhiều đa thức bậc năm, như $x^5 - 2$, giải được bằng căn thức.
:::

## Ruffini và Abel

Ruffini đưa ra chứng minh đầu tiên năm 1799 [@ruffini1799], trong một cuốn sách dày hơn 500 trang. Ông chứng tỏ rằng các hàm của năm chữ cái nhận ít giá trị dưới các hoán vị, một lập luận đếm theo tinh thần của Lagrange. Chứng minh của ông có một lỗ hổng: ông giả sử rằng mọi căn trong một công thức là một hàm hữu tỉ của các nghiệm (@exr:quin-ruffini1799). Abel đưa ra một chứng minh trong một tập sách nhỏ năm 1824 và lấp lỗ hổng đó trong chứng minh đầy đủ năm 1826 [@abel1826b]. Tiêu chuẩn Galois giải thích cả hai chứng minh, và nó đi tới các phương trình riêng lẻ mà hai chứng minh đó không đi tới.

::: check chk:quin-abel-ruffini
1. Đa thức tổng quát bậc 4 trên $\mathbb{Q}$ có giải được bằng căn thức không? Kết quả nào của Chương 8 nói vậy?
2. Hãy nêu một đa thức bậc năm trên $\mathbb{Q}$ giải được bằng căn thức, và nhóm của nó.
3. Trong @fig:quin-tower-fails, trường cố định nào ứng với $A_5$, và vì sao nó là một mở rộng căn của $E$?
:::
