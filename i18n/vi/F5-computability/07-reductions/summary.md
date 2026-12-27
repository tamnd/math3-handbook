---
title: Tóm tắt
source: content/F5-computability/07-reductions/summary.md
source_hash: "33925789"
translator: agent
reviewed_by: ""
---

- Một phép quy dẫn nhiều-một $f$ từ $A$ đến $B$ là một hàm toàn phần tính được với $x \in A \iff f(x) \in B$; một phép quy dẫn một-một là một phép quy dẫn như vậy có tính đơn ánh (@def:rice-many-one, @fig:rice-reduction). Các phép quy dẫn hợp thành được, và tính quyết định được đi xuống theo chúng, nên tính không quyết định được đi lên (@prop:rice-transitive, @prop:rice-down). $K$ và $K_0$ quy dẫn về nhau (@prop:rice-k-k0).
- Tính toàn phần, tính tương đương, việc dừng trên $0$, tính rỗng và việc là hằng $0$ đều không quyết định được, nhờ một chương trình dựng bằng định lý s-m-n (@prop:rice-totality, @prop:rice-equivalence).
- Định lý Rice: mọi tập chỉ số khác $\emptyset$ và $\mathbb{N}$ đều không quyết định được. Các tính chất của văn bản chương trình hoặc của thời gian chạy của nó không thuộc phạm vi định lý (@def:rice-index-set, @thm:rice-rice, @fig:rice-rice).
- Bài toán tương ứng Post không quyết định được: thể hiện ứng với một máy có lời giải đúng khi lần chạy dừng. Trên một chữ cái nó quyết định được (@def:rice-pcp, @lem:rice-pcp-run, @thm:rice-pcp, @prop:rice-pcp-unary, @fig:rice-pcp, @fig:rice-pcp-from-tm).
- Bài toán từ cho nửa nhóm không quyết định được, nhờ một hệ Thue tất định của một máy. Bài toán từ của một nhóm có trình bày hữu hạn nào đó và bài toán lát mặt phẳng cũng không quyết định được, nhưng hai điều này chỉ được phát biểu, không có chứng minh (@def:rice-thue-system, @thm:rice-word-semigroups, @thm:rice-word-groups, @thm:rice-tiling, @fig:rice-thue, @fig:rice-wang).
- Định lý Church: lần chạy của một máy là một câu bậc nhất hằng đúng logic đúng khi máy dừng, nên tính hằng đúng logic không quyết định được (@prop:rice-tableau-sentence, @thm:rice-church, @fig:rice-tableau).
- Tính khả tử của các ma trận nguyên $3 \times 3$ và bài toán thứ mười của Hilbert không quyết định được. Điều thứ nhất chỉ được phát biểu, và Chương 13 chứng minh điều thứ hai. Mỗi câu hỏi riêng lẻ đều có câu trả lời, và cái không có là một phương pháp đồng nhất (@thm:rice-mortality, @fig:rice-mortality).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \le_m B$ | $A$ quy dẫn nhiều-một được về $B$ | @sec:rice-reductions |
| $A \le_1 B$ | $A$ quy dẫn một-một được về $B$ | @sec:rice-reductions |
| $\mathrm{Tot}$ | các chỉ số của các hàm toàn phần | @sec:rice-programs |
| $\mathrm{Eq}$ | các cặp chỉ số của cùng một hàm | @sec:rice-programs |
| $E$ | các chỉ số của hàm rỗng | @sec:rice-programs |
| $\mathrm{PCP}$ | các thể hiện của bài toán tương ứng có lời giải | @sec:rice-pcp |
| $D_{M, w}$ | thể hiện ứng với máy $M$ trên đầu vào $w$ | @sec:rice-pcp |
| $T_M$ | hệ nửa Thue của máy $M$ | @sec:rice-word |
| $x \sim y$ | $x$ và $y$ tương đương trong một hệ Thue | @sec:rice-word |
| $\sigma_w$ | câu mô tả lần chạy trên $w$ | @sec:rice-church |
