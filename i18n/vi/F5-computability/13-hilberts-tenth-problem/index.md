---
title: "Bài toán thứ mười của Hilbert"
source: content/F5-computability/13-hilberts-tenth-problem/index.md
source_hash: "cfd8172b"
translator: agent
reviewed_by: ""
---

Năm 1900, Hilbert đòi hỏi một phương pháp quyết định xem một phương trình đa thức với hệ số nguyên có nghiệm nguyên hay không. Bảy mươi năm sau, câu trả lời là không. Chương này chứng minh định lý đứng sau câu trả lời đó: các tập c.e. của Chương 8 chính là các tập được định nghĩa bởi các phương trình đa thức.

::: figure fig:mrdp-opening {fig=f5-mrdp-opening width=1.0}
Kế hoạch của chứng minh. Các dãy Pell tăng như các lũy thừa, nên phép lũy thừa là Diophantus. Một lượng từ với mọi bị chặn có thể được gói vào một số duy nhất nhờ định lý phần dư Trung Hoa. Hai bước này cùng nhau biến mọi công thức $\Sigma_1$ thành một phương trình. Các máy thanh ghi của Chương 1 cho một con đường thứ hai, vẽ nét đứt, thay thế bước lượng từ bị chặn nhưng vẫn cần đến phép lũy thừa.
:::

Chứng minh này nối kết công trình của bốn người trong hai mươi năm: Davis, Putnam, Julia Robinson và Matiyasevich. Nó khép lại một vòng trong tập sách: một chương trình, một công thức $\Sigma_1$ và một đa thức giờ đây định nghĩa cùng những tập như nhau. Gói Go là `examples/F5/dioph`.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa các tập Diophantus và chứng tỏ rằng những tập như tập các hợp số là Diophantus;
- chứng minh các sự kiện về các dãy Pell mà chứng minh cần đến, trong đó có bổ đề bước xuống;
- chứng minh rằng $m = n^k$ là Diophantus;
- loại bỏ một lượng từ với mọi bị chặn nhờ định lý phần dư Trung Hoa;
- chứng minh định lý MRDP theo hai cách, và suy ra rằng bài toán thứ mười của Hilbert không có thuật toán;
- suy ra một đa thức cho các số nguyên tố và một phương trình Diophantus phổ dụng.

## Kiến thức cần có

Máy thanh ghi và hàm ghép cặp (@def:rgm-program, @def:rgm-configuration, @alg:rgm-pair), các tập c.e. (@def:cenum-ce, @thm:cenum-equivalent-forms, @prop:cenum-k-ce), các công thức $\Sigma_1$ (@def:ginc-sigma-one, @thm:ginc-ce-sigma-one) và các công thức bị chặn (@def:pa-delta-zero). Phương trình Pell của T1 (@def:pell-equation) có ích nhưng không bắt buộc.
