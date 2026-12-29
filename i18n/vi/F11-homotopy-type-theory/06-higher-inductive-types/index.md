---
title: "Kiểu quy nạp bậc cao: đường tròn, phép treo, đối tích thớ"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/index.md
source_hash: "b03fb324"
translator: agent
reviewed_by: ""
---

Một kiểu quy nạp được cho bởi các điểm của nó. Một kiểu quy nạp bậc cao được cho bởi các điểm của nó và bởi các đường giữa chúng. Với các quy tắc như thế, ta dựng đường tròn từ một điểm và một vòng, và dán hai kiểu dọc theo một kiểu thứ ba để được đối tích thớ. Các phép treo, các mặt cầu, các phép nối hai kiểu, các tổng nêm và các đối thớ đều là các đối tích thớ. Các quy tắc cho biết cách dựng ánh xạ đi ra từ các kiểu này, và các ánh xạ đi ra là tất cả những gì ta biết về chúng. Vì vậy chương này chứng minh các định lý của nó nhờ các ánh xạ đi ra: một kiểu được xác định bởi các ánh xạ đi ra từ nó, và một họ trên một đối tích thớ có không gian toàn phần cũng là một đối tích thớ. @fig:hits-sphere-tower vẽ các mặt cầu đầu tiên, mỗi mặt cầu được dán từ hai bản sao của một điểm dọc theo mặt cầu đứng trước nó.

::: figure fig:hits-sphere-tower {fig=f11-hits-sphere-tower width=0.9}
Các mặt cầu $S^0$, $S^1$ và $S^2$. Mặt cầu $S^0 = \mathbf{2}$ có hai điểm. Phép treo của một kiểu thêm hai cực $\mathrm{N}$ và $\mathrm{S}$, và thêm một kinh tuyến từ $\mathrm{N}$ tới $\mathrm{S}$ cho mỗi điểm của kiểu đó. Hai kinh tuyến trên $S^0$ tạo thành một đường tròn, và các kinh tuyến trên đường tròn tạo thành một mặt cầu.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu các quy tắc của đường tròn và của một đối tích thớ, kèm vũ trụ của mỗi kiểu và các quy tắc tính, và suy ra phép đệ quy từ phép quy nạp;
- tính kiểu của các ánh xạ đi ra từ đường tròn, từ một đối tích thớ, một phép treo, một phép nối hai kiểu, một tổng nêm và một đối thớ;
- chứng minh rằng đường tròn là phép treo của $\mathbf{2}$, và rằng các ánh xạ bảo toàn điểm gốc đi ra từ một phép treo là các ánh xạ bảo toàn điểm gốc đi vào một không gian vòng;
- chứng minh rằng hai kiểu tương đương với nhau, từ một tương đương tự nhiên giữa các ánh xạ đi ra từ chúng;
- mô tả một họ trên một đối tích thớ bằng dữ liệu trên các mảnh, và tính không gian toàn phần của nó nhờ bổ đề làm phẳng;
- chứng minh rằng phép nối của hai đường tròn là mặt cầu $S^3$.

## Kiến thức cần có

Bạn cần Chương 2: [[dependent-action-on-paths|tác động phụ thuộc lên đường]] (@def:pths-apd), phép vận chuyển (@prop:pths-transport-laws, @thm:pths-transport-paths), các đường nằm trên một đường (@def:pths-over), các đường trong các kiểu Σ (@thm:pths-sigma-paths) và các kiểu có điểm gốc cùng không gian vòng của chúng (@def:pths-pointed, @def:pths-loops). Bạn cần Chương 3: các kiểu một điểm có gốc (@prop:eqvt-singleton), các nghịch đảo (@lem:eqvt-biinv-inverse), các quy tắc cho tương đương (@sec:eqvt-calculus) và [[fundamental-theorem-of-identity-types|định lý cơ bản về kiểu đồng nhất]] (@thm:eqvt-fundamental-identity). Bạn cần Chương 4: phép vận chuyển dọc theo $\mathrm{ua}$ (@lem:uafe-transport-ua), một vòng của vũ trụ không phải là $\mathrm{refl}$ (@prop:uafe-universe-not-set), quy nạp tương đương (@thm:uafe-equivalence-induction), [[function-extensionality|tính ngoại diên của hàm]] (@thm:uafe-funext) và các ánh xạ đi ra từ các phép tạo kiểu (@prop:uafe-universal, @prop:uafe-choice). Từ Chương 1, bạn cần danh sách những gì cuốn sách giả thiết (@sec:mltt-axioms), nơi đường tròn và đối tích thớ xuất hiện lần đầu. Từ Chương 5, bạn chỉ cần hai từ “tập hợp” và “mệnh đề”. Từ G5, bạn cần phép treo của một không gian để so sánh, và không chứng minh nào dùng đến nó.
