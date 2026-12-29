---
title: "Tiên đề đơn trị và tính ngoại diên của hàm"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/index.md
source_hash: "fa966a79"
translator: agent
reviewed_by: ""
---

Chương này thêm tiên đề duy nhất của cuốn sách. Tiên đề đơn trị nói rằng các đường giữa hai kiểu của một vũ trụ tương ứng với các tương đương giữa hai kiểu đó. Tiên đề trả lời câu hỏi của Chương 1: kiểu $\mathbf{2} = \mathbf{2}$ có một phần tử cho mỗi cách ghép $\mathbf{2}$ với chính nó. Từ tiên đề, ta suy ra một nguyên lý quy nạp cho các tương đương, và suy ra tính ngoại diên của hàm. Với hai công cụ này, ta chứng minh bốn sự kiện. Việc là một tương đương là một tính chất của ánh xạ. Các ánh xạ đi ra từ các phép tạo kiểu và các ánh xạ đi vào các tích thớ có các tính chất phổ dụng của chúng. Các họ trên một kiểu và các ánh xạ đi vào kiểu đó là cùng một thứ. Các cấu trúc chuyển được dọc theo các tương đương. @fig:uafe-two-loops vẽ hai vòng trong vũ trụ tại $\mathbf{2}$.

::: figure fig:uafe-two-loops {fig=f11-uafe-two-loops width=0.8}
Vũ trụ $\mathcal{U}_0$ ở gần điểm $\mathbf{2}$, với hai vòng tại điểm đó. Vòng $\mathrm{refl}_{\mathbf{2}}$ giữ mỗi phần tử của $\mathbf{2}$ ở nguyên chỗ của nó. Vòng $\mathrm{ua}(\mathrm{exch})$ lấy từ phép đổi chỗ, và phép vận chuyển dọc theo vòng này đưa $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$ và đưa $1_{\mathbf{2}}$ tới $0_{\mathbf{2}}$, sai khác một đường. Hai vòng này không bằng nhau.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu tiên đề đơn trị, tính phép vận chuyển dọc theo $\mathrm{ua}(e)$, sai khác một đường, và tìm một vòng trong vũ trụ không phải là $\mathrm{refl}$;
- dùng quy nạp tương đương để chứng minh một phát biểu về mọi tương đương xuất phát từ một kiểu, chỉ cần trường hợp của phát biểu đó tại ánh xạ đồng nhất;
- chứng minh tính ngoại diên của hàm từ tính đơn trị, và nói rõ mỗi bước dùng những kết quả nào và cần vũ trụ nào;
- chứng minh rằng mỗi loại trong ba loại dữ liệu của một tương đương có nhiều nhất một phần tử, sai khác các đường;
- đi lại giữa một họ trên một kiểu và một ánh xạ đi vào kiểu đó, và chuyển một cấu trúc, chẳng hạn một phép toán hai ngôi, dọc theo một tương đương.

## Kiến thức cần có

Bạn cần toàn bộ Chương 3. Trong đó có các kiểu co rút được, các cái co rút và các kiểu một điểm có gốc (@prop:eqvt-singleton, @prop:eqvt-retract-contractible, @prop:eqvt-sigma-contractible). Có các thớ (@def:eqvt-fibre, @prop:eqvt-fibre-projection, @prop:eqvt-total-fibres) và ba loại dữ liệu của một tương đương (@lem:eqvt-biinv-inverse, @thm:eqvt-adjointify, @thm:eqvt-contractible-fibres). Cũng có các quy tắc của @sec:eqvt-calculus, định lý cơ bản (@thm:eqvt-fundamental-identity) và các tích thớ (@def:eqvt-pullback). Từ Chương 2, bạn cần các [[homotopy-of-functions|đồng luân]] (@def:pths-homotopy), phép vận chuyển (@prop:pths-transport-laws, @prop:pths-transport-functions), các đường trong các kiểu Σ (@thm:pths-sigma-paths) và các [[loop-space-of-type|không gian vòng]] (@def:pths-loops). Từ Chương 1, bạn cần các vũ trụ tích lũy (@sec:mltt-universes), danh sách những gì cuốn sách giả thiết (@sec:mltt-axioms) và [[type-theoretic-choice|ánh xạ chọn]] (@thm:mltt-choice-map). Từ F7, bạn cần [[univalence-axiom]] (@def:idty-univalence) và phát biểu của [[function-extensionality]] (@thm:idty-ua-funext). Với bài tập Lean, bạn cần các tương đương của Lean trong F7 (@def:idty-equivalence).
