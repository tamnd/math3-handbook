---
title: Số học Peano và các mô hình không chuẩn của nó
source: content/F2-logic/10-peano-arithmetic/index.md
source_hash: "3281e4a4"
translator: agent
reviewed_by: ""
---

F1 đã chứng minh rằng hai hệ Peano bất kỳ đều đẳng cấu, nên các tiên đề Peano mô tả các số tự nhiên sai khác một đẳng cấu. Chương 8 đã tìm ra một cấu trúc thỏa mọi câu đúng về $(\mathbb{N}, 0, S, +, \cdot, <)$ nhưng không đẳng cấu với nó. Cả hai kết quả đều đúng. Sự khác biệt nằm ở tiên đề quy nạp. Trong F1, tiên đề này nói về mọi tập con của các số. Một câu bậc nhất chỉ nói được về các phần tử, nên một lý thuyết bậc nhất chỉ phát biểu được quy nạp cho các tập mà công thức định nghĩa.

Chương này viết ra các tiên đề Peano bậc nhất và nghiên cứu những gì chúng chứng minh được và những gì chúng bỏ ngỏ. Một mô hình của các tiên đề này có một phần tử nằm trên mọi số hạng số là một *mô hình không chuẩn*. Các phần tử của nó bắt đầu bằng một bản sao của $\mathbb{N}$, và các phần tử còn lại xếp thành các khối, mỗi khối có thứ tự như $\mathbb{Z}$. Khi mô hình đếm được, các khối được sắp thứ tự như $\mathbb{Q}$. @fig:pa-opening cho thấy thứ tự này.

::: figure fig:pa-opening {fig=f2-pa-opening width=0.95}
Thứ tự của một mô hình không chuẩn đếm được của số học Peano. Nó bắt đầu bằng các số chuẩn $0, 1, 2, \dots$, một bản sao của $\mathbb{N}$. Phía trên chúng là các khối, mỗi khối là một bản sao của $\mathbb{Z}$, quanh các phần tử như $c$, $2c$ và $c^2$. Các khối không có khối đầu tiên và không có khối cuối cùng, và giữa hai khối bất kỳ có một khối thứ ba, nên các khối được sắp thứ tự như $\mathbb{Q}$.
:::

@sec:pa-two-kinds so sánh tiên đề quy nạp của F1 với dạng bậc nhất của nó. @sec:pa-axioms đưa ra số học Robinson $\mathsf{Q}$ và số học Peano $\mathsf{PA}$. @sec:pa-proves suy ra các luật số học trong $\mathsf{PA}$, và chỉ ra rằng $\mathsf{Q}$ tính được chân trị của mỗi câu có lượng từ bị chặn. @sec:pa-nonstandard dựng các mô hình không chuẩn và tìm thứ tự của chúng. @sec:pa-overspill chứng minh nguyên lý tràn, nói rằng một công thức đúng tại mọi số chuẩn thì cũng đúng tại một số không chuẩn. @sec:pa-presburger xét các số với phép cộng và không có phép nhân, ở đó các tiên đề quyết định được mọi câu. @sec:pa-independent phát biểu các định lý về số tự nhiên đúng nhưng $\mathsf{PA}$ không chứng minh được.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao quy nạp bậc nhất chỉ áp dụng cho các tập định nghĩa được, và vì sao điều đó cho phép có các mô hình không chuẩn;
- phát biểu các tiên đề của $\mathsf{Q}$ và $\mathsf{PA}$, và suy ra các luật số học từ chúng;
- chỉ ra bằng một phản mô hình rằng $\mathsf{Q}$ không chứng minh được một câu;
- quyết định chân trị của một câu có lượng từ bị chặn, bằng tay và bằng chương trình;
- mô tả thứ tự của một mô hình không chuẩn đếm được của $\mathsf{PA}$ và chứng minh rằng nó có dạng đó;
- dùng nguyên lý tràn để tìm các phần tử không chuẩn có những tính chất cho trước;
- tính các dãy Goodstein, và phát biểu điều mà số học Peano không chứng minh được về chúng.

## Kiến thức cần có

Bạn cần Chương 8: tính compact (@thm:lsk-compactness), các mô hình đếm được (@cor:henk-countable-model) và mô hình không chuẩn của @prop:lsk-nonstandard-n. Từ Chương 9, bạn cần các tập định nghĩa được (@def:dfn-definable), định lý Cantor về các thứ tự trù mật đếm được (@thm:dfn-cantor) và các tập tuần hoàn của số học Presburger (@prop:dfn-presburger-periodic). Từ Chương 7, bạn cần định lý đầy đủ ở dạng @cor:henk-strong-completeness. Từ F1, bạn cần các hệ Peano (@def:peano-system), [[proof-by-induction|chứng minh quy nạp]] và phép chia có dư (@thm:division-algorithm).
