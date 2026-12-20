---
title: Tóm tắt
source: content/F7-type-theory/11-identity-types/summary.md
source_hash: "c7b5f6dd"
translator: agent
reviewed_by: ""
---

- Đẳng thức có hai dạng: đẳng thức định nghĩa, do nhân kiểm tra quyết định, và kiểu đồng nhất, mà các hạng thức là các chứng minh (@fig:idty-opening). Trong Lean, `Eq` là kiểu đồng nhất trong `Prop`, và một phép viết lại là một phép khử.
- Kiểu đồng nhất có quy tắc hình thành, $\mathrm{refl}$ và hàm khử J cùng quy tắc tính toán của nó (@def:idty-identity, @def:idty-j, @fig:idty-j). `Eq.rec` của Lean là J ở dạng có gốc. Nhân kiểm tra của Chương 9 chấp nhận `Id` và J (@alg:idty-j).
- Quy nạp đường cho tính đối xứng, tính bắc cầu, tác động của hàm và phép vận chuyển (@prop:idty-symm, @prop:idty-trans, @prop:idty-ap, @def:idty-transport, @prop:idty-transport, @fig:idty-transport). Các đường của một kiểu tạo thành một grupoit sai khác các đường (@thm:idty-groupoid, @fig:idty-groupoid), và nhân kiểm tra xét từng luật (@alg:idty-paths).
- UIP và tiên đề K tương đương (@def:idty-uip, @thm:idty-k-uip), và mô hình grupoit cho thấy không điều nào trong hai điều đó suy ra được từ các quy tắc (@thm:idty-hofmann-streicher, @fig:idty-groupoid-model). Trong Lean cả hai đều đúng nhờ tính không phân biệt chứng minh (@prop:idty-lean-uip).
- Tính ngoại diên của hàm cũng không suy ra được từ các quy tắc. Lean chứng minh nó từ các thương, và các kiểu W cần đến nó.
- Đọc các kiểu như không gian: kiểu co rút được, mệnh đề và tập là các mức h đầu tiên (@def:idty-contractible, @fig:idty-hlevels). Tương đương là các ánh xạ khả nghịch hai phía (@def:idty-equivalence), và các kiểu hữu hạn nhỏ có $n!$ tương đương (@alg:idty-equivs).
- Tiên đề đơn trị làm cho $\mathrm{idtoeqv}$ là một tương đương (@def:idty-univalence, @fig:idty-univalence) và kéo theo tính ngoại diên của hàm (@thm:idty-ua-funext). Nó có các mô hình trong các tập đơn hình và trong các tập lập phương.
- `Bool ≃ Bool` có hai phần tử (@prop:idty-bool-equivs, @fig:idty-bool), nên tính đơn trị mâu thuẫn với tính không phân biệt chứng minh của Lean (@thm:idty-not-lean, @fig:idty-lean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{Id}_A(a, b)$ | kiểu đồng nhất của các hạng thức $a$ và $b$ của $A$ | @sec:idty-rules |
| $\mathrm{refl}_a$ | đường phản xạ của $a$ | @sec:idty-rules |
| $\mathrm{J}$ | hàm khử của kiểu đồng nhất, quy nạp đường | @sec:idty-rules |
| $\mathrm{sym}(p)$ | nghịch đảo của đường $p$ | @sec:idty-groupoid |
| $\mathrm{trans}(p, q)$ | hợp thành của các đường $p$ và $q$ | @sec:idty-groupoid |
| $\mathrm{ap}_f$ | tác động của hàm $f$ lên các đường | @sec:idty-groupoid |
| $\mathrm{transport}^P(p, u)$ | phép vận chuyển $u$ dọc theo đường $p$ trong họ $P$ | @sec:idty-groupoid |
| $\mathrm{isContr}(A)$ | kiểu các chứng minh rằng $A$ co rút được | @sec:idty-homotopy |
| $\mathrm{isProp}(A)$ | kiểu các chứng minh rằng $A$ là một mệnh đề | @sec:idty-homotopy |
| $\mathrm{isSet}(A)$ | kiểu các chứng minh rằng $A$ là một tập | @sec:idty-homotopy |
| $\mathrm{biinv}(f)$ | kiểu các nghịch đảo trái và phải của $f$ cùng các đường của chúng | @sec:idty-homotopy |
| $A \simeq B$ | kiểu các tương đương từ $A$ tới $B$ | @sec:idty-homotopy |
| $\mathrm{idtoeqv}$ | ánh xạ từ các đường giữa các kiểu tới các tương đương | @sec:idty-homotopy |
| $\mathrm{ua}$ | nghịch đảo của $\mathrm{idtoeqv}$ do tính đơn trị cho | @sec:idty-homotopy |
