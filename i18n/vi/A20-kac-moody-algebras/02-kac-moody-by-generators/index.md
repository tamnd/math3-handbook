---
title: "Đại số Kac-Moody cho bởi các phần tử sinh và các hệ thức"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/index.md
source_hash: "c605dc63"
translator: agent
reviewed_by: ""
---

Một ma trận Cartan suy rộng cho các quy tắc về móc: $[e_i, f_j] = \delta_{ij} h_i$ và $[h_i, e_j] = a_{ij} e_j$. Các phần tử sinh của một đại số Lie nửa đơn trong A9 thỏa các quy tắc này. Nhưng với $n \ge 2$, chỉ riêng các quy tắc này luôn cho một đại số có chiều vô hạn, nên ta vẫn phải cho một số móc bằng không. Chương này chọn các móc ấy theo cách duy nhất dùng được: ta áp đặt các quy tắc, rồi chia cho iđêan lớn nhất có giao với bao tuyến tính của các $h_i$ bằng $0$. Kết quả là đại số Kac-Moody $\mathfrak{g}(A)$. Ta chứng minh rằng đại số này có dạng như ta chờ đợi, rằng nó thỏa các hệ thức Serre, rằng với một ma trận Cartan nó chính là đại số nửa đơn của A9, và ta tìm xem khi nào nó đơn. Một chương trình nhỏ tính các không gian nghiệm đầu tiên của nó.

::: figure fig:kmal-opening {fig=a20-kmal-opening width=0.95}
Các móc đầu tiên của $e_1$ và $e_2$, vẽ tại bậc $(k_1, k_2)$ của chúng. Một mũi tên sang phải là $\operatorname{ad} e_1$, một mũi tên đi lên là $\operatorname{ad} e_2$. Các chấm đặc là các móc khác không, các dấu chéo là các móc phải bằng không. (a) Với $\mathfrak{sl}_3$, các móc dừng tại $(1, 1)$. (b) Với $(2, -2; -2, 2)$, các móc đi tiếp dọc đường chéo; $(2, 1)$ khác không và $(3, 1)$ bằng không.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dựng một thể hiện của ma trận và giải thích vì sao $\dim \mathfrak{h} = 2n - \operatorname{rank} A$;
- chứng minh phân tích tam giác của đại số lớn $\tilde{\mathfrak{g}}(A)$ và chứng minh rằng hai nửa của nó là tự do;
- định nghĩa $\mathfrak{g}(A)$ qua iđêan $\mathfrak{r}$, và dùng @lem:kmal-vacuum để quyết định một phần tử có bằng không hay không;
- nhận diện một đại số Lie nửa đơn là $\mathfrak{g}(C^T)$, và chứng minh các hệ thức Serre và tính lũy linh địa phương trong $\mathfrak{g}(A)$;
- mô tả các iđêan của $\mathfrak{g}(A)$ và quyết định khi nào $\mathfrak{g}(A)$ đơn;
- tính các bội của nghiệm ở bậc thấp, bằng tay và bằng một chương trình.

## Kiến thức cần có

Từ Chương 1 bạn cần các ma trận Cartan suy rộng (@def:gcmx-generalized-cartan), các ma trận không phân tích được (@def:gcmx-indecomposable) và ba kiểu (@def:gcmx-types). Từ A9 bạn cần [[free-lie-algebra|đại số Lie tự do]] và các đại số cho bởi các phần tử sinh và các hệ thức (@def:pbw-free, @def:pbw-relations), cùng [[universal-enveloping-algebra|đại số bao]] của một đại số Lie tự do (@thm:pbw-free-envelope). Bạn cũng cần [[root-space-decomposition|phân tích không gian nghiệm]] (@prop:rtsp-decomposition), các quy tắc giao hoán của $\mathfrak{sl}_2$ (@lem:sltw-commutation), và các phần tử sinh của một đại số nửa đơn (@prop:dynk-serre-hold). [[tensor-algebra|Đại số tensor]] của A6 xuất hiện trong @sec:kmal-big.
