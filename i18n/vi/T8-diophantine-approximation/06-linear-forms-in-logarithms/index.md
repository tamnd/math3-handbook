---
title: "Lý thuyết Baker về các dạng tuyến tính của các lôgarit"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/index.md
source_hash: "e8cb8d54"
translator: agent
reviewed_by: ""
---

Một lũy thừa của $2$ không bao giờ là một lũy thừa của $3$, trừ trường hợp $2^0 = 3^0$. Hai lũy thừa như vậy có thể gần nhau đến mức nào? Trong @fig:dbak-powers, ta tìm hai vạch gần như trùng nhau.

::: figure fig:dbak-powers {fig=t8-dbak-powers width=0.95}
Các lũy thừa của $2$ (phía trên đường thẳng) và của $3$ (phía dưới đường thẳng) trên một thang lôgarit. Sau $2^3$ và $3^2$, hai vạch đầu tiên gần như trùng nhau là $2^8$ và $3^5$. Cặp tiếp theo là $2^{19}$ và $3^{12}$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính độ cao và độ đo Mahler, và liệt kê mọi số có bậc và độ cao bị chặn;
- chứng minh định lý Baker về sự độc lập của các lôgarit;
- đọc được hằng số trong một cận dưới tường minh cho một dạng tuyến tính của các lôgarit;
- giải trọn vẹn một phương trình có số mũ chưa biết, từ cận ban đầu đến một bảng.

## Kiến thức cần có

Từ Chương 3, bạn cần tính siêu việt của $\pi$ (@thm:dliu-pi). Từ Chương 5, bạn cần [[siegel-lemma|bổ đề Siegel]] (@cor:dgsc-siegel-number-field) và [[liouville-inequality|bất đẳng thức Liouville]] (@lem:dgsc-liouville). Từ T2, bạn cần các chỗ của một [[number-field|trường số]] (@thm:padl-places), và từ T1, bạn cần các [[continued-fraction|liên phân số]]. Từ N5, bạn cần nguyên lý môđun cực đại (@thm:cif-maximum-modulus).
