---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/summary.md
source_hash: "a5d046c7"
translator: agent
reviewed_by: ""
---

- Một đồng luân là một họ đường. Từ một nghịch đảo kèm hai đồng luân ta được một ánh xạ khả nghịch hai phía, và ngược lại (@lem:eqvt-biinv-inverse), nhưng với $\mathrm{id}_A$ nó có thể mang theo một họ vòng.
- Một kiểu co rút được có một tâm và một phép co rút. Các kiểu một điểm có gốc, các cái co rút của kiểu co rút được, và các tổng của những kiểu co rút được trên một đáy co rút được đều co rút được (@prop:eqvt-singleton, @prop:eqvt-retract-contractible, @prop:eqvt-sigma-contractible).
- Thớ đồng luân $\mathrm{fib}_f(b)$ gom các điểm nằm trên $b$, mỗi điểm kèm một đường (@def:eqvt-fibre). Các thớ của một phép chiếu là các giá trị của họ, và các thớ của một ánh xạ gộp lại thành miền xác định của nó (@prop:eqvt-fibre-projection, @prop:eqvt-total-fibres).
- Một tương đương nửa liên hợp có thêm luật tam giác (@def:eqvt-half-adjoint). Mỗi nghịch đảo kèm hai đồng luân trở thành một tương đương nửa liên hợp sau khi ta đổi đồng luân thứ hai (@thm:eqvt-adjointify).
- Các tương đương nửa liên hợp có các thớ co rút được, và các ánh xạ có thớ co rút được là khả nghịch hai phía (@thm:eqvt-contractible-fibres). Vậy từ mỗi định nghĩa trong ba định nghĩa ta được hai định nghĩa kia. Việc chúng là các kiểu tương đương với nhau còn chờ đến Chương 4.
- Các tương đương thỏa mãn quy tắc hai trong ba (@prop:eqvt-two-of-three), tác động lên $\Sigma$ khi đổi kiểu đáy và lên $+$ (@prop:eqvt-type-formers), và tác động lên các kiểu đường (@thm:eqvt-ap-equivalence). Với $\Pi$ khi đổi kiểu đáy, nếu không có tính ngoại diên của hàm, chúng chỉ cho các đường tại từng điểm.
- Một họ ánh xạ gồm các tương đương khi và chỉ khi ánh xạ toàn phần của nó là một tương đương (@thm:eqvt-total).
- Một họ trên $A$ với một điểm nằm trên $a$ có không gian toàn phần co rút được khi và chỉ khi các ánh xạ xuất phát từ $a = x$ là các tương đương. Không gian toàn phần này cũng co rút được khi và chỉ khi họ có quy tắc quy nạp đường có gốc, trong đó quy tắc tính chỉ đúng nhờ một đường (@thm:eqvt-fundamental-identity).
- Một hình vuông là một hình vuông tích thớ khi và chỉ khi các ánh xạ của nó giữa các thớ là các tương đương (@prop:eqvt-pullback-fibres), và ta có thể dán các hình vuông tích thớ (@prop:eqvt-pullback-paste).
- Không chứng minh nào của chương này dùng tính ngoại diên của hàm hay tính đơn trị mà không nói rõ. Tính ngoại diên của hàm chỉ xuất hiện như một giả thiết được nêu tên, trong nhận xét sau @prop:eqvt-type-formers và trong @exr:eqvt-qinv-id.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{singl}(a)$ | kiểu một điểm có gốc $\sum_{x : A} (a = x)$ gồm các đường xuất phát từ $a$ | @sec:eqvt-contractible |
| $\mathrm{fib}_f(b)$ | thớ đồng luân của ánh xạ $f$ trên điểm $b$ | @sec:eqvt-fibres |
| $\mathrm{isHAE}(f)$ | kiểu các dữ liệu tương đương nửa liên hợp trên ánh xạ $f$ | @sec:eqvt-adjoint |
| $\mathrm{isContrMap}(f)$ | kiểu các phép co rút của mọi thớ của ánh xạ $f$ | @sec:eqvt-adjoint |
| $\mathrm{tot}(g)$ | ánh xạ toàn phần của một họ ánh xạ $g$ | @sec:eqvt-families |
| $A \times_C B$ | tích thớ đồng luân của hai ánh xạ đi vào $C$ | @sec:eqvt-pullbacks |
