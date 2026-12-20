---
title: "Các bậc và phương pháp ưu tiên của Friedberg và Muchnik"
source: content/F5-computability/11-turing-degrees/index.md
source_hash: "61885d65"
translator: agent
reviewed_by: ""
---

Chương 10 đã so sánh các tập bằng các phép quy dẫn có lời sấm. Chương này gộp các tập quy dẫn được về nhau thành các bậc và nghiên cứu thứ tự của chúng. Năm 1944 Post hỏi liệu mọi tập c.e. không quyết định được có khó bằng $K$ hay không. Friedberg và Muchnik trả lời là không, bằng một phương pháp chứng minh mới.

::: figure fig:tdeg-opening {fig=f5-tdeg-opening width=0.9}
Các bậc Turing c.e. $\mathbf{0}$, bậc của các tập quyết định được, nằm ở dưới cùng, và $\mathbf{0}'$, bậc của $K$, nằm ở trên cùng. Các bậc $\mathbf{a}$ và $\mathbf{b}$ của các tập $A$ và $B$ của Friedberg và Muchnik nằm thực sự giữa hai bậc đó, và không bậc nào nằm dưới bậc kia.
:::

Bốn mục đầu dùng các phép quy dẫn nhiều-một. Các tập sáng tạo là các tập c.e. khó bằng $K$, và các tập đơn của Post không sáng tạo. Ba mục cuối dùng các phép quy Turing và dựng các tập theo từng giai đoạn. Gói Go là `examples/F5/priority`.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các bậc m và các bậc Turing, cùng với thứ tự, phép nối và bước nhảy của chúng;
- chứng minh rằng $K$ và tập các định lý của một lý thuyết nhất quán chứa $\mathsf{Q}$ là sáng tạo;
- chứng minh các định lý của Myhill: các tập sáng tạo là đầy đủ $1$, và các tập tương đương $1$ thì đẳng cấu tính được;
- dựng một tập đơn và chứng tỏ rằng nó không sáng tạo;
- dựng hai bậc không so sánh được nằm dưới $\mathbf{0}'$ bằng các mở rộng hữu hạn;
- theo dõi một cách dựng ưu tiên với tổn thương hữu hạn, và chứng minh định lý của Friedberg và Muchnik.

## Kiến thức cần có

Từ F1 bạn cần định lý Cantor (@thm:cantor-power-set). Từ F2 bạn cần phương pháp qua lại (@thm:dfn-cantor). Từ các Chương 6 đến 8 bạn cần định lý s-m-n (@thm:halt-smn), các phép quy dẫn (@def:rice-many-one), các tập c.e. (@def:cenum-ce) và định lý đệ quy có tham số (@prop:cenum-parameters). Từ các Chương 9 và 10 bạn cần phép so sánh của Rosser (@prop:ginc-rosser), lời sấm (@def:ahier-oracle), nguyên lý sử dụng (@prop:ahier-use) và bước nhảy (@thm:ahier-jump).
