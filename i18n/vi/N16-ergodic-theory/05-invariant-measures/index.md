---
title: "Độ đo bất biến của các ánh xạ liên tục và tính ergodic duy nhất"
source: content/N16-ergodic-theory/05-invariant-measures/index.md
source_hash: "d255c2c6"
translator: agent
reviewed_by: ""
---

Các số $2^{n^2}$ với $n = 1, 2, 3, \dots$ là $2, 16, 512, 65536, 33554432, \dots$ và các chữ số đầu của chúng là $2, 1, 5, 6, 3, 6, 5, 1, 2, 1, \dots$. Trong đó tỉ lệ của chữ số $1$ là bao nhiêu? @fig:uqe-opening cho thấy tỉ lệ của chín chữ số với $n \le 1000$. Các tỉ lệ này gần với luật Benford, mà N10 chứng minh cho các lũy thừa $2^n$ bằng một phép quay của đường tròn. Với các số mũ $n^2$ ta cần một ánh xạ khác.

::: figure fig:uqe-opening {fig=n16-uqe-opening width=0.95}
Tỉ lệ của mỗi chữ số đầu trong các số $2^{n^2}$ với $1 \le n \le 1000$, và luật Benford $\log_{10}(1 + \frac1d)$.
:::

Các định lý ergodic của Chương 3 nói điều gì xảy ra tại hầu mọi điểm. Ở đây điểm được cho trước, và nó có thể nằm trong một tập không. Chương này lấy một ánh xạ liên tục của một không gian compact và xét mọi độ đo bất biến của nó cùng một lúc. Nếu chỉ có một độ đo như vậy, thì các trung bình của mỗi hàm liên tục hội tụ tại mỗi điểm.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng các điểm cực biên của tập các độ đo bất biến là các độ đo ergodic, và rằng hầu mọi điểm đối với mỗi độ đo đó đều điển hình;
- xấp xỉ các độ đo bất biến của một phép dịch đầy đủ bằng các quỹ đạo tuần hoàn;
- quyết định khi nào một phép quay của một nhóm compact là ergodic duy nhất;
- chứng minh định lý Weyl về các đa thức bằng các tích lệch;
- tìm tần suất của các từ của một phép thế nguyên thủy;
- nêu một ánh xạ cực tiểu có nhiều hơn một độ đo bất biến.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ, các tích lệch và tính ergodic (@def:mps-system, @def:mps-skew, @thm:mps-ergodic-forms), và từ Chương 3 định lý ergodic từng điểm (@thm:bkh-birkhoff). Từ N10 bạn cần các ánh xạ ergodic duy nhất (@def:erg-uniquely-ergodic, @thm:erg-unique-uniform), tiêu chuẩn Weyl (@thm:erg-weyl) và các không gian dãy (@def:symb-cylinder). Từ N6 và N7 bạn cần các độ đo của các phiếm hàm dương (@thm:rmk-riesz) và tôpô yếu-sao (@prop:wtop-sequential, @thm:wtop-krein-milman). @sec:uqe-substitutions dùng định lý Perron và Frobenius từ A2 (@thm:man-perron-frobenius).

Trong chương này $X$ là một không gian mêtric compact khác rỗng với các tập Borel của nó, và $T : X \to X$ liên tục. Ánh xạ này không nhất thiết khả nghịch, nên ánh xạ nhân đôi và các phép dịch một phía cũng được xét đến.
