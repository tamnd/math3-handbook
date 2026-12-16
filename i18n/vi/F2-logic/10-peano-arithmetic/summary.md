---
title: Tóm tắt
source: content/F2-logic/10-peano-arithmetic/summary.md
source_hash: "076b49b2"
translator: agent
reviewed_by: ""
---

- Tiên đề quy nạp của một hệ Peano nói về mọi tập con. Logic bậc nhất chỉ phát biểu được quy nạp cho các tập mà công thức định nghĩa, một tiên đề cho mỗi công thức (@def:pa-induction-schema).
- Số học Robinson $\mathsf{Q}$ có tám tiên đề về $0$, $S$, $+$, $\cdot$ và $<$ (@def:pa-robinson). Nó tính toán được với các số hạng số (@prop:pa-numerals), nhưng không chứng minh được các luật tổng quát như $x + y = y + x$ (@prop:pa-q-not-commutative).
- Số học Peano $\mathsf{PA}$ là $\mathsf{Q}$ cùng với lược đồ quy nạp (@def:pa-peano-arithmetic). Nó chứng minh các luật số học và thứ tự, nguyên lý số nhỏ nhất và phép chia có dư (@prop:pa-add-commutative, @prop:pa-order, @prop:pa-least-number, @prop:pa-division).
- $\mathsf{Q}$ quyết định mọi câu bị chặn (@prop:pa-delta-zero-absolute) và chứng minh mọi câu $\Sigma_1$ đúng. Một phép tìm kiếm bị chặn tính được chân lý của một công thức bị chặn (@alg:pa-delta-zero).
- Mỗi tập câu đúng trong $\mathfrak{N}$ có một mô hình không chuẩn đếm được (@thm:pa-nonstandard-exists). Phần chuẩn của nó là một đoạn đầu (@prop:pa-standard-initial), và kiểu thứ tự của nó là $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ (@thm:pa-order-type).
- Nguyên lý tràn: một công thức đúng tại mỗi phần tử chuẩn thì đúng tại một phần tử không chuẩn (@thm:pa-overspill). Vậy phần chuẩn không định nghĩa được (@prop:pa-standard-not-definable), và có một phần tử không chuẩn chia hết cho mọi số chuẩn (@prop:pa-divisible-element).
- Số học Presburger, lý thuyết của phép cộng không có phép nhân, là đầy đủ và quyết định được (@thm:pa-presburger-complete). Phép nhân không định nghĩa được từ phép cộng (@prop:pa-mul-not-definable).
- Định lý Goodstein và định lý Paris-Harrington đúng trong $\mathfrak{N}$ nhưng không chứng minh được trong $\mathsf{PA}$ (@thm:pa-goodstein). Không mô hình không chuẩn nào của $\mathsf{PA}$ có các phép toán tính được (@thm:pa-tennenbaum).
