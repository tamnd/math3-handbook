---
title: "Ghi chú"
source: content/T5-local-fields/08-different-discriminant/notes.md
source_hash: "bc155842"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1882, Dedekind đưa ra iđêan sai phân cho các trường số. Ông gọi nó là *Grundideal*, và chứng tỏ rằng chuẩn của nó là biệt thức [@dedekind1882]. Với một iđêan nguyên tố phân nhánh hiền, ông tìm ra số mũ $e - 1$. Trường hợp hoang dã thì ông chưa giải quyết được. Hensel tìm lũy thừa chính xác của một số nguyên tố trong biệt thức, và câu hỏi này là một trong những lý do dẫn ông đến các khai triển theo lũy thừa của $p$ [@hensel1897]. Cận trên trong @thm:ldif-exponent bắt nguồn từ ông.

Bản báo cáo năm 1897 của Hilbert có công thức với cấp của các nhóm phân nhánh [@hilbert1897]. Công thức này ra đời trước lý thuyết tổng quát về các trường đầy đủ. Hilbert làm việc với các iđêan của các trường số chứ không dùng bổ sung đầy đủ.

Năm 1926, Ore tìm ra những số mũ nào xuất hiện [@ore1926]. Cho $K$ là một mở rộng hữu hạn của $\mathbb{Q}_p$. Ta viết số mũ của một mở rộng phân nhánh hoàn toàn bậc $n$ dưới dạng $d = n - 1 + j$, rồi chia có dư: $j = an + b$ với $0 \leq b < n$. Khi đó $j$ xuất hiện khi và chỉ khi
$$ \min(v_L(b), v_L(n)) \leq j \leq v_L(n) , $$
trong đó $v_L(b) = n\,v_K(b)$ và $v_L(0) = \infty$. Khi $K = \mathbb{Q}_2$ và $n = 4$, điều kiện này loại $j = 2$ và $j = 4$, tức là loại $d = 5$ và $d = 7$, như trong @ex:ldif-exponents. Có thể suy ra ngay một chiều từ @eq:ldif-eisenstein: hạng tử ứng với $i$ bằng $n - 1 + j$ khi và chỉ khi $n\,v_K(ia_i) + i = n + j$.

## Đi tiếp từ đây

Chương 10 trở lại với các trường địa phương có đặc số $p$, trong đó số mũ của iđêan sai phân không bị chặn. Trong T6, mỗi đồng cấu $\chi$ của một nhóm Galois abel có một dẫn tử, với số mũ $c(\chi)$ của @exr:ldif-conductors. Biệt thức là tích của các dẫn tử, đối với các trường địa phương và cả đối với các trường số. Trong T20, câu hỏi của @sec:ldif-finite trở thành một bài toán đếm: có bao nhiêu trường bậc $n$ với $\lvert d_E \rvert \leq X$?

Mathlib định nghĩa iđêan sai phân cho một mở rộng các miền Dedekind (`differentIdeal`). Mathlib có công thức cho tháp mở rộng (`differentIdeal_eq_differentIdeal_mul_differentIdeal`), cả hai phần của @prop:ldif-derivative (`aeval_derivative_mem_differentIdeal`, `conductor_mul_differentIdeal`), và định lý nói rằng các iđêan nguyên tố là ước của iđêan sai phân chính là các iđêan nguyên tố phân nhánh (`dvd_differentIdeal_iff`) [@mathlib2026]. Công thức Hilbert là một việc còn để ngỏ cho phần Lean của bộ sách này.

## Sách khác

[@serre1979, Các chương III và IV] trình bày iđêan sai phân cho các miền Dedekind, và công thức Hilbert cùng với các nhóm phân nhánh. [@neukirch1999, Chương III, Mục 2] trình bày iđêan sai phân cùng với các vi phân, và cho biệt thức một ý nghĩa hình học. [@cohen1993, Chương 6] có các thuật toán để lập bảng các trường bậc ba.
